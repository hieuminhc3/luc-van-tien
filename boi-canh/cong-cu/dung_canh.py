"""Khung dựng một bối cảnh: trời, núi, đất, đường, nước, các kiểu ánh sáng và lệnh xuất ảnh.

Mỗi ve.py khai một hàm ve(kieu) vẽ tranh ban ngày và bảng {tên biến thể: hàm ánh sáng}, rồi gọi chay().
Chạy: python -B ve.py [tên biến thể ...] [--thu <thư mục>]   (--thu xuất kèm bản đặt thử hai nhân vật)
"""
from math import cos, sin, pi
from pathlib import Path
from random import Random
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from net import INK
from anh_sang import hau_ky
import do_vat as dv
from do_vat import P, L, F, O, R, T, mau, bong, sang, may, bui
from canh_vat import *
from canh_vat import _muot

GOC = Path(__file__).resolve().parents[1]
SANG = np.array([.299, .587, .114], dtype='f')


# ---------------------------------------------------------------- trời và cảnh xa
DAI_TROI = {'chieu': ('b9aeb6', 'cdbbb0', 'dfcaae'), 'binh-minh': ('b4c0c4', 'd3c7bd', 'ead3ba')}


def troi(kieu='ngay', mays=((560, 128, .82), (1395, 96, -.66), (1010, 214, .55)), trang=None, mt=None, sao=95, seed=40,
         chan=520):
    """Ba dải trời phẳng. trang=(x,y,r), mt=(x,y,r): trăng, mặt trời vẽ sau mây núi như thật."""
    m = DAI_TROI.get(kieu, ('a8c4c0', 'b9ccc0', 'c9d3bf'))
    R(-5, -5, 1930, 1090, m[0], None)
    F(f'0 236 Q420 196 900 226 Q1390 262 1920 190 L1920 {chan} 0 {chan}', m[1])
    F(f'0 318 Q520 286 1010 304 Q1480 326 1920 282 L1920 {chan} 0 {chan}', m[2])
    if kieu == 'u-am':
        may_nang()
        return
    if kieu.startswith('dem'):
        rng = Random(seed)
        for _ in range(sao):
            x, y = rng.uniform(0, 1920), 320 * rng.random() ** 1.25
            if not trang or abs(x - trang[0]) > trang[2] * 2.6 or abs(y - trang[1]) > trang[2] * 2.2:
                O(x, y, *[rng.choice([1.3, 1.3, 1.7, 1.7, 2.4])] * 2, 'ffffff', None)
        if trang:
            O(*trang[:2], trang[2], trang[2], 'ffffff', None)
    if kieu in ('chieu', 'binh-minh') and mt:
        O(*mt[:2], mt[2], mt[2], 'ffe9d6', None)
    for x, y, k in mays:
        may(x, y, k)


def nui_xa(seed=11, day=500, nhat='b3c2b6', dam='9db09c', cao=1.0, x0=-40):
    """Hai lớp núi đá nhọn xen hai dải sương."""
    rng = Random(seed)
    a = [(x + rng.randint(-60, 60), day - rng.randint(170, 330) * cao, rng.randint(170, 260)) for x in range(80, 1960, 270)]
    b = [(x + rng.randint(-70, 70), day - rng.randint(110, 230) * cao, rng.randint(150, 240)) for x in range(0, 1960, 330)]
    dinh_nui(a, day, nhat, seed)
    suong(x0, 1960, day - 100, day + 30, 'cdd6c5', seed + 1)
    dinh_nui(b, day + 20, dam, seed + 2, 2)
    suong(x0, 1960, day - 46, day + 60, 'c3cdb6', seed + 3)


def rung_xa(y, x0=-20, x1=1940, seed=5, thong=.5, k=1, ms=('8b9d7b', '94a57c', '829676'), mt=('7d9276', '728a69', '879b7b'), day=80):
    """Dải rừng: thông xen bụi tròn, chân lấp bằng màu đồi."""
    rng = Random(seed)
    x = x0
    while x < x1:
        if rng.random() < thong:
            thong_xa(x, y + rng.randint(4, 14) * k, rng.randint(66, 120) * k, rng.choice(mt))
        else:
            bui(x, y - 10 * k + rng.randint(-6, 12), rng.uniform(.5, .95) * k, rng.choice(ms), None, 2.5)
        x += rng.randint(26, 52) * k
    R(x0 - 20, y + 16 * k, x1 - x0 + 60, day, ms[0], None)


def ngan(x, y, k=1, m='77824c'):
    L([(x - 7 * k, y - 6 * k), (x - 2 * k, y), (x, y - 10 * k), (x + 3 * k, y), (x + 9 * k, y - 5 * k)], m, 2)


def dong_co(y0, m='98a062', m2='858f58', seed=3, y1=1090, n=80):
    """Đồng cỏ phẳng tới chân trời, vài dải sẫm và nhánh cỏ."""
    rng = Random(seed)
    R(-10, y0, 1940, y1 - y0, m, None)
    for j in range(4):
        y = y0 + (y1 - y0) * (.08 + .2 * j)
        x = rng.randint(-100, 900)
        w = rng.randint(500, 1100)
        F(f'{x} {y} Q{x+w*.5} {y-14} {x+w} {y+4} Q{x+w*.6} {y+20+12*j} {x} {y}', m2)
    for _ in range(n):
        y = y0 + 12 + (y1 - y0) * rng.random() ** 1.6
        ngan(rng.uniform(0, 1920), y, .7 + (y - y0) / 300, mau(m, .78, .8, .8))


def nui_doi(diem, day, m, net_m=None):
    """Đồi trải ngang: diem là chuỗi đường cong mép trên."""
    P(f'{diem} L1960 {day} L-40 {day}', m, None)
    L(diem, net_m or mau(m, .7, .72, .75), 3)


# ---------------------------------------------------------------- mặt đất, đường
def noi(D, y):
    ys = [p[0] for p in D]
    return float(np.interp(y, ys, [p[1] for p in D])), float(np.interp(y, ys, [p[2] for p in D]))


def duong(D, m='d3b692', vet=(-.36, .30), seed=77, y_soi=600):
    """Đường đất theo trục D: (y, tâm x, nửa bề rộng), từ xa tới gần."""
    rng = Random(seed)
    y0 = D[0][0]
    def doc(u): return _muot([(c + u * w, y) for y, c, w in D])
    def mep(u): return [(x + rng.uniform(-13, 13) * max(0, (y - y0 - 70) / 560), y) for x, y in doc(u)]
    tr, ph = mep(-1), mep(1)
    P(tr + ph[::-1], m, None)
    F(tr + [(x + (y - y0) * .055, y) for x, y in tr][::-1], mau(m, .88, .85, .81))
    F(ph + [(x - (y - y0) * .04, y) for x, y in ph][::-1], mau(m, .93, .91, .88))
    for q in (tr, ph):
        L(q, '7d6444', 3)
    for u in vet or ():
        a, c = doc(u - .045), doc(u + .045)
        F(a + c[::-1], mau(m, .96, .95, .94))
        for p, q in [(600, 690), (712, 820), (858, 930), (985, 1100)]:
            L([v for v in a if p < v[1] < q] or [(-9, -9), (-9, -9)], mau(m, .85, .82, .84), 2.5)
            L([v for v in c if p + 30 < v[1] < q + 22] or [(-9, -9), (-9, -9)], sang(m, 1.06), 2)
    soi(lambda y: noi(D, y), max(y_soi, y0 + 40), m, seed)


def soi(tam, y0, m='d3b692', seed=77, n=90, y1=1078):
    """Mảng đất, sỏi, vết nứt rải trong vùng tam(y) = (tâm, nửa bề rộng)."""
    rng = Random(seed)
    for _ in range(n // 3):
        y = rng.uniform(y0 + 60, y1)
        c, w = tam(y)
        k = (y - 435) / 420
        O(c + rng.uniform(-.8, .8) * w, y, rng.uniform(22, 62) * k, rng.uniform(2.5, 6) * k,
          rng.choice([mau(m, .96, .95, .94), sang(m, 1.04)]), None)
    for _ in range(n):
        y = y0 + (y1 - y0) * rng.random() ** .8
        c, w = tam(y)
        k = (y - 435) / 480
        O(c + rng.uniform(-.92, .92) * w, y, rng.uniform(3, 10) * k, rng.uniform(1.4, 3.6) * k,
          rng.choice([mau(m, .83, .79, .75), mau(m, .87, .84, .81)]), None)
    for _ in range(5):
        y = rng.uniform(y0 + 130, y1 - 20)
        c, w = tam(y)
        with T(c + rng.uniform(-.7, .7) * w, y, .5 + (y - y0) / 700):
            L('0 0 L26 8 40 3 66 13', mau(m, .85, .82, .8), 2.5)
            L('40 3 L52 -6', mau(m, .85, .82, .8), 2.5)


def san_dat(y0, m='d3b692', seed=77, n=90):
    """Sân đất nện phủ kín từ y0 xuống."""
    R(-10, y0, 1940, 1100 - y0, m, None)
    F(f'-10 {y0} L1930 {y0} 1930 {y0+26} Q960 {y0+40} -10 {y0+26}', mau(m, .87, .84, .84))
    soi(lambda y: (960, 960), y0 + 20, m, seed, n)


def ven(D, seed=29, bo=None, y0=None, day=1.0, k0=1.0):
    """Cỏ bám hai mép đường. bo(x, y) trả True thì bỏ khóm đó."""
    rng = Random(seed)
    ds, y = [], y0 or D[0][0] + 80
    g = D[0][0]
    while y < 1075:
        c, w = noi(D, y)
        k = (y - g) / 520 * k0
        for u in (-1, 1):
            x = c + u * w + rng.uniform(-14, 14) * k
            if -30 < x < 1950 and rng.random() < .82 * day and not (bo and bo(x, y)):
                ds.append((y, x, max(.12, k * rng.uniform(.62, 1.05)), rng.choice([0, 0, 1, 2]) if y > g + 200 else 1))
        y += 24 + 22 * k
    for y, x, k, m in sorted(ds):
        co(x, y, k, rng.uniform(-6, 6), m)


def bong_phang(da_giac=(), tron=(), he=(.80, .78, .83)):
    """Bóng đổ cạnh cứng trên mặt đất: nhân màu trong các đa giác và elip (x, y, rx, ry)."""
    b = dv._G.b
    mn = Image.new('L', b.img.size)
    d = ImageDraw.Draw(mn)
    for p in da_giac:
        d.polygon([b.map(*q) for q in p], fill=255)
    for x, y, a, c in tron:
        d.ellipse([*b.map(x - a, y - c), *b.map(x + a, y + c)], fill=255)
    hop = mn.getbbox()
    if not hop:
        return
    p = np.asarray(b.img.crop(hop)).astype('f')
    m = (np.asarray(mn.crop(hop)) > 127)[:, :, None]
    b.img.paste(Image.fromarray(np.where(m, np.minimum(255, p * np.array(he, dtype='f')), p).astype('uint8')), hop[:2])
    b.draw = ImageDraw.Draw(b.img)


def bong_tan(x0, x1, y0, y1, seed=18, n=34):
    """Bóng tán lá lốm đốm."""
    rng = Random(seed)
    bong_phang(tron=[(rng.uniform(x0, x1), rng.uniform(y0, y1), w, w * .17) for w in [rng.uniform(26, 84) for _ in range(n)]])


def la_rung(ds, seed=9, loai=(3, 0)):
    rng = Random(seed)
    for x, y in ds:
        O(x + 12, y + 5, 15, 3, 'a88b69', None)
        la(x, y, rng.uniform(.4, .56), rng.uniform(-20, 30), rng.choice(loai))


# ---------------------------------------------------------------- nước
def nuoc(y0, y1=1090, m='8fb0ab', seed=6, n=90, loe=None):
    """Mặt nước phẳng: dải sẫm nhạt theo chiều sâu, gợn nằm ngang to dần. loe=(x, nửa rộng): vệt sáng phản chiếu."""
    rng = Random(seed)
    R(-10, y0, 1940, y1 - y0, m, None)
    h = y1 - y0
    for a, b, k in [(0, .07, 1.10), (.07, .2, 1.05), (.52, .78, .95), (.78, 1.01, .90)]:
        R(-10, y0 + h * a, 1940, h * (b - a) + 1, mau(m, k, k, k), None)
    for t in (.2, .52, .78):
        s, x = f'-20 {y0+h*t}', -20
        while x < 1960:
            w = rng.randint(120, 320)
            s += f' Q{x+w*.5} {y0+h*t+rng.choice([-1, 1])*(4+12*t)} {x+w} {y0+h*t}'
            x += w
        k = {.2: 1.0, .52: .95, .78: .90}[t]
        F(s + f' L1960 {y0+h*t+18*t+4} L-20 {y0+h*t+18*t+4}', mau(m, k, k, k))
    def gon(x, y, w, c, d):
        c1 = w * .09
        L(f'{x-w} {y} Q{x-w*.5} {y-c1} {x} {y} Q{x+w*.5} {y+c1} {x+w} {y}', c, d)
    for _ in range(n):
        t = rng.random() ** 1.35
        y = y0 + 6 + h * t
        gon(rng.uniform(0, 1920), y, rng.uniform(14, 40) * (.6 + 2.6 * t), rng.choice([sang(m, 1.16), sang(m, 1.1), mau(m, .82, .84, .86)]),
            2 + 1.2 * t)
    if loe:
        for _ in range(int(n * .7)):
            t = rng.random()
            y = y0 + 3 + h * t
            w = rng.uniform(10, 34) * (1 + 1.6 * t)
            x = loe[0] + rng.gauss(0, 1) * loe[1] * (.35 + .8 * t)
            F(f'{x-w} {y} Q{x} {y-4-3*t} {x+w} {y} Q{x} {y+4+3*t} {x-w} {y}', 'fbf4e2')


# ---------------------------------------------------------------- ánh sáng
def _f(im): return np.asarray(im).astype('f')


def _anh(p): return Image.fromarray(np.clip(np.asarray(p).round(), 0, 255).astype('uint8'))


def ngay(im): return hau_ky(im)


def chieu(mt=(944, 346), manh=1.0):
    """Ánh cam. mt: tâm nắng loang; None thì chỉ nhuộm đều."""
    def f(im):
        p = _f(im) * np.array([1.10, .835, .60], dtype='f')
        y, x = np.ogrid[:1080, :1920]
        if mt:
            p += (np.exp(-((y - mt[1] - 14) / 170) ** 2) * .55 * manh)[:, :, None] * np.array([26, 4, -10], dtype='f') * np.ones((1, 1920, 1), dtype='f')
            p += (np.exp(-np.hypot((x - mt[0]) / 430, (y - mt[1]) / 260) ** 2) * manh)[:, :, None] * np.array([44, 22, 8], dtype='f')
        return dv.chot(p)
    return f


def binh_minh(mt=None, chan=400):
    """Rạng đông: hồng nhạt, sương sáng ở chân trời."""
    def f(im):
        p = _f(im)
        lum = (p @ SANG)[:, :, None]
        p = (p * .88 + lum * .12) * np.array([1.02, .885, .83], dtype='f')
        y, x = np.ogrid[:1080, :1920]
        p += np.exp(-((y - chan) / 190) ** 2)[:, :, None] * np.array([30, 15, 8], dtype='f') * np.ones((1, 1920, 1), dtype='f')
        if mt:
            p += np.exp(-np.hypot((x - mt[0]) / 420, (y - mt[1]) / 260) ** 2)[:, :, None] * np.array([36, 22, 10], dtype='f')
        return dv.chot(p)
    return f


def mua_xien(anh, seed=88, lop=((230, (26, 48), 1, 58), (150, (52, 90), 1.5, 74), (52, (100, 160), 2.2, 84))):
    rng, s = Random(seed), 2
    mn = Image.new('L', (1920 * s, 1080 * s))
    d = ImageDraw.Draw(mn)
    for n, dai, day, mo in lop:
        for _ in range(n):
            u, v, l = rng.uniform(-40, 2000), rng.uniform(-80, 1080), rng.uniform(*dai)
            d.line([(u * s, v * s), ((u - l * .30) * s, (v + l) * s)], mo, round(day * s))
    return Image.composite(Image.new('RGB', anh.size, '#dfe7e6'), anh, mn.resize((1920, 1080), Image.Resampling.LANCZOS))


def u_am(mua=False, den=(), he=(.70, .765, .80)):
    """Xám u ám, có thể kèm mưa và vài ngọn đèn ấm."""
    def f(im):
        g = _f(im)
        lum = (g @ SANG)[:, :, None]
        p = (g * .70 + lum * .30) * np.array(he, dtype='f')
        p = _den(p, g, den)
        anh = dv.chot(p)
        return mua_xien(anh) if mua else anh
    return f


def hoang_tan(im): return hau_ky(im, 'hoang-tan')


def _den(a, p, den):
    """Quầng ấm quanh từng nguồn sáng (x, y, bán kính, cường độ). Lửa giữ nguyên màu."""
    y, x = np.ogrid[:1080, :1920]
    for u, v, r, c in den:
        d = np.hypot(x - u, y - v)
        g = (np.exp(-(d / r) ** 2) * c)[:, :, None]
        a = a + g * (p * np.array([.62, .38, .02], dtype='f') + np.array([16, 6, 0], dtype='f'))
        a = a + (np.exp(-d / (r * .16)) * c)[:, :, None] * np.array([70, 44, 14], dtype='f')
        m = (d < r * .4) & (p[:, :, 0] > 225) & (p[:, :, 1] > 150) & (p[:, :, 2] < 200)
        a[m] = p[m]
    return a


def dem(trang=None, den=(), he=(.381, .495, .774), loa=330, san=600, tia=()):
    """Đêm. trang=(x,y,r) khớp trăng vẽ trong troi(). den: đèn, bếp. tia: đa giác vệt trăng hắt xuống sàn."""
    def f(im):
        g = _f(im)
        p = g * np.array(he, dtype='f')
        y, x = np.ogrid[:1080, :1920]
        if tia:
            mn = Image.new('L', (1920, 1080))
            for q in tia:
                ImageDraw.Draw(mn).polygon(q, fill=255)
            p += (_f(mn) / 255)[:, :, None] * (g * np.array([.10, .13, .16], dtype='f') + 6)
        sao = np.clip((g.min(2) - 240) / 14, 0, 1)
        if trang:
            a, b, r = trang
            d = np.hypot(x - a, y - b)
            ngoai = np.clip(d - r + .5, 0, 1)
            p += (np.exp(-np.maximum(0, d - r) / 54) * ngoai)[:, :, None] * np.array([42, 41, 28], dtype='f')
            p += (np.exp(-(d / loa) ** 2) * ngoai)[:, :, None] * np.array([20, 21, 15], dtype='f')
            p += (np.exp(-((x - a) / 465) ** 2 - ((y - 864) / 210) ** 2) * np.clip((y - san) / 36, 0, 1))[:, :, None] * np.array([13, 16, 20], dtype='f')
            t = (sao * (d <= r + 1))[:, :, None]
            p = p * (1 - t) + np.array([224, 216, 204]) * t
            sao = sao * (d > r + 1)
        t = (sao * (y < 1080))[:, :, None] * .85
        p = p * (1 - t) + np.array([206, 212, 220]) * t
        return dv.chot(_den(p, g, den))
    return f


# ---------------------------------------------------------------- xuất
LOC = {'dem': (.84, .86), 'u-am': (.93, .84), 'hoang-tan': (.93, .84)}


def dat_thu(im, kieu='ngay', cho=((730, False), (1190, True)), k=1.0):
    """Đặt thử hai nhân vật mẫu cao 41% khung, gấu áo ở 86%."""
    im = im.convert('RGBA')
    for ten, (x, lat) in zip(['nam-mau', 'nu-mau'], cho):
        nv = Image.open(GOC.parent / 'nhan-vat' / ten / f'{ten}_bt.png').convert('RGBA')
        nv = nv.crop(nv.getchannel('A').getbbox())
        h = round(443 * k)
        nv = nv.resize((round(nv.width * h / nv.height), h), Image.Resampling.LANCZOS)
        if lat:
            nv = nv.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        sg, bh = LOC.get('dem' if kieu.startswith('dem') else kieu, (1, 1))
        a = nv.getchannel('A')
        nv = ImageEnhance.Color(ImageEnhance.Brightness(nv.convert('RGB')).enhance(sg)).enhance(bh)
        nv.putalpha(a)
        bg = Image.new('L', im.size)
        ImageDraw.Draw(bg).ellipse((x - nv.width * .55, 916, x + nv.width * .55, 942), fill=72)
        im.paste((0, 0, 0, 255), (0, 0), bg.filter(ImageFilter.GaussianBlur(6)))
        im.alpha_composite(nv, (x - nv.width // 2, 929 - h))
    return im.convert('RGB')


def chay(tep, ve, ban, nen='d5bf9b'):
    """Vẽ và xuất các biến thể vào thư mục chứa ve.py. Biến thể vẽ giống nhau thì chỉ vẽ một lần."""
    noi_luu = Path(tep).resolve().parent
    thu = Path(sys.argv[sys.argv.index('--thu') + 1]) if '--thu' in sys.argv else None
    chon = [k for k in ban if k in sys.argv[1:]] or list(ban)
    for ten in chon:
        dv.moi(nen)
        ve(ten)
        anh = ban[ten](mau_ngay(dv.xuat()))
        anh.save(noi_luu / f'{noi_luu.name}_{ten}.png', compress_level=4)
        if thu:
            dat_thu(anh, ten).save(thu / f'{noi_luu.name}_{ten}.png')
        a = np.asarray(anh, dtype='f')
        print(f'{noi_luu.name}_{ten}: sáng {float((a @ SANG).mean()):.0f}, bão hoà {float((1 - a.min(2) / a.max(2).clip(1)).mean()) * 100:.0f}%')
