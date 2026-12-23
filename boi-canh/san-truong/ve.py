"""Sân trước lớp học của thầy: hiên nhà bên trái, tường thấp và trời rộng bên phải.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (1562, 150, 58)


def ve(kieu):
    troi(kieu, ((980, 120, .7), (1240, 236, -.6)), TRANG if kieu.startswith('dem') else None)
    dinh_nui([(1080, 300, 260), (1500, 270, 320), (1840, 300, 240)], 500, 'b3c2b6', 5)
    suong(700, 1960, 424, 540, 'cdd6c5', 6)
    rung_xa(500, 700, 1950, 7, .35, 1.0)
    tuong_rao(700, 1960, 640, 120)
    # Sân gạch
    dv.san_gach(640, 'd3b692', buoc=.62)
    soi(lambda y: (960, 900), 660, 'd3b692', 6, 50)
    F('-10 640 L1930 640 1930 664 -10 664', 'b59a7a')
    # Cổng nhỏ nhìn ra ngoài
    def ngoai():
        R(1236, 470, 128, 170, 'a9b98f', None)
        rung_xa(560, 1236, 1360, 4, 0, .5)
        R(1236, 566, 128, 74, 'a5a868', None)
        P('1276 640 L1294 566 1306 566 1340 640', 'd0b48c', None)
    cong_tam(1300, 640, 124, 176, sau=ngoai)
    # Lớp học
    mat_nha(-160, 760, 640, 262, [('song:o', 1.1), ('cua:mo', 1.35), ('song:o', 1.1), ('vach', .5)], 'voi', nen=34, kc=14)
    # Trong lớp: bàn thấp và sách
    R(262, 560, 120, 12, '7a583e', INK, 3)
    for x in (276, 366):
        R(x, 572, 9, 34, '7a583e', INK, 3)
    for x, w, m in [(284, 40, 'd9cfb2'), (290, 32, '8fa3a0'), (330, 34, 'c98f6d')]:
        R(x, 552, w, 8, m, INK, 2.4)
    ngoi(lambda u, v: (-200 + (1000 + 40 * v) * u, 176 + 206 * v - 12 * v * abs(u) ** 7), 26, 5, ti_le=1.1)
    P('-20 158 L792 158 Q820 152 836 124 Q850 150 830 180 L796 182 -20 182', '585b59', INK, 5)
    L([(-10, 165), (786, 165)], '898b80', 2.5)
    bac(190, 470, 664, 2, 18, 14)
    bong_phang([[(-10, 720), (800, 700), (880, 730), (520, 762), (-10, 800)]])
    # Giá phơi sách, chậu cây, gốc tre
    chum_vai(690, 716, .95)
    chau_cay(840, 712, .7, seed=6)
    dv.tre(1830, 740, .95, 6, 6)
    dv.tre(1910, 780, 1.05, 8, 5)
    for x, y, k in [(1770, 756, .8), (1850, 770, 1), (1910, 800, 1.2), (1010, 652, .4), (1120, 654, .35), (1500, 654, .45), (640, 720, .5)]:
        co(x, y, k)
    for x, y, k in [(1720, 772, .7), (1810, 800, .9), (1590, 662, .4)]:
        tang(x, y, k)
    # Bàn đá và hai ghế đôn
    with T(1580, 800):
        bong_phang([[(-90, 6), (110, 0), (190, 26), (-40, 30)]])
        P('-20 0 L-26 -70 26 -70 20 0', '9b9182', INK, 4)
        P('-100 -76 Q0 -58 100 -76 L96 -92 -96 -92', 'a59b8a', INK, 5)
        O(0, -92, 98, 17, 'bdb3a0', INK, 4)
        for x in (-140, 140):
            P(f'{x-26} 14 Q{x-36} -12 {x-26} -38 L{x+26} -38 Q{x+36} -12 {x+26} 14', '9b9182', INK, 4)
            O(x, -38, 27, 7, 'bdb3a0', INK, 3.5)
    la_rung([(1180, 960), (860, 1010), (1420, 930), (560, 940), (1040, 860)])


chay(__file__, ve, {'ngay': ngay, 'dem-trang': dem(TRANG, den=[(322, 530, 210, .7)], loa=360)})
