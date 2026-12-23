"""Đồ vật và ánh sáng dùng chung cho các nền vẽ thêm.
Gọi moi(mau_nen) trước khi vẽ; các hàm P, L, F, O, R, T vẽ lên tranh đang mở.
Toạ độ tính trên khung 1920x1080, điểm tụ mặc định (960,435).
"""
from math import sin, cos, pi, hypot
from random import Random
import numpy as np
from PIL import Image
from net import Tranh, INK
from anh_sang import hau_ky

VP = (960, 435)


class _G:
    b = None


def moi(nen='d5bf9b'):
    _G.b = Tranh(nen)
    return _G.b


def P(*a, **k): _G.b.ve(*a, **k)
def L(*a, **k): _G.b.duong(*a, **k)
def F(*a, **k): _G.b.mang(*a, **k)
def O(*a, **k): _G.b.oval(*a, **k)
def R(*a, **k): _G.b.hop(*a, **k)
def T(*a, **k): return _G.b.dat(*a, **k)
def B(f): return _G.b.bien(f)
def xuat(): return _G.b.xuat()


def mau(h, r=.70, g=.68, b=.85):
    """Đổi tông một màu hex theo hệ số từng kênh (mặc định: tông bóng)."""
    x = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '%02x%02x%02x' % tuple(max(0, min(255, round(v * k))) for v, k in zip(x, (r, g, b)))


def bong(h): return mau(h)
def net(h): return mau(h, .52, .48, .55)
def sang(h, k=1.16): return mau(h, k, k, k * .96)


def pts(s):
    return s


# ---------------------------------------------------------------- trời, núi, cây xa
def may(x, y, k=1, m='eeead4', h='e4e4cf'):
    with T(x, y, k, 0, abs(k)):
        F('0 0 Q3 -8 43 -10 Q55 -32 95 -24 C113 -58 155 -67 186 -49 C221 -93 300 -74 311 -29 '
          'Q358 -39 378 -13 Q449 -12 460 0 Q393 2 267 4 Q122 10 0 0', m)
        F('70 20 Q93 13 244 14 Q241 20 70 20', h)
        F('332 13 Q375 7 409 12 Q404 17 332 13', h)


def nui(dinh, day, m, d=3, x0=-20, x1=1940):
    """dinh: danh sách (x, y_đỉnh, nửa_bề_rộng). day: y chân núi; x0..x1: bề ngang dải chân."""
    n = mau(m, .7, .7, .74) if d else None
    bo = mau(m, .87, .88, .93)
    for x, t, w in dinh:
        P(f'{x-w} {day} C{x-w*.55} {day-(day-t)*.55} {x-w*.2} {t} {x} {t} '
          f'C{x+w*.2} {t} {x+w*.5} {day-(day-t)*.5} {x+w} {day}', m, n, d)
        F(f'{x} {t+2} C{x+w*.2} {t+2} {x+w*.48} {day-(day-t)*.5} {x+w-3} {day} '
          f'L{x+w*.22} {day} Q{x+w*.12} {t+(day-t)*.45} {x} {t+2}', bo)
    R(x0, day - 2, x1 - x0, 30, m, None)


def bui(x, y, k, m, s=None, d=2.5):
    s = s or net(m)
    with T(x, y, k):
        P('-76 68 Q-105 40 -75 29 Q-76 8 -53 11 Q-49 -17 -25 -13 Q-19 -45 11 -31 Q34 -41 43 -17 '
          'Q78 -21 72 6 Q101 10 85 39 L93 100 -72 100', m, s, d)
        L('-31 30 Q-29 13 -15 15 Q-9 -1 8 6 Q20 -6 31 8', s, 2.5)


def hang_cay(y0, y1, x0, x1, mau_list, seed=5, buoc=68, k=(.6, 1.2)):
    rng = Random(seed)
    for x in range(x0, x1, buoc):
        bui(x + rng.randint(-15, 15), rng.randrange(y0, y1), rng.uniform(*k), rng.choice(mau_list))


# ---------------------------------------------------------------- cỏ, đá, cây
def co(x, y, k=1, m='8b9654', s='57603c', g=0):
    with T(x, y, k, g):
        P('-33 0 Q-34 -22 -56 -37 Q-27 -29 -21 -14 Q-27 -45 -15 -69 Q-14 -40 0 -16 Q4 -43 32 -50 '
          'Q17 -34 13 -11 Q30 -33 54 -30 Q37 -17 34 0', m, s, 3)


def da(x, y, k=1, m='a49b8c'):
    with T(x, y, k):
        O(6, 2, 58, 9, mau(m, .62, .6, .66), None)
        P('-52 0 Q-55 -30 -27 -43 Q2 -57 31 -40 Q54 -27 52 0', m, INK, 4)
        F('6 -47 Q34 -38 47 -18 Q52 -8 50 -2 L14 -2 Q22 -24 6 -47', bong(m))
        L('-38 -22 Q-30 -36 -14 -40', sang(m, 1.2), 3)


def lau(x, y, k=1, g=0):
    """Một khóm lau bông trắng."""
    with T(x, y, k, g):
        for a, h in [(-14, 175), (6, 210), (20, 160)]:
            L(f'0 0 Q{a*.4} {-h*.5} {a} {-h}', '6d7552', 3)
            with T(a, -h, 1, a * 1.6):
                P('0 0 Q-16 -30 -4 -62 Q8 -40 6 -20 Q14 -42 26 -50 Q22 -20 0 0', 'e6e0cf', '8d8778', 2.4)
                L('2 -6 Q0 -30 -2 -48', 'b9b2a1', 2)
        for g2 in (-40, -12, 25, 48):
            with T(0, 0, 1, g2):
                P('-4 0 Q-6 -60 6 -118 Q10 -60 6 0', '6f8a4b', '44532f', 2.4)


def thong(x, y, k=1, seed=3, la='5f7a4f'):
    """Cây thông tán dẹt nhiều tầng. y là gốc."""
    rng = Random(seed)
    th = '7a5a43'
    with T(x, y, k):
        P('-26 0 Q-30 -120 -6 -210 Q14 -290 -2 -380 L18 -380 Q34 -290 16 -205 Q-2 -120 26 0', th, INK, 5)
        F('6 -2 Q-6 -120 12 -205 Q28 -280 14 -376 L18 -380 Q34 -290 16 -205 Q-2 -120 26 0', bong(th))
        L('-12 -60 Q-16 -100 -8 -140', mau(th, 1.2, 1.2, 1.1), 3)
        for bx, by, d in [(-14, -150, '-14 -150 L-120 -205'), (12, -235, '12 -235 L120 -280'),
                          (0, -320, '0 -320 L-95 -345')]:
            L(d, INK, 13)
            L(d, th, 7)
        for px, py, w in [(-125, -215, 95), (118, -290, 100), (-95, -352, 80), (6, -400, 92),
                          (-40, -260, 70), (70, -200, 60)]:
            h = w * .42
            with T(px + rng.randint(-6, 6), py, 1):
                P(f'-{w} 0 Q-{w*.85} -{h} -{w*.35} -{h*.85} Q0 -{h*1.35} {w*.38} -{h*.95} '
                  f'Q{w*.9} -{h*.85} {w} 0 Q0 {h*.42} -{w} 0', la, INK, 4)
                F(f'-{w*.96} 2 Q0 {h*.4} {w*.96} 2 Q{w*.3} -{h*.2} 0 -{h*.15} Q-{w*.5} -{h*.15} -{w*.96} 2',
                  bong(la))
                for j in range(-2, 3):
                    L(f'{j*w*.3-10} -{h*.4} Q{j*w*.3} -{h*.6} {j*w*.3+12} -{h*.4}', mau(la, .8, .8, .85), 2.4)


def cay_tan(x, y, k=1, la='7f9258', seed=8, cao=330):
    """Cây tán tròn kiểu bồ đề / cây đa nhỏ."""
    rng = Random(seed)
    th = '83614a'
    with T(x, y, k):
        P(f'-34 0 Q-20 -{cao*.4} -16 -{cao*.75} L18 -{cao*.75} Q20 -{cao*.4} 40 0', th, INK, 5)
        F(f'8 -2 Q10 -{cao*.4} 6 -{cao*.75} L18 -{cao*.75} Q20 -{cao*.4} 40 0', bong(th))
        L(f'-6 -{cao*.6} L-70 -{cao*.85}', INK, 14)
        L(f'-6 -{cao*.6} L-70 -{cao*.85}', th, 8)
        L(f'10 -{cao*.55} L80 -{cao*.8}', INK, 14)
        L(f'10 -{cao*.55} L80 -{cao*.8}', th, 8)
        for i in range(11):
            a = i / 10 * pi
            px, py = -cos(a) * 140 + rng.randint(-15, 15), -cao * .9 - sin(a) * 110 + rng.randint(-10, 10)
            r = rng.randint(55, 78)
            with T(px, py, r / 60):
                P('-60 10 Q-70 -30 -35 -45 Q-20 -72 10 -60 Q45 -66 55 -30 Q75 -5 55 20 Q0 40 -60 10',
                  la, INK, 4)
                F('-55 14 Q0 36 55 20 Q60 4 48 -6 Q10 18 -55 14', bong(la))
                L('-30 -20 Q-18 -34 0 -32', mau(la, .82, .82, .86), 2.5)


def lieu(x, y, k=1, seed=4):
    """Cây liễu rủ. y là gốc."""
    rng = Random(seed)
    th, la = '6f5341', '93a660'
    with T(x, y, k):
        P('-30 0 Q-10 -150 -40 -260 Q-60 -330 -20 -420 L5 -416 Q-28 -330 -10 -260 Q22 -150 34 0',
          th, INK, 5)
        F('6 -2 Q-4 -150 -24 -262 Q-44 -332 -6 -418 L5 -416 Q-28 -330 -10 -260 Q22 -150 34 0', bong(th))
        for d in ['-26 -300 Q40 -380 170 -360', '-30 -350 Q-120 -420 -230 -380', '-20 -400 Q60 -460 190 -440']:
            L(d, INK, 11)
            L(d, th, 6)
        for i in range(34):
            sx = rng.randint(-250, 210)
            sy = -440 + abs(sx) * .25 + rng.randint(-20, 20)
            ln = rng.randint(150, 290)
            c = rng.choice([la, '7f9550', 'a8b872'])
            L(f'{sx} {sy} Q{sx+8} {sy+ln*.5} {sx+3} {sy+ln}', mau(c, .7, .7, .75), 3)
            for j in range(4, ln, 26):
                with T(sx + 4, sy + j, 1, rng.choice([-1, 1]) * 30):
                    P('0 0 Q6 -6 4 -20 Q-2 -6 0 0', c, mau(c, .65, .65, .7), 1.6)


def tre(x, y, k=1, seed=2, n=5):
    """Khóm tre: thân thẳng có đốt và lá nhọn."""
    rng = Random(seed)
    with T(x, y, k):
        for i in range(n):
            dx, h, g = rng.randint(-70, 70), rng.randint(520, 760), rng.uniform(-6, 6)
            with T(dx, 0, 1, g):
                R(-11, -h, 22, h, '8ea45f', INK, 4)
                R(3, -h, 8, h, '6c8248', None)
                for j in range(60, h, rng.randint(80, 110)):
                    L([(-11, -j), (11, -j)], INK, 4)
                    L([(-8, -j - 4), (8, -j - 4)], 'b4c47f', 2)
                for j in range(4):
                    yy = -h + 40 + j * 70
                    s = rng.choice([-1, 1])
                    with T(0, yy, s, 0, 1):
                        L('0 0 Q40 -20 90 -10', '5e6d3c', 3)
                        for m in range(3):
                            with T(40 + m * 22, -12 + m * 3, 1, 15 + m * 10):
                                P('0 0 Q25 -10 64 4 Q28 8 0 0', '7c9550', '4c5c33', 2.2)


# ---------------------------------------------------------------- nhà cửa
def cot(x, day, cao, k=1, m='9f452f'):
    """Cột tròn sơn đỏ có chân tảng. day: y chân tảng."""
    with T(x, day, k):
        R(-37, -cao, 74, cao - 40, m, INK, 5)
        R(0, -cao, 35, cao - 45, bong(m), None)
        R(-30, -cao, 6, cao - 44, sang(m, 1.25), None)
        L(f'-14 -{cao*.7} Q-18 -{cao*.55} -13 -{cao*.4}', mau(m, .8, .75, .8), 2.6)
        L(f'20 -{cao*.5} Q16 -{cao*.35} 22 -{cao*.25}', mau(m, .55, .5, .6), 2.6)
        R(-39, -77 + 37, 78, 21, mau(m, .65, .6, .65))
        P('-48 -11 L48 -11 44 -40 -44 -40', '9a8e7a')
        F('6 -38 L44 -38 47 -12 0 -12', '6b645a')
        R(-54, -12, 108, 14, '857a68')
        L('-46 -6 L20 -6', 'bcae90', 3)


def mai_ngoi(x0, x1, y_noc, y_diem, cong=34, m='505353', toi='383b3c', mai_xa=False):
    """Mái ngói nhìn thẳng: bờ nóc ở y_noc, diềm mái ở y_diem, hai đầu đao cong lên."""
    w = x1 - x0
    P(f'{x0+w*.06} {y_noc} L{x1-w*.06} {y_noc} L{x1+20} {y_diem-10} Q{x1+40} {y_diem-cong} {x1+52} {y_diem-cong-14} '
      f'Q{x1+30} {y_diem+12} {x1-4} {y_diem+8} L{x0+4} {y_diem+8} Q{x0-30} {y_diem+12} {x0-52} {y_diem-cong-14} '
      f'Q{x0-40} {y_diem-cong} {x0-20} {y_diem-10} Z'.replace(' Z', ''), m, INK, 5)
    F(f'{x0-14} {y_diem-6} L{x1+14} {y_diem-6} L{x1-2} {y_diem+7} L{x0+2} {y_diem+7}', toi)
    n = max(6, int(w / 26))
    for i in range(1, n):
        t = i / n
        xa_ = x0 + w * .06 + (w * .88) * t
        xb = x0 - 14 + (w + 28) * t
        L([(xa_, y_noc + 6), (xb, y_diem - 8)], toi, 4)
        L([(xa_ + 6, y_noc + 6), (xb + 7, y_diem - 8)], mau(m, 1.35, 1.35, 1.3), 2)
    R(x0 + w * .04, y_noc - 16, w * .92, 20, toi, INK, 4)
    for s, xx in ((-1, x0 + w * .04), (1, x1 - w * .04)):
        with T(xx, y_noc - 6, s, 0, 1):
            P('0 -10 Q16 -14 22 -30 Q30 -18 24 -4 L0 10', toi, INK, 4)
    for xx in np.linspace(x0, x1, n + 1):
        O(xx, y_diem + 4, 8, 6, mau(m, 1.2, 1.2, 1.2), INK, 2.5)


def den_long(x, y, k=1, do=True, day=182):
    """Đèn lồng tròn treo. (x,y) là tâm đèn."""
    th, bo, hi = ('d8543b', 'a3352a', 'ef8a5c') if do else ('f5c16a', 'ce7440', 'ffe098')
    vien = 'd9a54a'
    with T(x, y, k):
        if day:
            L(f'0 -{day} L0 -75', INK, 6)
        O(0, -98, 7, 7, vien, INK, 3)
        L('0 68 L0 112', '653126', 6)
        P('-7 108 Q-7 151 -18 176 L13 178 Q7 138 8 108', 'a13223')
        L('-2 122 L-8 167', 'ec8150', 3)
        R(-36, -86, 72, 170, '784028')
        P('-37 -71 Q-85 -47 -80 11 Q-77 55 -39 70 L39 70 Q80 52 80 0 Q80 -50 38 -71', th, INK, 5)
        F('8 -70 Q55 -40 46 17 Q44 47 9 68 L39 68 Q78 51 78 0 Q78 -49 36 -69', bo)
        F('-24 -66 Q-68 -19 -44 32 Q-53 -27 -9 -66', hi)
        for s in (-1, 1):
            with T(0, 0, s, 0, 1):
                for a in (.35, 1):
                    with T(0, 0, a, 0, 1):
                        L('26 -68 C79 -31 76 34 27 68', mau(bo, .8, .75, .8), 2.6)
        for yy in (-69, 67):
            R(-42, yy - 7, 84, 14, '5a2a20', INK, 3)
            L([(-35, yy - 1), (34, yy - 1)], vien, 2.5)


def nen_do(x, y, k=1, cao=70):
    """Cây nến đỏ trên chân đồng. (x,y) là đáy chân nến."""
    with T(x, y, k):
        R(-11, -cao - 60, 22, cao, 'b53f2b', '523329', 3)
        L(f'-6 -{cao+54} L-6 -66', 'e17f5a', 3)
        L(f'0 -{cao+60} L0 -{cao+68}', '3a2a22', 3)
        P(f'0 -{cao+66} Q-12 -{cao+80} 0 -{cao+104} Q12 -{cao+80} 0 -{cao+66}', 'ffd36e', 'e07a2e', 2.5)
        F(f'0 -{cao+70} Q-5 -{cao+80} 0 -{cao+92} Q5 -{cao+80} 0 -{cao+70}', 'fff4c8')
        P('-28 0 Q-28 -12 -11 -15 L-7 -50 -22 -56 -28 -64 28 -64 22 -56 7 -50 11 -15 Q28 -12 28 0', 'c7954c')
        F('2 -62 L22 -62 18 -55 5 -50 9 -15 22 -5 6 -5 0 -15', '906137')


def rem(x_buoc, y_buoc, m='9e3021', rong=330, trai=True, vien='d9a54a'):
    """Rèm vải rủ từ mép trên, buộc túm ở (x_buoc, y_buoc). trai=False thì lật sang phải."""
    with T(0 if trai else 1920, 0, 1 if trai else -1, 0, 1):
        xb = x_buoc if trai else 1920 - x_buoc
        bo, hi = bong(m), sang(m, 1.22)
        P(f'-20 -20 L{rong} -20 Q{rong*.75} {y_buoc*.55} {xb+14} {y_buoc} Q{xb+40} {y_buoc+200} '
          f'{xb+90} {1000} Q{xb*.5} 1030 -20 1010', m, INK, 5)
        F(f'{rong*.55} -20 L{rong} -20 Q{rong*.75} {y_buoc*.55} {xb+14} {y_buoc} '
          f'Q{rong*.6} {y_buoc*.5} {rong*.55} -20', bo)
        F(f'{xb+14} {y_buoc+20} Q{xb+40} {y_buoc+200} {xb+86} 996 L{xb+30} 1000 Q{xb+20} {y_buoc+220} {xb} {y_buoc+30}', bo)
        for f in (.18, .38, .62):
            L(f'{rong*f} -10 Q{rong*f*.8+xb*.2} {y_buoc*.6} {xb*.9} {y_buoc-4}', mau(m, .62, .58, .66), 3)
            L(f'{xb*.8} {y_buoc+30} Q{xb*(.55+f*.4)} {y_buoc+300} {xb*(.3+f)} 1000', mau(m, .62, .58, .66), 3)
        L(f'{rong*.3} -10 Q{rong*.25} {y_buoc*.5} {xb*.6} {y_buoc-6}', hi, 3)
        O(xb, y_buoc, 22, 30, vien, INK, 4)
        L(f'{xb} {y_buoc+26} L{xb-6} {y_buoc+110}', vien, 5)
        P(f'{xb-18} {y_buoc+108} L{xb+6} {y_buoc+108} L{xb+12} {y_buoc+170} L{xb-24} {y_buoc+170}', vien, INK, 3)


def san_van(y0, m='b08a64', vp=VP, buoc=.42, seed=3, net_m=None, xen=True):
    """Sàn ván gỗ hội tụ về điểm tụ, từ y0 xuống mép dưới."""
    rng = Random(seed)
    nm = net_m or mau(m, .66, .62, .66)
    R(-10, y0, 1940, 1100 - y0, m, None)
    n = int(2.6 / buoc) + 2
    for j in range(-n, n):
        s0, s1 = j * buoc, (j + 1) * buoc
        a = [(vp[0] + s0 * (y0 - vp[1]), y0), (vp[0] + s1 * (y0 - vp[1]), y0),
             (vp[0] + s1 * (1085 - vp[1]), 1085), (vp[0] + s0 * (1085 - vp[1]), 1085)]
        if xen and j % 2:
            F(a, mau(m, .95, .94, .95))
    for j in range(-n, n + 1):
        s = j * buoc
        L([(vp[0] + s * (y0 - vp[1]), y0), (vp[0] + s * (1085 - vp[1]), 1085)], nm, 3)
    for j in range(-n, n):
        for t in (rng.uniform(.1, .4), rng.uniform(.5, .9)):
            yy = y0 + (1080 - y0) * t ** 1.3
            s0, s1 = j * buoc, (j + 1) * buoc
            L([(vp[0] + s0 * (yy - vp[1]), yy), (vp[0] + s1 * (yy - vp[1]), yy)], nm, 2.6)
        if rng.random() < .3:
            yy = y0 + (1080 - y0) * rng.uniform(.2, .9)
            xx = vp[0] + (j + .5) * buoc * (yy - vp[1])
            with T(xx, yy, .4 + (yy - y0) / 900):
                L('0 0 Q8 -6 16 0 Q8 6 0 0', nm, 2.4)


def san_gach(y0, m='cfb28e', vp=VP, buoc=.55, hang=(0, .07, .17, .31, .52, .8, 1.15)):
    """Sàn lát gạch vuông lớn."""
    nm = mau(m, .78, .74, .76)
    R(-10, y0, 1940, 1100 - y0, m, None)
    for t in hang:
        yy = y0 + (1080 - y0) * t
        L([(-10, yy), (1930, yy)], nm, 3)
        L([(-10, yy + 4), (1930, yy + 4)], sang(m, 1.07), 2)
    n = int(2.4 / buoc) + 2
    for j in range(-n, n + 1):
        s = (j + .5) * buoc
        L([(vp[0] + s * (y0 - vp[1]), y0), (vp[0] + s * (1085 - vp[1]), 1085)], nm, 3)


def bat_dia(x, y, k=1, m='e9e2cf', vien='6b8f9a', mon=None):
    """Đĩa thức ăn nhìn nghiêng. mon: màu món ăn."""
    with T(x, y, k):
        if mon:
            P('-34 -6 Q-30 -34 0 -38 Q30 -34 34 -6', mon, INK, 3)
            F('6 -36 Q28 -30 32 -8 L10 -8', bong(mon))
        O(0, 0, 46, 11, m, INK, 3.5)
        O(0, -2, 34, 6, mau(m, .92, .92, .92), vien, 2)


def binh_ruou(x, y, k=1, m='d9cfb7', c='9e3021'):
    """Bình rượu sành cổ hẹp có nút đỏ."""
    with T(x, y, k):
        P('-12 -96 L12 -96 14 -76 Q46 -62 46 -30 Q46 0 0 0 Q-46 0 -46 -30 Q-46 -62 -14 -76', m, INK, 4)
        F('8 -76 Q40 -62 42 -30 Q42 -3 6 -2 Q30 -30 8 -76', bong(m))
        L('-30 -44 Q-24 -60 -12 -66', sang(m, 1.1), 3)
        R(-14, -106, 28, 12, c, INK, 3)
        L('-22 -50 Q0 -44 22 -50', mau(c, .9, .9, .9), 3)


def chen(x, y, k=1, m='e9e2cf'):
    with T(x, y, k):
        P('-18 -18 L18 -18 Q16 0 0 0 Q-16 0 -18 -18', m, INK, 3)
        O(0, -18, 18, 4, mau(m, .8, .8, .82), INK, 2.5)


def co_hieu(x, day, cao, k=1, m='9e3021', vien='d9a54a', song_=0, trai=False):
    """Cột cờ có ngọn giáo, lá cờ đuôi nheo bay sang phải (trai=True bay sang trái)."""
    with T(x, day, k):
        L(f'0 0 L0 -{cao}', INK, 9)
        L(f'0 0 L0 -{cao}', '6b4a34', 5)
        P(f'-7 -{cao} L7 -{cao} L0 -{cao+34}', 'b7b4a8', INK, 3)
        O(0, -cao, 9, 5, vien, INK, 2.5)
        with T(0, -cao + 14, -1 if trai else 1, 0, 1):
            ph = 1 + song_
            P(f'4 0 Q60 {-14*ph} 120 6 Q170 {22*ph} 210 4 L180 40 L214 70 Q160 {84+10*ph} 110 76 '
              f'Q60 {64-12*ph} 4 86', m, INK, 4)
            F(f'4 70 Q60 {54-12*ph} 110 64 Q160 {74+10*ph} 205 66 L214 70 Q160 {84+10*ph} 110 76 '
              f'Q60 {64-12*ph} 4 86', bong(m))
            L(f'6 12 Q60 {2-14*ph} 120 20 Q170 {36*ph} 200 18', vien, 4)
            O(70, 40, 18, 18, vien, mau(vien, .7, .6, .5), 2.5)


# ---------------------------------------------------------------- ánh sáng
def _mang(im):
    return np.array(im, dtype='f')


def chot(p):
    """Thêm tối góc và hạt giấy theo quy tắc chung rồi trả ảnh."""
    return hau_ky(Image.fromarray(np.clip(np.asarray(p).round(), 0, 255).astype('uint8')))


def chinh_ngay(im, dam=1.0):
    p = _mang(im)
    lum = (p @ np.array([.299, .587, .114], dtype='f'))[:, :, None]
    p = p + (lum - p) * (1 - dam)
    return p


def dem(im, den=(), trang=None, he=(.40, .50, .79), lua=True):
    """Bản đêm: nhân hệ số trăng xanh, cộng quầng ấm quanh từng nguồn sáng.
    den: các (x, y, bán_kính, cường_độ). trang: (x, y, bán_kính) nếu có trăng trong khung."""
    p = _mang(im)
    y, x = np.ogrid[:1080, :1920]
    a = p * np.array(he, dtype='f')
    for u, v, r, c in den:
        d = np.hypot(x - u, y - v)
        g = (np.exp(-(d / r) ** 2) * c)[:, :, None]
        a += g * (p * np.array([.62, .38, .02], dtype='f') + [16, 6, 0])
        a += (np.exp(-d / (r * .16)) * c)[:, :, None] * [70, 44, 14]
        if lua:
            m = (d < r * .4) & (p[:, :, 0] > 225) & (p[:, :, 1] > 150) & (p[:, :, 2] < 200)
            a[m] = p[m]
    if trang:
        u, v, r = trang
        d = np.hypot(x - u, y - v)
        a += np.exp(-np.maximum(0, d - r) / 54)[:, :, None] * [42, 41, 28]
        t = np.clip(r + .5 - d, 0, 1)[:, :, None]
        a = a * (1 - t) + np.array([224, 216, 204]) * t
    return a


def binh_minh(im, chan=430):
    """Rạng đông: ấm hồng nhẹ, trời sáng dần về chân trời."""
    p = _mang(im)
    y, x = np.ogrid[:1080, :1920]
    a = p * np.array([1.0, .86, .80], dtype='f')
    hong = np.exp(-((y - chan) / 170.0) ** 2)[:, :, None] * np.array([34, 16, 6], dtype='f')
    return a + hong


def khoi_xam(im, lua=None):
    """Chiến trường: bạc màu, xám khói; lua=(x,y,rx,ry) là vùng hắt lửa cam."""
    p = _mang(im)
    lum = (p @ np.array([.299, .587, .114], dtype='f'))[:, :, None]
    a = (p * .55 + lum * .45) * np.array([.92, .88, .86], dtype='f')
    if lua:
        y, x = np.ogrid[:1080, :1920]
        u, v, rx, ry = lua
        g = np.exp(-((x - u) / rx) ** 2 - ((y - v) / ry) ** 2)[:, :, None]
        a = a * (1 + g * np.array([.32, .08, -.12], dtype='f')) + g * [26, 8, 0]
    return a
