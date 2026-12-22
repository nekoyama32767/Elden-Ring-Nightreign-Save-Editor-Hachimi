"""Effect rules from the NRCombo 2.8.1 RoguelikeCore tables."""

import re
from collections.abc import Iterable
from typing import NamedTuple


class EffectRule(NamedTuple):
    color: int
    auxiliary: bool
    grade_mask: int
    variants: int
    slot_mask: int


_EFFECT_RULES = {
    "NF-outpost-growth": EffectRule(0, False, 0b111111, 1, 1),
    "NF-outpost-health-growth": EffectRule(3, False, 0b111111, 1, 1),
    "NF-outpost-resource-growth": EffectRule(2, False, 0b111111, 1, 1),
    "NF-outpost-stamina-growth": EffectRule(3, False, 0b111111, 1, 1),
    "NF-outpost-status-growth": EffectRule(3, False, 0b111111, 1, 1),
    "NF-6030600": EffectRule(1, False, 0b111111, 1, 3),
    "NF-6090000": EffectRule(1, False, 0b111111, 1, 3),
    "NF-6160000": EffectRule(3, False, 0b111111, 1, 1),
    "NF-7012200": EffectRule(3, False, 0b111111, 1, 3),
    "NF-7030700": EffectRule(3, False, 0b111111, 1, 1),
    "NF-7035700": EffectRule(0, False, 0b111111, 1, 1),
    "NF-7050100": EffectRule(2, False, 0b111111, 1, 3),
    "NF-7120000": EffectRule(0, False, 0b111111, 7, 1),
    "NF-7260700": EffectRule(3, False, 0b111111, 1, 1),
    "NF-7260900": EffectRule(3, False, 0b111111, 1, 3),
    "NF-8450000": EffectRule(0, False, 0b111111, 1, 1),
    "NF-8610300": EffectRule(0, False, 0b111111, 4, 1),
    "NF-8620000": EffectRule(1, False, 0b111111, 1, 1),
    "NF-8630100": EffectRule(1, False, 0b111111, 1, 1),
    "NF-8630200": EffectRule(0, False, 0b111111, 7, 1),
    "NF-8690000": EffectRule(0, False, 0b111111, 5, 1),
    "NF-attack-negation": EffectRule(3, False, 0b111111, 1, 3),
    "NF-backstab-stealth": EffectRule(3, False, 0b111111, 1, 1),
    "NF-combo-fp": EffectRule(1, False, 0b111111, 1, 1),
    "NF-critical-cycle": EffectRule(1, False, 0b111111, 1, 3),
    "NF-damage-trigger-rot-enchant": EffectRule(0, False, 0b111111, 1, 3),
    "NF-fp-rest-madness": EffectRule(1, False, 0b111111, 1, 3),
    "NF-guard-heal": EffectRule(3, False, 0b111111, 1, 3),
    "NF-halberd-charge-whirlwind": EffectRule(0, False, 0b111111, 1, 1),
    "NF-hit-fp": EffectRule(1, False, 0b111111, 1, 1),
    "NF-hit-hp": EffectRule(3, False, 0b111111, 1, 3),
    "NF-hit-stamina": EffectRule(3, False, 0b111111, 1, 3),
    "NF-item-support": EffectRule(2, False, 0b111111, 1, 3),
    "NF-kill-heal-team": EffectRule(3, False, 0b111111, 1, 3),
    "NF-low-threat": EffectRule(3, False, 0b111111, 1, 1),
    "NF-passive-fp": EffectRule(1, False, 0b111111, 1, 3),
    "NF-passive-hp": EffectRule(3, False, 0b111111, 1, 3),
    "NF-regain": EffectRule(3, False, 0b111111, 1, 1),
    "NF-skill-charge": EffectRule(1, False, 0b111111, 1, 3),
    "NF-timed-glintblades": EffectRule(0, False, 0b111111, 1, 1),
    "NF-ultimate-skill-reset": EffectRule(1, False, 0b111111, 1, 3),
    "NF-ultimate-team-heal": EffectRule(3, False, 0b111111, 1, 1),
    "NF-walking-attack": EffectRule(0, False, 0b111111, 3, 1),
    "NF-weapon-find-bias": EffectRule(2, False, 0b111111, 9, 1),
    "NF-10001": EffectRule(0, True, 0b111111, 1, 3),
    "NF-10002": EffectRule(0, True, 0b111110, 1, 3),
    "NF-6001400": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6001500": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6002600": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6003000": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6035100": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6040100": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6040300": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6260000": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6260300": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6260400": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6600000": EffectRule(0, True, 0b111111, 1, 3),
    "NF-6610400": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6610500": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6610600": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6610700": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6611001": EffectRule(4, False, 0b111111, 1, 2),
    "NF-6611200": EffectRule(4, True, 0b111111, 1, 2),
    "NF-6611400": EffectRule(4, False, 0b111111, 1, 2),
    "NF-7000800": EffectRule(4, False, 0b111111, 1, 2),
    "NF-7001000": EffectRule(4, False, 0b111111, 1, 2),
    "NF-7006000": EffectRule(0, False, 0b111111, 1, 3),
    "NF-7006400": EffectRule(4, False, 0b111111, 1, 2),
    "NF-7006600": EffectRule(4, True, 0b111111, 1, 2),
    "NF-7006700": EffectRule(4, True, 0b111111, 1, 2),
    "NF-7012300": EffectRule(3, False, 0b111111, 1, 3),
    "NF-7035800": EffectRule(0, True, 0b111111, 1, 3),
    "NF-7037600": EffectRule(0, True, 0b111111, 1, 3),
    "NF-7037700": EffectRule(0, True, 0b111111, 1, 3),
    "NF-7040000": EffectRule(4, True, 0b111111, 1, 2),
    "NF-7040200": EffectRule(4, True, 0b111111, 1, 2),
    "NF-7043000": EffectRule(4, True, 0b111110, 1, 2),
    "NF-7080000": EffectRule(0, True, 0b111111, 6, 3),
    "NF-7150000": EffectRule(0, True, 0b111111, 1, 3),
    "NF-7330000": EffectRule(4, True, 0b111111, 6, 2),
    "NF-8140000": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8220000": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8300000": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8320000": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8320100": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8320300": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8320400": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8330200": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8330400": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8330900": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8340000": EffectRule(4, True, 0b111111, 1, 2),
    "NF-8340100": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8610700": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8620100": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8652000": EffectRule(4, False, 0b111111, 1, 2),
    "NF-8660000": EffectRule(4, True, 0b111111, 1, 2),
    "NF-8670000": EffectRule(4, True, 0b111110, 1, 2),
    "NF-8670100": EffectRule(4, False, 0b111111, 1, 2),
    "NF-economy": EffectRule(4, False, 0b111111, 1, 2),
    "NF-finisher-attack": EffectRule(0, True, 0b111111, 1, 3),
    "NF-knockback-defense": EffectRule(3, False, 0b111111, 1, 3),
    "NF-self-prayer-attack": EffectRule(0, True, 0b111111, 1, 3),
    "NF-sprint-roll-attack": EffectRule(4, True, 0b111110, 1, 2),
    "NF-team-stamina": EffectRule(3, False, 0b111111, 1, 1),
    "NF-ultimate-attack": EffectRule(0, True, 0b111111, 1, 3),
    "NF-ultimate-charge-rate": EffectRule(4, False, 0b111111, 1, 2),
    "NF-ultimate-max-hp": EffectRule(3, False, 0b111111, 1, 3),
    "NF-three-shields-hp": EffectRule(3, False, 0b111111, 1, 3),
    "NF-three-catalysts-fp": EffectRule(1, False, 0b111111, 1, 3),
    "NQ-forge-road": EffectRule(2, False, 0b111111, 1, 1),
    "NF-damage-reduction-all": EffectRule(4, False, 0b111111, 1, 2),
    "NF-skill-ultimate-damage": EffectRule(4, True, 0b111111, 1, 2),
    "NF-ultimate-full-attack": EffectRule(0, True, 0b111111, 1, 3),
    "NF-skill-cooldown-defense": EffectRule(3, False, 0b111111, 1, 3),
    "NF-ailment-buildup": EffectRule(4, True, 0b111111, 1, 2),
    "NF-bleed-chain": EffectRule(0, False, 0b111100, 1, 1),
    "NF-auto-revive": EffectRule(3, False, 0b110000, 1, 1),
    "NF-rain-damage": EffectRule(4, False, 0b111111, 1, 2),
    "NF-ultimate-hit-heal": EffectRule(3, False, 0b111111, 1, 3),
    "NF-levelup-regrant": EffectRule(2, False, 0b111111, 1, 3),
    "NF-pickup-extra": EffectRule(2, False, 0b111111, 1, 3),
    "NF-shop-more": EffectRule(2, False, 0b111111, 1, 1),
    "NF-shop-free-refresh": EffectRule(2, False, 0b111111, 1, 1),
    "NF-charged-spell-guard": EffectRule(3, False, 0b111111, 1, 3),
    "NF-bubble-shield": EffectRule(3, False, 0b111111, 1, 3),
    "NF-flask-random-buff": EffectRule(2, False, 0b111111, 1, 3),
    "NF-ally-down-buff": EffectRule(3, False, 0b111111, 1, 1),
    "NF-strong-foe": EffectRule(4, True, 0b111111, 1, 2),
    "NF-flask-charge": EffectRule(2, False, 0b111111, 1, 3),
    "NF-merchant-quest": EffectRule(2, False, 0b111111, 1, 1),
    "NF-curse-rot-kin": EffectRule(0, False, 0b111111, 1, 1),
    "NF-curse-blood": EffectRule(3, False, 0b111111, 1, 1),
    "NF-curse-frost": EffectRule(1, False, 0b111111, 1, 1),
    "NF-curse-sleep": EffectRule(3, False, 0b111111, 1, 1),
    "NF-curse-madness": EffectRule(0, False, 0b111111, 1, 1),
    "NF-stat-vigor": EffectRule(4, False, 0b111111, 1, 2),
    "NF-stat-endurance": EffectRule(4, False, 0b111111, 1, 2),
    "NF-stat-mind": EffectRule(4, False, 0b111111, 1, 2),
    "NQ-jiahao-road": EffectRule(2, False, 0b111111, 1, 1),
}

# External effect IDs registered by the NRCombo 2.8.1 loader.
_EXTERNAL_EFFECT_IDS = frozenset((
    0, 19001, 100000, 311100, 320400, 320500, 320600, 320700, 320900, 321200, 321300, 321604, 321700,
    321800, 321810, 321830, 321900, 322000, 322100, 322200, 330600, 330900, 340710, 340730, 340740,
    340800, 340900, 341000, 350210, 350300, 350310, 350400, 350410, 350500, 350600, 350700, 360200,
    360700, 361100, 370010, 370020, 370030, 370040, 370050, 370060, 370070, 6030200, 6030600,
    6030800, 6040300, 6040400, 6040500, 6043100, 6060300, 6060400, 6060500, 6060600, 6090000,
    6500000, 6500100, 6500200, 6500300, 6500400, 6500500, 6500600, 6500700, 6500800, 6500900,
    6610400, 6610500, 6610600, 6611400, 6621000, 6621100, 6621200, 6621300, 6621400, 6621500,
    6621600, 6621700, 6621800, 6621900, 6622000, 6622100, 6622200, 6622300, 6622400, 6622500,
    6622600, 6622700, 6622800, 6622900, 6623000, 6623100, 6623200, 6624000, 6624100, 6624200,
    6624300, 6624400, 6624500, 6630000, 6630100, 6630200, 6630300, 6630400, 6630500, 6630600,
    6630700, 6630800, 6630900, 6631000, 6631100, 6631200, 6631300, 6631400, 6631500, 6631600,
    6631700, 6631800, 6631900, 6632000, 6632100, 6632200, 6632300, 6632400, 6632500, 6632600,
    6632700, 6632800, 6632900, 6633000, 6633100, 6633200, 6633300, 6633400, 6633500, 6640000,
    6640100, 6641000, 6641100, 6642000, 6642100, 6643000, 6643100, 6644000, 6644100, 6645000,
    6645100, 6646000, 6646100, 6647000, 6647100, 6647200, 6647300, 6647400, 6647500, 6820000,
    6820100, 6820200, 6820300, 6820400, 6820600, 6830000, 6830100, 6830200, 6830300, 6830400,
    6840000, 6840100, 6840200, 6850200, 6850500, 6850600, 6850700, 6850800, 6850900, 6851000,
    6851100, 6851200, 6851300, 6851400, 6851500, 6851700, 7000090, 7000190, 7000290, 7001100,
    7001409, 7002600, 7002700, 7002800, 7002900, 7003000, 7003100, 7003200, 7003300, 7003400,
    7003500, 7003600, 7005600, 7006200, 7006300, 7006400, 7006500, 7006700, 7010200, 7010500,
    7010700, 7010900, 7011000, 7011200, 7011600, 7011700, 7012000, 7012200, 7020000, 7030000,
    7030200, 7030600, 7030700, 7030800, 7030900, 7031200, 7031300, 7031800, 7031900, 7032400,
    7032700, 7032800, 7032900, 7033200, 7033400, 7034100, 7034400, 7034500, 7034600, 7034700,
    7035100, 7035400, 7035410, 7035500, 7035510, 7035700, 7035800, 7035900, 7036000, 7036010,
    7036100, 7036200, 7036300, 7036400, 7036500, 7036800, 7036900, 7037000, 7037300, 7037600,
    7037700, 7037800, 7040100, 7040300, 7040400, 7040500, 7043000, 7043100, 7043200, 7043300,
    7043400, 7043500, 7043600, 7043700, 7043800, 7044000, 7044100, 7044200, 7044300, 7044400,
    7044500, 7044600, 7050000, 7050010, 7060000, 7060100, 7060200, 7070000, 7080000, 7080100,
    7080200, 7080300, 7080400, 7080500, 7080600, 7080700, 7080800, 7080900, 7081000, 7081100,
    7081200, 7081300, 7081400, 7081500, 7081700, 7081800, 7081900, 7082000, 7082100, 7082200,
    7082300, 7082400, 7082500, 7082600, 7082700, 7082800, 7082900, 7083000, 7083100, 7083200,
    7090000, 7090100, 7090300, 7100100, 7110000, 7120000, 7120100, 7120200, 7120300, 7120400,
    7120500, 7120600, 7120900, 7121100, 7121200, 7121300, 7121400, 7121500, 7121600, 7121700,
    7121800, 7121900, 7122000, 7122100, 7122200, 7122300, 7122400, 7122500, 7122600, 7122700,
    7122800, 7122900, 7123000, 7123100, 7123200, 7123300, 7123400, 7123500, 7123600, 7123700,
    7123800, 7123900, 7124000, 7124100, 7124300, 7124400, 7124500, 7124600, 7124700, 7150000,
    7160000, 7170100, 7220000, 7240000, 7260000, 7260300, 7260400, 7260700, 7260800, 7260900,
    7270100, 7280000, 7290000, 7310000, 7330000, 7330100, 7330200, 7330300, 7330400, 7330500,
    7330600, 7330700, 7330800, 7330900, 7331000, 7331100, 7331200, 7331300, 7331400, 7331500,
    7331700, 7331800, 7331900, 7332000, 7332100, 7332200, 7332300, 7332400, 7332500, 7332600,
    7332700, 7340000, 7340100, 7340200, 7340300, 7340400, 7340500, 7340600, 7340700, 7340800,
    7340900, 7341000, 7341100, 7341200, 7341300, 7341400, 7341500, 7341700, 7341800, 7341900,
    7342000, 7342100, 7342200, 7342300, 7342400, 7350000, 7350100, 7350200, 7350300, 7350400,
    7350500, 7350600, 7350700, 7350800, 7350900, 7351000, 7351100, 7351200, 7351300, 7351400,
    7351500, 7351700, 7351800, 7351900, 7352000, 7352100, 7352200, 7352300, 7352400, 7360600,
    7360900, 7361200, 7361300, 7362100, 7370300, 7370400, 7370600, 7370900, 7371500, 8320400,
    8320410, 8320420, 8320500, 8320510, 8320520, 8320600, 8320610, 8320620, 8320700, 8320710,
    8320720, 8330500, 8330700, 8330900, 8330920, 8350400, 8360000, 8370000, 8391000, 8391002,
    8391004, 8391006, 8391008, 8391010, 8391012, 8391014, 8391016, 8391018, 8391020, 8391022,
    8391024, 8391026, 8391028, 8391030, 8391032, 8391034, 8391036, 8391038, 8391040, 8391042,
    8391044, 8391046, 8391048, 8391050, 8391052, 8391054, 8391056, 8391058, 8391060, 8391062,
    8391064, 8391066, 8391068, 8391070, 8391073, 8391076, 8391078, 8391080, 8391082, 8391084,
    8391087, 8391089, 8391091, 8391093, 8391097, 8391099, 8391102, 8391106, 8391110, 8391113,
    8391116, 8391118, 8391120, 8391125, 8391130, 8391135, 8391140, 8391145, 8391148, 8391151,
    8391154, 8391157, 8391159, 8391161, 8391163, 8391165, 8391167, 8391169, 8391171, 8391173,
    8391175, 8391177, 8391179, 8391181, 8391183, 8391185, 8391187, 8391189, 8391191, 8391193,
    8391195, 8391197, 8391199, 8391201, 8391203, 8391205, 8391207, 8391209, 8391211, 8391213,
    8391215, 8391217, 8391219, 8391221, 8391223, 8391229, 8391236, 8391238, 8410000, 8410100,
    8410110, 8420100, 8420110, 8420200, 8430000, 8440200, 8450000, 8450100, 8450110, 8460100,
    8460200, 8460300, 8460400, 8460500, 8473310, 8500000, 8520010, 8530000, 8530100, 8530200,
    8540000, 8600300, 8610000, 8610100, 8610300, 8610400, 8610500, 8610600, 8610700, 8610710,
    8610720, 8620000, 8620010, 8620020, 8620100, 8620110, 8620120, 8630000, 8630010, 8630100,
    8630110, 8630120, 8630200, 8630300, 8630400, 8630500, 8630600, 8630700, 8630800, 8640000,
    8640100, 8642000, 8650000, 8650100, 8652000, 8652010, 8652020, 8652100, 8652110, 8652120,
    8660200, 8660300, 8660310, 8680000, 8680100, 8690000, 8690100, 8690200, 8690300, 8690400,
    8700002, 8710002, 8760000, 8760050, 8760150, 8760200, 8760250, 8761000, 8761050, 8761100,
    8761150, 8762000, 8762050, 8763000, 8763050, 8766000, 8766050, 8766060, 8770000, 8770050,
    8771000, 8771050, 8800100, 8800150, 8800200, 8800250, 8801000, 8801050, 8801060, 8810000,
    8810050, 8810200, 8810250, 8810300, 8810400, 8810450, 8813100, 8813161, 8821000, 8821050,
    8830000, 8830050, 8831000, 8831050, 8831200, 8831250, 8850000, 8850050, 8850100, 8850150,
    8850200, 8850250, 8850300, 8850350, 8850400, 8850450, 8850500, 8850550, 8850600, 8850650,
    8850700, 8850800, 8850850, 8850900, 8850950, 8851000, 8851050, 8851100, 8851150, 8851200,
    8851250, 8851300, 8851350, 8851800, 8851850, 8851900, 8851950, 8852000, 8852050, 8880000,
    8880200, 8880300, 8881000, 8881200, 8881500, 8882100, 8882500, 8883000, 8883100, 8883200,
    8883300, 8883400, 8884200, 8884300, 8885100, 8885200, 8900001, 8972050, 8972060, 8972080,
    8972090, 8972100, 8972120, 8972130, 8972433, 8972435, 8976000, 8976020, 8976070, 8976080,
    8976120, 8977400, 8978120, 8979500, 8990000, 8990010, 8990020, 8990030, 8990040, 8990050,
    8990100, 8990110, 8990120, 8990130, 8990140, 8990150, 8990200, 8990210, 8990220, 8990230,
    8990240, 8990250, 8995300, 9021400, 9030900, 9031000, 9031400, 9031500, 9031700, 9040200,
    9040800, 9041000, 9060400, 9071000, 9081000, 9090200, 9100600, 9111500, 9122000, 9130300,
    9150400, 9151100, 9160900, 9170100, 9195000, 9200600, 9210600, 9230500, 9321601, 9330900,
    9341100, 9420000, 9510000, 9520000, 9530000, 9540000, 9550000, 9560000, 9570000, 9580000,
    9590000, 9990000, 12003008, 12100000, 12530113, 12530117, 12550010, 12550020, 76140000, 87753000,
    89976020, 89976040, 89976080, 89976800, 97600020, 99070164, 99216495, 99216610, 99645310,
    99645321, 99646000, 99721300, 99722800, 99725500, 99725600, 99794000, 982931200, 982941200,
    999999999,
)) | frozenset(
    effect_id
    for first, last in (
        (10000, 10002), (11000, 11002), (12000, 12003), (13000, 13002), (14000, 14002), (15000, 15002),
        (16000, 16002), (17000, 17002), (18000, 18002), (310000, 310003), (310100, 310103),
        (310200, 310202), (310400, 310405), (311000, 311001), (311500, 311503), (311600, 311605),
        (311700, 311705), (311800, 311805), (311900, 311901), (312000, 312008), (312100, 312104),
        (312300, 312302), (312500, 312501), (320000, 320001), (320100, 320101), (320200, 320201),
        (320300, 320301), (320800, 320801), (320810, 320811), (321000, 321001), (321500, 321501),
        (321600, 321602), (330000, 330001), (330400, 330401), (330700, 330704), (330800, 330801),
        (340000, 340002), (340100, 340102), (340200, 340202), (340300, 340302), (340400, 340402),
        (340500, 340504), (340700, 340701), (350000, 350001), (350200, 350202), (370000, 370007),
        (6001400, 6001401), (6001500, 6001501), (6001600, 6001601), (6001700, 6001701),
        (6001800, 6001801), (6002600, 6002601), (6002700, 6002701), (6002800, 6002801),
        (6002900, 6002901), (6003000, 6003001), (6003100, 6003101), (6003200, 6003201),
        (6003300, 6003301), (6003400, 6003401), (6003500, 6003501), (6003600, 6003601),
        (6005600, 6005601), (6030900, 6030901), (6035100, 6035101), (6040100, 6040101),
        (6160000, 6160001), (6260000, 6260002), (6260300, 6260301), (6260400, 6260402),
        (6600000, 6600001), (6600100, 6600101), (6610700, 6610702), (6610800, 6610802),
        (6611001, 6611002), (6611100, 6611102), (6611200, 6611202), (6611300, 6611302),
        (6820500, 6820501), (7000000, 7000002), (7000100, 7000102), (7000200, 7000202),
        (7000300, 7000302), (7000400, 7000402), (7000500, 7000502), (7000600, 7000602),
        (7000700, 7000702), (7000800, 7000808), (7000900, 7000908), (7001000, 7001004),
        (7001400, 7001402), (7001500, 7001502), (7001600, 7001602), (7001700, 7001702),
        (7001800, 7001802), (7006000, 7006003), (7006100, 7006103), (7006600, 7006601),
        (7011100, 7011101), (7011300, 7011301), (7011400, 7011401), (7012300, 7012302),
        (7031400, 7031401), (7031500, 7031501), (7032200, 7032202), (7032500, 7032501),
        (7033000, 7033001), (7033100, 7033101), (7033300, 7033301), (7033500, 7033501),
        (7034200, 7034201), (7034300, 7034301), (7034800, 7034801), (7034900, 7034901),
        (7036600, 7036601), (7036700, 7036701), (7037200, 7037201), (7037400, 7037401),
        (7037500, 7037501), (7040000, 7040002), (7040200, 7040201), (7050020, 7050021),
        (7050100, 7050101), (7100110, 7100111), (7100120, 7100121), (7121000, 7121001),
        (7126000, 7126002), (7220100, 7220101), (7220200, 7220201), (7230000, 7230001),
        (7280100, 7280101), (8000000, 8000001), (8010000, 8010001), (8010100, 8010102),
        (8020000, 8020001), (8020200, 8020201), (8100000, 8100001), (8100100, 8100102),
        (8100200, 8100202), (8100300, 8100302), (8100400, 8100402), (8100500, 8100501),
        (8110000, 8110002), (8110010, 8110012), (8110100, 8110102), (8110110, 8110112),
        (8110200, 8110202), (8110210, 8110212), (8110400, 8110402), (8110410, 8110412),
        (8110500, 8110502), (8110510, 8110512), (8110700, 8110703), (8110800, 8110803),
        (8110900, 8110903), (8111000, 8111003), (8120000, 8120001), (8130000, 8130002),
        (8140000, 8140002), (8200000, 8200001), (8200100, 8200102), (8200200, 8200202),
        (8200300, 8200302), (8200400, 8200402), (8200500, 8200501), (8210000, 8210002),
        (8210100, 8210102), (8210200, 8210202), (8210300, 8210302), (8210400, 8210402),
        (8210500, 8210502), (8210600, 8210602), (8210700, 8210701), (8220000, 8220002),
        (8230000, 8230001), (8300000, 8300004), (8310000, 8310002), (8320000, 8320002),
        (8320100, 8320102), (8320300, 8320302), (8330000, 8330002), (8330100, 8330104),
        (8330200, 8330202), (8330300, 8330302), (8330400, 8330401), (8330600, 8330602),
        (8330910, 8330911), (8340000, 8340002), (8340100, 8340102), (8350000, 8350002),
        (8350200, 8350202), (8391233, 8391234), (8420000, 8420002), (8440000, 8440001),
        (8473301, 8473305), (8473400, 8473462), (8479000, 8479079), (8487000, 8487139),
        (8492000, 8492039), (8493300, 8493309), (8500100, 8500102), (8510000, 8510002),
        (8520000, 8520002), (8600100, 8600102), (8600200, 8600202), (8630020, 8630021),
        (8660000, 8660002), (8660100, 8660102), (8670000, 8670002), (8670100, 8670102),
        (8692002, 8692003), (8760100, 8760101), (8810350, 8810351), (8813150, 8813151),
        (8850750, 8850751), (8882400, 8882402), (8885000, 8885001), (8937000, 8937003),
        (8937020, 8937055), (8972000, 8972002), (8972010, 8972012), (8972020, 8972022),
        (8972030, 8972036), (8972040, 8972042), (8972143, 8972154), (8972300, 8972301),
        (8972310, 8972311), (8972447, 8972449), (8979000, 8979005), (8979600, 8979601),
        (9040500, 9040501), (9600000, 9600001), (9990100, 9991099), (12003000, 12003003),
        (12003010, 12003012), (12003014, 12003015), (12530110, 12530111), (12536310, 12536314),
        (12536320, 12536324), (12536330, 12536336), (15050000, 15050004), (15600005, 15600006),
        (15600008, 15600012), (15800000, 15800001), (15900000, 15900004), (18530000, 18530002),
        (18620000, 18620021), (18670000, 18670001), (89976000, 89976004), (89976022, 89976031),
        (89976070, 89976073), (97000803, 97000804), (97000903, 97000904), (97711000, 97711127),
        (97735000, 97735095), (97760000, 97760015), (99070150, 99070152), (99070154, 99070156),
        (99070161, 99070162), (99645325, 99645326), (99880000, 99880008), (99900000, 99900368),
        (99910000, 99910004),
    )
    for effect_id in range(first, last + 1)
)


# Each row contains Simplified Chinese, English, Traditional Chinese and Japanese.
_WEAPON_GROUPS = (
    ("刀剑类", "Swords and Blades", "刀劍類", "刀剣類"),
    ("斧槌与连枷类", "Axes, Hammers, and Flails", "斧槌與連枷類", "斧・槌・フレイル類"),
    ("长柄重兵类", "Polearms and Heavy Weapons", "長柄重兵類", "長柄・大型武器類"),
    ("拳爪类", "Fists and Claws", "拳爪類", "拳・爪類"),
    ("软鞭类", "Whips", "軟鞭類", "鞭類"),
    ("弓弩类", "Bows and Crossbows", "弓弩類", "弓・弩類"),
    ("法器类", "Casting Tools", "法器類", "触媒類"),
    ("盾类", "Shields", "盾類", "盾類"),
    ("火把类", "Torches", "火把類", "松明類"),
)
_WEAPON_FORMATS = {
    "NF-7330000": ("提升%s的攻击力，并降低精力消耗", "Improved Attack Power and Reduced Stamina Cost With %s", "提升%s的攻擊力，並降低精力消耗", "%sの攻撃力上昇、スタミナ消費軽減"),
    "NF-7080000": ("装备三件以上%s时，提升攻击力", "Improved Attack Power With 3 or More %s Armaments Equipped", "裝備三件以上%s時，提升攻擊力", "%sの武器を3つ以上装備時、攻撃力上昇"),
    "NF-weapon-find-bias": ("通过潜在能力，更容易找到%s", "Dormant Power Helps Discover %s", "透過潛在能力，更容易找到%s", "潜在する力から%sを見つけやすくなる"),
}
_VARIANT_NAMES = {
    "NF-7120000": (
        ("出击时的武器，附加魔力属性攻击力", "Starting armament deals magic damage", "出擊時的武器，附加魔力屬性攻擊力", "出撃時の武器に魔力攻撃力を付加"),
        ("出击时的武器，附加火属性攻击力", "Starting armament deals fire damage", "出擊時的武器，附加火屬性攻擊力", "出撃時の武器に炎攻撃力を付加"),
        ("出击时的武器，附加雷属性攻击力", "Starting armament deals lightning damage", "出擊時的武器，附加雷屬性攻擊力", "出撃時の武器に雷攻撃力を付加"),
        ("出击时的武器，附加圣属性攻击力", "Starting armament deals holy damage", "出擊時的武器，附加聖屬性攻擊力", "出撃時の武器に聖攻撃力を付加"),
        ("出击时的武器，附加异常状态冻伤", "Starting armament inflicts frost", "出擊時的武器，附加異常狀態凍傷", "出撃時の武器に冷気の状態異常を付加"),
        ("出击时的武器，附加异常状态中毒", "Starting armament inflicts poison", "出擊時的武器，附加異常狀態中毒", "出撃時の武器に毒の状態異常を付加"),
        ("出击时的武器，附加异常状态出血", "Starting armament inflicts blood loss", "出擊時的武器，附加異常狀態出血", "出撃時の武器に出血の状態異常を付加"),
    ),
    "NF-8610300": (
        ("蓄力攻击命中时，追加魔力属性攻击", "Magic Attack Follows Charge Attacks that Land", "蓄力攻擊命中時，追加魔力屬性攻擊", "タメ攻撃命中時、魔力攻撃が発生"),
        ("蓄力攻击命中时，追加火属性攻击", "Fire Attack Follows Charge Attacks that Land", "蓄力攻擊命中時，追加火屬性攻擊", "タメ攻撃命中時、炎攻撃が発生"),
        ("蓄力攻击命中时，追加雷属性攻击", "Lightning Follows Charge Attacks that Land", "蓄力攻擊命中時，追加雷屬性攻擊", "タメ攻撃命中時、雷攻撃が発生"),
        ("蓄力攻击命中时，追加圣属性攻击", "Holy Attack Follows Charge Attacks that Land", "蓄力攻擊命中時，追加聖屬性攻擊", "タメ攻撃命中時、聖攻撃が発生"),
    ),
    "NF-8630200": (
        ("打倒多名敌人时，释放咒魂", "Attacks Summon Wraiths", "打倒多名敵人時，釋放咒魂", "敵複数撃破で、呪霊を放つ"),
        ("打倒多名敌人时，形成魅惑烟雾", "Attacks Release Mist of Charm", "打倒多名敵人時，形成魅惑煙霧", "敵複数撃破で、魅了の霧を発生"),
        ("打倒多名敌人时，召唤怨魂", "Attacks Call Vengeful Spirits", "打倒多名敵人時，召喚怨魂", "敵複数撃破で、怨霊を呼ぶ"),
        ("打倒多名敌人时，形成熔岩", "Attacks Generate Lava", "打倒多名敵人時，形成熔岩", "敵複数撃破で、溶岩を発生"),
        ("打倒多名敌人时，形成寒气冻雾", "Attacks Release Mist of Frost", "打倒多名敵人時，形成寒氣凍霧", "敵複数撃破で、冷気の霧を発生"),
        ("打倒多名敌人时，降下落雷", "Attacks Unleash Lightning", "打倒多名敵人時，降下落雷", "敵複数撃破で、落雷を発生"),
        ("打倒多名敌人时，形成黄金冲击波", "Attacks Generate Golden Shockwave", "打倒多名敵人時，形成黃金衝擊波", "敵複数撃破で、黄金の衝撃波を発生"),
    ),
    "NF-8690000": (
        ("陷入中毒时，形成毒性烟雾", "Poison Produces a Mist of Poison", "陷入中毒時，形成毒性煙霧", "毒状態になると、毒の霧を発生"),
        ("陷入发狂时，释放划空癫火", "Madness Produces a Frenzied Burst", "陷入發狂時，釋放劃空癲火", "発狂状態になると、空裂狂火を放つ"),
        ("陷入猩红腐败时，形成腐败烟雾", "Rot Produces a Mist of Scarlet Rot", "陷入猩紅腐敗時，形成腐敗煙霧", "腐敗状態になると、腐敗の霧を発生"),
        ("陷入冻伤时，形成寒气冻雾", "Frostbite Produces a Mist of Frost", "陷入凍傷時，形成寒氣凍霧", "凍傷状態になると、冷気の霧を発生"),
        ("陷入催眠时，形成催眠烟雾", "Sleep Produces a Mist of Sleep", "陷入催眠時，形成催眠煙霧", "睡眠状態になると、睡眠の霧を発生"),
    ),
    "NF-walking-attack": (
        ("慢步移动时，燃起接连形成的火焰柱", "Savage Pillars of Flame Rise While Walking", "慢步移動時，燃起接連形成的火焰柱", "歩きで、次々と火柱を燃え上がらせる"),
        ("慢步移动时，召唤怨魂", "Vengeful Spirits Summoned While Walking Slowly", "慢步移動時，召喚怨魂", "ゆっくり歩くと怨霊を召喚する"),
        ("慢步移动时，召唤红落雷", "Storm of Red Lightning While Walking", "慢步移動時，召喚紅落雷", "歩きで、赤い落雷を周囲に呼ぶ"),
    ),
}


def regular_variant_name(key: str, locale: str) -> str | None:
    code, _, suffix = key.partition(":")
    rule = _EFFECT_RULES.get(code)
    if not rule or rule.variants == 1 or not suffix.isascii() or not suffix.isdecimal():
        return None
    variant = int(suffix)
    if variant >= rule.variants:
        return None
    language = {"zh_CN": 0, "zh_TW": 2, "ja_JP": 3}.get(locale, 1)
    if code in _WEAPON_FORMATS:
        return _WEAPON_FORMATS[code][language] % _WEAPON_GROUPS[variant][language]
    return _VARIANT_NAMES[code][variant][language]


def regular_relic_effect_keys(effect_ids: Iterable[int]) -> set[str]:
    keys = {
        f"{key}:{variant}"
        for key, rule in _EFFECT_RULES.items()
        for variant in range(rule.variants)
    }
    keys.update(
        f"ae{effect_id}:0" for effect_id in _EXTERNAL_EFFECT_IDS.intersection(effect_ids)
        if f"NF-{effect_id}" not in _EFFECT_RULES
    )
    return keys


# (core type, maximum variant), indexed by the numeric effect ID.
_CORE_EFFECT_RULES = (
    (0, 5), (0, 7), (0, 2), (0, 0), (0, 8), (0, 2),
    (1, 8), (1, 15), (1, 8), (1, 15), (1, 15), (2, 10),
    (2, 10), (2, 10), (2, 15), (2, 10), (3, 0), (3, 9),
    (3, 7), (3, 15), (3, 7), (3, 5), (4, 10), (4, 7),
    (4, 2), (4, 3), (4, 10), (4, 5), (3, 7), (3, 15),
    (4, 5), (4, 15), (5, 0), (5, 7), (5, 5), (5, 15),
    (5, 10), (6, 15), (6, 15), (6, 10), (6, 0), (6, 10),
)

# Display names and value steps from the NRCombo 2.8.1 Core Relic panel.
_CORE_EFFECT_DISPLAY = (
    ('取得ルーン量を増加させる', '增加获得的卢恩', 'Increases number of runes obtained', 3.0, 1.0, '%'),
    ('レベルアップ時、紫の潜在する力の球が出やすくなる', '升级时获得的潜在能力球，为紫色的几率提升', 'Higher Chance of Purple Dormant Power Orbs on Level-Up', 3.0, 1.0, '%'),
    ('レベルアップ時、金の潜在する力の球が出やすくなる', '升级时获得的潜在能力球，为金色的几率提升', 'Higher Chance of Gold Dormant Power Orbs on Level-Up', 1.0, 1.0, '%'),
    ('レベル15到達時、金の潜在する力の球を入手', '达到等级15时，获得金色潜在能力球', 'Gold Dormant Power Orb at Level 15', 1.0, 1.0, ''),
    ('潜在する力の球を入手すると、ルーンを獲得', '获取潜在能力球时，获得卢恩', 'Rune Gain on Obtaining Dormant Power Orbs', 2000.0, 500.0, ''),
    ('レベルN以降、レベルアップ時に紫の潜在する力の球が必ず含まれる', '等级N以后，升级时获得的潜在能力球中必定有紫色', 'Guaranteed Purple Dormant Power Orb on Level-Up From Level N', 10.0, 1.0, ''),
    ('強敵以外の敵を倒した時、ルーン取得量増加', '击败强敌以外的敌人时，增加获得的卢恩', 'Increased Runes From Defeating Regular Enemies', 4.0, 1.0, '%'),
    ('強敵撃破時、ルーン取得量増加', '击败强敌时，增加获得的卢恩', 'Increased Runes From Defeating Strong Enemies', 10.0, 1.0, '%'),
    ('強敵撃破時、追加で入手する潜在する力の球が金になりやすい', '击败强敌时额外获得的潜在能力球，为金色的几率提升', 'Higher Chance of Gold Bonus Dormant Power Orbs From Strong Enemies', 4.0, 1.0, '%'),
    ('強敵撃破時、確率で潜在する力の球をもう1つ入手', '击败强敌时，再获得一个潜在能力球的几率', 'Chance of an Extra Dormant Power Orb From Strong Enemies', 10.0, 1.0, '%'),
    ('強敵撃破後、一時的に攻撃力上昇', '击败强敌后，暂时提升攻击力', 'Temporary Attack Power Boost After Defeating a Strong Enemy', 10.0, 1.0, ''),
    ('レベル16以降、レベルアップに必要なルーンが減少', '等级16以后，减少升级所需的卢恩', 'Reduced Level-Up Cost From Level 16', 10.0, 1.0, '%'),
    ('レベル16以降、レベルアップのたびに攻撃力上昇', '等级16以后，每次升级提升攻击力', 'Attack Power Increase per Level-Up From Level 16', 0.5, 0.1, '%'),
    ('レベル16以降、レベルアップのたびに最大HP上昇', '等级16以后，每次升级提升血量上限', 'Maximum HP Increase per Level-Up From Level 16', 0.5, 0.1, '%'),
    ('レベル20、25、30到達時、入手する潜在する力の球が金になりやすい', '达到等级20、25、30时获得的潜在能力球，为金色的几率提升', 'Higher Chance of Gold Dormant Power Orbs at Levels 20, 25, and 30', 10.0, 1.0, '%'),
    ('取得ルーン量を増加させる', '增加获得的卢恩', 'Increases number of runes obtained', 10.0, 1.0, '%'),
    ('出撃時のレベル上昇', '出击时的等级提升', 'Increased Starting Expedition Level', 1.0, 1.0, ''),
    ('初日の攻撃力上昇', '初始日，提升攻击力', 'Improved Attack Power on Day One', 6.0, 1.0, '%'),
    ('初日のカット率上昇', '初始日，提升减伤率', 'Improved Damage Negation on Day One', 5.0, 1.0, '%'),
    ('初日のルーン取得量増加', '初始日，增加获得的卢恩', 'Increased Rune Acquisition on Day One', 10.0, 1.0, '%'),
    ('最大レベル到達後、攻撃力上昇', '达到等级上限后，提升攻击力', 'Improved Attack Power at Maximum Level', 3.0, 1.0, '%'),
    ('最大レベル到達後、カット率上昇', '达到等级上限后，提升减伤率', 'Improved Damage Negation at Maximum Level', 3.0, 1.0, '%'),
    ('潜在する力の球との交換に必要なルーンが減少', '减少换取潜在能力球所需的卢恩', 'Reduced Rune Cost of Exchanging for Dormant Power Orbs', 5.0, 1.0, '%'),
    ('交換で入手する潜在する力の球が金になりやすい', '换取的潜在能力球，为金色的几率提升', 'Higher Chance of Gold Dormant Power Orbs From Exchanges', 3.0, 1.0, '%'),
    ('潜在する力の球をN個交換するごとに、1個が必ず金になる', '每换取N个潜在能力球，其中一个必定为金色', 'One Guaranteed Gold Orb per N Dormant Power Orbs Exchanged For', 4.0, 1.0, ''),
    ('潜在する力の球を1個交換するごとに、最大HP上昇', '每换取一个潜在能力球，提升血量上限', 'Maximum HP Increase per Dormant Power Orb Exchanged For', 1.0, 0.5, '%'),
    ('潜在する力の球を1個交換するごとに、攻撃力上昇', '每换取一个潜在能力球，提升攻击力', 'Attack Power Increase per Dormant Power Orb Exchanged For', 0.5, 0.1, '%'),
    ('取得ルーン量を増加させる', '增加获得的卢恩', 'Increases number of runes obtained', 3.0, 1.0, '%'),
    ('初日の最大HP上昇', '初始日，提升血量上限', 'Increased Maximum HP on Day One', 5.0, 1.0, '%'),
    ('最大レベル到達後、商品の購入に必要なルーンが減少', '达到等级上限后，减少购买商品所需的卢恩', 'Reduced Shop Prices at Maximum Level', 10.0, 1.0, '%'),
    ('潜在する力の球を1個交換するごとに、カット率上昇', '每换取一个潜在能力球，提升减伤率', 'Damage Negation Increase per Dormant Power Orb Exchanged For', 0.5, 0.1, '%'),
    ('最大レベル到達前、ルーン取得量増加', '达到等级上限前，增加获得的卢恩', 'Increased Rune Acquisition Before Reaching Maximum Level', 10.0, 1.0, '%'),
    ('瀕死時に失う蓄積は33%のみ、最大N個', '倒地时，只失去33%的积攒，至多N个', 'Lose Only 33% of Accumulated Stacks When Downed, Up to N', 2.0, 1.0, ''),
    ('その日に瀕死になっていない間、攻撃力上昇', '当天没有倒地时，提升攻击力', 'Improved Attack Power While You Have Yet to Be Downed That Day', 3.0, 1.0, '%'),
    ('その日に瀕死になっていない間、カット率上昇', '当天没有倒地时，提升减伤率', 'Improved Damage Negation While You Have Yet to Be Downed That Day', 3.0, 1.0, '%'),
    ('ＨＰ低下時、カット率上昇', '血量偏低时，提升减伤率', 'Improved Damage Negation at Low HP', 25.0, 1.0, '%'),
    ('初日と2日目に一度も瀕死にならなければ、最終日に攻撃力とカット率上昇', '初始日与中间日都没有倒地时，最终日提升攻击力与减伤率', 'Improved Final-Day Attack Power and Damage Negation if Never Downed on Days One and Two', 10.0, 1.0, '%'),
    ('商品の購入に必要なルーンが減少', '减少购买商品所需的卢恩', 'Reduced Shop Prices', 10.0, 1.0, '%'),
    ('レベルアップに必要なルーンが減少', '减少升级所需的卢恩', 'Reduced Level-Up Cost', 10.0, 1.0, '%'),
    ('運命のルーレットを回すたびに、攻撃力上昇', '每转动一次命运轮盘，提升攻击力', 'Attack Power Increase per Spin of the Wheel of Fate', 0.5, 0.1, '%'),
    ('運命のルーレットは、1日につき最初の1回が無料', '每天第一次转动命运轮盘，无需卢恩', 'First Daily Spin of the Wheel of Fate Is Free', 1.0, 1.0, ''),
    ('取得ルーン量を増加させる', '增加获得的卢恩', 'Increases number of runes obtained', 5.0, 1.0, '%'),
)

CORE_EFFECT_POOLS = tuple(
    tuple(effect_id for effect_id, (owner, _) in enumerate(_CORE_EFFECT_RULES) if owner == core_type)
    for core_type in range(7)
)
_CORE_EFFECT = re.compile(r"(-?[0-9]+):(-?[0-9]+)")


def core_effect_name(effect_id: int, locale: str) -> str:
    japanese, chinese, english, *_ = _CORE_EFFECT_DISPLAY[effect_id]
    if locale == "ja_JP":
        return japanese or chinese
    if locale in ("zh_CN", "zh_TW"):
        return chinese
    return english or chinese


def core_effect_values(effect_id: int) -> tuple[str, ...]:
    _, maximum = _CORE_EFFECT_RULES[effect_id]
    _, _, _, base, step, unit = _CORE_EFFECT_DISPLAY[effect_id]
    return tuple(f"{base + variant * step:g}{unit}" for variant in range(maximum + 1))


def _regular_effect_issue(grade: int, slot: int, effect: str) -> str | None:
    key, _, variant = effect.partition(":")
    rule = _EFFECT_RULES.get(key)
    if rule is None:
        if key.startswith("ae") and key[2:].isascii() and key[2:].isdecimal():
            return f"Effect {slot}: external effect key"
        return f"Effect {slot}: unknown or empty effect"
    if not rule.slot_mask & (1 if slot == 1 else 2):
        return f"Effect {slot}: effect is disallowed in this slot"
    if not rule.grade_mask & (1 << (grade - 1)):
        return f"Effect {slot}: effect is disallowed at grade {grade}"
    if not variant.isascii() or not variant.isdecimal() or int(variant) >= rule.variants:
        return f"Effect {slot}: effect variant is out of range"
    return None


def regular_relic_option_is_invalid(
    color: int, grade: int, effects: tuple[str, str, str], slot: int, candidate: str,
) -> bool:
    if not 0 <= color <= 3 or not 1 <= grade <= 6:
        return True
    if _regular_effect_issue(grade, slot + 1, candidate):
        return True

    key = candidate.partition(":")[0]
    if any(key == effect.partition(":")[0] for i, effect in enumerate(effects) if i != slot):
        return True
    rule = _EFFECT_RULES[key]
    if slot == 0:
        return rule.color != color
    other_rule = _EFFECT_RULES.get(effects[3 - slot].partition(":")[0])
    return rule.auxiliary and other_rule is not None and other_rule.auxiliary


def regular_relic_rule_issue(color: int, grade: int, effects: tuple[str, str, str]) -> str | None:
    if not 0 <= color <= 3 or not 1 <= grade <= 6:
        return "Color or grade is outside the NRCombo range"

    rules = []
    keys = []
    for slot, effect in enumerate(effects, start=1):
        issue = _regular_effect_issue(grade, slot, effect)
        if issue:
            return issue
        key = effect.partition(":")[0]
        rules.append(_EFFECT_RULES[key])
        keys.append(key)

    if len(set(keys)) != 3:
        return "Duplicate effects"
    if rules[1].auxiliary and rules[2].auxiliary:
        return "Effects 2 and 3 cannot both be auxiliary effects"
    if rules[0].color != color:
        return "Effect 1 does not match the relic color"
    return None


def core_relic_rule_issue(core_type: int, grade: int, effects: tuple[str, str, str]) -> str | None:
    if not 0 <= core_type < len(CORE_EFFECT_POOLS) or not 0 <= grade <= 3:
        return "Core type or grade is outside the NRCombo range"

    seen = set()
    for slot, effect in enumerate(effects, start=1):
        match = _CORE_EFFECT.fullmatch(effect)
        if match is None:
            return f"Effect {slot}: invalid core effect"
        effect_id, variant = map(int, match.groups())
        if slot > grade:
            if effect_id >= 0:
                return f"Effect {slot}: this grade requires an empty slot"
            continue
        if effect_id not in CORE_EFFECT_POOLS[core_type]:
            return f"Effect {slot}: effect does not belong to this core type"
        if effect_id in seen:
            return f"Effect {slot}: duplicate core effect"
        if not 0 <= variant <= _CORE_EFFECT_RULES[effect_id][1]:
            return f"Effect {slot}: core effect variant is out of range"
        seen.add(effect_id)
    return None
