"""Bên trong nhà: phòng một điểm tụ và đồ đạc. Gọi phong() trước, rồi kê đồ từ xa tới gần.

Tường sau: x 230-1690, y 90-610. Tường bên hội tụ về (960, 435). Đồ kê sát tường sau dùng k khoảng .75.
Mọi món đồ lấy (x, y) là giữa chân đồ, trừ khi ghi khác.
"""
from math import sin, cos, pi
from random import Random
from net import INK
import do_vat as dv
from do_vat import P, L, F, O, R, T, mau, bong, sang
from nha_cua import GO, GO_DO, GO_CU, VOI, DAT, vach, song, cua
from dung_canh import bong_phang

TX0, TX1, TY0, TY1 = 230, 1690, 90, 610
MAU_TUONG = {'voi': VOI, 'dat': DAT, 'go': GO, 'tre': 'b9a468'}


def ben(trai=True):
    """Mặt phẳng tường bên: trục ngang 0 (góc trong) tới 230 (mép khung), trục dọc như tường sau."""
    s = -1 if trai else 1
    return dv.B(lambda u, y: (960 + s * (730 + u), 435 + (y - 435) * (730 + u) / 730))


def phong(san='van', tuong='voi', m=GO_DO, noc='go', cots=(), seed=3, ms=None, cu=0, chan=True, mt=None):
    """San: van, gach, dat. tuong: voi, dat, go, tre. noc: go (ván, xà), la (mái lá, rui tre). mt: màu tường riêng."""
    rng = Random(seed)
    # Trần
    if noc == 'la':
        R(-10, -10, 1940, 110, '8f7a50', None)
        for i in range(70):
            x = 960 + (i - 35) * 34
            L([(x, 92), (960 + (x - 960) * 1.3, -12)], rng.choice(['7a6640', 'a08a5c', '6d5a38']), 3)
        for i in range(-6, 7):
            q = [(960 + i * 120, 92), (960 + i * 120 * 1.3, -12)]
            L(q, INK, 15)
            L(q, '9c8148', 9)
        L([(130, 40), (1790, 40)], INK, 20)
        L([(130, 40), (1790, 40)], '7d6650', 13)
    else:
        R(-10, -10, 1940, 110, mau(m, .5, .5, .55), None)
        for i in range(-16, 17):
            L([(960 + i * 46, 92), (960 + i * 46 * 1.3, -12)], mau(m, .36, .36, .4), 3)
        for y, d in ((14, 26), (62, 17)):
            k = (435 - y) / 345
            R(960 - 730 * k, y, 1460 * k, d, mau(m, .8, .78, .8), INK, 4)
            L([(960 - 730 * k, y + 5), (960 + 730 * k, y + 5)], sang(m, 1.05), 2.4)
    # Sàn
    if san == 'van':
        dv.san_van(TY1, ms or 'b08a64', seed=seed)
    elif san == 'gach':
        dv.san_gach(TY1, ms or 'c9b291', buoc=.5)
    else:
        R(-10, TY1, 1940, 500, ms or 'b99b74', None)
        for _ in range(110):
            t = rng.random() ** .6
            x, y = rng.uniform(0, 1920), TY1 + 10 + 455 * t
            if t < .5 or rng.random() < .6:
                O(x, y, rng.uniform(3, 14) * (.5 + t), rng.uniform(1.5, 3.5) * (.5 + t), mau(ms or 'b99b74', *rng.choice([(.86, .84, .82), (1.07, 1.07, 1.05)])), None)
            else:
                L([(x, y), (x + 16, y - 5), (x + 34, y + 3), (x + 50, y)], mau(ms or 'b99b74', .78, .74, .72), 2.4)
    # Tường
    c = mt or MAU_TUONG[tuong]
    for tr in (True, False):
        with ben(tr):
            vach(0, TY0, 236, TY1 - TY0, tuong, seed + 1 + tr, cu)
            if mt:
                R(0, TY0, 236, TY1 - TY0, mt, INK, 4)
    vach(TX0, TY0, TX1 - TX0, TY1 - TY0, tuong, seed, cu)
    if mt:
        R(TX0, TY0, TX1 - TX0, TY1 - TY0, mt, INK, 4)
    bong_phang([[(-10, -24), (230, 90), (230, 610), (-10, 667)]], he=(.90, .88, .91))
    bong_phang([[(1930, -24), (1690, 90), (1690, 610), (1930, 667)]], he=(.78, .76, .82))
    bong_phang([[(230, 90), (1690, 90), (1690, 134), (230, 134)]], he=(.80, .78, .84))
    bong_phang([[(-10, 667), (230, 610), (1690, 610), (1930, 667), (1930, 690), (1684, 628), (236, 628), (-10, 692)]])
    # Chân tường
    if chan:
        h = 24 if tuong != 'dat' else 16
        mm = mau(m, .86, .84, .86) if tuong != 'dat' else mau(c, .74, .72, .72)
        for tr in (True, False):
            with ben(tr):
                R(0, TY1 - h, 236, h, mau(mm, .84, .82, .86), INK, 4)
        R(TX0, TY1 - h, TX1 - TX0, h, mm, INK, 4)
    # Xà và cột
    R(TX0 - 4, TY0 - 4, TX1 - TX0 + 8, 26, mau(m, .86, .84, .86), INK, 5)
    L([(TX0, TY0 + 3), (TX1, TY0 + 3)], sang(m, 1.2), 3)
    for x in (TX0, *cots, TX1):
        R(x - 15, TY0 - 2, 30, TY1 - TY0 + 6, m, INK, 5)
        R(x + 2, TY0, 12, TY1 - TY0 + 2, bong(m), None)
        R(x - 11, TY0, 4, TY1 - TY0 + 2, sang(m, 1.25), None)
        P([(x - 23, TY1 + 10), (x - 18, TY1 - 14), (x + 18, TY1 - 14), (x + 23, TY1 + 10)], '94897a', INK, 4)


def nang(x0, x1, lech=170, y0=700, y1=900):
    """Vệt nắng từ cửa hắt xuống sàn."""
    d = (x1 - x0) / 3
    bong_phang([[(x0 + i * d + 6, y0), (x0 + (i + 1) * d - 6, y0), (x0 - d * .2 + (i + 1) * d * 1.14 - 8 + lech, y1), (x0 - d * .2 + i * d * 1.14 + 8 + lech, y1)] for i in range(3)], he=(1.12, 1.11, 1.04))


def _bong_do(w, k=1): O(8, 2, w, max(7, w * .09), '6e5540', None)


# ---------------------------------------------------------------- bàn ghế
def ban(x, y, w=300, h=150, k=1, m=GO, kieu='thang'):
    """Bàn nhìn thẳng. Mặt bàn ở y - h*k. kieu: thang, an (án thư đầu cong, có diềm)."""
    with T(x, y, k):
        _bong_do(w * .56)
        a = w / 2
        for s in (-1, 1):
            R(s * (a - 34) - 8, -h + 20, 16, h - 30, mau(m, .62, .6, .66), INK, 4)
            R(s * (a - 14) - 10, -h + 20, 20, h - 18, m, INK, 4)
            R(s * (a - 14) + 1, -h + 22, 8, h - 21, bong(m), None)
        L([(-a + 20, -36), (a - 20, -36)], INK, 13)
        L([(-a + 20, -36), (a - 20, -36)], mau(m, .8, .78, .8), 7)
        P([(-a + 10, -h - 16), (a - 10, -h - 16), (a + 6, -h + 4), (-a - 6, -h + 4)], sang(m, 1.22), INK, 5)
        R(-a - 6, -h + 4, w + 12, 16, m, INK, 4)
        if kieu == 'an':
            P(f'{-a+14} {-h+20} L{a-14} {-h+20} {a-14} {-h+34} Q{a*.5} {-h+36} {a*.3} {-h+50} Q0 {-h+34} {-a*.3} {-h+50} Q{-a*.5} {-h+36} {-a+14} {-h+34}', mau(m, .86, .84, .86), INK, 4)
            for s in (-1, 1):
                P(f'{s*(a-10)} {-h-16} Q{s*(a+10)} {-h-18} {s*(a+18)} {-h-34} Q{s*(a+30)} {-h-10} {s*(a+6)} {-h+4}', m, INK, 4)
        L([(-a + 40, -h - 8), (a * .3, -h - 8)], m, 2.6)


def ghe_dau(x, y, k=1, m=GO):
    with T(x, y, k):
        _bong_do(48)
        for s in (-1, 1):
            P([(s * 30 - 6, -70), (s * 30 + 6, -70), (s * 38 + 6, 0), (s * 38 - 6, 0)], m, INK, 4)
        L([(-34, -26), (34, -26)], INK, 11)
        L([(-34, -26), (34, -26)], mau(m, .8, .78, .8), 5)
        P([(-38, -86), (38, -86), (46, -74), (-46, -74)], sang(m, 1.22), INK, 4)
        R(-46, -74, 92, 11, m, INK, 4)


def ghe_dai(x, y, w=260, k=1, m=GO):
    with T(x, y, k):
        _bong_do(w * .54)
        for s in (-1, 1):
            P([(s * (w / 2 - 36) - 7, -66), (s * (w / 2 - 36) + 7, -66), (s * (w / 2 - 26) + 7, 0), (s * (w / 2 - 26) - 7, 0)], m, INK, 4)
        P([(-w / 2 + 6, -80), (w / 2 - 6, -80), (w / 2 + 4, -68), (-w / 2 - 4, -68)], sang(m, 1.22), INK, 4)
        R(-w / 2 - 4, -68, w + 8, 12, m, INK, 4)


def ghe_tua(x, y, k=1, m=GO_DO, nem=None, cao=220):
    """Ghế tựa có tay, nhìn thẳng."""
    with T(x, y, k):
        _bong_do(82)
        for s in (-1, 1):
            R(s * 54 - 6, -92, 12, 82, mau(m, .6, .58, .64), INK, 4)
            L([(s * 56, -96), (s * 52, -cao)], INK, 17)
            L([(s * 56, -96), (s * 52, -cao)], m, 10)
        P(f'-66 {-cao-4} Q-40 {-cao-24} 0 {-cao-20} Q40 {-cao-24} 66 {-cao-4} L60 {-cao+14} Q0 {-cao} -60 {-cao+14}', m, INK, 5)
        R(-22, -cao + 6, 44, cao - 104, sang(m, 1.12), INK, 4)
        O(0, -cao + 44, 13, 13, mau(m, .7, .66, .7), INK, 3)
        for t in (-34, 34):
            L([(t, -cao + 10), (t, -98)], mau(m, .66, .62, .68), 4)
        P([(-58, -112), (58, -112), (70, -90), (-70, -90)], nem or sang(m, 1.2), INK, 4)
        R(-70, -90, 140, 16, m, INK, 4)
        P('-60 -74 L60 -74 60 -66 Q30 -64 20 -56 Q0 -66 -20 -56 Q-30 -64 -60 -66', mau(m, .84, .8, .84), INK, 3.5)
        for s in (-1, 1):
            R(s * 62 - 8, -76, 16, 76, m, INK, 4)
            R(s * 62 + 1, -74, 6, 73, bong(m), None)
            L([(s * 56, -150), (s * 76, -144), (s * 74, -92)], INK, 16)
            L([(s * 56, -150), (s * 76, -144), (s * 74, -92)], m, 9)
        L([(-54, -20), (54, -20)], INK, 11)
        L([(-54, -20), (54, -20)], m, 5)


def giuong(x, y, w=420, k=1, m='b9a468', man=None, chieu_='d9c48c', goi='c98f6d', tre=True):
    """Giường tre hoặc sập gỗ. man: màu màn buông."""
    with T(x, y, k):
        a = w / 2
        _bong_do(a * 1.04)
        if man:
            R(-a, -400, w, 320, mau(man, .82, .8, .84), INK, 4)
            for i in range(1, 12):
                L([(-a + w * i / 12, -396), (-a + w * i / 12, -90)], mau(man, .7, .68, .74), 2.6)
        for s in (-1, 1):
            R(s * (a - 16) - 9, -84, 18, 84, m, INK, 4)
            L([(s * (a - 16) - 9, -40), (s * (a - 16) + 9, -40)], INK, 3)
        P([(-a + 14, -112), (a - 14, -112), (a, -84), (-a, -84)], chieu_, INK, 5)
        for i in range(1, 16):
            L([(-a + 14 + (w - 28) * i / 16, -110), (-a + w * i / 16, -86)], mau(chieu_, .84, .82, .78), 2.4)
        R(-a - 4, -84, w + 8, 20, m, INK, 4)
        if tre:
            for i in range(1, 9):
                L([(-a + w * i / 9, -82), (-a + w * i / 9, -66)], mau(m, .62, .58, .56), 3)
        P(f'{-a+30} -106 Q{-a+22} -136 {-a+48} -138 L{-a+112} -138 Q{-a+134} -134 {-a+126} -106', goi, INK, 4)
        L(f'{-a+44} -124 Q{-a+76} -130 {-a+108} -124', mau(goi, .7, .66, .7), 3)
        P(f'{a-150} -104 L{a-138} -132 Q{a-90} -142 {a-36} -132 L{a-22} -104', '7f94a0', INK, 4)
        L(f'{a-140} -118 L{a-30} -118', '5b6d7c', 3)
        if man:
            for s in (-1, 1):
                L([(s * (a - 6), -84), (s * (a - 6), -404)], INK, 15)
                L([(s * (a - 6), -84), (s * (a - 6), -404)], m, 9)
                P(f'{s*a} -396 L{s*(a-90)} -396 Q{s*(a-60)} -300 {s*(a-18)} -240 Q{s*(a-30)} -160 {s*(a-34)} -92 L{s*a} -92', man, INK, 4)
                L(f'{s*(a-50)} -390 Q{s*(a-34)} -300 {s*(a-12)} -246', mau(man, .74, .72, .78), 3)
                O(s * (a - 10), -240, 13, 8, 'c99a4e', INK, 3)
            R(-a - 12, -416, w + 24, 24, m, INK, 4)


def phan(x, y, w=460, k=1, m='8b6747'):
    """Phản gỗ dày, chân quỳ."""
    with T(x, y, k):
        a = w / 2
        _bong_do(a * 1.04)
        for s in (-1, 1):
            P(f'{s*(a-10)} -52 L{s*(a-66)} -52 Q{s*(a-44)} -30 {s*(a-40)} 0 L{s*(a-6)} 0 Q{s*(a+2)} -30 {s*(a-10)} -52', m, INK, 4)
        P([(-a + 16, -98), (a - 16, -98), (a, -74), (-a, -74)], sang(m, 1.24), INK, 5)
        for t in (-.33, .33):
            L([(t * (w - 32), -97), (t * w, -75)], mau(m, .7, .66, .66), 3)
        R(-a, -74, w, 24, m, INK, 5)
        L([(-a + 20, -64), (a * .4, -64)], mau(m, .74, .7, .7), 2.6)


# ---------------------------------------------------------------- tủ, kệ, quầy
def sach(x, y, k=1, ms=('8fa3a0', 'd9cfb2', 'b5785a'), w=62):
    """Chồng sách nằm. y: đáy."""
    with T(x, y, k):
        for i, c in enumerate(ms):
            d = [0, 5, -4, 3, -2][i % 5]
            R(-w / 2 + d, -13 * (i + 1), w, 13, c, INK, 3.5)
            R(w / 2 + d - 8, -13 * (i + 1) + 3, 7, 7, 'eee6d0', None)


def hu(x, y, k=1, m='8b6a52', nap='b5482f'):
    """Hũ nhỏ bịt vải."""
    with T(x, y, k):
        P('-16 0 Q-34 -22 -26 -46 L-16 -54 16 -54 26 -46 Q34 -22 16 0', m, INK, 4)
        F('4 -2 Q24 -24 14 -52 L16 -54 26 -46 Q34 -22 16 0', mau(m, .7, .68, .74))
        P('-20 -52 Q0 -72 20 -52 L24 -44 -24 -44', nap, INK, 3.5)


def ke(x, y, w=240, h=320, n=4, k=1, m=GO, do='sach', seed=2):
    """Kệ hở nhiều tầng. do: sach, hu, tap (lẫn lộn), trong."""
    rng = Random(seed)
    with T(x, y, k):
        a = w / 2
        _bong_do(a * 1.05)
        R(-a, -h, w, h - 8, mau(m, .46, .44, .5), INK, 5)
        for j in range(n):
            yy = -h + (h - 14) * (j + 1) / n
            u = -a + 22
            while u < a - 40 and do != 'trong':
                loai = do if do != 'tap' else rng.choice(['sach', 'hu', 'cuon'])
                if loai == 'sach' and rng.random() < .5:
                    for _ in range(rng.randint(3, 5)):
                        if u > a - 24:
                            break
                        hh = rng.uniform(38, 52)
                        c = rng.choice(['8fa3a0', 'd9cfb2', 'b5785a', '6f7f8c', 'c9b27a'])
                        R(u, yy - hh, 12, hh, c, INK, 3)
                        L([(u + 3, yy - hh * .7), (u + 9, yy - hh * .7)], 'eee6d0', 3)
                        u += 13
                elif loai == 'sach':
                    if u < a - 64:
                        sach(u + 28, yy, .84, tuple(rng.choice(['8fa3a0', 'd9cfb2', 'b5785a', '6f7f8c']) for _ in range(rng.randint(2, 4))))
                    u += 62
                elif loai == 'hu':
                    hu(u + 16, yy, .8, rng.choice(['8b6a52', '7fa59b', 'd9cfb7', 'a86a4a']), rng.choice(['b5482f', '7d6438', '6f7f8c']))
                    u += 58
                else:
                    for i in range(3):
                        O(u + 12 + i * 15, yy - 9, 8, 8, 'e6dcc2', INK, 3)
                        O(u + 12 + i * 15, yy - 9, 2.5, 2.5, '7a583e', None)
                    O(u + 20, yy - 23, 8, 8, 'e6dcc2', INK, 3)
                    u += 58
                u += rng.uniform(4, 16)
            R(-a, yy, w, 12, m, INK, 4)
        for s in (-1, 1):
            R(s * (a - 5) - 8, -h - 6, 16, h + 6, m, INK, 4)
        R(-a - 14, -h - 14, w + 28, 16, sang(m, 1.1), INK, 4)


def tu_thuoc(x, y, w=620, h=380, c=9, r=6, k=1, m=GO):
    """Tủ thuốc bắc nhiều ngăn kéo; trên nóc bày hũ."""
    with T(x, y, k):
        a = w / 2
        _bong_do(a * 1.02)
        R(-a, -h, w, h, m, INK, 5)
        cw, rh = (w - 28) / c, (h - 44) / r
        for i in range(c):
            for j in range(r):
                u, v = -a + 14 + i * cw, -h + 16 + j * rh
                R(u + 3, v + 3, cw - 6, rh - 6, sang(m, 1.14 if (i * 7 + j * 3) % 5 else 1.24), mau(m, .45, .42, .44), 3.5)
                R(u + cw * .28, v + rh * .16, cw * .44, rh * .28, 'e6dcc2', mau(m, .5, .46, .46), 2.4)
                O(u + cw * .5, v + rh * .68, 5, 5, 'c99a4e', INK, 2.4)
        R(-a - 12, -h - 14, w + 24, 18, sang(m, 1.12), INK, 5)
        R(-a - 6, -16, w + 12, 18, mau(m, .8, .78, .8), INK, 4)


def quay(x, y, w=430, h=170, k=1, m=GO):
    """Quầy gỗ có ô chạm."""
    with T(x, y, k):
        a = w / 2
        _bong_do(a * 1.05)
        R(-a, -h, w, h, m, INK, 5)
        n = max(2, round(w / 130))
        for i in range(n):
            u, ww = -a + 14 + (w - 28) * i / n, (w - 28) / n
            R(u + 6, -h + 40, ww - 12, h - 62, mau(m, .84, .82, .84), mau(m, .45, .42, .44), 4)
            R(u + 18, -h + 52, ww - 36, h - 86, m, mau(m, .55, .5, .5), 3)
        P([(-a - 4, -h - 18), (a + 4, -h - 18), (a + 16, -h + 2), (-a - 16, -h + 2)], sang(m, 1.24), INK, 5)
        R(-a - 16, -h + 2, w + 32, 16, m, INK, 4)
        R(-a - 6, -14, w + 12, 16, mau(m, .72, .7, .74), INK, 4)


# ---------------------------------------------------------------- thờ cúng, đèn, tranh
def ngon_lua(x, y, k=1):
    with T(x, y, k):
        P('0 0 Q-13 -14 0 -40 Q13 -14 0 0', 'ffd36e', 'e07a2e', 2.5)
        F('0 -3 Q-5 -14 0 -27 Q5 -14 0 -3', 'fff4c8')


def den_dau(x, y, k=1, thap=True, cao=0):
    """Đèn dầu đĩa trên chân. cao: chân cao thêm (đèn đứng sàn). Tâm lửa ở y-(74+cao)*k."""
    with T(x, y, k):
        P('-26 0 Q-24 -12 -7 -14 L7 -14 Q24 -12 26 0', '9b7a4e', INK, 4)
        R(-5, -42 - cao, 10, 30 + cao, '9b7a4e', INK, 3.5)
        O(0, -26 - cao / 2, 10, 6, 'b8935c', INK, 3)
        P(f'-28 {-56-cao} L28 {-56-cao} Q22 {-38-cao} 0 {-38-cao} Q-22 {-38-cao} -28 {-56-cao}', 'b8935c', INK, 4)
        L(f'8 {-56-cao} L15 {-64-cao}', 'eee6d0', 4)
        if thap:
            ngon_lua(14, -61 - cao, .9)


def bat_huong(x, y, k=1, khoi=True, m='7fa59b'):
    with T(x, y, k):
        P('-30 -44 Q-36 -8 -16 -4 L-20 0 20 0 16 -4 Q36 -8 30 -44', m, INK, 4)
        F('6 -42 Q16 -12 4 -4 L16 -4 Q36 -8 30 -44', mau(m, .7, .72, .78))
        R(-34, -52, 68, 10, sang(m, 1.12), INK, 3.5)
        for a in (-9, 0, 9):
            L([(a, -52), (a * 1.7, -102)], '9e3021', 3)
            O(a * 1.7, -103, 2.6, 2.6, 'f0a35a', None)
        if khoi:
            for d, h in ((-10, 70), (8, 100)):
                L(f'{d} -108 Q{d-20} {-124-h*.2} {d} {-132-h*.4} Q{d+20} {-146-h*.6} {d+3} {-160-h}', 'e6e6da', 3.6)


def mam_qua(x, y, k=1):
    with T(x, y, k):
        for u, v, c in [(-20, -34, 'd9753f'), (0, -36, 'e0b24e'), (20, -34, 'b5482f'), (-10, -52, 'e0b24e'), (11, -53, 'd9753f'), (0, -68, 'b5482f')]:
            O(u, v, 13, 12, c, INK, 3)
        P('-40 -26 L40 -26 Q34 -12 10 -10 L14 0 -14 0 -10 -10 Q-34 -12 -40 -26', 'd9cfb7', INK, 4)


def ban_tho(x, y, w=340, h=170, k=1, m=GO_DO, nen=True, khoi=True, vai=None, qua=True):
    """Bàn thờ: án, bát hương, nến, mâm quả. vai: màu khăn phủ."""
    ban(x, y, w, h, k, m, 'an')
    with T(x, y - h * k - 8 * k, k):
        if vai:
            P([(-w * .3, 0), (w * .3, 0), (w * .3, h * .55), (0, h * .7), (-w * .3, h * .55)], vai, INK, 4)
            P([(-w * .3, h * .46), (0, h * .6), (w * .3, h * .46), (w * .3, h * .55), (0, h * .7), (-w * .3, h * .55)], 'c99a4e', INK, 3)
    bat_huong(x, y - (h + 8) * k, k, khoi)
    for s in (-1, 1):
        if nen:
            dv.nen_do(x + s * w * .36 * k, y - (h + 8) * k, .62 * k)
    if qua:
        mam_qua(x - w * .2 * k, y - (h + 6) * k, .72 * k)
        hu(x + w * .2 * k, y - (h + 6) * k, .8 * k, '7fa59b')


def tranh(x, y, w=120, h=240, loai='nui', nen='e6dcc2', bo='8a6a4e'):
    """Tranh cuộn treo vách. (x, y): giữa mép trên. loai: nui, truc, hoa, trong."""
    L([(x - w * .3, y + 4), (x, y - 22), (x + w * .3, y + 4)], '5a4535', 3)
    R(x - w / 2, y, w, h, bo, INK, 4)
    R(x - w / 2 + 8, y + h * .1, w - 16, h * .8, nen, mau(bo, .7, .66, .66), 3)
    for yy in (y - 5, y + h - 5):
        R(x - w / 2 - 10, yy, w + 20, 11, '6b4a34', INK, 4)
    a, b, ww, hh = x - w / 2 + 12, y + h * .13, w - 24, h * .74
    if loai == 'nui':
        P(f'{a} {b+hh*.7} Q{a+ww*.2} {b+hh*.35} {a+ww*.36} {b+hh*.2} Q{a+ww*.5} {b+hh*.4} {a+ww*.6} {b+hh*.62} Q{a+ww*.74} {b+hh*.42} {a+ww*.84} {b+hh*.4} L{a+ww} {b+hh*.7}', 'a9b5a4', '6f7d70', 3)
        F(f'{a} {b+hh*.66} Q{a+ww*.5} {b+hh*.56} {a+ww} {b+hh*.66} L{a+ww} {b+hh*.78} {a} {b+hh*.78}', mau(nen, .97, .97, .97))
        L(f'{a+ww*.1} {b+hh*.88} Q{a+ww*.4} {b+hh*.84} {a+ww*.8} {b+hh*.9}', '8a9a92', 3)
        O(a + ww * .78, b + hh * .16, ww * .09, ww * .09, 'c9694a', None)
    elif loai == 'truc':
        for t, l in ((.3, .1), (.5, 0), (.68, .2)):
            L([(a + ww * t, b + hh), (a + ww * (t + .05), b + hh * l)], '6f7d5c', 5)
            for v in (.3, .5, .72):
                u = a + ww * t + 2
                P(f'{u} {b+hh*v} Q{u+ww*.16} {b+hh*v-6} {u+ww*.3} {b+hh*v+10} Q{u+ww*.12} {b+hh*v+8} {u} {b+hh*v}', '7d8f66', None)
    elif loai == 'hoa':
        L(f'{a+ww*.2} {b+hh} Q{a+ww*.3} {b+hh*.5} {a+ww*.7} {b+hh*.2}', '6b5545', 5)
        L(f'{a+ww*.36} {b+hh*.56} Q{a+ww*.2} {b+hh*.4} {a+ww*.24} {b+hh*.24}', '6b5545', 4)
        for u, v in [(.7, .2), (.58, .34), (.44, .46), (.24, .24), (.27, .4), (.66, .1)]:
            O(a + ww * u, b + hh * v, ww * .08, ww * .08, 'd9705c', 'a64943', 2)


def binh_hoa(x, y, k=1, m='7fa59b', c='e7786a'):
    with T(x, y, k):
        for g, l in ((-28, 110), (-8, 140), (14, 122), (34, 92)):
            r = g * pi / 180
            u, v = l * sin(r), -72 - l * cos(r)
            L([(0, -70), (u * .5 + 4, (-72 + v) * .5 - 10), (u, v)], '5f7340', 4)
            P(f'{u*.5} {(v-72)*.5} Q{u*.5+22} {(v-72)*.5-16} {u*.5+36} {(v-72)*.5+2} Q{u*.5+16} {(v-72)*.5+8} {u*.5} {(v-72)*.5}', '7d8f55', '4f5f38', 2.5)
            for i in range(5):
                O(u + 9 * cos(i * 1.257), v + 9 * sin(i * 1.257), 8, 8, c, mau(c, .68, .6, .6), 2.2)
            O(u, v, 5, 5, 'f0c069', None)
        P('-14 -76 L14 -76 12 -58 Q36 -44 32 -18 Q26 0 0 0 Q-26 0 -32 -18 Q-36 -44 -12 -58', m, INK, 4)
        F('6 -74 L14 -76 12 -58 Q36 -44 32 -18 Q26 0 4 -1 Q22 -26 6 -56', mau(m, .7, .72, .78))
        L('-26 -28 Q0 -20 26 -28', mau(m, .62, .66, .7), 3)


# ---------------------------------------------------------------- cửa sổ, rèm, vật treo
def cua_so_tron(cx, cy, r, trong=None, m=GO_DO):
    """Cửa sổ tròn. trong: hàm vẽ cảnh ngoài trời (nên giữ trong ô vuông quanh tâm, viền dày che mép)."""
    import do_vat
    from PIL import Image, ImageDraw
    b = do_vat._G.b
    cu = b.img.copy()
    trong()
    mn = Image.new('L', b.img.size)
    (x0, y0), (x1, y1) = b.map(cx - r, cy - r), b.map(cx + r, cy + r)
    ImageDraw.Draw(mn).ellipse((x0, y0, x1, y1), fill=255)
    b.img.paste(Image.composite(b.img, cu, mn))
    b.draw = ImageDraw.Draw(b.img)
    O(cx, cy, r + 9, r + 9, None, INK, 28)
    O(cx, cy, r + 9, r + 9, None, m, 20)
    O(cx, cy, r + 13, r + 13, None, sang(m, 1.22), 3)


def rem_cua(x, y, w, h, m='9e3021', vien='d9a54a', mo=True):
    """Cửa có rèm hai cánh vén. (x, y): góc trên trái."""
    R(x - 12, y - 12, w + 24, h + 12, GO_DO, INK, 5)
    R(x, y, w, h, '3f322a', INK, 4)
    F([(x + 2, y + h - 2), (x + w * .2, y + h * .84), (x + w * .8, y + h * .84), (x + w - 2, y + h - 2)], '6d5846')
    for s, u in ((1, x), (-1, x + w)):
        a, b = w * .5, w * .16
        if mo:
            P(f'{u} {y} L{u+s*a} {y} Q{u+s*a*.8} {y+h*.34} {u+s*b} {y+h*.56} Q{u+s*b*1.9} {y+h*.8} {u+s*b*1.8} {y+h-2} L{u} {y+h-2}', m, INK, 4)
            F(f'{u+s*a*.7} {y+3} L{u+s*a} {y+3} Q{u+s*a*.8} {y+h*.34} {u+s*b} {y+h*.56} Q{u+s*a*.6} {y+h*.3} {u+s*a*.7} {y+3}', bong(m))
            for f in (.25, .5):
                L(f'{u+s*a*f} {y+4} Q{u+s*a*f*.8} {y+h*.34} {u+s*b*.7} {y+h*.55}', mau(m, .62, .58, .66), 3)
                L(f'{u+s*b*.6} {y+h*.6} Q{u+s*b*(f*2+.2)} {y+h*.8} {u+s*b*(f*2+.3)} {y+h-6}', mau(m, .62, .58, .66), 3)
            O(u + s * b * .7, y + h * .56, b * .7, 8, vien, INK, 3.5)
        else:
            P(f'{u} {y} L{u+s*a} {y} {u+s*a} {y+h-4} {u} {y+h-4}', m, INK, 4)
            for f in (.25, .5, .75):
                L([(u + s * a * f, y + 6), (u + s * a * f, y + h - 8)], mau(m, .62, .58, .66), 3)
    P(f'{x-4} {y-2} L{x+w+4} {y-2} {x+w+4} {y+h*.09} ' + ' '.join(f'Q{x+w-w*(i+.5)/6} {y+h*.15} {x+w-w*(i+1)/6} {y+h*.09}' for i in range(6)), mau(m, .9, .86, .9), INK, 4)
    L([(x, y + h * .06), (x + w, y + h * .06)], vien, 3.5)


def luoi(x, y, w, h, seed=3):
    """Lưới cá treo vách, võng giữa, có phao."""
    n, k = 14, 8
    def d(i, j):
        u, v = i / n, j / k
        return x + w * u, y + h * v * (1 - .22 * abs(2 * u - 1)) + 34 * sin(pi * u) * (1 - v * .3)
    for i in range(n + 1):
        for j in range(k):
            for s in (-1, 1):
                if 0 <= i + s <= n:
                    L([d(i, j), d(i + s, j + 1)], '7d7258', 2.6)
    L([d(i, 0) for i in range(n + 1)], INK, 8)
    L([d(i, 0) for i in range(n + 1)], 'a5906a', 4)
    for i in range(0, n + 1, 2):
        u, v = d(i, 0)
        O(u, v, 10, 8, 'c98a4a', INK, 3)
        u, v = d(i, k)
        O(u, v, 6, 7, '8d8a80', INK, 2.6)
    for u in (x, x + w):
        O(u, y - 2, 6, 6, '5a4535', INK, 3)


def bep(x, y, k=1, lua=True, cot=True):
    """Bếp lửa giữa nhà: vòng đá, củi, nồi treo giá ba chân. Tâm lửa ở (x, y-46*k)."""
    with T(x, y, k):
        O(6, 4, 150, 24, '6e5540', None)
        O(0, -6, 118, 22, '4a3b32', INK, 4)
        for i in range(7):
            a = pi + pi * i / 6
            O(108 * cos(a), -8 + 20 * sin(a), 26, 18, ['8d8478', '9b9182', '7f776c'][i % 3], INK, 4)
        for g in (-24, 20, -4):
            with T(0, -12, 1, g):
                R(-74, -9, 148, 18, '7a5a43', INK, 4)
                O(-74, 0, 7, 9, 'c09a70', INK, 3)
        if lua:
            P('-54 -14 Q-72 -50 -44 -82 Q-40 -60 -26 -62 Q-34 -104 0 -136 Q0 -100 22 -92 Q24 -108 36 -116 Q34 -84 54 -64 Q66 -38 50 -14', 'f0823c', 'b5482f', 4)
            P('-34 -14 Q-44 -44 -20 -66 Q-16 -52 -4 -52 Q-6 -80 8 -98 Q10 -70 26 -58 Q42 -38 30 -14', 'ffd36e', None)
            F('-14 -14 Q-20 -36 0 -56 Q18 -36 14 -14', 'fff4c8')
        for i in range(7):
            a = pi * i / 6
            O(112 * cos(a), -4 + 24 * sin(a), 27, 19, ['9b9182', '8d8478', 'a59b8a'][i % 3], INK, 4)
        if cot:
            for q in ([(-128, 0), (6, -330)], [(128, 0), (-6, -330)], [(20, -24), (0, -334)]):
                if q[0][0] != 20:
                    L(q, INK, 15)
                    L(q, '8a6a4e', 9)
            O(0, -312, 15, 11, 'a5906a', INK, 4)
            L('0 -300 L0 -212', INK, 5)
            L('-46 -196 Q0 -240 46 -196', INK, 6)
            P('-58 -196 L58 -196 Q66 -140 30 -128 L-30 -128 Q-66 -140 -58 -196', '55524c', INK, 5)
            F('12 -194 L58 -196 Q66 -140 30 -128 L6 -128 Q34 -150 12 -194', '3b3935')
            O(0, -197, 59, 9, '6b6860', INK, 4)


def khung_cui(x, y, k=1, m='9a7450', vai='c98f6d'):
    """Khung cửi nhìn thẳng: trụ, trục cuốn, sợi dọc, tấm vải đang dệt, ghế ngồi."""
    with T(x, y, k):
        O(10, 4, 250, 20, '6e5540', None)
        for s in (-1, 1):
            R(s * 190 - 10, -350, 20, 340, mau(m, .72, .7, .74), INK, 4)
        L([(-196, -330), (196, -330)], INK, 24)
        L([(-196, -330), (196, -330)], m, 16)
        for i in range(44):
            u = -150 + i * 300 / 43
            L([(u, -322), (u * 1.05, -152)], 'eadfc4' if i % 2 else 'cdbf9e', 2.4)
        R(-168, -262, 336, 14, m, INK, 4)
        R(-168, -206, 336, 20, sang(m, 1.1), INK, 4)
        for i in range(40):
            L([(-158 + i * 8.1, -246), (-158 + i * 8.1, -208)], '7a583e', 2)
        for u in (-90, 90):
            L([(u, -322), (u, -262)], '6b4a34', 4)
        P([(-158, -160), (158, -160), (170, -92), (-170, -92)], vai, INK, 4)
        for t in (.25, .5, .75):
            L([(-158 - 12 * t, -160 + 68 * t), (158 + 12 * t, -160 + 68 * t)], mau(vai, .78, .74, .74) if t != .5 else 'eadfc4', 5)
        L([(-206, -88), (206, -88)], INK, 30)
        L([(-206, -88), (206, -88)], m, 21)
        L([(-176, -88), (176, -88)], vai, 21)
        for s in (-1, 1):
            R(s * 212 - 13, -230, 26, 230, m, INK, 5)
            R(s * 212 + 1, -228, 11, 226, bong(m), None)
            L([(s * 212, -224), (s * 192, -334)], INK, 20)
            L([(s * 212, -224), (s * 192, -334)], m, 12)
            O(s * 212, -88, 15, 15, sang(m, 1.15), INK, 4)
        L([(-206, -24), (206, -24)], INK, 15)
        L([(-206, -24), (206, -24)], mau(m, .84, .8, .84), 8)
        for u in (-50, 30):
            L([(u, -70), (u + 6, -6)], '6b4a34', 4)
            R(u - 26, -10, 64, 10, m, INK, 4)
        P('-30 -196 Q0 -208 30 -196 Q0 -184 -30 -196', 'b5482f', INK, 3.5)


def gio(x, y, k=1, do=None):
    with T(x, y, k):
        O(4, 1, 52, 9, '6e5540', None)
        if do:
            for u, v in [(-24, -48), (0, -54), (24, -48), (-12, -62), (12, -62)]:
                O(u, v, 15, 14, do, INK, 3)
        P('-50 -44 Q0 -30 50 -44 L36 0 Q0 8 -36 0', 'b99a5e', INK, 4)
        for j in (-24, -8, 8, 24):
            L([(j * 1.2, -37), (j, 3)], '7d6438', 2.4)
        L('-43 -20 Q0 -8 43 -20', '7d6438', 3)


def binh_phong(x, y, w=420, h=300, k=1, n=4, m=GO_DO, nen='e0d3b2', ve_=True):
    """Bình phong gấp n tấm."""
    with T(x, y, k):
        ww = w / n
        _bong_do(w * .53)
        for i in range(n):
            a, b = -w / 2 + i * ww, -w / 2 + (i + 1) * ww
            d0, d1 = (0, 12) if i % 2 else (12, 0)
            P([(a, -h + d0), (b, -h + d1), (b, -d1), (a, -d0)], m, INK, 5)
            P([(a + 9, -h + d0 + 14), (b - 9, -h + d1 + 14), (b - 9, -d1 - h * .26), (a + 9, -d0 - h * .26)], nen if i % 2 else mau(nen, .93, .92, .93), mau(m, .5, .46, .5), 3)
            P([(a + 9, -d0 - h * .22), (b - 9, -d1 - h * .22), (b - 9, -d1 - 16), (a + 9, -d0 - 16)], mau(m, .84, .8, .84), mau(m, .5, .46, .5), 3)
        if ve_:
            a, b = -w / 2 + 16, w / 2 - 16
            L(f'{a} {-h*.36} Q{-w*.2} {-h*.6} {w*.1} {-h*.62} Q{w*.3} {-h*.7} {b-20} {-h*.84}', '6b5545', 6)
            L(f'{-w*.1} {-h*.6} Q{-w*.12} {-h*.76} {-w*.02} {-h*.84}', '6b5545', 5)
            rng = Random(4)
            for u, v in [(-.02, .84), (-.09, .72), (.1, .62), (.22, .67), (.36, .79), (.42, .84), (-.2, .58), (-.32, .47), (.3, .72)]:
                for i in range(5):
                    O(w * u + 8 * cos(i * 1.257), -h * v + 8 * sin(i * 1.257), 7.5, 7.5, 'd9705c', 'a64943', 2)
                O(w * u, -h * v, 4, 4, 'f0c069', None)


def ngai(x, y, k=1, m='c08a3a'):
    """Ngai vua sơn son thếp vàng. y: chân ngai."""
    do_ = '9e3021'
    with T(x, y, k):
        _bong_do(170)
        P('-120 -150 L-128 -330 Q-120 -372 -70 -378 Q-46 -430 0 -440 Q46 -430 70 -378 Q120 -372 128 -330 L120 -150', m, INK, 6)
        F('40 -150 L48 -330 Q46 -372 20 -434 Q50 -420 70 -378 Q120 -372 128 -330 L120 -150', bong(m))
        P('-90 -150 L-94 -310 Q-60 -346 0 -352 Q60 -346 94 -310 L90 -150', do_, INK, 4)
        O(0, -258, 48, 48, 'd9a54a', INK, 4)
        O(0, -258, 34, 34, None, '9a6b30', 3)
        for i in range(8):
            a = i * pi / 4
            L([(16 * cos(a), -258 + 16 * sin(a)), (30 * cos(a), -258 + 30 * sin(a))], '9a6b30', 4)
        O(0, -404, 17, 17, 'd8543b', INK, 4)
        for s in (-1, 1):
            L(f'{s*70} -318 Q{s*86} -290 {s*70} -262 Q{s*56} -240 {s*72} -216', 'd9a54a', 4)
            P(f'{s*128} -330 Q{s*160} -346 {s*158} -378 Q{s*182} -346 {s*160} -316 Q{s*144} -304 {s*126} -300', m, INK, 5)
        P([(-140, -168), (140, -168), (162, -136), (-162, -136)], 'd8543b', INK, 5)
        L([(-140, -146), (140, -146)], 'd9a54a', 4)
        R(-166, -136, 332, 34, m, INK, 5)
        R(-150, -102, 300, 80, do_, INK, 5)
        for u in (-90, 0, 90):
            P(f'{u-34} -62 L{u} -90 {u+34} -62 {u} -34', 'd9a54a', INK, 3.5)
        R(-170, -24, 340, 26, m, INK, 5)
        for s in (-1, 1):
            R(s * 148 - 13, -250, 26, 120, m, INK, 5)
            R(s * 148 + 1, -248, 11, 116, bong(m), None)
            P(f'{s*128} -252 L{s*170} -252 Q{s*188} -274 {s*170} -290 Q{s*150} -300 {s*132} -280', 'd9a54a', INK, 5)
            O(s * 160, -272, 5, 5, INK, None)


def phuon(x, y, h=330, w=56, m='b5482f', vien='d9a54a'):
    """Cờ phướn dài treo sào. (x, y): đỉnh sào."""
    L([(x - w * .8, y), (x + w * .8, y)], INK, 11)
    L([(x - w * .8, y), (x + w * .8, y)], '9a7450', 6)
    P(f'{x-w/2} {y+4} L{x+w/2} {y+4} {x+w/2} {y+h*.8} {x} {y+h} {x-w/2} {y+h*.8}', m, INK, 5)
    F([(x + w * .14, y + 6), (x + w / 2 - 2, y + 6), (x + w / 2 - 2, y + h * .79), (x + w * .14, y + h * .93)], bong(m))
    L([(x - w * .36, y + 12), (x - w * .36, y + h * .77), (x, y + h * .93), (x + w * .36, y + h * .77), (x + w * .36, y + 12)], vien, 3.5)
    for t in (.2, .42, .64):
        O(x, y + h * t, w * .19, w * .19, None, vien, 4)
        O(x, y + h * t, w * .07, w * .07, vien, None)
    for i in (-1, 0, 1):
        L([(x + i * 9, y + h * (.99 if not i else .95)), (x + i * 9, y + h * 1.08)], vien, 3.5)


def bui_nhen(x, y, k=1, lat=False):
    """Mạng nhện góc trần."""
    s = -k if lat else k
    with T(x, y, s, 0, k):
        q = [(0, 130), (46, 118), (88, 84), (116, 42), (124, 0)]
        for u, v in q:
            L([(0, 0), (u, v)], 'cfc8b6', 2.4)
        for t in (.35, .6, .85):
            for (a, b), (c, d) in zip(q, q[1:]):
                L(f'{a*t} {b*t} Q{(a+c)*t*.44} {(b+d)*t*.44} {c*t} {d*t}', 'cfc8b6', 2.2)
