"""Phố kinh đô, hai dãy hàng quán, cuối phố là cổng trường thi.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


def day_nha(trai):
    """Dãy cửa hiệu một bên phố, vẽ trên mặt phẳng tụ về điểm (960,435)."""
    s = -1 if trai else 1
    X0 = 250  # cách trục giữa ở đầu xa
    def ph(u, y): return 960 + s * (X0 + u), 435 + (y - 435) * (X0 + u) / X0
    moc = [0, 92, 230, 430, 720]
    ms = ['8a5a3c', '964632', '7d5a40', 'a04a30'] if trai else ['964632', '7d5a40', 'a04a30', '8a5a3c']
    for i in range(4):
        a, b = moc[i], moc[i + 1]
        w, m = b - a, ms[i]
        with dv.B(ph):
            vach(a, 330, w, 188, 'voi' if (i + trai) % 2 else 'go', i + 3)
            if i % 2 == trai:
                R(a + w * .16, 372, w * .68, 146, '43362d', INK, 4)
                R(a + w * .16, 462, w * .68, 14, '9a7450', INK, 4)
                R(a + w * .18, 476, w * .64, 42, '7a583e', INK, 3)
                for j in range(4):
                    c, t = ['c98f6d', 'd9cfb2', '8fa35c', 'b5482f'][j], a + w * (.26 + j * .16)
                    R(t - w * .06, 455, w * .12, 7, c, INK, 2.5)
                    R(t - w * .05, 448, w * .10, 7, sang(c, 1.1), INK, 2.5)
                F([(a + w * .16, 372), (a + w * .84, 372), (a + w * .84, 384), (a + w * .16, 384)], '2f2620')
            else:
                song(a + w * .1, 374, w * .26, 76, 'o', m, nk=3)
                song(a + w * .64, 374, w * .26, 76, 'o', m, nk=3)
                R(a + w * .42, 372, w * .17, 146, '43362d', INK, 4)
            for t in (.03, .97):
                R(a + w * t - w * .03, 330, w * .06, 188, m, INK, 4)
            R(a - 1, 324, w + 2, 18, mau(m, .8, .78, .8), INK, 4)
            R(a, 516, w, 9, '94897a', INK, 3)
        # Mái: diềm nhô ra phố, bờ nóc lùi vào trong
        cao = [296, 270, 300, 262][i]
        def diem(u, v, a=a, b=b, cao=cao):
            x = a + (b - a) * u
            k = (X0 + x) / X0
            return 960 + s * (X0 + x + (1 - v) * 40 * k - 10 * v * k), 435 + (cao - 435 + (336 - cao) * v) * k
        L([diem(j / 8, 1) for j in range(9)], INK, 14)
        ngoi(diem, max(5, int(5 + i * 3)), 4, ti_le=.55 + .3 * i)
        q = [diem(j / 8, 0) for j in range(9)]
        L(q, INK, 15 + 5 * i)
        L(q, '585b59', 8 + 5 * i)
        # Biển hiệu trơn, đèn, cờ quán
        xx, yy = ph(a + w * .5, 356)
        k = (X0 + a + w * .5) / X0
        if i % 2:
            dv.den_long(960 + s * (X0 + a + 8), 435 - 74 * (X0 + a) / X0, .2 * k, True, 90)
        else:
            u, v = 960 + s * (X0 + a + 4), 435 - 98 * (X0 + a) / X0
            ww, hh = 17 * k, 58 * k
            L([(u, v), (u - s * ww * 1.8, v)], INK, 4 + 2 * k)
            P([(u - s * ww * .4, v), (u - s * ww * 1.7, v), (u - s * ww * 1.7, v + hh), (u - s * ww * 1.05, v + hh * .86), (u - s * ww * .4, v + hh)], 'c0563a' if trai else '4f7477', INK, 4)
            F([(u - s * ww * .9, v + 2), (u - s * ww * .4, v + 2), (u - s * ww * .4, v + hh - 3), (u - s * ww * .9, v + hh * .9)], '80372a' if trai else '34525a')


def cong_thi():
    """Cổng trường thi: tường gạch, ba cửa, lầu hai tầng mái."""
    R(690, 416, 540, 104, 'b9a68a', INK, 4)
    for y in range(434, 518, 18):
        L([(692, y), (1228, y)], '93826b', 2.2)
        for x in range(700 + (y // 18 % 2) * 22, 1228, 44):
            L([(x, y), (x, y + 18)], '93826b', 2)
    F('692 418 L1228 418 1228 430 692 430', '8d7c68')
    for cx, w, h in [(960, 84, 86), (810, 52, 62), (1110, 52, 62)]:
        P(f'{cx-w/2} 520 L{cx-w/2} {520-h*.6} Q{cx} {520-h*1.35} {cx+w/2} {520-h*.6} L{cx+w/2} 520', '4b382e', INK, 4)
        for sg in (-1, 1):
            P(f'{cx+sg*w*.5} 520 L{cx+sg*w*.5} {520-h*.6} L{cx+sg*w*.26} {520-h*.72} L{cx+sg*w*.26} 516', '964632', INK, 3)
    R(812, 338, 296, 80, '964632', INK, 4)
    for i in range(1, 8):
        L([(812 + i * 37, 340), (812 + i * 37, 416)], '5e2a1f', 4)
    song(840, 352, 240, 42, 'o', '964632', nk=2)
    dv.mai_ngoi(792, 1128, 286, 342, 26)
    R(868, 236, 184, 46, '964632', INK, 4)
    for i in range(1, 5):
        L([(868 + i * 37, 238), (868 + i * 37, 280)], '5e2a1f', 4)
    dv.mai_ngoi(848, 1072, 182, 242, 26)
    R(918, 400, 84, 26, '34525a', 'c99a4e', 4)


def ve(kieu):
    troi(kieu, ((620, 120, .7), (1310, 90, -.7)))
    rung_xa(420, 500, 1420, 9, .2, .8)
    cong_thi()
    dv.san_gach(520, 'c9b291', buoc=.42, hang=(0, .035, .08, .14, .22, .33, .47, .65, .87))
    F('-10 520 L1930 520 1930 536 -10 538', 'a89273')
    # Rãnh lát giữa phố
    P('934 520 L986 520 1130 1100 790 1100', 'bba382', '93805f', 3)
    soi(lambda y: (960, (y - 435) * 1.3), 560, 'c9b291', 9, 70)
    if kieu == 'ngay':
        bong_phang([[(700, 526), (740, 526), (560, 760), (330, 1100), (-10, 1100), (-10, 900)]])
    day_nha(True)
    day_nha(False)
    # Hàng hoá sát hai mép
    for x, y, k, m in [(120, 1000, 1.25, '8b6a52'), (236, 960, .95, '93745a'), (1790, 1010, 1.25, '8b6a52')]:
        chum_vai(x, y, k, m)
    chau_cay(1660, 950, .9, 'a86a4a', 4)
    dv.co_hieu(330, 880, 470, .9, 'b5482f', song_=.2)
    dv.co_hieu(1590, 880, 470, .9, '4f7477', song_=.2, trai=True)


chay(__file__, ve, {'ngay': ngay, 'u-am': u_am()})
