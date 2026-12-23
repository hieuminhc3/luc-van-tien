"""Quán trọ: quầy rượu bên trái, bàn gỗ ở giữa, cửa bên phải, đèn lồng.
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
    phong('van', 'go', '7d4a34', cots=(700, 1250), seed=12, mt='c9b893', ms='a98260')
    ke(450, 610, 430, 330, 4, 1, GO, 'hu', 6)
    # Cửa sổ và cầu thang lên gác
    song(800, 240, 340, 190, 'o', '7d4a34', '4f6078' if toi_ else 'e8e0c4')
    with ben(False):
        cua(50, 250, 140, 360, 'mo', '7d4a34')
    for i in range(7):
        x, y = 1300 + i * 52, 598 - i * 62
        R(x, y - 62, 400 - i * 52 - 25, 64, mau('9a7450', *[1 - i * .02] * 3), INK, 4)
        P([(x - 8, y - 70), (1676, y - 70), (1676, y - 58), (x - 8, y - 58)], 'c09468', INK, 4)
    for o, d, x in ((150, 15, 1576), (96, 7, 1624)):
        L([(1290, 598 - o), (x, 598 - o - (x - 1290) * 1.137)], INK, d + 7)
        L([(1290, 598 - o), (x, 598 - o - (x - 1290) * 1.137)], '7d4a34', d)
    R(1276, 420, 26, 190, '7d4a34', INK, 5)
    O(1289, 414, 18, 16, '9e6a48', INK, 4)
    # Bàn giữa và ghế dài
    ban(960, 690, 400, 150, .92, '9a6a48')
    ghe_dai(960, 760, 340, .92, '9a6a48')
    dv.binh_ruou(900, 540, .62)
    for x in (962, 1010):
        dv.chen(x, 540, .8)
    dv.bat_dia(1086, 542, .7, mon='c98a4a')
    if toi_:
        den_dau(810, 540, .72)
    # Quầy
    quay(300, 740, 480, 190, 1, '8a5a3c')
    for x, k in ((130, .8), (210, .9), (290, .8)):
        dv.binh_ruou(x, 540, k, '8b6a52')
    sach(410, 540, .8)
    with T(470, 540, .8):
        R(-40, -44, 80, 44, '8a5a3c', INK, 4)
        for i in range(5):
            L([(-30 + i * 15, -40), (-30 + i * 15, -4)], '4b3726', 2)
            for v in (-32, -18, -11):
                O(-30 + i * 15, v, 6, 3.6, '3c2f27', None)
    for x in (560, 1176):
        dv.den_long(x, 250, .66, True, 210)
    chum_vai(90, 850, 1.35)
    chum_vai(1800, 800, 1.25, '93745a')
    gio(1660, 740, .95, 'd9753f')
    if not toi_:
        nang(820, 1120, 230, 790, 960)


chay(__file__, ve, {'ngay': ngay, 'dem': dem(None, den=[(560, 250, 360, .9), (1176, 250, 360, .9), (822, 492, 260, .8)], he=(.42, .47, .68))})
