"""Giữa sông rộng, nước chiếm nửa dưới, bờ xa mờ, thấp thoáng một ngôi nhà lớn bên phải.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


TRANG = (1530, 150, 40)
MT = (430, 412, 58)


def nha_xa():
    """Nhà họ Võ mờ ở bờ xa."""
    n = '7f8478'
    for x, y, w, h in [(1360, 470, 120, 34), (1470, 470, 190, 48), (1650, 470, 110, 32)]:
        R(x, y - h, w, h, 'cdc9b4', n, 2.5)
        for i in range(1, 5):
            L([(x + w * i / 5, y - h), (x + w * i / 5, y)], 'a98f7a', 3)
        P([(x + 8, y - h - 24), (x + w - 8, y - h - 24), (x + w + 16, y - h + 2), (x - 16, y - h + 2)], '8d918a', n, 3)
        for i in range(1, 9):
            L([(x + 8 + (w - 16) * i / 9, y - h - 22), (x - 14 + (w + 28) * i / 9, y - h)], '777b74', 2)


def ve(kieu):
    troi(kieu, ((330, 140, .9), (1180, 110, -.7), (800, 220, .5)), TRANG if kieu == 'dem' else None, MT, sao=130)
    dinh_nui([(140, 300, 260), (520, 270, 300), (940, 320, 260), (1330, 280, 300), (1760, 250, 320)], 480, 'b0c1b8', 71)
    suong(-40, 1960, 420, 520, 'cdd6c5', 12)
    rung_xa(466, seed=2, thong=.2, k=.42, ms=('9db093', 'a5b596', '94a88c'), mt=('8fa58a',))
    nha_xa()
    suong(-40, 1960, 478, 494, 'c9d3c2', 15)
    nuoc(486, 1090, '86aaa6', 21, 190, (MT[0], 60) if kieu == 'chieu' else (TRANG[0], 60) if kieu == 'dem' else None)
    # Bãi lau xa hai bên
    for x0, x1, y in [(-30, 300, 540), (1700, 1950, 560)]:
        P(f'{x0} {y} Q{(x0+x1)/2} {y-14} {x1} {y} Q{(x0+x1)/2} {y+9} {x0} {y}', 'a9a077', '7d7a5c', 3)
        for i in range(9):
            dv.lau(x0 + 24 + (x1 - x0 - 50) * i / 8, y - 2, .3)


chay(__file__, ve, {'ngay': ngay, 'chieu': chieu(MT), 'dem': dem(TRANG, loa=300, he=(.34, .45, .72))})
