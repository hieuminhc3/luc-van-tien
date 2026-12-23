"""Trong ngôi miếu nhỏ bỏ hoang: bệ thờ cũ ở giữa, tường bong, mạng nhện, nắng xiên qua cửa.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def ve(kieu):
    phong('gach', 'voi', '85523c', cots=(610, 1310), seed=5, ms='b9a78c', cu=3)
    # Cửa sổ song gãy bên trái, cửa mở bên phải
    song(320, 250, 200, 190, 'doc', '85523c', 'dfe6d2')
    L([(392, 250), (402, 340)], 'dfe6d2', 9)
    with ben(False):
        cua(56, 270, 130, 340, 'mo', '85523c')
    # Bệ thờ xây
    R(690, 470, 540, 140, 'a59b8a', INK, 5)
    R(660, 446, 600, 30, 'bdb3a0', INK, 5)
    R(640, 592, 640, 26, '8f8474', INK, 5)
    for x in (780, 960, 1140):
        R(x - 66, 498, 132, 74, '958b7b', '6b6256', 3)
        P(f'{x-34} 536 Q{x-20} 512 {x} 522 Q{x+20} 512 {x+34} 536 Q{x+16} 560 {x} 548 Q{x-16} 560 {x-34} 536', 'aba190', '6b6256', 3)
    L([(1060, 448), (1074, 476), (1066, 500), (1084, 528)], '5c544b', 3)
    # Khám thờ trống phía sau bệ
    R(800, 214, 320, 234, '7a4634', INK, 5)
    R(830, 262, 260, 184, '3f322a', INK, 4)
    P('780 222 Q800 196 812 168 L1108 168 Q1120 196 1140 222', '8f5540', INK, 5)
    P('830 262 L1090 262 1090 280 Q1040 276 1020 300 Q990 282 960 284 Q930 282 900 300 Q880 276 830 280', '9e4a34', INK, 4)
    P('900 446 L910 372 1010 372 1020 446', '8d6b4b', INK, 4)
    P('930 372 L936 306 Q960 290 984 306 L990 372', 'b08a62', INK, 4)
    bat_huong(960, 446, .95, False, 'a09a7c')
    for x, c in ((752, 40), (1168, 22)):
        dv.nen_do(x, 446, .62, c)
    mam_qua(1086, 446, .62)
    # Màn vải rách
    for s, x in ((1, 640), (-1, 1280)):
        with T(x, 112, s, 0, 1):
            P('0 0 L150 0 Q120 70 70 120 Q52 190 62 270 L40 246 28 290 14 250 0 276', '9a4634', INK, 5)
            F('96 4 L150 0 Q120 70 70 120 Q90 60 96 4', '6b3028')
            L('40 6 Q44 80 30 200', '6b3028', 3)
    bui_nhen(248, 118, 1.3)
    bui_nhen(1672, 118, 1.1, True)
    nang(1180, 1420, -300, 690, 900)
    # Đồ cũ hai bên
    chum_vai(330, 690, 1.05, '85705c', False)
    ghe_dai(500, 640, 170, .75, GO_CU)
    with T(1500, 660, .9, 82):
        ghe_dau(0, 40, .9, GO_CU)
    for x, y, k in [(250, 700, .5), (1560, 640, .4), (600, 634, .35), (1330, 640, .4)]:
        co(x, y, k, 0, 2)
    # Rơm khô trải nền
    rng = Random(9)
    P('180 812 Q260 764 420 760 Q560 762 610 800 Q560 842 400 850 Q240 852 180 812', 'c4a863', '7d6438', 4)
    for _ in range(90):
        x, y, g = rng.uniform(200, 590), rng.uniform(772, 846), rng.uniform(-30, 30)
        with T(x, y, 1, g):
            L([(-26, 0), (26, 0)], rng.choice(['a08448', 'dcc68e', '8d7440']), 3)
    for x, y in [(700, 980), (1240, 940), (980, 1030), (1500, 900)]:
        P(f'{x} {y} L{x+22} {y-9} {x+38} {y+2} {x+16} {y+9}', '9a8a74', '6b6256', 2.5)


chay(__file__, ve, {'ngay': ngay})
