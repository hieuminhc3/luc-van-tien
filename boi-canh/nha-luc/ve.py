"""Gian giữa nhà họ Lục: bàn thờ, phản gỗ, vách đất, chỗ trống trên vách để treo tranh.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def ve(kieu):
    cu, cuoi, toi_ = kieu == 'hoang-tan', kieu == 'cuoi', kieu == 'dem'
    phong('dat' if cu else 'gach', 'dat' if cu else 'voi', GO_CU if cu else '8a5a3c', 'la', cots=(640, 1280), seed=8, cu=4 if cu else 0, ms=None if cu else 'c4a684')
    # Bàn thờ gian giữa
    if not cuoi:
        R(810, 176, 300, 210, 'a98d63' if cu else '964632', INK, 5)
        R(828, 194, 264, 174, 'c2ab80' if cu else 'd9c48c', mau('964632', .6, .6, .6), 3)
        O(1030, 232, 17, 17, 'b39a6c' if cu else 'c9694a', None)
        for d, m in (('830 330 Q864 262 890 240 Q904 226 918 246 Q944 290 990 330', 'a5a98f'), ('900 336 Q950 288 972 276 Q986 268 1000 284 Q1030 318 1090 336', '8f9c84')):
            P(d, mau(m, .95, .86, .74) if cu else m, '6b6a54', 3)
        F('830 322 Q900 312 960 324 Q1030 334 1090 318 L1090 366 830 366', 'b8a176' if cu else 'cfb97e')
        for x, y, w in ((850, 346, 60), (950, 352, 90), (1020, 340, 44)):
            L([(x, y), (x + w, y)], '8d7a54', 3)
    else:
        R(790, 150, 340, 262, 'b5382a', INK, 5)
        for s in (-1, 1):
            O(960 + s * 44, 276, 52, 52, None, 'e0b24e', 10)
        O(960, 276, 16, 16, 'e0b24e', None)
        L([(800, 162), (1120, 162), (1120, 400), (800, 400), (800, 162)], 'd9a54a', 4)
    ban_tho(960, 640, 470, 168, 1, GO_CU if cu else '8a4a34', not cu, not cu, None if cu else 'b5482f', not cu)
    if cu:
        bat_huong(960, 464, 1, False, '9a948a')
    # Cửa sổ trái, cửa ra vào phải
    if cu:
        song(330, 280, 220, 170, 'mo', GO_CU)
        L([(390, 280), (440, 450)], '43362d', 12)
    else:
        song(330, 280, 220, 170, 'doc', '8a5a3c', '5b6d7c' if toi_ else 'e8e0c4')
    with ben(True):
        cua(52, 262, 136, 348, 'mo', GO_CU if cu else '8a5a3c')
    # Vách phải để trống treo tranh, phía dưới là phản gỗ
    if not cu:
        phan(1480, 672, 400, .84)
        with T(1480, 594):
            P('-60 0 Q-58 -26 -30 -26 L-22 -26 Q0 -26 0 0', 'd9cfb7', INK, 4)
            for x in (20, 52):
                dv.chen(x, 0, .72)
        den_dau(1610, 594, .8, toi_)
        chum_vai(300, 700, .95)
        ghe_dau(470, 660, .8, '8a5a3c')
    else:
        with T(1470, 680, 1, 7):
            phan(0, 0, 390, .84, GO_CU)
        chum_vai(300, 706, .95, '85705c', False)
        bui_nhen(248, 116, 1.5)
        bui_nhen(1672, 116, 1.4, True)
        bui_nhen(658, 116, .8)
        with T(520, 690, .8, 78):
            ghe_dau(0, 40, 1, GO_CU)
        for x, y, k in [(420, 640, .4), (700, 650, .35), (1660, 650, .5), (200, 720, .6), (1250, 646, .35)]:
            co(x, y, k, 0, 2)
        for x, y in [(640, 940), (1180, 990), (860, 1030), (1400, 880), (420, 860)]:
            P(f'{x} {y} L{x+26} {y-10} {x+44} {y+3} {x+18} {y+11}', '94805f', '6b5a44', 2.5)
        P('470 82 L506 46 560 38 590 10 660 26 700 62 672 84 610 72 560 86', 'c9d6c8', '4b3f30', 4)
        for x in (540, 610):
            L([(x, 88), (x - 26, 6)], '6d5a38', 5)
    if kieu == 'ngay':
        nang(300, 520, 210)
    if cuoi:
        nang(300, 520, 210)
        for x in (500, 1420):
            dv.den_long(x, 270, .74, True, 200)
        for i in range(4):
            a, b = 255 + i * 352, 255 + (i + 1) * 352
            P(f'{a} 112 L{b} 112 Q{(a+b)/2} 206 {a} 112', 'c0432f', INK, 4)
            F(f'{a+30} 116 L{b-30} 116 Q{(a+b)/2} 158 {a+30} 116', '8f2f24')
            L(f'{a+6} 118 Q{(a+b)/2} 200 {b-6} 118', 'd9a54a', 4)
        for x in (255, 607, 959, 1311, 1663):
            O(x, 118, 22, 20, 'd8543b', INK, 4)
            for d in (-7, 7):
                P(f'{x+d-6} 132 L{x+d+6} 132 {x+d*1.6+7} 196 {x+d*1.6} 186 {x+d*1.6-7} 196', 'd8543b', INK, 3)
        binh_hoa(1360, 594, .8)
        chau_cay(170, 770, 1.0, '7fa59b', 5, (0, 1, 2))
        chau_cay(1790, 780, 1.0, '7fa59b', 7, (0, 1, 2))
        P('760 1100 L850 660 1070 660 1160 1100', 'b5482f', INK, 5)
        for s in (-1, 1):
            L([(960 + s * 98, 664), (960 + s * 182, 1096)], 'd9a54a', 5)


chay(__file__, ve, {'ngay': ngay, 'hoang-tan': hoang_tan, 'dem': dem(None, den=[(1621, 540, 420, 1.0), (791, 390, 260, .6), (1129, 390, 260, .6)], he=(.40, .48, .70)), 'cuoi': ngay})
