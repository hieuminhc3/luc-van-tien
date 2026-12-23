"""Góc chợ: sạp hàng mái vải phía sau, khoảng đất trống phía trước để trải chiếu bói.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


def sap(x, y, w, h, m, seed, hang):
    """Sạp hàng có mái vải sọc. y: chân sạp."""
    rng = Random(seed)
    for t in (.02, .98):
        L([(x + w * t, y), (x + w * t, y - h)], INK, 13)
        L([(x + w * t, y), (x + w * t, y - h)], '9a7450', 8)
    R(x + 10, y - h * .62, w - 20, h * .3, '5b4a3c', None)
    P([(x, y - h * .36), (x + w, y - h * .36), (x + w + 12, y - h * .28), (x - 12, y - h * .28)], 'b08a64', INK, 4)
    vach(x - 10, y - h * .28, w + 20, h * .28, 'go', seed)
    # Giỏ hàng
    n = len(hang)
    for i, c in enumerate(hang):
        cx, r = x + w * (i + .5) / n, w / n * .40
        yy = y - h * .34
        for _ in range(9):
            a = rng.uniform(-.8, .8)
            O(cx + a * r, yy - r * .5 - (1 - a * a) * r * .32 + rng.uniform(-3, 3), r * .27, r * .25, c, INK, 2.5)
        P(f'{cx-r} {yy-r*.42} Q{cx} {yy-r*.2} {cx+r} {yy-r*.42} L{cx+r*.74} {yy+4} Q{cx} {yy+10} {cx-r*.74} {yy+4}', 'b99a5e', INK, 3.5)
        for j in (-.5, 0, .5):
            L([(cx + j * r * 1.5, yy - r * .3), (cx + j * r * 1.2, yy + 3)], '7d6438', 2.2)
    # Mái vải
    k = 9
    a, b, c, d = x + 14, x + w - 14, x - 26, x + w + 26
    y0, y1 = y - h - 26, y - h + 44
    for i in range(k):
        q = [(a + (b - a) * i / k, y0), (a + (b - a) * (i + 1) / k, y0), (c + (d - c) * (i + 1) / k, y1), (c + (d - c) * i / k, y1)]
        F(q, m if i % 2 else 'e2d5b8')
    L([(a, y0), (b, y0), (d, y1), (c, y1), (a, y0)], INK, 5)
    for i in range(k):
        u, v = c + (d - c) * i / k, c + (d - c) * (i + 1) / k
        P(f'{u} {y1} Q{(u+v)/2} {y1+26} {v} {y1}', mau(m, .8, .78, .8) if i % 2 else 'c4b698', INK, 3.5)


def ve(kieu):
    troi(kieu, ((560, 110, .7), (1240, 80, -.7)))
    rung_xa(410, seed=3, thong=.1, k=1.0)
    R(-10, 500, 1940, 90, 'b9a988', None)
    # Dãy nhà sau chợ
    for x0, x1, y, h, yn, tuong in [(-60, 420, 560, 150, 300, 'voi'), (460, 900, 560, 140, 320, 'go'), (940, 1420, 560, 156, 294, 'voi'), (1450, 1980, 560, 142, 318, 'go')]:
        mat_nha(x0, x1, 560, h, [('song:o', 1), ('cua:mo', 1), ('song:doc', 1)], tuong, '8a5a3c', nen=10, kc=9, seed=int(x1))
        cx, w = (x0 + x1) / 2, x1 - x0 + 60
        mai(cx, yn + 12, w, 560 - h - yn + 2, int(w / 25))
    san_dat(576, 'cfb189', 21, 130)
    # Đường chợ
    P('-20 700 Q600 660 1000 672 Q1500 690 1940 650 L1940 700 Q1500 740 1000 724 Q600 712 -20 756', 'd9bf99', None)
    for x, y, w, h, m, s, hg in [(150, 690, 330, 250, 'b5482f', 3, ['d9753f', '8fa35c', 'c98f6d', 'e0b24e']), (560, 660, 270, 206, '4f7477', 5, ['d9cfb2', 'b5482f', '8fa35c']),
                                 (1010, 660, 280, 206, 'b98a3a', 7, ['8a5a78', 'e0b24e', 'd9753f']), (1400, 690, 340, 250, '7d8f4e', 9, ['c9b48a', 'd9753f', 'b5482f', '9ab06a'])]:
        bong_phang([[(x, y + 2), (x + w, y + 2), (x + w + 60, y + 24), (x + 20, y + 26)]])
        sap(x, y, w, h, m, s, hg)
    # Thúng, chum, lồng ở hai mép
    def thung(x, y, k, c):
        with T(x, y, k):
            O(6, 2, 76, 13, 'a88b69', None)
            for i in range(11):
                r = Random(i)
                O(r.uniform(-46, 46), -56 - r.uniform(0, 20), 17, 16, c, INK, 3)
            P('-72 -56 Q0 -34 72 -56 L50 0 Q0 12 -50 0', 'b99a5e', INK, 5)
            F('12 -42 Q50 -46 72 -56 L50 0 Q30 8 8 8', mau('b99a5e', .72, .7, .74))
            for j in range(-3, 4):
                L([(j * 19, -46 + abs(j) * -1), (j * 14, 6 - abs(j))], '7d6438', 2.4)
            L('-62 -28 Q0 -8 62 -28', '7d6438', 3)
    thung(110, 860, 1.15, '8fa35c')
    thung(260, 830, .9, 'd9753f')
    thung(1800, 880, 1.2, 'c9b48a')
    chum_vai(1650, 830, .95)
    chum_vai(1880, 800, 1.1, '93745a')
    thung(1700, 910, .85, 'b5482f')
    # Lồng tre và đòn gánh
    with T(60, 980, 1.2):
        for i in range(9):
            a = -60 + i * 15
            L(f'{a*.8} 0 Q{a*1.15} -60 {a*.25} -112', INK, 6)
            L(f'{a*.8} 0 Q{a*1.15} -60 {a*.25} -112', 'b99a5e', 3)
        for y_, w_ in ((-30, 62), (-70, 50), (-2, 50)):
            L(f'-{w_} {y_} Q0 {y_+14} {w_} {y_}', INK, 8)
            L(f'-{w_} {y_} Q0 {y_+14} {w_} {y_}', '9c8148', 4)
        O(0, -114, 13, 7, '9c8148', INK, 3.5)
    for x, y, k in [(500, 676, .4), (900, 668, .35), (1350, 676, .4), (1560, 846, .5), (340, 850, .5)]:
        co(x, y, k, 0, 2)
    # Lá rau vương vãi
    la_rung([(560, 900), (1320, 940), (860, 1020), (1120, 860), (420, 980), (1480, 1010)], loai=(1, 0))


chay(__file__, ve, {'ngay': ngay})
