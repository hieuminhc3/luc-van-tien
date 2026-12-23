"""Phòng khách tăng trong chùa: giường tre, cửa sổ, bàn thấp để kinh.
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
    phong('van', 'voi', '7d5a44', cots=(1000,), seed=24, ms='a88665')
    # Cửa sổ lớn nhìn ra cây
    R(1090, 210, 400, 250, '7d5a44', INK, 5)
    R(1106, 226, 368, 218, '5f7f9e' if toi_ else 'c3d6cc', INK, 4)
    if toi_:
        O(1390, 296, 30, 30, 'ffffff', None)
    F('1108 400 Q1180 366 1260 396 Q1350 370 1472 400 L1472 442 1108 442', '7d9276' if not toi_ else '4f6a68')
    for x, h in ((1150, 170), (1186, 200), (1216, 150)):
        L([(x, 442), (x + 5, 442 - h)], '4b5a34', 11)
        L([(x, 442), (x + 5, 442 - h)], '8ea45f', 6)
        for j in range(3):
            P(f'{x+4} {442-h+20+j*34} q'.replace(' q', '') + f' Q{x+30} {430-h+20+j*34} {x+54} {452-h+20+j*34} Q{x+26} {446-h+20+j*34} {x+4} {442-h+20+j*34}', '7c9550', '4c5c33', 2)
    L([(1290, 226), (1290, 444)], INK, 15)
    L([(1290, 226), (1290, 444)], '7d5a44', 8)
    R(1076, 456, 428, 18, '9a7450', INK, 4)
    for s, x in ((-1, 1090), (1, 1490)):
        P([(x, 214), (x + s * 62, 198), (x + s * 62, 478), (x, 456)], '8d684f', INK, 5)
        P([(x + s * 10, 232), (x + s * 52, 222), (x + s * 52, 370), (x + s * 10, 364)], 'e2d6b6' if not toi_ else '7f8f9c', INK, 3)
    # Giường tre bên trái
    giuong(540, 690, 560, 1.0, goi='b99a5e')
    tranh(720, 170, 130, 250, 'nui')
    # Tràng hạt, áo vải treo
    L([(330, 200), (470, 200)], INK, 8)
    L([(330, 200), (470, 200)], '9a7450', 4)
    for i in range(26):
        a = i / 26 * 6.283
        O(372 + 20 * cos(a), 254 + 46 * sin(a), 5, 5, '8a4a34', INK, 2)
    P('410 204 L466 204 480 330 Q440 344 400 330', 'b08a5c', INK, 4)
    for x in (424, 440, 456):
        L([(x, 214), (x + (x - 440) * .3, 330)], '7d6040', 2.6)
    # Bàn kinh dưới cửa sổ
    ban(1290, 664, 330, 120, .92, '8a6248')
    sach(1200, 546, .9)
    P('1252 540 L1332 540 1344 550 1240 550', 'eadfc4', INK, 3)
    L([(1292, 540), (1292, 550)], '9a8a6c', 2.4)
    with T(1390, 546, .72):
        P('-34 0 Q-48 -34 -14 -42 Q30 -48 38 -18 Q38 0 20 0', 'b5482f', INK, 4)
        P('-30 -14 L10 -16 10 -10 -30 -8', '4b2018')
    den_dau(1440, 546, .74, toi_)
    # Ấm nước, bồ đoàn
    chum_vai(1610, 690, 1.0)
    for x, y, k in ((1700, 830, 1.0), (180, 860, 1.05)):
        with T(x, y, k):
            O(6, 4, 104, 18, '6e5540', None)
            P('-96 -22 Q-100 6 0 10 Q100 6 96 -22', 'a88850', INK, 5)
            O(0, -22, 97, 21, 'c9ae72', INK, 5)
            O(0, -22, 62, 12, None, '9c8148', 3)
            O(0, -22, 26, 5, None, '9c8148', 3)
    if not toi_:
        nang(1130, 1440, -300, 700, 900)


chay(__file__, ve, {'dem': dem((1390, 296, 30), den=[(1450, 498, 330, .9)], he=(.40, .49, .72), loa=170, tia=[[(1130, 700), (1280, 700), (1040, 900), (820, 900)]]), 'ngay': ngay})
