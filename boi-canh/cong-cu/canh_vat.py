"""Cây, đá, núi, sương, mưa, mái ngói dùng chung, tách từ duong-nui (đã duyệt) và san-vuon-mau.
Gọi do_vat.moi() trước khi vẽ. Toạ độ trên khung 1920x1080.
"""
from math import cos, sin, pi
from random import Random
import numpy as np
from PIL import Image
from net import INK
import do_vat as dv
from do_vat import P, L, F, O, R, T, mau, bong, sang, may, bui


def dinh_nui(dinh, day, m, seed, d=0):
    """Dãy núi đá nhọn. dinh: (x, y_đỉnh, nửa bề rộng). Sườn phải là mảng bóng cứng."""
    rng = Random(seed)
    toi, net = mau(m, .90, .92, .95), mau(m, .74, .76, .79)
    for x, t, w in dinh:
        h = day - t
        trai = [(x - w * a + rng.uniform(-.035, .035) * w, t + h * b)
                for a, b in [(1, 1), (.72, .74), (.6, .52), (.4, .38), (.3, .2), (.13, .1), (.07, .015)]]
        phai = [(x + w * a + rng.uniform(-.035, .035) * w, t + h * b)
                for a, b in [(.08, .02), (.18, .14), (.34, .24), (.42, .42), (.62, .55), (.76, .78), (1, 1)]]
        P(trai + phai, m, None)
        song = [(x + w * a, t + h * b) for a, b in
                [(.02, .01), (-.03, .14), (.09, .25), (.01, .42), (.17, .55), (.08, .74), (.24, 1)]]
        F(song + phai[::-1], toi)
        # Vài mảng khe đá ở sườn sáng
        for a, b, c in [(-.2, .3, .16), (-.38, .5, .2), (-.12, .56, .22)]:
            px, py = x + w * a, t + h * b
            F([(px, py), (px + w * .05, py + h * c * .7), (px + w * .02, py + h * c * 1.7),
               (px - w * .05, py + h * c * 1.5), (px - w * .01, py + h * c * .8)], toi)
        if d:
            L(trai + phai, net, d)


def suong(x0, x1, y, day, m, seed):
    """Dải sương phẳng, mép trên lượn như mây."""
    rng = Random(seed)
    s, x = f'M{x0} {y}', x0
    while x < x1:
        w = rng.randint(90, 210)
        s += f' Q{x+w*.45:.0f} {y-rng.randint(16, 40)} {x+w} {y+rng.randint(-5, 7)}'
        x += w
    F(s + f' L{x} {day} L{x0} {day}', m)


def thong_xa(x, y, h, m):
    """Cây thông nhỏ ở xa, ba tầng tán."""
    net = mau(m, .66, .68, .68)
    L([(x, y), (x, y - h * .4)], mau(m, .7, .6, .55), max(2, h * .06))
    for a, b, w in [(.12, .52, .30), (.36, .74, .23), (.6, 1, .16)]:
        w *= h
        P([(x - w, y - h * a), (x - w * .45, y - h * (a + (b - a) * .45)), (x, y - h * b),
           (x + w * .45, y - h * (a + (b - a) * .45)), (x + w, y - h * a),
           (x + w * .3, y - h * a + h * .035), (x - w * .4, y - h * a + h * .02)], m, net, 2)
        F([(x + w * .08, y - h * b), (x + w * .45, y - h * (a + (b - a) * .45)), (x + w, y - h * a),
           (x + w * .15, y - h * a + 1)], mau(m, .8, .83, .86))


def mom_da(x0, x1, dinh, day, seed, m='a08b73', net=INK, d=5, nghieng=0, song=.56):
    """Một mỏm đá đứng: mặt trái sáng, mặt phải bóng cứng, sống đá gãy khúc ở giữa."""
    rng = Random(seed)
    w, h = x1 - x0, day - dinh
    n = max(4, int(h / 75))
    def canh(x, r):
        return [(x + nghieng * (1 - j / n) + (rng.uniform(-r, r) if 0 < j < n else 0),
                 dinh + h * (.09 + .91 * j / n) + (rng.uniform(-14, 14) if 0 < j < n else 0)) for j in range(n + 1)]
    trai, phai = canh(x0, w * .07), canh(x1, w * .09)
    tl, tr = trai[0], phai[0]
    dx = x0 + w * song + nghieng
    tran = [(tl[0] + w * .12, dinh + h * .035), (dx - w * .22, dinh + 6), (dx, dinh),
            (dx + w * .2, dinh + h * .028), (tr[0] - w * .06, dinh + h * .06)]
    P(trai[::-1] + tran + phai, m, None)
    toi, vua = mau(m, .69, .67, .73), mau(m, .86, .85, .88)
    # Sống đá phân hai mặt: dốc dài xuống phải rồi hụt ngắn vào trái, không đều nhịp
    sd, t, lech = [(dx, dinh)], 0, 0
    while t < .93:
        t = min(.96, t + rng.uniform(34, 118) / h)
        lech = min(.2, lech + rng.uniform(.03, .13))
        sd.append((dx - nghieng * t + lech * w, dinh + h * t))
        t += rng.uniform(5, 15) / h
        lech = max(-.2, lech - rng.uniform(.08, .26))
        sd.append((dx - nghieng * t + lech * w, dinh + h * t))
    sd.append((dx - nghieng + lech * w, day))
    F(sd + phai[::-1] + tran[:2:-1], toi)
    # Mặt trên hứng nắng
    F([tl] + tran[:3] + [(dx - w * .06, dinh + h * .06 + 8), (tl[0] + w * .2, dinh + h * .085 + 8)], sang(m, 1.13))
    # Gờ tầng trên sườn sáng: vết ngang, dưới gờ có bóng mỏng
    for j in range(1, n * 2):
        if rng.random() < .62:
            y = dinh + h * (j + rng.uniform(-.3, .3)) / (n * 2)
            if y < dinh + h * .14:
                continue
            x = x0 + nghieng * (1 - (y - dinh) / h) + w * rng.choice([.02, .02, .14, .24])
            a, c = w * rng.uniform(.14, .32), rng.uniform(9, 26)
            F([(x, y), (x + a * .55, y + 4), (x + a, y - 3), (x + a * .86, y + c * .5), (x + a * .5, y + c), (x + a * .2, y + c * .6)], vua)
            L([(x, y), (x + a * .55, y + 4), (x + a, y - 3)], mau(m, .56, .52, .56), 2.6)
    # Phiến nhô bắt sáng trong mặt tối
    for j in range(1, n):
        if rng.random() < .7:
            y = dinh + h * (j + rng.uniform(0, .5)) / n
            x = x0 + nghieng * (1 - (y - dinh) / h) + w * rng.uniform(.74, .82)
            c = h / n * rng.uniform(.5, .9)
            F([(x, y), (x + w * .09, y + 8), (x + w * .12, y + c * .7), (x + w * .04, y + c), (x + w * .02, y + c * .4)], mau(m, .79, .77, .82))
    # Khe nứt
    nt = mau(m, .5, .46, .5)
    for _ in range(max(2, n // 2)):
        x, y = x0 + w * rng.uniform(.2, .85), dinh + h * rng.uniform(.18, .8)
        p = [(x, y)]
        for _ in range(4):
            x, y = x + rng.uniform(-.09, .09) * w, y + rng.uniform(16, 38) * min(1, h / 420)
            p.append((x, y))
        L(p, nt, 2.8)
        L([p[2], (p[2][0] + w * .1, p[2][1] + 11)], nt, 2.4)
    L(trai[::-1] + tran + phai, net, d)
    return tran


def co(x, y, k=1, g=0, m=0):
    sg, tm, nt = [('788343', '4e5c32', '403e25'), ('8b9654', '667142', '4c5030'), ('a79e59', '7d8145', '6b6340')][m]
    with T(x, y, k, g):
        P('-42 0 Q-52 -19 -68 -22 Q-39 -21 -30 -6 Q-41 -36 -57 -43 Q-28 -41 -13 -16 Q-20 -45 -9 -64 '
          'Q-13 -37 2 -21 Q10 -49 36 -57 Q17 -41 16 -15 Q33 -37 63 -31 Q41 -26 31 -8 Q49 -19 62 -12 Q44 -11 41 0',
          sg, nt, 3)
        F('-43 -2 Q-29 -8 -20 -1 Q-19 -13 -27 -21 Q-10 -12 -9 -4 L-4 -26 6 -5 22 -19 18 -4 37 -10 39 -2', tm)


def tang(x, y, k=1, g=0, m='998770'):
    """Tảng đá rời ven đường."""
    with T(x, y, k, g):
        P('-57 -5 L-43 -43 -12 -60 20 -56 52 -32 63 -8 27 2 -33 0', m, INK, 4)
        F('63 -8 L27 2 -33 0 -29 -4 6 -14 12 -34 2 -57 20 -56 52 -32', mau(m, .70, .68, .82))
        F('-43 -43 L-12 -60 1 -57 7 -41 -20 -34', sang(m, 1.13))
        L('-30 -24 L-16 -20 -11 -8', mau(m, .62, .58, .62), 2.5)
        L('26 -40 L34 -28 31 -16', mau(m, .5, .46, .55), 2.5)


def day_leo(x, y, dai, seed):
    rng = Random(seed)
    p = [(x + 9 * sin(j * .7 + seed) + j * .8, y + j * 9) for j in range(int(dai / 9))]
    L(p, '4b4a2c', 3)
    for j, (u, v) in enumerate(p[1:]):
        with T(u, v, rng.uniform(.7, 1.15), (35 if j % 2 else 145) + rng.randint(-20, 20)):
            P('0 0 Q8 -11 24 -5 Q27 2 21 8 Q8 11 0 0', rng.choice(['788343', '66763b', '8b9654']), '444527', 2)
            L('3 1 L17 1', '4e5c32', 1.8)


def la(x, y, k, g, loai=0):
    sg, tm, nt = [('929648', '656f39', '494828'), ('6f833e', '485d33', '343c22'), ('83924c', '536839', '3b462a'),
                  ('b0a552', '7f7a3c', '5a5230'), ('4e6c48', '344e37', '292f22')][loai]
    with T(x, y, k, g):
        P('0 0 Q14 -17 46 -5 Q58 -1 60 1 Q40 13 24 11 Q8 9 0 0', sg, nt, 2.4)
        F('2 1 Q24 -1 58 1 Q40 12 24 10 Q9 8 2 1', tm)


def nhanh(d, w, m='7a4c37'):
    L(d, INK, w + 6)
    L(d, m, w)


def chum(x, y, r, seed, n=None, xoe=1.0):
    """Chùm lá: lá sẫm lót sau, lá sáng phía trên bên trái."""
    rng = Random(seed)
    n = n or int(r * .62)
    for lop, loai in ((0, [4, 1]), (1, [1, 2, 2]), (2, [0, 2, 0, 3])):
        for _ in range(int(n * (.42, .36, .3)[lop])):
            a = rng.uniform(-pi, pi)
            q = rng.random() ** .5 * (1, .82, .62)[lop]
            u, v = x + cos(a) * r * q - lop * r * .09, y + sin(a) * r * .66 * q - lop * r * .1
            huong = a * 57.3 * .55 + (35 if cos(a) > 0 else 145) * .45 + rng.uniform(-28, 28)
            la(u, v, rng.uniform(.62, .98) * xoe, huong, rng.choice(loai))


def bui_gan(x, y, r, seed):
    """Bụi rậm gần: cành khẳng khiu rồi lá."""
    rng = Random(seed)
    for _ in range(11):
        a = rng.uniform(-2.8, -.34)
        q = r * rng.uniform(.75, 1.12)
        L(f'{x} {y} Q{x+cos(a)*q*.3:.0f} {y+sin(a)*q*.7:.0f} {x+cos(a)*q:.0f} {y+sin(a)*q*.8:.0f}', '4a3526', 4)
    for lop, loai in ((0, [4, 1]), (1, [1, 2]), (2, [2, 0])):
        for _ in range(int(r * (.36, .32, .26)[lop])):
            a = rng.uniform(-pi, 0)
            q = r * rng.random() ** .5 * (1, .88, .7)[lop]
            u, v = x + cos(a) * q - lop * 5, y - 8 + sin(a) * q * .74 - lop * 4
            la(u, v, rng.uniform(.6, 1) * (.55 + r / 220), a * 57.3 + rng.uniform(-34, 34), rng.choice(loai))


def song_mua(x, y, k):
    """Vòng nước do hạt mưa rơi."""
    n = 26
    for q in (1, .5):
        L([(x + 26 * k * q * cos(i * 2 * pi / n), y + 6.5 * k * q * sin(i * 2 * pi / n)) for i in range(n + 1)], 'dbe3dc', 2)


def _muot(p):
    """Làm trơn Catmull-Rom."""
    q = [p[0]] + p + [p[-1]]
    ra = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for j in range(8):
            t = j / 8
            ra.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t
                                  + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    return ra + [p[-1]]


def mau_ngay(im):
    """Nâng các mảng sáng vừa, cùng đường cong với bối cảnh mẫu."""
    p = np.array(im, dtype='f')
    lum = (p @ np.array([.299, .587, .114], dtype='f'))[:, :, None]
    k = np.interp(lum, [0, 45, 68, 115, 163, 192, 235, 255], [0, 0, 10, 18, 20, 12, 0, 0])
    p = p + k + (lum - p) * .085 * (k / 18)
    return Image.fromarray(np.clip(p.round(), 0, 255).astype('uint8'))


def may_nang():
    """Mây mưa kín trời: ba lớp phẳng, lớp trên sẫm hơn, mép dưới phồng."""
    rng = Random(12)
    for y, m, k in [(262, 'aab5b1', 1.25), (178, '98a5a4', 1.1), (92, '87959a', 1)]:
        x, p = -60, f'M-60 -20 L-60 {y}'
        while x < 1980:
            w = rng.choice([70, 95, 150, 210, 330]) * k * rng.uniform(.85, 1.15)
            p += f' C{x+w*.04:.0f} {y+w*.26:.0f} {x+w*.92:.0f} {y+w*.30:.0f} {x+w:.0f} {y+rng.randint(-20, 22)}'
            x += w
        F(p + ' L2300 -20', m)


# ---------------------------------------------------------------- mái ngói lòng máng
def ngoi(diem,n,hang,xa=False,ti_le=1):
    # Ngói lòng máng xen ngói ống. Điểm (u,v) đi từ bờ nóc xuống diềm.
    net,am,toi,ong,sang,noi=(
        ('484644','666964','494c4a','717570','919389','525450') if xa else
        ('332e2a','505353','383b3c','616461','85877f','393b3b'))
    def day(v,dy=0):
        return [(x,y+dy) for x,y in (diem(i/n,v) for i in range(n+1))]
    P(day(1,-3)+day(1,10*ti_le)[::-1],toi,net,4)
    P(day(0)+day(1)[::-1],am,net,4)
    for i in range(n):
        def mang(v):
            return [(x,y+ti_le*3.5*sin(pi*j/8))
                    for j in range(9) for x,y in [diem((i+j/8)/n,v)]]
        # Mỗi hàng ngói che lên hàng bên dưới, đầu máng để hở.
        for j in range(1,hang+1):
            v=j/hang
            duoi=mang(v)
            F(mang(v-.21/hang)+duoi[::-1],toi)
            L(duoi,net if j==hang else noi,3 if j==hang else 2)
    for i in range(n+1):
        u=i/n
        z=diem(u,1)
        w=(6.3 if i in (0,n) else 4.6)*ti_le
        def canh(v,t):
            x,y=diem(u,v)
            return x+t*w*(.8+.2*v),y
        P([canh(0,-1),canh(0,1),canh(1,1),canh(1,-1)],ong,net,2.6)
        L([canh(.02,-.32),canh(.96,-.32)],sang,2)
        for j in range(1,hang):
            v=(j+.12)/hang
            x,y=diem(u,v)
            L([canh(v,-1),(x,y-1.1*ti_le),canh(v,1)],noi,2)
        with T(*z,ti_le):
            P('-5 4 Q-5 -3 0 -3 Q5 -3 5 4 L3 5 -3 5',toi,net,2)
            L('-4 1 Q-1 -4 3 0',ong,2)


def mai(cx,y,w,h,n,xa=False):
    net,bo,sang=('474441','696d68','99998a') if xa else (INK,'585b59','898b80')
    with T(cx,y):
        def diem(u,v):
            t=2*u-1
            return (t*w*(.408+.092*v),h*v-7*v*abs(t)**6)
        ngoi(diem,n,4,xa)
        # Bờ nóc thẳng, chặn hai đầu bằng viên ngói xếp giật cấp.
        r=w*.408
        R(-r-5,-12,2*r+10,14,bo,net,4)
        L([(-r,-8),(r,-8)],sang,2.5)
        for s in (-1,1):
            with T(s*r,0,s,0,1):
                P('-14 1 L-14 -10 -8 -10 -8 -17 6 -17 10 1',bo,net,3.5)
                L('-5 -12 L3 -12 4 -5',sang,2.5)


# ---------------------------------------------------------------- cây già tán lớn
def _cay_goc(thap=True, chum=chum):
    # Tán khuất phía sau
    for i, (x, y, r) in enumerate([(1815, 40, 120), (1680, 20, 110), (1900, 190, 95), (1570, 48, 82), (1770, 150, 80)]):
        chum(x, y, r, 200 + i)
    # Cành sau thân
    nhanh('1860 222 Q1900 200 1950 190', 18)
    nhanh('1826 262 Q1838 196 1880 130', 11)
    nhanh('1716 250 Q1730 120 1702 -20', 24)
    nhanh('1722 160 Q1770 100 1792 30', 11)
    if thap:
        nhanh('1730 500 Q1650 436 1588 440 Q1540 444 1500 416', 15)
        nhanh('1588 440 Q1560 470 1518 482', 7)
        nhanh('1620 438 Q1596 404 1560 392', 7)
        L('1730 508 Q1642 444 1588 447 Q1542 450 1506 424', '573728', 4)
    nhanh('1584 236 Q1522 252 1462 236', 8)
    nhanh('1536 204 Q1542 150 1520 96', 9)
    # Thân xoắn, rễ nổi
    P('1588 858 Q1640 838 1662 792 Q1690 726 1676 648 Q1660 566 1690 488 Q1712 420 1682 356 Q1648 292 1566 240 '
      'Q1510 206 1470 150 L1486 142 Q1530 194 1590 222 Q1660 252 1694 292 Q1700 240 1698 190 L1730 186 '
      'Q1732 254 1750 296 Q1796 240 1868 206 L1882 228 Q1812 268 1784 326 Q1768 368 1774 420 Q1784 492 1768 560 Q1758 640 1786 716 '
      'Q1808 780 1868 812 L1946 834 1946 868 Q1880 866 1826 846 Q1822 868 1850 892 L1816 892 Q1780 874 1762 848 '
      'Q1730 852 1706 884 L1668 890 Q1692 862 1696 838 Q1648 862 1588 858', '85543b', INK, 5)
    F('1724 190 L1730 186 Q1732 254 1750 296 Q1796 240 1868 206 L1882 228 Q1812 268 1784 326 Q1768 368 1774 420 Q1784 492 1768 560 '
      'Q1758 640 1786 716 Q1808 780 1868 812 L1943 834 1943 864 Q1880 862 1822 838 Q1812 858 1838 889 L1816 889 '
      'Q1780 870 1760 842 Q1778 800 1748 742 Q1716 668 1734 580 Q1752 500 1734 430 Q1722 372 1746 322 '
      'Q1726 270 1724 190', '573728')
    F('1696 838 Q1724 800 1712 744 Q1730 806 1758 846 Q1730 850 1706 882 L1674 888 Q1694 862 1696 838', '573728')
    F('1692 494 Q1714 424 1688 360 Q1664 316 1612 276 Q1674 306 1702 346 Q1722 420 1704 486 Q1682 568 1696 640 '
      'Q1700 700 1684 752 Q1694 696 1684 648 Q1668 566 1692 494', 'a06b46')
    for d in ['1716 640 Q1700 580 1718 520', '1728 712 Q1712 676 1716 652', '1704 800 Q1722 760 1714 712',
              '1712 404 Q1724 440 1716 484', '1760 440 Q1766 490 1756 540', '1772 730 Q1790 780 1822 808',
              '1664 836 Q1688 812 1696 778', '1752 610 Q1744 656 1758 700', '1640 266 Q1680 290 1706 326']:
        L(d, '462c21', 3)
    with T(1728, 566, 1, 6):
        P('0 -38 C-9 -14 -24 -2 -11 24 Q-1 32 3 44 Q8 28 14 16 C23 -6 -1 -16 0 -38', '69402c', '492d20', 3)
        L('0 -11 C-20 16 12 33 7 5 Q-1 -7 -3 8', '472d22', 3)
    # Tán trước
    for i, (x, y, r) in enumerate([(1486, 122, 74), (1548, 84, 74), (1462, 226, 46), (1640, 84, 92), (1742, 64, 92),
                                   (1850, 104, 88), (1604, 178, 60), (1908, 56, 84), (1702, 168, 58), (1896, 226, 62)]):
        chum(x, y, r, 300 + i)
    if thap:
        for i, (x, y, r) in enumerate([(1496, 412, 34), (1512, 484, 28), (1556, 388, 30), (1590, 424, 20)]):
            chum(x, y, r, 400 + i, 20, .74)


def cay_gia(x, y, k=1, lat=False, thap=True, chum_=None):
    """Cây già của đường núi. (x, y) là gốc cây; lat=True thì cành thấp chìa sang phải."""
    s = -k if lat else k
    with T(x - 1728 * s, y - 866 * k, s, 0, k):
        _cay_goc(thap, chum_ or chum)


# ---------------------------------------------------------------- cây vẽ thêm
def thuon(p, w0, w1, m='85543b', d=4, bong_=True):
    """Cành thuôn dần theo đường gấp khúc trơn p, rộng w0 ở gốc tới w1 ở ngọn."""
    q = _muot(p)
    n = len(q)
    tr, ph, gi = [], [], []
    for i, (x, y) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(n - 1, i + 1)]
        u, v = b[0] - a[0], b[1] - a[1]
        l = max(1e-3, (u * u + v * v) ** .5)
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        tr.append((x + v / l * w, y - u / l * w))
        ph.append((x - v / l * w, y + u / l * w))
        gi.append((x - v / l * w * .1, y + u / l * w * .1))
    # Mặt bóng là mép nằm bên phải hoặc bên dưới
    toi_ = ph if sum(p_[0] + p_[1] for p_ in ph) > sum(p_[0] + p_[1] for p_ in tr) else tr
    P(tr + ph[::-1], m, INK, d)
    if bong_:
        F(toi_ + gi[::-1], mau(m, .66, .63, .70))
        L(tr, INK, d)
        L(ph, INK, d)


def cay_kho(x, y, k=1, m='7a6552', lat=False):
    """Cây trụi lá, cành nhọn dần."""
    s = -k if lat else k
    with T(x, y, s, 0, k):
        for p, a, b in [([(-6, -330), (-60, -420), (-150, -470), (-235, -475)], 26, 5), ([(-105, -448), (-140, -520), (-128, -590)], 13, 3),
                        ([(-178, -474), (-214, -520), (-262, -540)], 9, 3), ([(12, -320), (66, -420), (150, -480), (206, -580)], 28, 5),
                        ([(120, -462), (190, -470), (262, -442)], 12, 3), ([(170, -510), (162, -580), (184, -640)], 10, 3),
                        ([(-10, -210), (-84, -262), (-150, -258), (-186, -290)], 15, 3), ([(16, -250), (90, -290), (120, -350)], 11, 3)]:
            thuon(p, a, b, m)
        P('-66 8 Q-36 -30 -38 -120 Q-42 -230 -26 -320 Q-16 -400 -34 -470 Q-62 -540 -30 -640 Q-34 -550 -8 -490 Q8 -460 10 -430 Q30 -360 30 -270 Q32 -190 36 -130 Q40 -40 84 8 '
          'Q44 2 26 16 Q0 -4 -20 16 Q-40 0 -66 8', m, INK, 5)
        F('-30 -640 Q-34 -550 -8 -490 Q8 -460 10 -430 Q30 -360 30 -270 Q32 -190 36 -130 Q40 -40 84 8 Q44 2 26 16 Q16 8 8 4 Q20 -100 8 -210 Q2 -330 -4 -420 Q-24 -500 -42 -550 Q-40 -600 -30 -640', mau(m, .66, .63, .70))
        for d in ['-18 -60 Q-24 -140 -14 -210', '-12 -240 Q-8 -310 -10 -370', '22 -60 Q26 -120 18 -170', '-30 -20 Q-26 -60 -28 -96']:
            L(d, mau(m, .5, .46, .5), 3)
        with T(-6, -150, .8, 8):
            P('0 -38 C-9 -14 -24 -2 -11 24 Q-1 32 3 44 Q8 28 14 16 C23 -6 -1 -16 0 -38', mau(m, .7, .66, .7), mau(m, .45, .42, .45), 3)


def tan_thong(x, y, w, la_='66804f', seed=0):
    """Tán thông dẹt: mép trên búi kim tròn, mép dưới gần phẳng."""
    h, rng = w * .5, Random(seed)
    s, n = f'{x-w:.1f} {y:.1f}', 5
    for j in range(n):
        a, c = -1 + 2 * (j + .5) / n, -1 + 2 * (j + 1) / n
        s += f' Q{x+a*w-3:.1f} {y-h*(1.55*(1-a*a)+.35):.1f} {x+c*w:.1f} {y-h*.72*(1-c*c):.1f}'
    s += f' Q{x+w*.5:.1f} {y+h*.42:.1f} {x:.1f} {y+h*.22:.1f} Q{x-w*.5:.1f} {y+h*.42:.1f} {x-w:.1f} {y:.1f}'
    P(s, la_, INK, 4)
    F(f'{x-w*.94:.1f} {y:.1f} Q{x-w*.4:.1f} {y-h*.32:.1f} {x:.1f} {y-h*.1:.1f} Q{x+w*.45:.1f} {y-h*.38:.1f} {x+w*.94:.1f} {y:.1f} '
      f'Q{x+w*.5:.1f} {y+h*.36:.1f} {x:.1f} {y+h*.16:.1f} Q{x-w*.5:.1f} {y+h*.36:.1f} {x-w*.94:.1f} {y:.1f}', mau(la_, .69, .75, .80))
    for j in range(int(w / 5)):
        u, v = x + rng.uniform(-.72, .72) * w, y - h * rng.uniform(.12, .7)
        v = max(v, y - h * .72 * (1 - ((u - x) / w) ** 2))
        for a in (-28, 0, 28):
            r = a / 57.3
            L([(u, v), (u + 11 * sin(r), v - 11 * cos(r))], mau(la_, .62, .67, .71) if j % 3 else sang(la_, 1.3), 2)


def thong_gia(x, y, k=1, lat=False):
    """Cây thông già dáng nghiêng, tán nhiều tầng. (x, y) là gốc."""
    s, th = (-k if lat else k), '85543b'
    with T(x, y, s, 0, k):
        for i, (u, v, w) in enumerate([(-150, -262, 78), (126, -330, 74)]):
            tan_thong(u, v, w, '5c7549', 30 + i)
        for p, a, b in [([(-6, -190), (-70, -224), (-150, -246)], 17, 7), ([(22, -290), (80, -300), (140, -318)], 16, 6),
                        ([(6, -400), (-60, -420), (-122, -440)], 15, 6), ([(16, -470), (60, -500), (96, -528)], 13, 6), ([(12, -480), (-6, -540), (-24, -574)], 15, 7)]:
            thuon(p, a, b, th)
        P('-70 8 Q-34 -14 -32 -80 Q-38 -170 -8 -250 Q14 -320 -6 -400 Q-14 -450 4 -500 L24 -496 Q14 -446 22 -400 Q44 -310 26 -236 Q6 -170 26 -80 '
          'Q36 -20 82 8 Q42 2 22 14 Q-4 -2 -22 14 Q-40 2 -70 8', th, INK, 5)
        F('14 -498 L24 -496 Q14 -446 22 -400 Q44 -310 26 -236 Q6 -170 26 -80 Q36 -20 82 8 Q42 2 22 14 Q12 6 4 2 Q8 -80 -4 -160 Q14 -240 22 -310 Q14 -400 8 -440 Q6 -470 14 -498', '573728')
        for u, v in [(-14, -60), (-10, -120), (-12, -180), (6, -262), (12, -330), (4, -390)]:
            L(f'{u-8} {v-12} Q{u+3} {v-6} {u} {v+8}', '462c21', 2.5)
        for i, (u, v, w) in enumerate([(-190, -238, 84), (-128, -250, 60), (176, -312, 88), (112, -306, 56), (-150, -434, 82), (-84, -426, 52),
                                       (120, -526, 78), (66, -512, 48), (-34, -580, 92), (30, -596, 66)]):
            tan_thong(u, v, w, seed=i)


def lieu_ru(x, y, k=1, seed=4, lat=False):
    """Liễu rủ: tán tròn trên đầu cành, lá buông thành dải."""
    rng = Random(seed)
    s, th = (-k if lat else k), '79573f'
    with T(x, y, s, 0, k):
        def dai(u, v, a):
            g = [(u + 9 * sin(j / 7), v + j * a / 14) for j in range(15)]
            L(g, '657048', 2.5)
            for j in range(4, int(a), 14):
                i = j / a
                with T(u + 9 * sin(i * 2), v + j, rng.choice([-1, 1]), rng.uniform(-12, 12), 1):
                    P('0 0 Q15 6 10 30 Q8 20 0 0', rng.choice(['a3ac5e', '899650', '77894f']), '56603c', 2)
        def cum(u, v, r):
            with T(u, v, r):
                P('-64 47 Q-68 11 -46 5 Q-43 -19 -21 -15 Q-6 -41 16 -20 Q54 -31 55 -2 Q79 9 66 41 Q55 26 38 38 Q18 28 7 48 Q-6 22 -25 36 Q-48 30 -64 47',
                  rng.choice(['8e994d', '9aa556', '7f8d53']), '575b38', 3)
                L('-39 11 Q-24 -3 -16 11 Q-4 -1 4 10', '687535', 2.5)
        for i in range(15):
            u = -205 + i * 30
            dai(u, -400 + abs(u) * .42 + rng.randint(-12, 20), rng.randint(110, 210))
        for p, a, b in [([(-10, -270), (-70, -350), (-150, -372)], 22, 8), ([(6, -280), (70, -360), (160, -368)], 22, 8), ([(0, -300), (10, -380), (-10, -440)], 20, 9)]:
            thuon(p, a, b, th)
        P('-58 8 Q-26 -20 -24 -90 Q-34 -180 -22 -300 L18 -304 Q4 -190 26 -90 Q34 -18 70 8 Q34 2 18 14 Q-2 -2 -18 14 Q-32 2 -58 8', th, INK, 5)
        F('4 -302 L18 -304 Q4 -190 26 -90 Q34 -18 70 8 Q34 2 18 14 Q10 6 4 4 Q8 -90 -2 -180 Q-4 -240 4 -302', '4f3a30')
        for d in ['-12 -40 Q-18 -100 -12 -150', '-10 -170 Q-14 -220 -8 -260', '14 -40 Q18 -80 10 -120']:
            L(d, '462c21', 3)
        for u, v, r in [(-190, -330, .95), (188, -326, .95), (-130, -392, 1.15), (134, -390, 1.15), (-60, -432, 1.25), (64, -436, 1.25), (0, -462, 1.2),
                        (-20, -402, 1.2), (-150, -340, .9), (90, -372, 1.0), (-86, -366, 1.0), (24, -376, .9), (150, -336, .9)]:
            cum(u, v, r)
        for i in range(13):
            u = -210 + i * 35 + rng.randint(-8, 8)
            if abs(u) > 34:
                dai(u, -350 + abs(u) * .22 + rng.randint(-10, 14), rng.randint(90, 190))


# ---------------------------------------------------------------- hoa
# 0-3 hồng đào, 4-5 trắng ngà, 6-7 tím, 8-9 vàng nghệ
BANG_HOA = [('f68c7e', 'de6257', 'a03e39'), ('f8b2a2', 'e7786a', 'a64943'), ('ef755f', 'c64b47', '923e39'), ('ffccad', 'ed9482', 'b65c4c'),
            ('f0e8d6', 'd3c3a8', '9a8468'), ('e9dcc8', 'c9b596', '94795c'), ('b79ac0', '8f6f9c', '65496f'), ('c9b0cc', '9d7fa6', '70547a'),
            ('f0c069', 'd2923f', '94632a'), ('f3d08a', 'dba455', '9a6b30')]


def hoa(x,y,k,g,m,ty):
    # Năm cánh rời, đài sẫm, nhị vàng
    nen,bong,net=BANG_HOA[m]
    with T(x,y,k,g,k*ty):
        for i in range(5):
            with T(0,0,1,72*i):
                P('0 2 Q-15 -6 -10 -16 Q-7 -23 -1 -19 Q6 -25 10 -17 Q14 -8 0 2',nen,net,2)
                F('0 1 Q-8 -3 -8 -12 Q-5 -7 -4 -9 L-3 -14 0 -8 5 -14 4 -8 8 -11 Q5 -2 0 1',bong)
        O(0,0,6,6,'b7493c',None)
        for j in range(6):
            with T(0,0,1,j*60):
                L('0 0 L2 -9','963e35',1.5)
                O(2,-9,1.9,2,'ffda82',None)


def chum_hoa(x, y, r, seed, n=None, xoe=1.0, ms=(0, 0, 1, 1, 2, 3)):
    """Chùm hoa kiểu cây đào: lá lót, hoa phủ. Dùng thay chum() trong cay_gia(chum_=...)."""
    rng = Random(seed)
    chum(x, y, r * 1.02, seed, int(r * .34), .85)
    for j in range(max(5, int(r * .17))):
        a, q = rng.uniform(-pi, pi), rng.random() ** .5 * .92
        hoa(x + cos(a) * r * q, y + sin(a) * r * .7 * q, rng.uniform(.72, 1.15), rng.uniform(-180, 180), rng.choice(ms), rng.uniform(.68, 1.05))


def bui_hoa(x, y, r, seed, ms=(0, 1, 2), k=1.25, n=None):
    """Bụi hoa vườn: tán lá thấp, bông to phủ trên."""
    rng = Random(seed)
    bui_gan(x, y, r, seed)
    for j in range(n or int(r * .15) + 3):
        a = rng.uniform(-2.9, -.24)
        q = r * rng.uniform(.3, .95)
        hoa(x + cos(a) * q, y - 12 + sin(a) * q * .74, k * rng.uniform(.8, 1.15), rng.uniform(-180, 180), rng.choice(ms), rng.uniform(.7, 1))
