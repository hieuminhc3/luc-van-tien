"""Phòng riêng của Kiều Nguyệt Nga: bàn viết dưới cửa sổ tròn có trăng, giường màn, bàn thờ nhỏ.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


TRANG = (1262, 334, 32)


def ngoai():
    """Trời đêm và cành cây nhìn qua cửa sổ."""
    R(1090, 220, 300, 300, '8fb0c4', None)
    for x, y in ((1150, 300), (1190, 270), (1320, 290), (1340, 380), (1170, 370), (1300, 420)):
        O(x, y, 2.2, 2.2, 'ffffff', None)
    O(*TRANG[:2], 32, 32, 'ffffff', None)
    F('1090 440 Q1160 412 1230 436 Q1300 414 1390 440 L1390 520 1090 520', '6f8a86')
    thuon([(1100, 420), (1150, 392), (1210, 396), (1268, 380)], 13, 3, '6b5545', 3)
    thuon([(1160, 392), (1186, 356), (1200, 336)], 7, 2, '6b5545', 2.5)
    for x, y in ((1210, 392), (1262, 378), (1200, 338), (1180, 366), (1236, 392), (1150, 388)):
        hoa(x, y, .5, x % 60, x % 4, .8)


def ve(kieu):
    phong('van', 'voi', '8a4a34', cots=(620,), seed=34, mt='d8c9b4', ms='a5805f')
    # Giường màn bên trái
    giuong(420, 656, 470, .98, '8a4a34', man='c98f8a', chieu_='e0cfa6', goi='b5785a', tre=False)
    # Bàn thờ nhỏ giữa vách, phía trên để trống treo tranh
    ban(810, 640, 260, 150, .9, '8a4a34', 'an')
    bat_huong(810, 498, .72)
    for x in (735, 885):
        dv.nen_do(x, 498, .5, 50)
    # Cửa sổ tròn
    cua_so_tron(1240, 366, 122, ngoai, '8a4a34')
    # Bàn viết và ghế
    ban(1240, 664, 420, 150, .96, '96573c', 'an')
    P('1150 508 L1270 508 1286 520 1136 520', 'eee6d0', INK, 3)
    with T(1312, 516, .8):
        R(-30, -10, 60, 11, '3c3a38', INK, 3.5)
        O(0, -10, 16, 4, '23211f', None)
    with T(1366, 516, .8):
        P('-17 0 L-20 -46 20 -46 17 0', '7fa59b', INK, 4)
        for a, b in ((-9, -20), (0, 2), (9, 24)):
            L([(a, -46), (b, -98)], '9a7450', 5)
            L([(b, -98), (b * 1.1, -110)], '3c2f27', 6)
    sach(1086, 516, .84)
    den_dau(1428, 516, .84)
    ghe_dau(1240, 716, .94, '96573c')
    # Tủ gương, đàn, bình hoa bên phải
    ke(1590, 620, 170, 330, 4, .96, '8a4a34', 'tap', 12)
    binh_hoa(1590, 290, .72, 'c98f6d', 'f0e8d6')
    # Đàn tỳ dựng góc trái
    with T(664, 634, .86, -7):
        P('-7 -300 L7 -300 9 -170 -9 -170', '6b4a34', INK, 4)
        P('-9 -190 Q-60 -110 -52 -50 Q-46 0 0 0 Q46 0 52 -50 Q60 -110 9 -190', 'b08a62', INK, 5)
        F('8 -180 Q56 -108 48 -50 Q42 -3 6 -3 Q34 -60 8 -180', '7d5d42')
        for a in (-5, -1.6, 1.6, 5):
            L([(a, -296), (a * 1.7, -30)], 'eadfc4', 1.8)
        R(-20, -36, 40, 8, '4b3726', INK, 3)
        P('-7 -300 Q-16 -326 4 -336 L10 -326 Q0 -318 7 -300', '6b4a34', INK, 4)
        for s in (-1, 1):
            for v in (-290, -274):
                L([(s * 6, v), (s * 24, v - 3)], INK, 6)
    # Rèm lụa mép trái và chậu cảnh, bình phong mép phải
    dv.rem(70, 560, 'a65a52', 190)
    with T(1800, 820, 1.02):
        binh_phong(0, 0, 330, 420, 1, 3, '8a4a34')


chay(__file__, ve, {'dem': dem(TRANG, den=[(1440, 466, 430, 1.1), (735, 400, 190, .55), (885, 400, 190, .55)], he=(.41, .47, .70), loa=170)})
