"""Nhà cửa nhìn từ ngoài: mái, vách, cửa, hàng rào, bậc thềm, cổng. Vẽ bằng các hàm P, L, F... của do_vat."""
from math import sin, pi
from random import Random
from net import INK
import do_vat as dv
from do_vat import P, L, F, O, R, T, mau, bong, sang
from canh_vat import mai, ngoi

GO, GO_DO, GO_CU, VOI, DAT = '8a5a3c', '964632', '7d6650', 'd9d4c2', 'c2a47c'


def mai_la(x0, x1, yn, yd, seed=1, m='b79d68', thut=.15, n=4, noc=True):
    """Mái rơm hoặc mái lá: các lớp phủ lên nhau, diềm tua."""
    rng = Random(seed)
    w = x1 - x0
    a, b = x0 + w * thut, x1 - w * thut
    def t_(v): return a + (x0 - a) * v, b + (x1 - b) * v, yn + (yd - yn) * v
    F([(x0 + 14, yd - 6), (x1 - 14, yd - 6), (x1 - 30, yd + 24), (x0 + 30, yd + 24)], mau(m, .42, .40, .46))
    for j in reversed(range(n)):
        l0, r0, y0 = t_(max(0, (j - .12) / n))
        l1, r1, y1 = t_((j + 1) / n)
        d, x = [], l1
        while x < r1:
            d.append((x, y1 + rng.uniform(-3, 12)))
            x += rng.uniform(8, 20)
        d.append((r1, y1))
        c = mau(m, *[rng.uniform(.95, 1.03)] * 3)
        P([(l0, y0), (r0, y0)] + d[::-1], c, INK if j == n - 1 else mau(m, .55, .5, .5), 4 if j == n - 1 else 3)
        if j:
            hh = (y1 - y0) * .22
            F([(l0, y0), (r0, y0), (r0 + 3, y0 + hh), (l0 - 3, y0 + hh)], mau(m, .74, .70, .74))
        for _ in range(int(w / 15)):
            u = rng.random()
            p, q = rng.uniform(.15, .5), rng.uniform(.6, 1)
            xa, xb = l0 + (r0 - l0) * u, l1 + (r1 - l1) * u
            L([(xa + (xb - xa) * p, y0 + (y1 - y0) * p), (xa + (xb - xa) * q, y0 + (y1 - y0) * q)],
              rng.choice([mau(m, .74, .7, .68), sang(m, 1.12), mau(m, .82, .79, .76)]), 2.4)
        L([(l0, y0), (l1, y1)], INK, 4)
        L([(r0, y0), (r1, y1)], INK, 4)
    if noc:
        P([(a - 14, yn + 12), (a - 8, yn - 12), (b + 8, yn - 12), (b + 14, yn + 12)], mau(m, .88, .84, .8), INK, 4)
        for i in range(int((b - a) / 70) + 1):
            x = a + 10 + i * 70
            L([(x - 12, yn + 24), (x + 10, yn - 24)], INK, 8)
            L([(x - 12, yn + 24), (x + 10, yn - 24)], '9a7b52', 4)
            L([(x + 12, yn + 24), (x - 10, yn - 24)], INK, 8)
            L([(x + 12, yn + 24), (x - 10, yn - 24)], '9a7b52', 4)


def vach(x, y, w, h, loai='voi', seed=2, cu=0):
    """Mảng tường: voi, dat, go, tre. (x,y) góc trên trái. cu: số chỗ bong."""
    rng = Random(seed)
    if loai == 'go':
        m = GO
        R(x, y, w, h, m, INK, 4)
        n = max(2, round(w / 38))
        for i in range(n):
            xx = x + w * i / n
            F([(xx, y + 2), (xx + w / n, y + 2), (xx + w / n, y + h - 2), (xx, y + h - 2)], mau(m, *[rng.uniform(.94, 1.06)] * 3))
            L([(xx, y), (xx, y + h)], mau(m, .55, .5, .5), 3)
            if rng.random() < .6:
                yy = y + h * rng.uniform(.1, .5)
                L(f'{xx+w/n*.4} {yy} Q{xx+w/n*.7} {yy+h*.15} {xx+w/n*.45} {yy+h*.35}', mau(m, .74, .7, .7), 2.2)
    elif loai == 'tre':
        m = 'b9a468'
        R(x, y, w, h, m, INK, 4)
        n = max(2, round(w / 17))
        for i in range(n):
            xx = x + w * i / n
            F([(xx + 1, y + 2), (xx + w / n * .45, y + 2), (xx + w / n * .45, y + h - 2), (xx + 1, y + h - 2)], sang(m, 1.1))
            L([(xx, y + 2), (xx, y + h - 2)], mau(m, .6, .57, .55), 2.4)
            yy = y + h * rng.random()
            L([(xx + 2, yy), (xx + w / n - 1, yy)], mau(m, .66, .62, .6), 2.2)
        for t in (.18, .55, .9):
            L([(x, y + h * t), (x + w, y + h * t)], INK, 9)
            L([(x, y + h * t), (x + w, y + h * t)], '9c8148', 5)
    else:
        m = VOI if loai == 'voi' else DAT
        R(x, y, w, h, m, INK, 4)
        for _ in range(max(1, int(w * h / 26000))):
            xx, yy = x + w * rng.uniform(.06, .75), y + h * rng.uniform(.12, .85)
            L([(xx, yy), (xx + 14, yy - 4), (xx + 44, yy - 1)], mau(m, .87, .85, .82), 2.4)
        if loai == 'dat':
            for _ in range(int(w * h / 3200)):
                xx, yy = x + w * rng.uniform(.02, .95), y + h * rng.uniform(.05, .95)
                L([(xx, yy), (xx + rng.uniform(5, 13), yy + rng.uniform(-4, 4))], rng.choice([mau(m, .86, .82, .76), sang(m, 1.08)]), 2)
        for _ in range(cu):
            xx, yy = x + w * rng.uniform(.1, .7), y + h * rng.uniform(.35, .8)
            with T(xx, yy, rng.uniform(.7, 1.2)):
                P('0 0 L10 -18 32 -20 44 -34 70 -28 78 -8 92 2 70 14 40 12 22 18', mau(m, .8, .72, .62), mau(m, .66, .6, .52), 2.5)
                L('14 -4 L76 -6', mau(m, .66, .58, .5), 2.4)
                L('36 -18 L36 8', mau(m, .66, .58, .5), 2.4)
                L('60 -24 L60 10', mau(m, .66, .58, .5), 2.4)


def song(x, y, w, h, loai='doc', m=GO_DO, giay='e2d6b6', nk=8):
    """Cửa sổ hoặc cánh cửa có song: doc, o (ô vuông lồng), thoi, mo (mở, trong tối)."""
    R(x - nk, y - nk, w + 2 * nk, h + 2 * nk, m, INK, 4)
    R(x, y, w, h, giay if loai != 'mo' else '43362d', INK, 3)
    F([(x + 2, y + 2), (x + w - 2, y + 2), (x + w - 2, y + 12), (x + 12, y + 12), (x + 12, y + h - 2), (x + 2, y + h - 2)], mau(giay, .74, .72, .76) if loai != 'mo' else '31271f')
    def que(p, d=5):
        L(p, mau(m, .45, .42, .45), d + 3)
        L(p, m, d - 1)
    if loai in ('doc', 'mo'):
        n = max(3, round(w / 24))
        for i in range(1, n):
            que([(x + w * i / n, y), (x + w * i / n, y + h)])
        for t in (.12, .88):
            que([(x, y + h * t), (x + w, y + h * t)])
    elif loai == 'o':
        n, k = max(2, round(w / 34)), max(2, round(h / 34))
        for i in range(1, n):
            que([(x + w * i / n, y), (x + w * i / n, y + h)], 4)
        for i in range(1, k):
            que([(x, y + h * i / k), (x + w, y + h * i / k)], 4)
        a, b = w * .5, h * .5
        R(x + w * .25, y + h * .3, a, b * .8, giay, mau(m, .45, .42, .45), 7)
        R(x + w * .25, y + h * .3, a, b * .8, None, m, 3.5)
    elif loai == 'thoi':
        s = w / max(1, round(w / 46))
        for i in range(-int(h / s) - 1, int(w / s) + 1):
            def cat(p, q):
                (xa, ya), (xb, yb) = p, q
                dx, dy = xb - xa, yb - ya
                t0, t1 = 0, 1
                for a, d, lo, hi in ((xa, dx, x, x + w), (ya, dy, y, y + h)):
                    if d:
                        u, v = sorted(((lo - a) / d, (hi - a) / d))
                        t0, t1 = max(t0, u), min(t1, v)
                if t0 < t1:
                    que([(xa + dx * t0, ya + dy * t0), (xa + dx * t1, ya + dy * t1)], 4)
            cat((x + i * s, y), (x + i * s + h, y + h))
            cat((x + w - i * s, y), (x + w - i * s - h, y + h))


def cua(x, y, w, h, loai='go', m=GO_DO, canh=2):
    """Cửa: go (cánh gỗ đóng, khoen đồng), mo (mở tối), song (nửa song nửa ván), vom (rèm vải)."""
    R(x - 10, y - 12, w + 20, h + 12, mau(m, .8, .78, .8), INK, 5)
    if loai == 'mo':
        R(x, y, w, h, '43362d', INK, 4)
        F([(x + 3, y + h - 3), (x + w * .2, y + h * .8), (x + w * .8, y + h * .8), (x + w - 3, y + h - 3)], '6d5846')
        for s, xx in ((1, x), (-1, x + w)):
            P([(xx, y), (xx + s * w * .16, y + h * .05), (xx + s * w * .16, y + h * .93), (xx, y + h)], m, INK, 4)
            L([(xx + s * w * .08, y + h * .06), (xx + s * w * .08, y + h * .93)], mau(m, .6, .55, .6), 2.4)
        return
    for i in range(canh):
        xx, ww = x + w * i / canh, w / canh
        R(xx, y, ww, h, m, INK, 4)
        if loai == 'song':
            song(xx + ww * .17, y + h * .08, ww * .66, h * .5, 'o' if ww > 70 else 'doc', m, nk=4)
            R(xx + ww * .15, y + h * .66, ww * .7, h * .26, mau(m, .86, .84, .86), mau(m, .5, .46, .5), 3)
            L([(xx + ww * .22, y + h * .7), (xx + ww * .78, y + h * .7)], sang(m, 1.2), 2)
        else:
            for j in range(1, 4):
                L([(xx + ww * j / 4, y + 4), (xx + ww * j / 4, y + h - 4)], mau(m, .62, .58, .62), 2.5)
            for t in (.14, .84):
                R(xx, y + h * t, ww, h * .045, mau(m, .72, .68, .72), INK, 2.5)
            xk = xx + ww * (.84 if i % 2 == 0 else .16)
            O(xk, y + h * .5, 7, 7, 'c99a4e', INK, 2.5)
            O(xk, y + h * .5 + 11, 8, 10, None, '8a6a34', 3.5)


def bac(x0, x1, y, n=2, cao=20, lui=16, m='a39a88'):
    """Bậc thềm đá, y là mặt trên bậc cao nhất."""
    for i in range(n):
        a, b, yy = x0 - i * lui, x1 + i * lui, y + i * (cao + 8)
        P([(a, yy), (b, yy), (b + lui * .7, yy + 8), (a - lui * .7, yy + 8)], sang(m, 1.12), INK, 4)
        P([(a - lui * .7, yy + 8), (b + lui * .7, yy + 8), (b + lui * .7, yy + 8 + cao), (a - lui * .7, yy + 8 + cao)], mau(m, .78, .76, .82), INK, 4)
        w = b - a
        for t in (.23, .51, .78):
            L([(a + w * (t + .05 * (i % 2)), yy + 10), (a + w * (t + .05 * (i % 2)), yy + 6 + cao)], mau(m, .55, .53, .58), 2.4)


def mat_nha(x0, x1, y, h, o, tuong='voi', m=GO_DO, cot=True, nen=26, seed=3, kc=12):
    """Mặt tiền một gian nhà nhìn thẳng. y: chân tường, h: chiều cao. o: danh sách ô (loại, bề rộng tương đối).
    Loại ô: vach, song:doc|o|thoi|mo, cua:go|mo|song."""
    tong = sum(b for _, b in o)
    x = x0
    vach(x0, y - h, x1 - x0, h, tuong, seed)
    F([(x0 + 3, y - h), (x1 - 3, y - h), (x1 - 3, y - h * .80), (x0 + 3, y - h * .80)], mau({'voi': VOI, 'dat': DAT, 'go': GO, 'tre': 'b9a468'}[tuong], .70, .68, .76))
    moc = [x0]
    for loai, b in o:
        w = (x1 - x0) * b / tong
        t, _, k = loai.partition(':')
        if t == 'song':
            song(x + w * .5 - w * .33, y - h * .74, w * .66, h * .42, k or 'doc', m)
            R(x + w * .13, y - h * .27, w * .74, 9, mau(m, .85, .8, .8), INK, 3)
        elif t == 'cua':
            cua(x + kc + 14, y - h * .82, w - 2 * kc - 28, h * .82, k or 'go', m, 2 if k != 'song' or w < 260 else 4)
        x += w
        moc.append(x)
    R(x0 - 6, y - h - 2, x1 - x0 + 12, h * .09, mau(m, .82, .8, .82), INK, 4)
    L([(x0, y - h + 5), (x1, y - h + 5)], sang(m, 1.2), 2.5)
    if cot:
        for xx in moc:
            R(xx - kc, y - h + 2, 2 * kc, h - 2, m, INK, 4)
            R(xx + 1, y - h + 4, kc - 3, h - 6, bong(m), None)
            R(xx - kc + 3, y - h + 4, 3, h - 6, sang(m, 1.25), None)
            P([(xx - kc - 6, y + 2), (xx - kc - 2, y - 14), (xx + kc + 2, y - 14), (xx + kc + 6, y + 2)], '94897a', INK, 3)
    if nen:
        P([(x0 - 26, y), (x1 + 26, y), (x1 + 34, y + 8), (x0 - 34, y + 8)], 'b9ae99', INK, 4)
        R(x0 - 34, y + 8, x1 - x0 + 68, nen, '887d6d', INK, 4)
        n = int((x1 - x0) / 90)
        for i in range(1, n):
            L([(x0 - 34 + (x1 - x0 + 68) * i / n, y + 10), (x0 - 34 + (x1 - x0 + 68) * i / n, y + 6 + nen)], '665d50', 2.4)


def hang_rao(x0, x1, y, h=90, buoc=30, seed=4, m='a98d5c', nghieng=3):
    """Hàng rào tre thấp."""
    rng = Random(seed)
    for t in (.32, .72):
        L([(x0, y - h * t), (x1, y - h * t + 2)], INK, 11)
        L([(x0, y - h * t), (x1, y - h * t + 2)], mau(m, .85, .82, .8), 6)
    x = x0
    while x <= x1:
        hh = h * rng.uniform(.9, 1.08)
        with T(x, y, 1, rng.uniform(-nghieng, nghieng)):
            P([(-7, 3), (-6, -hh), (0, -hh - 9), (6, -hh), (7, 3)], m, INK, 3.5)
            F([(1, 2), (1, -hh - 3), (5, -hh + 2), (5, 2)], mau(m, .74, .7, .74))
            L([(-6, -hh * .52), (6, -hh * .52)], mau(m, .55, .5, .5), 2.4)
            L([(-6, -hh * .32), (4, -hh * .32 - 3)], 'd6c396', 3)
        x += buoc * rng.uniform(.9, 1.1)


def tuong_rao(x0, x1, y, h=150, m=VOI, mai_=True, seed=5):
    """Tường rào vôi có mái ngói nhỏ. y: chân tường."""
    vach(x0, y - h, x1 - x0, h, 'voi', seed)
    R(x0, y - h, x1 - x0, h * .17, mau(m, .72, .71, .77), None)
    R(x0, y - 30, x1 - x0, 30, '94938a', '6d6b60', 3)
    n = max(2, int((x1 - x0) / 120))
    for i in range(1, n):
        L([(x0 + (x1 - x0) * i / n, y - 28), (x0 + (x1 - x0) * i / n, y - 3)], '737469', 2.4)
    if mai_:
        ngoi(lambda u, v: (x0 - 12 + (x1 - x0 + 24) * u, y - h - 18 + 26 * v), max(6, int((x1 - x0) / 26)), 1, ti_le=.8)
        R(x0 - 14, y - h - 28, x1 - x0 + 28, 11, '585b59', INK, 3.5)
        L([(x0 - 8, y - h - 24), (x1 + 8, y - h - 24)], '898b80', 2)


def cong_tam(cx, y, w, h, m=GO_DO, mo=True, sau=None):
    """Cổng gỗ có mái ngói. y: chân cổng. sau: hàm vẽ cảnh nhìn qua cổng mở."""
    if mo and sau:
        sau()
    elif mo:
        R(cx - w / 2, y - h, w, h, '9aa07a', None)
    if not mo:
        cua(cx - w / 2, y - h, w, h, 'go', m)
    for s in (-1, 1):
        x = cx + s * (w / 2 + 14)
        R(x - 17, y - h - 6, 34, h + 6, m, INK, 5)
        R(x + 1, y - h - 4, 14, h + 2, bong(m), None)
        R(x - 13, y - h - 4, 4, h + 2, sang(m, 1.25), None)
        R(x - 23, y - 36, 46, 36, '94897a', INK, 4)
        R(x - 26, y - 42, 52, 10, 'b9ae99', INK, 3.5)
        if mo:
            xx = cx + s * w / 2
            P([(xx, y - h + 4), (xx - s * w * .17, y - h + 18), (xx - s * w * .17, y - 12), (xx, y - 2)], mau(m, .9, .86, .84), INK, 4)
            L([(xx - s * w * .085, y - h + 14), (xx - s * w * .085, y - 8)], mau(m, .6, .55, .6), 2.4)
            O(xx - s * w * .13, y - h * .48, 5, 7, 'c99a4e', INK, 2.4)
    R(cx - w / 2 - 44, y - h - 34, w + 88, 30, mau(m, .8, .76, .8), INK, 5)
    R(cx - w / 2 - 50, y - h - 10, w + 100, 12, sang(m, 1.08), INK, 4)
    dv.mai_ngoi(cx - w / 2 - 66, cx + w / 2 + 66, y - h - 34 - h * .27, y - h - 40, 26)


def den_da(x, y, k=1, m='a09a8c'):
    """Đèn đá sân chùa."""
    with T(x, y, k):
        P('-34 0 L-28 -18 28 -18 34 0', m, INK, 4)
        R(-13, -92, 26, 76, m, INK, 4)
        R(1, -90, 10, 72, bong(m), None)
        P('-30 -92 L-24 -106 24 -106 30 -92', m, INK, 4)
        R(-24, -146, 48, 40, m, INK, 4)
        R(-12, -138, 24, 26, '4c4236', INK, 3)
        P('-44 -146 Q-20 -158 -8 -178 L8 -178 Q20 -158 44 -146', m, INK, 4)
        F('4 -148 L6 -176 8 -176 Q20 -158 40 -148', bong(m))
        O(0, -184, 8, 9, m, INK, 3.5)


def dinh(cx, y, w, h, m=GO_DO):
    """Đình nhỏ trong vườn: nền đá, bốn cột, lan can, mái cong hai đầu. y: mặt nền."""
    R(cx - w * .5, y - h, w, h, 'b7bfa6', None)
    bac(cx - w * .22, cx + w * .22, y + 16, 2, 14, 12)
    P([(cx - w * .58, y), (cx + w * .58, y), (cx + w * .62, y + 10), (cx - w * .62, y + 10)], 'b9ae99', INK, 4)
    R(cx - w * .62, y + 10, w * 1.24, 22, '887d6d', INK, 4)
    return_ = []
    for t in (-.27, .27):
        R(cx + w * t - 6, y - h, 12, h - 6, mau(m, .8, .78, .8), INK, 3.5)
    for s in (-1, 1):
        a, b = sorted((cx + s * w * .5, cx + s * w * .2))
        for o, d in ((46, 7), (14, 5)):
            L([(a, y - o), (b, y - o)], INK, d + 5)
            L([(a, y - o), (b, y - o)], m, d)
        for i in range(1, 5):
            L([(a + (b - a) * i / 5, y - 46), (a + (b - a) * i / 5, y - 14)], INK, 7)
            L([(a + (b - a) * i / 5, y - 46), (a + (b - a) * i / 5, y - 14)], m, 3)
    for t in (-.5, .5):
        x = cx + w * t
        R(x - 11, y - h, 22, h, m, INK, 4)
        R(x + 1, y - h + 2, 8, h - 4, bong(m), None)
        R(x - 16, y - 14, 32, 14, '94897a', INK, 3.5)
    R(cx - w * .56, y - h - 6, w * 1.12, 22, mau(m, .82, .8, .82), INK, 4)
    song(cx - w * .46, y - h + 20, w * .92, 24, 'doc', m, 'b7bfa6', nk=3)
    dv.mai_ngoi(cx - w * .62, cx + w * .62, y - h - h * .52, y - h - 6, 40)
    O(cx, y - h - h * .52 - 28, 13, 15, 'c99a4e', INK, 4)


def chau_cay(x, y, k=1, m='7fa59b', seed=3, hoa_=None):
    """Chậu sứ trồng cây bụi, có thể nở hoa."""
    from canh_vat import bui_gan, bui_hoa
    with T(x, y, k):
        O(6, 1, 84, 12, '806952', None)
    (bui_hoa(x, y - 84 * k, 74 * k, seed, hoa_, 1.0 * k) if hoa_ else bui_gan(x, y - 84 * k, 78 * k, seed))
    with T(x, y, k):
        R(-36, -14, 72, 15, mau(m, .72, .74, .78), INK, 4)
        P('-60 -86 Q-68 -30 -34 -12 Q-8 -6 34 -12 Q68 -30 60 -86', m, INK, 5)
        F('58 -84 Q64 -32 32 -14 Q12 -10 -4 -12 Q30 -34 26 -84', mau(m, .7, .72, .78))
        P('-68 -94 Q0 -84 68 -94 L66 -78 Q0 -66 -66 -78', sang(m, 1.12), INK, 4)
        L('-50 -50 Q0 -36 50 -50', mau(m, .6, .64, .7), 3)
        L('-46 -44 Q-40 -30 -30 -24', sang(m, 1.3), 3)


def chum_vai(x, y, k=1, m='8b6a52', nap=True):
    """Chum sành."""
    with T(x, y, k):
        O(5, 1, 54, 10, '806952', None)
        P('-30 0 Q-62 -40 -48 -84 L-34 -100 34 -100 48 -84 Q62 -40 30 0', m, INK, 5)
        F('6 -2 Q40 -44 26 -98 L34 -100 48 -84 Q62 -40 30 0', mau(m, .7, .68, .74))
        L('-44 -70 Q0 -58 44 -70', mau(m, .62, .58, .6), 3)
        L('-42 -56 Q-44 -36 -34 -20', sang(m, 1.3), 3)
        O(0, -100, 36, 9, '9a7450' if nap else '3c2f27', INK, 4)
        if nap:
            O(0, -106, 8, 5, '7a583e', INK, 3)


def go_boi(x, y, k=1):
    """Đống củi."""
    with T(x, y, k):
        for r, n in ((0, 5), (1, 4), (2, 3)):
            for i in range(n):
                O(10 + r * 13 + i * 26, -12 - r * 22, 13, 12, 'b08a62', INK, 3)
                O(10 + r * 13 + i * 26, -12 - r * 22, 6, 5, None, '7d5d42', 2)
