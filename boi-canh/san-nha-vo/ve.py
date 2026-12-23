"""Sân trước nhà họ Võ: thềm cao, hiên có cột đỏ, mái cong, chậu cảnh hai bên.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (180, 128, 46)


def ve(kieu):
    troi(kieu, ((430, 90, .6), (1500, 70, -.6)), TRANG if kieu.startswith('dem') else None)
    rung_xa(420, seed=41, thong=.1, k=1.2)
    R(-10, 600, 1940, 80, 'ac9478', None)
    tuong_rao(-20, 330, 640, 190, seed=3)
    tuong_rao(1590, 1960, 640, 190, seed=4)
    # Nhà chính trên nền cao
    mat_nha(330, 1590, 560, 236, [('song:o', 1), ('cua:song', 1.05), ('cua:mo', 1.35), ('cua:song', 1.05), ('song:o', 1)], 'voi', '9e3b26', nen=0, kc=13, seed=6)
    ngoi(lambda u, v: (330 - 60 * v + (1260 + 120 * v) * u, 168 + 164 * v - 15 * v * abs(2 * u - 1) ** 6), 38, 5, ti_le=1.0)
    R(318, 146, 1284, 24, '585b59', INK, 5)
    L([(330, 153), (1590, 153)], '898b80', 2.5)
    for s, x in ((-1, 318), (1, 1602)):
        with T(x, 158, s, 0, 1):
            P('-10 -12 Q18 -16 26 -46 Q44 -20 34 6 Q16 20 -10 14', '585b59', INK, 5)
    O(960, 138, 22, 20, 'c99a4e', INK, 4)
    P('936 146 Q960 116 984 146', 'c99a4e', INK, 4)
    # Hiên: diềm chạm và hàng cột trước
    R(300, 336, 1320, 26, '7c2f22', INK, 5)
    L([(306, 343), (1614, 343)], 'c5613f', 3)
    song(332, 364, 1256, 26, 'doc', '9e3b26', '5a3a2c', nk=2)
    # Nền và bậc
    P('286 566 L1634 566 1650 584 270 584', 'c4b9a3', INK, 5)
    R(270, 584, 1380, 78, '8f8474', INK, 5)
    for j, y in enumerate((610, 636)):
        L([(272, y), (1648, y)], '6b6256', 2.6)
    for i in range(23):
        L([(300 + i * 60, 586 + 26 * (i % 3)), (300 + i * 60, 610 + 26 * (i % 3))], '6b6256', 2.4)
    for x in (360, 640, 1280, 1560):
        dv.cot(x, 574, 236, .74, '9e3b26')
    for x0, x1 in [(376, 624), (1296, 1544)]:
        for o in (52, 14):
            L([(x0, 566 - o), (x1, 566 - o)], INK, 12)
            L([(x0, 566 - o), (x1, 566 - o)], '9e3b26', 6)
        for i in range(1, 8):
            x = x0 + (x1 - x0) * i / 8
            L([(x, 516), (x, 550)], INK, 8)
            L([(x, 516), (x, 550)], 'b5482f', 4)
    for x in (780, 1140):
        dv.den_long(x, 440, .62, True, 90)
    dv.san_gach(662, 'cdb493', buoc=.5)
    F('-10 662 L1930 662 1930 690 -10 690', 'ac9478')
    bac(800, 1120, 580, 4, 18, 20)
    bong_phang([[(-10, 700), (290, 690), (420, 720), (150, 760), (-10, 780)], [(1500, 690), (1930, 690), (1930, 720)]])
    for s, x in ((1, 700), (-1, 1220)):
        with T(x, 716, s * .95, 0, .95):
            # Nghê đá chầu
            R(-52, -34, 104, 36, '9b9182', INK, 5)
            P('-36 -34 Q-44 -80 -24 -108 Q-40 -120 -32 -146 Q-10 -168 18 -154 Q40 -146 36 -124 Q40 -112 26 -106 Q40 -80 38 -34', 'aaa08e', INK, 5)
            F('8 -34 Q14 -84 6 -106 L26 -106 Q40 -80 38 -34', '756d63')
            for u, v in [(-26, -136), (-32, -116), (-12, -152)]:
                O(u, v, 9, 8, 'bdb3a0', INK, 3)
            O(16, -134, 4, 4, INK, None)
            L('20 -116 Q30 -112 36 -118', INK, 3)
            L('-14 -34 Q-16 -60 -4 -72', '6b6256', 3)
    chau_cay(150, 800, 1.35, '7fa59b', 5, (0, 1, 2))
    chau_cay(1770, 800, 1.35, '7fa59b', 7, (0, 1, 2))
    chau_cay(420, 726, .85, 'a86a4a', 8)
    chau_cay(1500, 726, .85, 'a86a4a', 9)
    for x, y, k in [(30, 700, .7), (90, 830, .6), (1880, 720, .8)]:
        co(x, y, k)


chay(__file__, ve, {'ngay': ngay, 'dem-trang': dem(TRANG, den=[(780, 440, 230, .8), (1140, 440, 230, .8)], loa=320, san=680)})
