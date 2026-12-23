"""Boong thuyền lớn đi cống: khoang có rèm bên trái, mũi thuyền bên phải, sông và núi phía sau.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (1300, 286, 46)
MT = (1290, 392, 56)


def rem_tre(x, y, w, h):
    """Mành tre buông."""
    R(x, y, w, h, 'c9ae72', INK, 4)
    for i in range(int(h / 9)):
        L([(x + 2, y + i * 9), (x + w - 2, y + i * 9)], '9c8148' if i % 2 else 'dcc68e', 2.4)
    for t in (.2, .8):
        L([(x + w * t, y), (x + w * t, y + h)], '8f3a2a', 4)
    R(x - 6, y - 8, w + 12, 14, '7a4030', INK, 4)
    R(x - 4, y + h - 4, w + 8, 12, '8b6747', INK, 4)
    for t in (.2, .8):
        L([(x + w * t, y + h + 8), (x + w * t, y + h + 34)], 'b5482f', 5)


def ve(kieu):
    troi(kieu, ((560, 150, .7), (1480, 110, -.8)), TRANG if kieu.startswith('dem') else None, MT, sao=110)
    dinh_nui([(700, 280, 280), (1080, 330, 230), (1560, 260, 330), (1880, 310, 220)], 480, 'aabfb4', 91)
    suong(-40, 1960, 420, 520, 'cdd6c5', 14)
    rung_xa(462, seed=26, thong=.2, k=.42)
    nuoc(474, 760, '86aaa6', 41, 110, (MT[0], 46) if kieu == 'binh-minh' else (TRANG[0], 44))
    # Mạn thuyền vểnh lên về phía mũi
    P('480 700 L1380 700 Q1640 690 1790 600 Q1850 560 1880 470 L1960 470 L1960 860 480 860', '8a4a34', INK, 5)
    F('480 742 L1380 742 Q1660 732 1810 646 Q1880 600 1920 520 L1960 520 1960 860 480 860', '6b3527')
    # Sàn boong
    rng = Random(8)
    R(-10, 760, 1940, 340, 'b08a64', None)
    n = 22
    for i in range(-n, n):
        a, b = i * .22, (i + 1) * .22
        q = [(960 + a * 325, 760), (960 + b * 325, 760), (960 + b * 650, 1085), (960 + a * 650, 1085)]
        F(q, mau('b08a64', *[rng.uniform(.95, 1.04)] * 3))
        L([q[0], q[3]], '755941', 3)
        for t in (rng.uniform(.05, .4), rng.uniform(.5, .95)):
            yy = 760 + 325 * t
            k = (yy - 435)
            L([(960 + a * k, yy), (960 + b * k, yy)], '755941', 2.6)
            O(960 + (a + .03) * k, yy + 7, 2.6, 2, '5b4433', None)
    F('480 760 L1940 760 1940 792 480 792', '8a6a4e')
    # Lan can
    def yy(x): return 640 if x < 1380 else 640 - 190 * ((x - 1380) / 500) ** 2.1
    for x in range(600, 1880, 94):
        t, d = yy(x), 762 if x < 1500 else 762 - 40 * ((x - 1500) / 400) ** 1.6
        R(x - 9, t, 18, d - t, 'a5553a', INK, 4)
        R(x + 1, t + 2, 7, d - t - 4, '743526', None)
        O(x, t - 14, 11, 12, 'c99a4e', INK, 3.5)
    for o, w in ((0, 16), (56, 9)):
        q = [(x, yy(x) + 6 + o) for x in range(480, 1900, 20)]
        L(q, INK, w + 7)
        L(q, 'b5623f', w)
        L([(x, y - w * .25) for x, y in q], 'd18a5c', 2.5)
    # Mũi thuyền chạm mây
    P('1850 470 Q1846 400 1880 350 Q1900 310 1880 280 Q1920 270 1960 290 L1960 520 1880 520', 'b5623f', INK, 5)
    P('1872 440 Q1874 400 1904 372 Q1926 350 1916 326 Q1940 330 1960 326 L1960 470', '8a4a34', INK, 4)
    L('1866 474 Q1880 440 1910 430', 'e0a45c', 4)
    dv.den_long(1790, 470, .62, True, 0)
    L('1790 420 L1790 372 Q1810 356 1866 366', INK, 6)
    # Khoang thuyền bên trái
    R(-10, 200, 500, 580, '8a5a3c', INK, 5)
    vach(-10, 270, 150, 500, 'go', 4)
    vach(424, 270, 60, 500, 'go', 5)
    R(140, 270, 284, 496, '3f322a', INK, 4)
    F('142 766 L200 690 364 690 422 766', '6d5846')
    rem_tre(148, 280, 268, 300)
    song(6, 350, 104, 190, 'thoi')
    for x in (138, 426, 484):
        R(x - 14, 256, 28, 516, 'a5553a', INK, 5)
        R(x + 1, 258, 12, 512, '743526', None)
        R(x - 10, 258, 4, 512, 'cd7a52', None)
    R(-10, 246, 520, 34, '7a4030', INK, 5)
    L([(0, 254), (506, 254)], 'b5623f', 3)
    ngoi(lambda u, v: (-60 + (560 + 60 * v) * u, 150 + 96 * v - 8 * v * u ** 5), 17, 4)
    R(-20, 132, 524, 22, '585b59', INK, 4)
    L([(-10, 138), (496, 138)], '898b80', 2.5)
    P('496 132 Q530 128 548 100 Q560 126 540 152 L496 156', '585b59', INK, 4)
    dv.den_long(536, 360, .8, True, 120)
    R(-10, 762, 512, 20, '7a583e', INK, 4)
    bong_phang([[(-10, 784), (512, 784), (640, 836), (-10, 850)]])
    # Dây chão cuộn, thùng gỗ
    with T(1640, 860):
        for i in range(4):
            O(0, -i * 13, 74 - i * 3, 21, 'c7ad78', INK, 4)
            O(0, -i * 13, 52 - i * 3, 13, None, '8d7648', 3)
        O(0, -40, 32, 8, '6b5535', INK, 3.5)
    P('1770 900 L1762 790 1900 790 1892 900', '9a7450', INK, 5)
    O(1831, 790, 69, 16, 'b08a64', INK, 4)
    for y in (822, 868):
        L(f'1764 {y} Q1831 {y+12} 1898 {y}', INK, 11)
        L(f'1764 {y} Q1831 {y+12} 1898 {y}', '6b6a62', 5)
    F('1846 806 L1898 800 1890 898 1846 899', mau('9a7450', .72, .7, .76))
    for x in (1790, 1812, 1868):
        L([(x, 808), (x, 894)], '5f4634', 2.6)


chay(__file__, ve, {'dem-trang': dem(TRANG, den=[(536, 360, 330, .9), (1790, 470, 260, .75)], loa=330, san=770), 'binh-minh': binh_minh(MT, 420)})
