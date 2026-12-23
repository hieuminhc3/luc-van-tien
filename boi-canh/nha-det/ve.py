"""Nhà bà lão dệt vải: khung cửi, vách trống để treo tranh, cửa ra vào, đèn dầu.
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
    phong('dat', 'dat', '7d5f48', 'la', cots=(820, 1330), seed=27)
    # Cửa ra vào và cửa sổ bên trái
    cua(300, 270, 170, 340, 'go' if toi_ else 'mo', '8a6a4e')
    song(570, 280, 180, 150, 'doc', '8a6a4e', '55697c' if toi_ else 'e8e0c4')
    # Khung cửi
    khung_cui(1080, 662, .92)
    # Vách phải để trống treo tranh, kệ sợi ở dưới
    ke(1510, 632, 250, 170, 2, .92, '8a6a4e', 'trong')
    for i, c in enumerate(['b5482f', '7fa59b', 'e6dcc2', 'c9963f', '8f6f9c', '7d8f66']):
        x, y = 1430 + (i % 3) * 78, 546 + (i // 3) * 74
        R(x - 16, y - 32, 32, 32, c, INK, 3.5)
        for v in (-24, -16, -8):
            L([(x - 14, y + v), (x + 14, y + v + 3)], mau(c, .72, .7, .74), 2.4)
        R(x - 20, y - 36, 40, 7, '9a7450', INK, 3)
        R(x - 20, y - 4, 40, 7, '9a7450', INK, 3)
    # Bàn nhỏ và đèn
    ban(650, 654, 210, 120, .84, '8a6248')
    den_dau(650, 548, .88, toi_)
    dv.chen(590, 548, .8)
    with T(706, 548, .7):
        P('-28 0 Q-40 -34 -12 -44 L12 -44 Q40 -34 28 0', '8b6a52', INK, 4)
        P('28 -28 L54 -40 56 -32 32 -16', '8b6a52', INK, 4)
        O(0, -46, 12, 6, '6b5040', INK, 3)
    # Vải phơi, giỏ sợi, guồng quay tơ
    gio(860, 700, .9, 'e6dcc2')
    with T(200, 800, 1.25):
        O(8, 3, 110, 14, '6e5540', None)
        R(-100, -14, 200, 16, '8a6248', INK, 4)
        R(-58, -112, 12, 100, '8a6248', INK, 4)
        O(-52, -112, 68, 68, None, INK, 12)
        O(-52, -112, 68, 68, None, 'b08a62', 6)
        for i in range(6):
            a = i * pi / 6
            L([(-52 - 64 * cos(a), -112 - 64 * sin(a)), (-52 + 64 * cos(a), -112 + 64 * sin(a))], '8a6248', 4)
        O(-52, -112, 9, 9, 'c99a4e', INK, 4)
        R(70, -60, 11, 48, '8a6248', INK, 4)
        L([(-46, -178), (76, -56)], 'eadfc4', 2.6)
        P('62 -62 L108 -66 108 -54 62 -52', 'e6dcc2', INK, 3.5)
    chum_vai(1770, 800, 1.2)
    gio(1660, 760, 1.0, 'c98f6d')
    ghe_dau(470, 690, .84, '8a6248')
    if not toi_:
        nang(300, 470, 230, 690, 900)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(662, 494, 480, 1.15)], he=(.38, .46, .68))})
