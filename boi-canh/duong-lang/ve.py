"""Đường đất ngoài làng, liễu và tre hai bên, xa có quán lá treo cờ.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (408, 150, 42)
D = [(452, 985, 8), (470, 972, 22), (500, 955, 46), (545, 940, 90), (610, 925, 170), (700, 915, 300), (800, 910, 455),
     (920, 908, 650), (1100, 908, 950)]


def ruong():
    dong_co(452, 'a3ab66', '929a58', 4)
    # Ruộng lúa chia bờ, tụ về điểm tụ
    for x0, x1, y0, y1, m in [(-20, 640, 505, 560, 'b7b56b'), (-20, 470, 578, 660, 'a9ae62'), (1230, 1940, 505, 556, 'b7b56b'),
                              (1420, 1940, 575, 655, 'adb166')]:
        a, b = (x0, x1) if x0 < 0 else (x1, x0)
        k = (y0 - 435) / (y1 - 435)
        xt = 960 + (b - 960) * k
        P([(a, y0), (xt, y0), (b, y1), (a, y1)], m, '737b45', 3)
        rng = Random(int(x0 + y0))
        for _ in range(int(abs(b - a) / 9)):
            x, y = rng.uniform(min(a, b), max(a, b)), rng.uniform(y0 + 10, y1 - 4)
            if (x - xt) * (1 if b > a else -1) < 0 or y > y0 + (y1 - y0) * .6:
                ngan(x, y, .8 + (y - 500) / 200, mau(m, .76, .78, .74))


def quan_la():
    """Quán lá đầu làng."""
    bong_phang([[(1130, 560), (1450, 560), (1500, 574), (1180, 576)]])
    mat_nha(1150, 1400, 560, 92, [('song:mo', 1), ('cua:mo', 1.2), ('song:mo', 1)], 'dat', '7d5a40', nen=6, kc=6)
    mai_la(1112, 1438, 404, 486, 8, n=3)
    L('1450 566 L1450 398', INK, 8)
    L('1450 566 L1450 398', '8b6747', 4)
    P('1452 404 L1492 410 1488 470 1470 462 1452 474', 'b5482f', INK, 3)
    F('1474 407 L1492 410 1488 470 1472 463', '80332a')
    for x in (1126, 1166):
        O(x, 560, 13, 6, '6f5342', INK, 2.5)
        R(x - 13, 540, 26, 20, 'a27c5c', INK, 3)


def ve(kieu):
    troi(kieu, ((600, 150, .7), (1500, 90, -.8), (1050, 226, .5)), TRANG if kieu == 'dem' else None)
    nui_xa(21, 470, cao=.62)
    rung_xa(436, seed=8, thong=.18, k=.72)
    ruong()
    duong(D)
    quan_la()
    for x, y, k, s in [(800, 512, .26, 5), (1096, 508, .22, 9), (690, 548, .40, 2), (1560, 590, .46, 11), (500, 620, .66, 3)]:
        bong_phang(tron=[(x + 60 * k, y, 190 * k, 12 * k)])
        lieu_ru(x, y, k, s)
        for d in (-30, 20):
            co(x + d * k, y + 5 * k, .8 * k, 0, 1)
    if kieu != 'u-am':
        bong_tan(40, 560, 900, 1040, 5, 26)
        bong_tan(1420, 1900, 880, 1050, 6, 30)
    ven(D, 31)
    dv.tre(120, 850, 1.12, 4, 6)
    dv.tre(-10, 880, 1.2, 9, 5)
    dv.tre(230, 800, .9, 14, 4)
    lieu_ru(1770, 858, 1.72, 12)
    for x, y, k in [(1700, 868, .9), (1860, 872, 1.1), (1660, 850, .5)]:
        tang(x, y, k)
    for x, y, k in [(30, 896, 1.2), (130, 872, 1), (230, 838, .8), (300, 820, .6), (1640, 868, .8), (1740, 884, 1.1), (1830, 896, 1),
                    (1900, 900, 1.3), (1590, 846, .6)]:
        co(x, y, k)
    la_rung([(1392, 936), (1476, 1004), (520, 1022), (640, 900), (1290, 852), (430, 960), (1130, 1010), (860, 980)])


chay(__file__, ve, {'ngay': ngay, 'chieu': chieu((960, 420), .8), 'u-am': u_am(), 'dem': dem(TRANG, loa=280)})
