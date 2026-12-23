"""Chòi ông chài: vách tre, bếp lửa giữa nhà, lưới treo trên vách.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def ve(kieu):
    toi_ = kieu == 'dem'
    phong('dat', 'tre', GO_CU, 'la', cots=(1180,), seed=21, mt=None)
    luoi(300, 170, 560, 250)
    # Cửa nhìn ra sông
    R(1290, 280, 260, 330, GO_CU, INK, 5)
    R(1304, 294, 232, 316, '5a6f80' if toi_ else 'c3d3c4', INK, 4)
    if not toi_:
        F('1306 430 L1534 430 1534 520 1306 520', '9fbcb4')
        F('1306 414 Q1360 396 1420 412 Q1480 398 1534 410 L1534 434 1306 434', '93a88c')
        for x, y, w in ((1330, 456, 50), (1420, 476, 70), (1350, 498, 60)):
            L([(x, y), (x + w, y)], 'cfe0d6', 3)
        F('1306 520 L1534 520 1534 608 1306 608', 'b09a74')
    else:
        F('1306 430 L1534 430 1534 520 1306 520', '6f8fa0')
        F('1306 414 Q1360 396 1420 412 Q1480 398 1534 410 L1534 434 1306 434', '4f6660')
        F('1306 520 L1534 520 1534 608 1306 608', '8a7a62')
    with T(1304, 290, 1, 0):
        P('-4 0 L-4 318 -74 336 -74 -14', 'b9a468', INK, 5)
        for t in (.2, .5, .8):
            L([(-74, -14 + 350 * t), (-4, 318 * t)], '9c8148', 6)
        for i in range(1, 5):
            L([(-74 + i * 14, -10), (-74 + i * 14, 330)], '7d6b3f', 2.6)
    # Mái chèo, nơm cá, nón lá
    for x, g in ((1630, 5), (1590, 9)):
        with T(x, 640, 1, g):
            R(-7, -330, 14, 330, 'a07b54', INK, 4)
            P('-20 0 Q-26 -80 -7 -130 L7 -130 Q26 -80 20 0', 'b08a62', INK, 4)
    with T(930, 330):
        P('-62 26 L0 -40 62 26 Q0 46 -62 26', 'd9c48c', INK, 5)
        for a in (-36, -12, 12, 36):
            L([(0, -38), (a, 34)], 'a08a5c', 2.6)
    # Chõng tre và chum
    giuong(520, 660, 420, .82)
    chum_vai(1130, 660, .82)
    with ben(True):
        for y in (300, 390):
            R(40, y, 160, 10, 'a5906a', INK, 4)
    for x, y, k, m in [(66, 262, .9, '8b6a52'), (140, 276, .8, 'a86a4a'), (100, 372, .9, '7fa59b'), (166, 372, .7, '8b6a52')]:
        hu(x, y, k, m)
    # Cá phơi
    L([(960, 150), (1180, 146)], INK, 7)
    L([(960, 150), (1180, 146)], 'a5906a', 3)
    for x in (990, 1036, 1082, 1128):
        with T(x, 152):
            L([(0, 0), (0, 12)], '5a4535', 3)
            P('0 10 Q-17 40 0 76 Q17 40 0 10', '9aa5a0', INK, 3.5)
            P('0 72 L-13 94 0 88 13 94', '9aa5a0', INK, 3.5)
            O(-3, 24, 2.4, 2.4, INK, None)
    bep(960, 770, .96)
    # Nơm và giỏ ở mép
    with T(120, 880, 1.35):
        O(6, 2, 86, 13, '6e5540', None)
        for i in range(11):
            a = -70 + i * 14
            L([(a, 0), (a * .34, -132)], INK, 7)
            L([(a, 0), (a * .34, -132)], 'b99a5e', 3.5)
        for t, w in ((-6, 72), (-60, 50), (-128, 26)):
            L(f'{-w} {t} Q0 {t+14} {w} {t}', INK, 10)
            L(f'{-w} {t} Q0 {t+14} {w} {t}', '9c8148', 5)
    gio(1780, 830, 1.35, '9aa5a0')
    go_boi(1610, 760, .9)
    if not toi_:
        nang(1290, 1520, -260, 690, 880)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(960, 700, 520, 1.15)], he=(.34, .41, .62))})
