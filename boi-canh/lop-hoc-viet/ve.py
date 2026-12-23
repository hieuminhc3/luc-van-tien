"""Lớp học của thầy đồ Gia Định: mái lá, phản gỗ, bàn thấp, giá sách và hũ thuốc.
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
    phong('dat', 'tre', '7d6650', 'la', cots=(600, 1320), seed=31, mt='cdb48a')
    # Cửa chống lên nhìn ra vườn chuối
    R(700, 236, 520, 210, '7d6650', INK, 5)
    R(714, 250, 492, 182, '5f7a94' if toi_ else 'c6d9cc', INK, 4)
    F('716 390 Q800 350 900 386 Q1010 356 1204 384 L1204 430 716 430', '87a06c' if not toi_ else '4f6a68')
    if not toi_:
        for x, s in ((800, 1), (1110, -1)):
            for g, l in ((-62, 120), (-30, 140), (4, 132), (36, 128), (66, 104)):
                a = g * pi / 180
                u, v = x + l * sin(a), 426 - l * cos(a) * 1.05
                P(f'{x} 428 Q{(x+u)/2-20} {(428+v)/2-14} {u} {v} Q{(x+u)/2+20} {(428+v)/2+12} {x} 428', '8fae5c', '55703a', 3)
                L([(x, 426), (u, v)], '6b8a48', 2.4)
    for x in (836, 960, 1084):
        L([(x, 250), (x, 432)], INK, 12)
        L([(x, 250), (x, 432)], '9c8148', 6)
    P('690 236 L1230 236 1270 190 650 190', 'b79d68', INK, 5)
    for i in range(1, 16):
        L([(690 + i * 33.7, 234), (650 + i * 38.7, 192)], '8d7648', 2.6)
    # Giá sách và hũ thuốc bên phải
    ke(1500, 622, 290, 340, 4, 1, '8a6a4e', 'tap', 9)
    # Phản gỗ thầy ngồi
    phan(960, 676, 520, 1.0)
    ban(960, 602, 230, 60, .9, '96613f')
    P('900 538 L980 538 992 548 888 548', 'eadfc4', INK, 3)
    with T(1030, 546, .7):
        R(-24, -10, 48, 10, '3c3a38', INK, 3)
        P('30 0 L26 -40 58 -40 54 0', '7fa59b', INK, 4)
        for a, b in ((34, 24), (42, 42), (50, 60)):
            L([(a, -40), (b, -86)], '9a7450', 4)
    if toi_:
        den_dau(1180, 578, .9)
    else:
        with T(1170, 578, .8):
            P('-28 0 Q-40 -34 -12 -44 L12 -44 Q40 -34 28 0', 'd9cfb7', INK, 4)
            P('28 -28 L54 -40 56 -32 32 -16', 'd9cfb7', INK, 4)
            O(0, -46, 12, 6, 'b9ae96', INK, 3)
    # Vách trái: nón lá, bó thuốc
    with T(430, 260):
        P('-74 30 L0 -48 74 30 Q0 54 -74 30', 'd9c48c', INK, 5)
        for a in (-44, -15, 15, 44):
            L([(0, -46), (a, 40)], 'a08a5c', 2.6)
    for i, x in enumerate((290, 340, 520, 565)):
        L([(x, 150), (x, 178)], '6b5535', 3)
        for a in (-15, 0, 15):
            with T(x, 178, .9, a):
                P('-5 0 Q-16 50 0 92 Q14 50 5 0', ['8fa35c', 'a89a55'][i % 2], '5b5a38', 2.6)
        R(x - 10, 176, 20, 9, 'b5482f', INK, 3)
    # Bàn thấp của học trò và chiếu
    for x, y, k in ((390, 690, .86), (170, 800, 1.1), (1760, 800, 1.1)):
        P([(x - 160 * k, y - 8), (x + 160 * k, y - 8), (x + 190 * k, y + 34 * k), (x - 190 * k, y + 34 * k)], 'd1b878', INK, 4)
        for j in range(-4, 5):
            L([(x + j * 34 * k, y - 6), (x + j * 40 * k, y + 32 * k)], 'a88f54', 2.4)
        ban(x, y + 6, 220, 62, k, '9a7450')
        P(f'{x-54*k} {y-66*k} L{x+22*k} {y-66*k} {x+32*k} {y-56*k} {x-66*k} {y-56*k}', 'eadfc4', INK, 3)
        sach(x + 74 * k, y - 60 * k, .72 * k, ('8fa3a0', 'd9cfb2'))
    if not toi_:
        nang(740, 1180, 180, 740, 930)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(1192, 522, 480, 1.15)], he=(.38, .46, .68))})
