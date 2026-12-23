"""Sảnh dinh quan: án thư và ghế ở giữa trên bục, tranh mặt trời sóng nước, cửa bên có rèm, giá giáo.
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
    phong('gach', 'voi', '7a3a2c', cots=(560, 1360), seed=41, mt='cfc4a8', ms='b9a58c')
    # Tranh tường mặt trời sóng nước
    R(640, 142, 640, 330, '7a3a2c', INK, 6)
    R(660, 162, 600, 290, '9fb8b4', mau('7a3a2c', .6, .56, .6), 4)
    O(1130, 250, 54, 54, 'd8543b', INK, 4)
    for x, y, k in ((780, 236, .40), (900, 206, .26)):
        may(x - 60, y, k, 'e6e2cc', 'd3d3bf')
    for y, m, o in ((372, '6f979a', 0), (398, '5d858c', 37), (424, '4d727c', 0)):
        s = f'662 450 L662 {y}'
        for i in range(8):
            a = 662 + i * 74.5
            s += f' Q{a+12+o*.4:.0f} {y-44} {a+44:.0f} {y-26} Q{a+34:.0f} {y-6} {a+74.5:.0f} {y}'
        P(s + ' L1258 450', m, '34525a', 3)
    # Cửa bên có rèm
    rem_cua(330, 256, 170, 354, '4f6f78', 'c99a4e')
    # Giá giáo bên phải
    for i, (x, l) in enumerate(((1440, 420), (1490, 440), (1540, 430), (1590, 416))):
        L([(x, 612), (x, 612 - l + 40)], INK, 12)
        L([(x, 612), (x, 612 - l + 40)], '9a6a48' if i % 2 else 'a5553a', 7)
        t = 612 - l + 40
        if i == 1:
            P(f'{x} {t-4} Q{x+42} {t-20} {x+34} {t-76} Q{x+12} {t-40} {x-6} {t-30}', 'b7b4a8', INK, 4)
        else:
            P(f'{x-12} {t} L{x} {t-52} {x+12} {t}', 'b7b4a8', INK, 4)
        P(f'{x-8} {t} L{x+8} {t} {x+13} {t+34} {x} {t+26} {x-13} {t+34}', 'c0432f', INK, 3)
    for y in (470, 570):
        R(1404, y, 226, 16, '7a3a2c', INK, 4)
    for x in (1412, 1622):
        R(x - 9, 446, 18, 170, '7a3a2c', INK, 4)
    # Bục và án thư
    for w, y in ((400, 628), (450, 662)):
        P([(960 - w, y), (960 + w, y), (960 + w + 16, y + 14), (960 - w - 16, y + 14)], 'b08a68', INK, 5)
        R(960 - w - 16, y + 14, 2 * w + 32, 22, '7d5540', INK, 5)
    ghe_tua(960, 640, 1.1, '7a3a2c', 'b5482f', 270)
    ban(960, 672, 480, 150, 1.0, '8a4634', 'an')
    with T(960, 508):
        P([(-150, 0), (150, 0), (150, 84), (0, 108), (-150, 84)], 'b5482f', INK, 4)
        P([(-150, 68), (0, 92), (150, 68), (150, 84), (0, 108), (-150, 84)], 'c99a4e', INK, 3)
    sach(790, 508, .9)
    P('880 500 L980 500 992 512 868 512', 'eee6d0', INK, 3)
    with T(1050, 508, .8):
        R(-26, -34, 52, 34, 'b5482f', INK, 4)
        P('-12 -34 Q-14 -56 0 -58 Q14 -56 12 -34', 'c99a4e', INK, 4)
    with T(1130, 508, .8):
        P('-17 0 L-20 -46 20 -46 17 0', '7fa59b', INK, 4)
        for a, b in ((-9, -20), (0, 2), (9, 24)):
            L([(a, -46), (b, -98)], '9a7450', 5)
    # Đèn đứng hai bên bục
    for x in (440, 1480):
        with T(x, 730, 1):
            O(4, 2, 44, 8, '6e5540', None)
            P('-34 0 L-10 -20 10 -20 34 0', '7a3a2c', INK, 4)
            R(-6, -210, 12, 192, '7a3a2c', INK, 4)
            P('-30 -300 L30 -300 36 -214 -36 -214', 'f5c16a' if toi_ else 'eadfb8', INK, 4)
            for a in (-12, 12):
                L([(a, -298), (a * 1.2, -216)], '7a3a2c', 4)
            R(-34, -308, 68, 12, '7a3a2c', INK, 4)
            R(-39, -218, 78, 12, '7a3a2c', INK, 4)
    # Trống lệnh, chậu cảnh, cờ
    with T(170, 830, 1.25):
        O(4, 3, 90, 13, '6e5540', None)
        for s in (-1, 1):
            R(s * 74 - 8, -210, 16, 210, '7a3a2c', INK, 5)
        R(-88, -224, 176, 18, '7a3a2c', INK, 5)
        R(-82, -26, 164, 14, '7a3a2c', INK, 4)
        O(0, -120, 64, 64, 'a5402f', INK, 6)
        O(0, -120, 50, 50, 'e6dcc2', INK, 4)
        O(0, -120, 20, 20, None, 'c9694a', 4)
        for i in range(12):
            O(57 * cos(i * pi / 6), -120 + 57 * sin(i * pi / 6), 3.6, 3.6, 'd9a54a', None)
    chau_cay(1770, 830, 1.35, '7fa59b', 9)
    P('800 1100 L872 700 1048 700 1120 1100', 'a5402f', INK, 5)
    for s in (-1, 1):
        L([(960 + s * 76, 706), (960 + s * 142, 1096)], 'd9a54a', 4)
    if not toi_:
        nang(300, 520, 170)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(440, 472, 400, 1.0), (1480, 472, 400, 1.0)], he=(.41, .46, .67))})
