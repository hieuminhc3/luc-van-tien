"""Nhà thầy thuốc: tủ thuốc nhiều ngăn, quầy cân thuốc, cửa ra vào bên phải.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def ve(kieu):
    phong('gach', 'voi', '8a5a3c', cots=(1090,), seed=14)
    tu_thuoc(660, 622, 760, 350, 11, 6)
    for x, m in [(330, '8b6a52'), (410, '7fa59b'), (490, 'd9cfb7'), (590, 'a86a4a'), (680, '7fa59b'), (770, '8b6a52'), (870, 'd9cfb7'), (960, 'a86a4a')]:
        hu(x, 258, .92, m)
    # Bó thuốc treo
    L([(1120, 176), (1660, 176)], INK, 10)
    L([(1120, 176), (1660, 176)], '9a7b52', 5)
    for i, x in enumerate(range(1160, 1660, 84)):
        L([(x, 178), (x, 204)], '6b5535', 3)
        for a in (-18, -6, 6, 18):
            with T(x, 204, 1, a):
                P('-5 0 Q-16 50 0 92 Q14 50 5 0', ['8fa35c', 'a89a55', '7d8f66'][i % 3], '5b5a38', 2.6)
        R(x - 11, 204, 22, 9, 'b5482f', INK, 3)
    # Cửa sổ, cửa ra vào
    song(1160, 340, 200, 160, 'o', '8a5a3c', 'e8e0c4')
    cua(1450, 306, 170, 304, 'mo', '8a5a3c')
    # Quầy với cân, cối, gói thuốc
    quay(560, 744, 620, 176, 1, '96613f')
    with T(420, 556):
        P('-40 0 L-34 -36 34 -36 40 0', '9b9182', INK, 4)
        O(0, -36, 35, 8, '6b6256', INK, 3.5)
        L([(6, -40), (38, -96)], INK, 15)
        L([(6, -40), (38, -96)], 'bdb3a0', 8)
    with T(600, 556):
        L([(-70, -96), (80, -84)], INK, 8)
        L([(-70, -96), (80, -84)], 'c99a4e', 4)
        L([(0, -128), (0, -90)], INK, 4)
        L('-60 -94 L-88 -28 M'.replace(' M', ''), INK, 2.6)
        L([(-60, -94), (-34, -28)], INK, 2.6)
        P('-92 -28 L-30 -28 Q-40 -10 -61 -10 Q-82 -10 -92 -28', 'c99a4e', INK, 4)
        P('44 -84 L60 -84 64 -58 40 -58', '6b6860', INK, 3.5)
    for x, c in ((720, 'e6dcc2'), (770, 'd9cfb2')):
        P(f'{x-24} 554 L{x-20} 520 {x+20} 520 {x+24} 554', c, INK, 4)
        L([(x, 520), (x, 554)], 'b5482f', 3)
        L([(x - 22, 536), (x + 22, 536)], 'b5482f', 3)
    # Ghế khám, giỏ thuốc, siêu sắc thuốc
    ghe_dau(1210, 690, .9, '96613f')
    ghe_dau(1390, 700, .9, '96613f')
    gio(150, 800, 1.2, '8fa35c')
    gio(60, 880, 1.4, 'a89a55')
    gio(1760, 790, 1.2, 'c98f6d')
    with T(1850, 880, 1.3):
        O(4, 2, 60, 10, '6e5540', None)
        P('-44 0 L-52 -52 52 -52 44 0', 'a86a4a', INK, 5)
        P('-18 -8 Q-20 -36 0 -36 Q20 -36 18 -8', '3c2f27', INK, 3.5)
        P('-38 -56 Q-54 -96 -22 -112 L22 -112 Q54 -96 38 -56', '8b6a52', INK, 5)
        P('38 -88 L76 -108 80 -98 42 -72', '8b6a52', INK, 4)
        O(0, -114, 24, 7, '6b5040', INK, 4)
        for d, h in ((-6, 60), (10, 84)):
            L(f'{d} -124 Q{d-16} {-134-h*.3} {d} {-140-h*.5} Q{d+16} {-150-h*.7} {d+2} {-150-h}', 'eeeade', 4)
    nang(1440, 1640, -220, 680, 900)


chay(__file__, ve, {'ngay': ngay})
