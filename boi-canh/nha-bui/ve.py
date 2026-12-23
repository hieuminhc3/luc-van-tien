"""Nhà quan họ Bùi: ghế ở giữa, kệ sách và cửa bên trái, vách trắng để trống bên phải.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def ve(kieu):
    toi_ = kieu == 'dem'
    phong('van', 'voi', '7a4a38', cots=(700, 1190), seed=47, ms='a88062')
    # Cửa và kệ sách bên trái
    cua(290, 262, 164, 348, 'go' if toi_ else 'mo', '8a5540')
    ke(580, 618, 200, 350, 4, 1, '7a4a38', 'sach', 15)
    binh_hoa(580, 256, .72, '7fa59b', 'f0c069')
    # Gian giữa: cửa sổ chạm, ghế, bàn trà
    song(810, 196, 290, 190, 'thoi', '7a4a38', '55697c' if toi_ else 'f0e2bc')
    ghe_tua(945, 676, 1.12, '7a4a38', 'c98f4a', 240)
    ban(1110, 664, 130, 140, .92, '8a5540')
    with T(1096, 518, .74):
        P('-28 0 Q-42 -36 -12 -46 L12 -46 Q42 -36 28 0', 'e9e2cf', INK, 4)
        P('28 -28 L54 -42 56 -32 32 -14', 'e9e2cf', INK, 4)
        O(0, -48, 12, 6, '6b8f9a', INK, 3)
    dv.chen(1146, 518, .8)
    # Vách phải để trống, dưới là tủ thấp có đèn
    with T(1440, 622, 1):
        O(6, 2, 160, 14, '6e5540', None)
        R(-150, -96, 300, 94, '8a5540', INK, 5)
        for x in (-138, -44, 50):
            R(x, -82, 88, 64, sang('8a5540', 1.12), mau('8a5540', .45, .42, .44), 4)
            O(x + 44, -50, 7, 7, 'c99a4e', INK, 3)
        P([(-156, -112), (156, -112), (166, -96), (-166, -96)], sang('8a5540', 1.25), INK, 5)
    den_dau(1550, 514, .9, toi_)
    sach(1340, 514, .84)
    # Bình phong thấp, chậu cảnh, đèn đứng
    chau_cay(150, 830, 1.3, 'a86a4a', 14)
    with T(1780, 830, 1.2):
        O(6, 2, 74, 12, '6e5540', None)
        P('-56 0 L-62 -70 62 -70 56 0', '6b8fa0', INK, 5)
        F('14 -4 L18 -68 62 -70 56 0', mau('6b8fa0', .7, .72, .8))
        P('-68 -84 L68 -84 64 -68 -64 -68', sang('6b8fa0', 1.15), INK, 4)
        L('-50 -40 Q-24 -56 0 -40 Q24 -24 50 -40', 'dfe0d4', 5)
        for g, l, m in ((-26, 150, 'e6dcc2'), (-10, 176, 'd9cfb2'), (8, 168, 'e6dcc2'), (24, 144, 'd3c39c')):
            with T(0, -78, 1, g):
                R(-11, -l, 22, l, m, INK, 4)
                O(0, -l, 11, 5, sang(m, 1.05), INK, 3)
                R(-14, -l * .6, 28, 9, 'b5482f', INK, 3)
    # Thảm
    P('610 1040 L740 740 1180 740 1310 1040', '8f9f94', INK, 5)
    L([(640, 1026), (756, 754), (1164, 754), (1280, 1026), (640, 1026)], 'e0d3b2', 4)
    if not toi_:
        nang(290, 460, 230)


chay(__file__, ve, {'ngay': ngay, 'chieu': chieu((560, 480), .7), 'dem': dem(None, den=[(1562, 456, 460, 1.1)], he=(.40, .47, .69))})
