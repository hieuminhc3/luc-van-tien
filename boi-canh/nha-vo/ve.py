"""Sảnh nhà họ Võ giàu có: bàn và hai ghế ở giữa, cửa trong có rèm, bình phong, đèn lồng.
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
    phong('gach', 'voi', '9e3b26', cots=(620, 1300), seed=37, mt='d9ccb0', ms='c0a48c')
    # Vách gỗ chạm phía dưới, diềm chạm phía trên
    R(245, 500, 1430, 88, '8a3a28', INK, 4)
    for i in range(18):
        R(254 + i * 79.4, 512, 66, 64, 'a5492f', '4f2018', 3)
    song(248, 122, 1424, 34, 'thoi', 'b98a3a', '6b2a20', nk=3)
    for x in (620, 1300):
        R(x - 15, 100, 30, 510, '9e3b26', INK, 5)
        R(x + 2, 102, 12, 506, bong('9e3b26'), None)
        R(x - 11, 102, 4, 506, sang('9e3b26', 1.25), None)
        R(x - 22, 128, 44, 24, 'c99a4e', INK, 4)
    # Cửa trong có rèm
    rem_cua(340, 250, 190, 360, 'b5482f')
    # Tranh lớn và bộ bàn ghế giữa
    R(760, 190, 400, 240, 'b98a3a', INK, 5)
    R(778, 208, 364, 204, 'e6dcc2', mau('b98a3a', .6, .56, .5), 4)
    for d, m in (('780 380 Q820 300 856 268 Q878 250 900 280 Q940 340 990 380', 'a9b5a4'), ('900 384 Q970 300 1010 284 Q1034 276 1060 306 Q1090 350 1140 384', '8f9f90')):
        P(d, m, '6f7d70', 3)
    F('780 366 Q880 350 960 368 Q1060 384 1140 360 L1140 410 780 410', 'd9d0b4')
    O(1080, 248, 19, 19, 'c9694a', None)
    for x, y in ((830, 250), (860, 236), (890, 252)):
        L(f'{x-12} {y-5} Q{x-5} {y-9} {x} {y} Q{x+5} {y-9} {x+12} {y-5}', '5f6b66', 3)
    for x in (740, 1180):
        ghe_tua(x, 668, 1.02, '8a3a28', 'c98f4a')
    ban(960, 668, 250, 160, 1.0, '8a3a28', 'an')
    with T(960, 494, 1):
        P('-30 0 Q-44 -36 -14 -46 L14 -46 Q44 -36 30 0', 'e9e2cf', INK, 4)
        P('30 -30 L58 -44 60 -34 34 -16', 'e9e2cf', INK, 4)
        L('-32 -32 Q-58 -32 -52 -10 Q-46 -2 -30 -8', INK, 7)
        O(0, -48, 13, 6, '6b8f9a', INK, 3)
        L('-26 -20 Q0 -12 26 -20', '6b8f9a', 4)
    for x in (888, 1034):
        dv.chen(x, 494, .9)
    # Bình lớn trên đôn, tủ bày đồ quý
    for x, m, c in ((680, '6b8fa0', 'e7786a'), (1240, '6b8fa0', 'f0c069')):
        pass
    ke(1490, 624, 280, 340, 4, 1, '7a3426', 'trong')
    for x, y, m in ((1400, 372, '7fa59b'), (1490, 372, 'c99a4e'), (1580, 372, 'e9e2cf'), (1410, 454, 'e9e2cf'), (1570, 454, '7fa59b'), (1400, 535, 'c98f6d'), (1580, 535, 'c99a4e')):
        hu(x, y, .84, m, 'b5482f' if m != 'c99a4e' else '8a3a28')
    with T(1490, 454, .8):
        P('-34 0 L-24 -10 24 -10 34 0', '6b4a34', INK, 3.5)
        P('-20 -10 Q-32 -50 0 -58 Q30 -54 22 -10', '8fb09a', INK, 4)
    sach(1490, 535, .9)
    binh_hoa(1490, 270, .8, 'e9e2cf', 'd9705c')
    # Đèn lồng
    for x in (680, 1240):
        dv.den_long(x, 268, .6, True, 210)
    # Thảm và bình lớn hai mép
    P('640 1100 L760 720 1160 720 1280 1100', 'a5402f', INK, 5)
    for o in (24, 44):
        L([(640 + o * 1.7, 1096), (760 + o, 736), (1160 - o, 736), (1280 - o * 1.7, 1096)], 'd9a54a', 4 if o == 24 else 2.6)
    O(960, 900, 150, 60, None, 'd9a54a', 5)
    O(960, 900, 104, 40, 'b5563f', 'd9a54a', 4)
    for x, y, k in ((140, 850, 1.5), (1790, 850, 1.5)):
        with T(x, y, k):
            O(6, 3, 70, 13, '6e5540', None)
            P('-34 0 Q-78 -70 -44 -130 Q-24 -150 -26 -176 L26 -176 Q24 -150 44 -130 Q78 -70 34 0', 'dfe0d4', INK, 4)
            F('8 -2 Q46 -70 18 -130 Q6 -150 8 -174 L26 -176 Q24 -150 44 -130 Q78 -70 34 0', mau('dfe0d4', .72, .73, .80))
            R(-33, -186, 66, 12, 'c8cfc6', INK, 4)
            for v, w in ((-132, 43), (-26, 47)):
                L(f'{-w} {v} Q0 {v+14} {w} {v}', '4f7690', 5)
            L('-50 -80 Q-30 -112 -8 -90 Q8 -70 26 -96 Q40 -108 52 -86', '4f7690', 5)
            for u, v in ((-24, -66), (6, -60), (30, -70)):
                O(u, v, 11, 11, '6b8fa0', '3f6078', 2.5)
    for x, s in ((140, 21), (1790, 22)):
        with T(x, 566, 1.3):
            for g, l in ((-40, 90), (-14, 130), (12, 116), (38, 84)):
                a = g * pi / 180
                L([(0, 4), (l * sin(a) * .5 + 5, -l * cos(a) * .5), (l * sin(a), -l * cos(a))], '6b5545', 5)
                for i in range(3):
                    hoa(l * sin(a) * (.55 + .22 * i), -l * cos(a) * (.55 + .22 * i), .62, g + i * 50, i % 4, .8)
    if not toi_:
        nang(300, 520, 170)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(680, 268, 400, .9), (1240, 268, 400, .9)], he=(.43, .46, .66))})
