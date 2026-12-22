import os
import re
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

from nrcombo_relic_rules import CORE_EFFECT_POOLS, core_relic_rule_issue


_MASK = (1 << 64) - 1
_EFFECT = re.compile(r"(?:-?\d+|[A-Za-z][A-Za-z0-9_-]*):-?\d+")
_RECORD = re.compile(rb"([rc] [0-9]+ [0-9]+ [0-9]+ [0-9]+ [0-9]+) ([^\s]+) ([^\s]+) ([^\s]+) ([0-9a-fA-F]{16})(\r?\n)?")
_HEADER = b"EldenNR.Relics 3"
MOD_RELIC_GRADES = range(1, 7)
CORE_RELIC_GRADES = range(4)
CORE_RELIC_TYPES = (
    "大器晩成", "猎首", "登峰造极", "少年得志", "苦行", "Core type 5", "Core type 6",
)
RELIC_CAPACITY = 6000


def _rotl(value: int, shift: int) -> int:
    return ((value << shift) | (value >> (64 - shift))) & _MASK


def _sip_round(v0: int, v1: int, v2: int, v3: int) -> tuple[int, int, int, int]:
    v0 = (v0 + v1) & _MASK
    v1 = _rotl(v1, 13) ^ v0
    v0 = _rotl(v0, 32)
    v2 = (v2 + v3) & _MASK
    v3 = _rotl(v3, 16) ^ v2
    v0 = (v0 + v3) & _MASK
    v3 = _rotl(v3, 21) ^ v0
    v2 = (v2 + v1) & _MASK
    v1 = _rotl(v1, 17) ^ v2
    return v0, v1, _rotl(v2, 32), v3


def _relic_seal(seed: int, prefix: bytes, effects: tuple[bytes, bytes, bytes]) -> bytes:
    fields = prefix.split(b" ")
    # The on-disk flags field is excluded from the signed text.
    payload = b" ".join((*fields[:4], fields[5], *effects))
    k0 = seed ^ 0xD30E16CAF03DA479
    k1 = _rotl(seed, 29) ^ 0xF5C735780FFD2380
    v0 = 0x736F6D6570736575 ^ k0
    v1 = 0x646F72616E646F6D ^ k1
    v2 = 0x6C7967656E657261 ^ k0
    v3 = 0x7465646279746573 ^ k1

    end = len(payload) // 8 * 8
    blocks = [
        int.from_bytes(payload[index:index + 8], "little")
        for index in range(0, end, 8)
    ]
    blocks.append((len(payload) & 0xFF) << 56 | int.from_bytes(payload[end:], "little"))
    for block in blocks:
        v3 ^= block
        v0, v1, v2, v3 = _sip_round(*_sip_round(v0, v1, v2, v3))
        v0 ^= block

    v2 ^= 0xFF
    for _ in range(4):
        v0, v1, v2, v3 = _sip_round(v0, v1, v2, v3)
    return f"{v0 ^ v1 ^ v2 ^ v3:016x}".encode("ascii")


@dataclass(frozen=True)
class ModRelic:
    id: int
    color: int
    grade: int
    effects: tuple[str, str, str]
    verified: bool
    line_index: int


class ModRelicInventory:
    def __init__(self, path: Path):
        self.path = path
        self._original = path.read_bytes()
        self._lines = self._original.splitlines(keepends=True)
        if not self._lines or self._lines[0].removeprefix(b"\xef\xbb\xbf").rstrip() != _HEADER:
            raise ValueError("Unsupported NRCombo relic inventory format.")

        keys = [line.split()[1:] for line in self._lines if line.startswith(b"k ")]
        self._seed = None
        if len(keys) == 1 and len(keys[0]) == 1 and re.fullmatch(rb"[0-9a-fA-F]{16}", keys[0][0]):
            self._seed = int(keys[0][0], 16)

        self.relics = []
        self.core_relics = []
        for index, line in enumerate(self._lines):
            if not line.startswith((b"r ", b"c ")):
                continue
            record = _RECORD.fullmatch(line)
            if record is None:
                raise ValueError(f"Invalid NRCombo relic record on line {index + 1}.")
            prefix, first, second, third, seal, _ = record.groups()
            kind, relic_id, color, grade, _, _ = prefix.split()
            raw_effects = (first, second, third)
            verified = self._seed is not None and _relic_seal(self._seed, prefix, raw_effects) == seal.lower()
            effects = tuple(effect.decode("ascii") for effect in raw_effects)
            is_core = kind == b"c"
            collection = self.core_relics if is_core else self.relics
            collection.append(ModRelic(int(relic_id), int(color), int(grade), effects, verified, index))

    def add_core_relic(self, core_type: int, grade: int) -> tuple[int, Path]:
        if self._seed is None or self._seed == 0:
            raise ValueError("The NRCombo seal key is missing or invalid.")
        if core_type not in range(len(CORE_RELIC_TYPES)) or grade not in CORE_RELIC_GRADES:
            raise ValueError("Select a core relic type and a grade from 0 to 3.")
        if len(self.relics) + len(self.core_relics) >= RELIC_CAPACITY:
            raise ValueError("The NRCombo inventory is full (6,000 relics). Free a slot in the game first.")

        metadata = [index for index, line in enumerate(self._lines) if line.startswith(b"m ")]
        if len(metadata) != 1:
            raise ValueError("Could not find the NRCombo inventory counters.")
        meta_index = metadata[0]
        meta = re.fullmatch(rb"m((?: [0-9]+){6})(\r?\n)", self._lines[meta_index])
        if meta is None:
            raise ValueError("Invalid NRCombo inventory counters.")
        values = [int(value) for value in meta[1].split()]
        # IDs and acquisition order are independent counters shared with regular relics.
        next_id, next_order = values[2:4]
        for line in self._lines:
            fields = line.split(maxsplit=6)
            if len(fields) >= 6 and fields[0] in (b"r", b"c", b"hr", b"hc"):
                next_id = max(next_id, int(fields[1]) + 1)
                next_order = max(next_order, int(fields[5]) + 1)
        if not 0 < next_id < 0xFFFFFFFF or not 0 < next_order < 0xFFFFFFFF:
            raise ValueError("NRCombo inventory counters are out of range.")
        values[2:4] = [next_id + 1, next_order + 1]

        # A core relic rolls one distinct effect per grade. Variant zero exists for each effect.
        identifiers = (*CORE_EFFECT_POOLS[core_type][:grade], *([-1] * (3 - grade)))
        effects = tuple(f"{effect}:0".encode("ascii") for effect in identifiers)
        prefix = f"c {next_id} {core_type} {grade} 16 {next_order}".encode("ascii")
        seal = _relic_seal(self._seed, prefix, effects)
        lines = self._lines.copy()
        lines[meta_index] = b"m " + b" ".join(str(value).encode("ascii") for value in values) + meta[2]
        insert_at = self.core_relics[-1].line_index + 1 if self.core_relics else len(lines)
        if insert_at and not lines[insert_at - 1].endswith(b"\n"):
            lines[insert_at - 1] += meta[2]
        lines.insert(insert_at, b" ".join((prefix, *effects, seal)) + meta[2])
        return next_id, self._write_lines(lines)

    def save_relic(self, relic: ModRelic, grade: int, effects: tuple[str, str, str]) -> Path | None:
        is_core = relic in self.core_relics
        if self._seed is None or not relic.verified or (not is_core and relic not in self.relics):
            raise ValueError("The current relic seal could not be verified.")
        if len(effects) != 3 or any(not _EFFECT.fullmatch(effect) for effect in effects):
            raise ValueError("Each effect must use the NRCombo key:value format.")
        if is_core:
            issue = core_relic_rule_issue(relic.color, grade, effects)
            if issue:
                raise ValueError(issue)
        elif grade != relic.grade and grade not in MOD_RELIC_GRADES:
            raise ValueError("NRCombo relic grade must be between 1 and 6.")
        if grade == relic.grade and effects == relic.effects:
            return None
        prefix, _, _, _, _, ending = _RECORD.fullmatch(self._lines[relic.line_index]).groups()
        if grade != relic.grade:
            fields = prefix.split(b" ")
            fields[3] = str(grade).encode("ascii")
            prefix = b" ".join(fields)
        raw_effects = tuple(effect.encode("ascii") for effect in effects)
        seal = _relic_seal(self._seed, prefix, raw_effects)
        replacement = b" ".join((prefix, *raw_effects, seal)) + (ending or b"")
        lines = self._lines.copy()
        lines[relic.line_index] = replacement
        return self._write_lines(lines)

    def _write_lines(self, lines: list[bytes]) -> Path:
        if self.path.read_bytes() != self._original:
            raise ValueError("The NRCombo inventory changed on disk. Reload it before editing.")
        with NamedTemporaryFile(
            dir=self.path.parent, prefix=f"{self.path.name}.editor-", suffix=".bak", delete=False
        ) as backup:
            backup.write(self._original)
        backup_path = Path(backup.name)
        pending_path = None
        try:
            with NamedTemporaryFile(dir=self.path.parent, suffix=".tmp", delete=False) as pending:
                pending_path = Path(pending.name)
                pending.writelines(lines)
                pending.flush()
                os.fsync(pending.fileno())
            if self.path.read_bytes() != self._original:
                raise ValueError("The NRCombo inventory changed on disk. Reload it before editing.")
            os.replace(pending_path, self.path)
        finally:
            if pending_path is not None:
                pending_path.unlink(missing_ok=True)
        return backup_path


def read_mod_relic_inventory(path: Path) -> list[ModRelic]:
    return ModRelicInventory(path).relics
