"""Bến sông rộng, cầu gỗ nhô ra mặt nước, núi xanh bờ bên kia, một cây thông cao bên phải.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (400, 146, 42)
MT = (520, 396, 56)


def cau_ben(x0, x1, y0, y1):
    """Cầu ván nhô ra sông, tụ về điểm tụ. (x0, x1) mép cầu phía gần ở y1."""
    rng = Random(7)
    def x(u, y):
        a = x0 if u < 0 else x1
        return 960 + (a + (x1 - x0) * (u if u > 0 else 1 + u) * (0 if u in (-1, 1) else 0) - 960) * (y - 435) / (y1 - 435)
    def xs(t, y): return x(-1, y) + (x(1, y) - x(-1, y)) * t
    F([(xs(-.08, y0 + 8), y0 + 10), (xs(1.1, y0 + 8), y0 + 10), (xs(1.12, y1), y1), (xs(-.06, y1), y1)], '64807f')
    for y in (y0 + 6, (y0 * 2 + y1) / 3, (y0 + 2 * y1) / 3):
        k = (y - 435) / 260
        for t in (-.01, 1.01):
            R(xs(t, y) - 9 * k, y, 18 * k, 44 * k, '5f4636', INK, 4)
            L([(xs(t, y) - 26 * k, y + 44 * k), (xs(t, y) + 26 * k, y + 44 * k)], 'c3d3cb', 3)
    y = y0
    while y < y1 - 1:
        d = min((y - 435) * .075, y1 - y)
        a, b = rng.uniform(-6, 6), rng.uniform(-6, 6)
        m = rng.choice(['a5815c', '9a7753', 'ae8a65', 'a07d5a'])
        P([(xs(0, y) + a, y), (xs(1, y) + b, y), (xs(1, y + d) + b, y + d), (xs(0, y + d) + a, y + d)], m, '4b3726', 3)
        L([(xs(.03, y), y + 4), (xs(.8, y), y + 4)], mau(m, 1.14, 1.13, 1.1), 2)
        for t in (.06, .94):
            O(xs(t, y + d / 2), y + d / 2, 2.6, 2, '4b3726', None)
        y += d
    for t in (-.01, 1.01):
        for y in (y0 + 2, (y0 + y1) / 2, y1 - 6):
            k = (y - 435) / 260
            R(xs(t, y) - 9 * k, y - 62 * k, 18 * k, 66 * k, '8b6747', INK, 4)
            R(xs(t, y) + 1, y - 60 * k, 7 * k, 62 * k, '5f4532', None)
            for z in (-40, -34):
                L([(xs(t, y) - 10 * k, y + z * k), (xs(t, y) + 10 * k, y + (z + 3) * k)], 'c0a77c', 3)


def ve(kieu):
    troi(kieu, ((640, 128, .8), (1240, 176, -.6)), TRANG if kieu == 'dem' else None, MT)
    dinh_nui([(180, 250, 260), (560, 180, 320), (1000, 236, 280), (1420, 160, 340), (1820, 230, 280)], 480, 'aabfb9', 44)
    suong(-40, 1960, 392, 520, 'cdd6c5', 2)
    dinh_nui([(330, 320, 260), (820, 300, 260), (1230, 330, 230), (1660, 300, 280)], 480, '8fa99a', 46, 2)
    suong(-40, 1960, 446, 500, 'c3cdb6', 9)
    rung_xa(462, seed=6, thong=.25, k=.5)
    nuoc(476, 760, '8fb0ab', 12, 80, (MT[0], 40) if kieu == 'chieu' else (TRANG[0], 34) if kieu == 'dem' else None)
    for x, y, w in [(1080, 512, 120), (300, 520, 90)]:
        P(f'{x-w} {y} Q{x-w*.4} {y-16} {x} {y-14} Q{x+w*.6} {y-16} {x+w} {y} Q{x} {y+7} {x-w} {y}', 'b9ad86', '7d7a5c', 3)
        for d in (-.4, 0, .35):
            co(x + d * w, y - 8, .32, 0, 1)
    # Bờ gần
    P('-20 700 Q200 676 420 688 Q700 706 960 700 Q1300 690 1500 664 Q1720 640 1940 650 L1940 1100 -20 1100', 'a89370', '5d5038', 4)
    P('-20 728 Q200 704 420 716 Q700 734 960 728 Q1300 718 1500 692 Q1720 668 1940 678 L1940 1100 -20 1100', '98a062', '66704a', 3)
    P('180 1100 Q300 900 470 800 Q600 740 640 716 L1000 722 Q1040 800 1200 880 Q1500 980 1640 1100', 'd3b692', '7d6444', 3)
    soi(lambda y: (850, 170 + (y - 716) * 1.35), 740, 'd3b692', 14, 90)
    for i in range(50):
        r = Random(i)
        x, y = r.uniform(0, 1920), r.uniform(740, 1060)
        if not 850 - 190 - (y - 716) * 1.5 < x < 850 + 190 + (y - 716) * 1.6:
            ngan(x, y, r.uniform(1, 1.7), '75803f')
    cau_ben(640, 1000, 560, 726)
    # Khóm lau sát nước
    for x, y, k in [(330, 716, .8), (260, 706, .7), (1160, 716, .6), (1240, 710, .7), (60, 716, .9), (400, 722, .5)]:
        dv.lau(x, y, k)
    for x, y, k, g in [(560, 732, .6, 0), (1064, 738, .7, 3), (1330, 716, .8, 0), (460, 738, .5, 0), (150, 730, .9, 0)]:
        tang(x, y, k, g)
    thong_gia(1690, 860, 1.36)
    bong_tan(1180, 1640, 890, 1040, 6, 22)
    for x, y, r, s in [(1880, 790, 90, 3), (60, 900, 110, 5)]:
        bui_gan(x, y, r, s)
    for x, y, k in [(1610, 880, .9), (1700, 890, 1.1), (1790, 882, .9), (1890, 880, 1.2), (150, 920, 1), (240, 900, .7), (20, 960, 1.3), (1480, 760, .5), (420, 780, .5), (1240, 860, .6),
                    (1420, 936, .8), (300, 960, .8)]:
        co(x, y, k)
    for x, y, k in [(1560, 886, .8), (1842, 886, .8), (190, 930, .7)]:
        tang(x, y, k)


chay(__file__, ve, {'ngay': ngay, 'chieu': chieu(MT), 'dem': dem(TRANG, loa=300)})
