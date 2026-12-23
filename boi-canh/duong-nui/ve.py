"""Đường qua núi. Chạy: python -B ve.py (Python 3.11+, Pillow, NumPy).
Khung 1920x1080, điểm tụ (960,435). Các hàm xếp theo thứ tự lớp, từ xa tới gần.
Thêm tên bản (ngay, chieu, u-am, dem) để chỉ vẽ bản đó. Thêm --thu <thư mục> để xuất kèm bản đặt thử hai nhân vật mẫu vào thư mục đó.
"""
from math import cos, sin, pi
from pathlib import Path
from random import Random
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cong-cu'))
from net import INK
from anh_sang import hau_ky, so_do
import do_vat as dv
from do_vat import P, L, F, O, R, T, mau, bong, sang, may, bui
from canh_vat import (dinh_nui, suong, thong_xa, mom_da, co, tang, day_leo, la, nhanh, chum, bui_gan, song_mua, _muot,
                      mau_ngay, may_nang)


# ---------------------------------------------------------------- núi xa


MAT_TROI = (944, 346, 60)  # lặn sau dải sương trên đèo
TRANG = (950, 306, 50)  # khoảng trời hở trên đèo, dưới vùng chữ thơ


def sao():
    """Sao: chấm trắng tinh, ban_dem() nhận ra màu này để thắp sáng."""
    rng = Random(40)
    for _ in range(95):
        x, y = rng.uniform(400, 1700), 300 * rng.random() ** 1.25
        if abs(x - TRANG[0]) > 130 or y < 170:
            O(x, y, *[rng.choice([1.3, 1.3, 1.7, 1.7, 2.4])] * 2, 'ffffff', None)


def troi(kieu='ngay'):
    m = ('b9aeb6', 'cdbbb0', 'dfcaae') if kieu == 'chieu' else ('a8c4c0', 'b9ccc0', 'c9d3bf')
    R(0, 0, 1920, 1080, m[0], None)
    F('0 236 Q420 196 900 226 Q1390 262 1920 190 L1920 520 0 520', m[1])
    F('0 318 Q520 286 1010 304 Q1480 326 1920 282 L1920 520 0 520', m[2])
    if kieu == 'u-am':
        may_nang()
    else:
        if kieu == 'dem':
            sao()
        may(560, 128, .82)
        may(1395, 96, -.66)
        may(1010, 214, .55)
    if kieu == 'chieu':
        O(*MAT_TROI[:2], MAT_TROI[2], MAT_TROI[2], 'ffe9d6', None)
    dinh_nui([(640, 196, 210), (820, 262, 170), (1180, 168, 230), (1345, 236, 190),
              (1560, 150, 250), (1800, 226, 230)], 500, 'b3c2b6', 11)
    suong(380, 1940, 392, 520, 'cdd6c5', 4)
    dinh_nui([(560, 300, 180), (742, 334, 150), (1290, 268, 190), (1470, 316, 170),
              (1700, 250, 240), (1905, 306, 190)], 520, '9db09c', 23, 2)
    suong(380, 1940, 446, 560, 'c3cdb6', 9)


# ---------------------------------------------------------------- sườn đồi và rừng tầm giữa


def doi():
    rng = Random(61)
    # Đồi sau, bên phải đèo: rừng thông dày, chân rừng chìm trong màu đồi
    def y_doi(x): return 430 - 34 * sin(max(0, x - 1080) / 850 * pi)
    for x in range(1090, 1930, 30):
        thong_xa(x + rng.randint(-8, 8), y_doi(x) + rng.randint(2, 14), rng.randint(62, 104), rng.choice(['8a9d82', '93a688']))
    F([(1000, 470)] + [(x, y_doi(x)) for x in range(1060, 1950, 20)] + [(1940, 720), (1010, 720)], '8b9d7b')
    for x in range(1120, 1950, 46):
        bui(x, y_doi(x) + rng.randint(4, 16), rng.uniform(.42, .7), rng.choice(['8b9d7b', '94a57c', '829676']), '6b7b61', 2)
    F('1060 482 Q1200 452 1400 470 Q1680 480 1940 470 L1940 720 1010 720', '8b9d7b')
    for x in range(1190, 1950, 34):
        thong_xa(x + rng.randint(-10, 10), 500 + rng.randint(-6, 14) - max(0, 1300 - x) * .28, rng.randint(70, 118),
                 rng.choice(['728a69', '7c9270', '6a8264']))
    # Đồi trước đèo: con đường trèo lên đây
    P('470 640 Q640 520 830 474 Q950 436 1040 437 Q1130 440 1230 474 Q1420 520 1610 512 Q1790 508 1940 540 '
      'L1940 900 470 900', '98a062', None)
    L('470 640 Q640 520 830 474 Q950 436 1040 437 Q1130 440 1230 474 Q1420 520 1610 512 Q1790 508 1940 540', '66704a', 3)
    F('1050 440 Q1130 440 1230 474 Q1420 520 1610 512 Q1790 508 1940 540 L1940 640 Q1620 566 1380 572 '
      'Q1200 566 1140 510 Q1100 470 1050 440', '858f58')
    # Thông và đá trên sườn trước, đứng thưa dần về phía đường
    for x, y, h in [(742, 500, 62), (790, 488, 50), (700, 530, 84), (1290, 512, 104), (1372, 540, 132), (1246, 500, 72),
                    (1448, 548, 112), (1560, 560, 150), (1850, 566, 150), (1912, 560, 120)]:
        F(f'{x-h*.1} {y-2} L{x+h*.5} {y+h*.05} {x+h*.62} {y+h*.1} {x} {y+h*.05}', '78824f')
        thong_xa(x, y, h, rng.choice(['5f7a54', '69825a', '587350']))
    for x, y, k in [(1186, 520, .3), (1220, 530, .42), (1330, 584, .5), (850, 520, .3), (1480, 600, .52), (1256, 596, .34)]:
        F([(x - 40 * k, y), (x + 95 * k, y + 6 * k), (x + 50 * k, y + 12 * k), (x - 30 * k, y + 8 * k)], '737d4c')
        with T(x, y, k):
            P('-60 4 L-50 -26 -20 -48 14 -42 34 -46 58 -20 70 4 30 9 -30 9', 'a69c84', '6b6652', 6)
            F('70 4 L30 9 2 7 14 -14 6 -28 14 -42 34 -46 58 -20', '857e6c')
            F('-50 -26 L-20 -48 14 -42 6 -28 -24 -22', 'b9ae94')
    for _ in range(70):
        x, y = rng.uniform(700, 1640), rng.uniform(520, 680)
        if y > 500 + abs(x - 1060) * .13:
            k = (y - 435) / 170
            L([(x - 7 * k, y - 6 * k), (x - 2 * k, y), (x, y - 10 * k), (x + 3 * k, y), (x + 9 * k, y - 5 * k)], '77824c', 2)


# Trục đường: (y, tâm x, nửa bề rộng)
DUONG = [(438, 1040, 7), (447, 1026, 11), (460, 1016, 17), (476, 1036, 25), (494, 1066, 36), (514, 1070, 51),
         (538, 1040, 74), (566, 992, 108), (600, 948, 160), (645, 922, 238), (705, 912, 350), (790, 908, 505),
         (900, 906, 700), (1000, 906, 872), (1100, 906, 1040)]


def duong_tai(y):
    ys = [p[0] for p in DUONG]
    return float(np.interp(y, ys, [p[1] for p in DUONG])), float(np.interp(y, ys, [p[2] for p in DUONG]))


def doc_duong(u):
    """Đường dọc theo lối đi; u từ -1 (mép trái) tới 1 (mép phải)."""
    return _muot([(c + u * w, y) for y, c, w in DUONG])


def mat_duong():
    rng = Random(77)
    # Nền cỏ hai bên ở tiền cảnh
    F('-20 700 Q300 640 640 640 L1130 596 Q1500 612 1940 616 L1940 1100 -20 1100', '8d9150')
    # Mép đường sứt nhẹ
    def mep(u):
        ra = []
        for x, y in doc_duong(u):
            k = max(0, (y - 520) / 560)
            ra.append((x + rng.uniform(-13, 13) * k, y))
        return ra
    tr, ph = mep(-1), mep(1)
    P(tr + ph[::-1], 'd3b692', None)
    # Bờ đất: dải sẫm hai bên mép
    F(tr + [(x + (y - 435) * .055, y) for x, y in tr][::-1], 'b99a76')
    F(ph + [(x - (y - 435) * .04, y) for x, y in ph][::-1], 'c4a581')
    for m in (tr, ph):
        L(m, '7d6444', 3)
    # Vệt bánh xe, hai rãnh tụ về đèo
    for u, w in [(-.36, .045), (.30, .045)]:
        a, c = doc_duong(u - w), doc_duong(u + w)
        F(a + c[::-1], 'cbad89')
        for y0, y1 in [(600, 690), (712, 820), (858, 930), (985, 1100)]:
            L([p for p in a if y0 < p[1] < y1], 'b3957a', 2.5)
            L([(x + 2, y) for x, y in c if y0 + 30 < y < y1 + 22], 'dfc5a1', 2)
    # Vết nứt, sỏi, mảng đất
    for _ in range(26):
        y = rng.uniform(690, 1070)
        c, w = duong_tai(y)
        x = c + rng.uniform(-.8, .8) * w
        k = (y - 435) / 420
        O(x, y, rng.uniform(22, 62) * k, rng.uniform(2.5, 6) * k, rng.choice(['cbae89', 'dac09b']), None)
    for _ in range(90):
        y = 600 + 478 * rng.random() ** .8
        c, w = duong_tai(y)
        x = c + rng.uniform(-.92, .92) * w
        k = (y - 435) / 480
        O(x, y, rng.uniform(3, 10) * k, rng.uniform(1.4, 3.6) * k, rng.choice(['b08f6c', 'b89876', 'a78a69']), None)
    for x, y, k in [(610, 1010, 1), (1180, 1034, 1.1), (850, 742, .6), (1320, 836, .8), (420, 930, .9)]:
        with T(x, y, k):
            L('0 0 L26 8 40 3 66 13', 'b4966f', 2.5)
            L('40 3 L52 -6', 'b4966f', 2.5)


# ---------------------------------------------------------------- vách đá


def thong_vach():
    """Cây thông cong mọc chìa từ vách đá."""
    th, la = '85543b', '66804f'
    for d, w in [('300 268 Q352 296 398 262 Q432 226 476 224 Q520 222 552 188', 21),
                 ('398 262 Q440 270 488 288 Q520 296 548 288', 11), ('452 230 Q452 190 428 158', 10)]:
        L(d, INK, w + 8)
        L(d, th, w)
    P('352 268 Q318 252 292 214 L302 250 Q276 246 252 262 L288 274 Q270 292 262 326 Q288 300 316 298 Q338 300 362 294', th, INK, 4)
    L('356 281 L330 278', th, 22)
    F('292 278 Q270 292 262 326 Q288 300 316 298 Q338 300 372 294 L376 288 Q330 292 292 278', '573728')
    L('340 290 Q366 296 400 270 Q434 233 478 231 Q520 228 548 197', '573728', 7)
    L('298 232 Q312 256 338 268', '462c21', 2.5)
    L('266 262 Q296 266 326 276', '462c21', 2.5)
    for x, y in [(338, 286), (372, 280), (420, 242), (470, 226)]:
        L([(x - 3, y - 6), (x + 2, y), (x - 1, y + 7)], '462c21', 2.5)
    for i, (x, y, w) in enumerate([(545, 292, 62), (478, 300, 46), (424, 150, 66), (486, 178, 60), (560, 178, 74)]):
        h, rng = w * .5, Random(i)
        # Tán dẹt, mép trên là các búi kim tròn, mép dưới gần phẳng
        s = f'{x-w} {y}'
        n = 5
        for j in range(n):
            a, c = -1 + 2 * (j + .5) / n, -1 + 2 * (j + 1) / n
            ya = y - h * (1.55 * (1 - a * a) + .35)
            s += f' Q{x+a*w-3:.0f} {ya:.0f} {x+c*w:.0f} {y-h*.72*(1-c*c):.0f}'
        s += f' Q{x+w*.5} {y+h*.42} {x} {y+h*.22} Q{x-w*.5} {y+h*.42} {x-w} {y}'
        P(s, la, INK, 4)
        F(f'{x-w*.94} {y} Q{x-w*.4} {y-h*.32} {x} {y-h*.1} Q{x+w*.45} {y-h*.38} {x+w*.94} {y} '
          f'Q{x+w*.5} {y+h*.36} {x} {y+h*.16} Q{x-w*.5} {y+h*.36} {x-w*.94} {y}', '46603f')
        for j in range(12):
            u, v = x + rng.uniform(-.72, .72) * w, y - h * rng.uniform(.12, .7)
            v = max(v, y - h * .72 * (1 - ((u - x) / w) ** 2))
            for a in (-28, 0, 28):
                r = a / 57.3
                L([(u, v), (u + 11 * sin(r), v - 11 * cos(r))], '3f5638' if j % 3 else '88a066', 2)


def vach():
    # Hai mỏm lùi xa dần, nhạt hơn, che chỗ con đường khuất
    nx = '615647'
    mom_da(585, 690, 352, 612, 5, 'aaa38a', '7d7a66', 3, 6)
    mom_da(505, 612, 268, 650, 8, 'a69a80', '716a57', 3.5, 8)
    for x, y, k in [(620, 618, .36), (655, 616, .34), (688, 612, .3), (580, 654, .4), (610, 650, .36)]:
        co(x, y, k, 0, 1)
    mom_da(420, 545, 330, 690, 21, 'a39277', nx, 4, -6)
    mom_da(448, 560, 300, 670, 34, 'a4957b', '6a5f50', 3.5, 0)
    mom_da(352, 462, 214, 700, 14, 'a28f75', '4c4136', 4.5, 10)
    for x, y, k in [(462, 336, .4), (492, 334, .34), (410, 220, .4), (560, 272, .3)]:
        co(x, y, k, 0, 1)
    for x, y, k in [(668, 616, .3), (632, 622, .36), (602, 652, .4), (566, 660, .48), (530, 676, .46), (548, 692, .4),
                    (498, 698, .56), (462, 708, .5)]:
        tang(x, y, k, 0, '9b917b')
    for x, y, k in [(650, 624, .32), (616, 658, .38), (582, 670, .42), (516, 702, .46), (478, 712, .5)]:
        co(x, y, k, 0, 1)
    # Vách chính
    mom_da(170, 392, -90, 730, 31, 'a48d73', INK, 5, 26)
    mom_da(-60, 236, -120, 860, 47, 'a08a71', INK, 5, 20, .6)
    thong_vach()
    mom_da(262, 384, 330, 748, 52, 'a8927a', INK, 5, -4)
    mom_da(96, 268, 226, 806, 66, 'a48e74', INK, 5, 8, .5)
    mom_da(212, 330, 508, 790, 71, 'aa957b', INK, 5, 0)
    mom_da(-50, 142, 402, 880, 83, 'a58f76', INK, 5, -6, .58)
    # Cỏ và dây leo bám gờ đá
    for x, y, k, g in [(322, 340, .62, 4), (356, 346, .45, 10), (164, 238, .85, -6), (214, 246, .6, 10),
                       (260, 516, .5, 0), (44, 412, .95, -4), (98, 420, .6, 8), (296, 522, .4, 8)]:
        co(x, y, k, g)
    day_leo(238, 258, 190, 3)
    day_leo(20, 425, 150, 5)
    day_leo(120, -10, 170, 8)


# ---------------------------------------------------------------- bên phải: cây già, bụi


def cay():
    # Tán khuất phía sau
    for i, (x, y, r) in enumerate([(1815, 40, 120), (1680, 20, 110), (1900, 190, 95), (1570, 48, 82), (1770, 150, 80)]):
        chum(x, y, r, 200 + i)
    # Cành sau thân
    nhanh('1860 222 Q1900 200 1950 190', 18)
    nhanh('1826 262 Q1838 196 1880 130', 11)
    nhanh('1716 250 Q1730 120 1702 -20', 24)
    nhanh('1722 160 Q1770 100 1792 30', 11)
    # Cành thấp chìa ra đường: cành Vân Tiên bẻ làm gậy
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
    for i, (x, y, r) in enumerate([(1496, 412, 34), (1512, 484, 28), (1556, 388, 30), (1590, 424, 20)]):
        chum(x, y, r, 400 + i, 20, .74)


# ---------------------------------------------------------------- bóng đổ và viền tiền cảnh
def bong_do():
    """Bóng vách bên trái và bóng tán cây bên phải, cạnh cứng, chỉ đổ trên mặt đất."""
    b = dv._G.b
    mn = Image.new('L', b.img.size)
    d = ImageDraw.Draw(mn)
    def f(p): d.polygon([b.map(*q) for q in p], fill=255)
    f([(-10, 700), (330, 690), (520, 648), (640, 622), (676, 640), (604, 664), (640, 684), (520, 716), (566, 742),
       (468, 776), (500, 812), (372, 842), (398, 886), (244, 916), (252, 958), (96, 986), (60, 1040), (-10, 1052)])
    rng = Random(18)
    for _ in range(34):
        x, y = rng.uniform(1480, 1940), rng.uniform(872, 1050)
        if x + (y - 860) * .4 < 1545:
            continue
        w = rng.uniform(26, 84)
        d.ellipse([*b.map(x - w, y - w * .17), *b.map(x + w, y + w * .17)], fill=255)
    f([(1640, 880), (1960, 872), (1960, 950), (1760, 934)])
    p = np.asarray(b.img).astype('f')
    m = (np.asarray(mn) > 127)[:, :, None]
    p = np.where(m, p * np.array([.80, .78, .83], dtype='f'), p)
    b.img = Image.fromarray(p.astype('uint8'))
    b.draw = ImageDraw.Draw(b.img)


def suoi():
    """Suối nhỏ rỉ từ chân vách, cắt ngang đường rồi chảy sang phải."""
    tren = '505 704 Q580 676 700 662 Q930 640 1180 654 Q1420 668 1620 652 Q1800 640 1950 650'
    duoi = 'L1950 744 Q1760 728 1600 742 Q1400 754 1230 738 Q960 722 760 744 Q600 760 500 744'
    P(f'{tren} {duoi}', '8aa5a2', '4f4a38', 4)
    # Bờ đất phía xa và bóng bờ trên mặt nước
    F(f'{tren} L1950 668 Q1800 658 1620 670 Q1420 687 1180 673 Q930 659 700 681 Q580 696 505 722', '8a7353')
    F('505 722 Q580 696 700 681 Q930 659 1180 673 Q1420 687 1620 670 Q1800 658 1950 668 L1950 684 Q1800 674 1620 685 '
      'Q1420 702 1180 688 Q930 674 700 696 Q580 710 505 732', '64807f')
    L('505 722 Q580 696 700 681 Q930 659 1180 673 Q1420 687 1620 670 Q1800 658 1950 668', '4f5a50', 2.5)
    rng = Random(44)
    for _ in range(34):
        x, y, w = rng.uniform(560, 1900), rng.uniform(696, 728), rng.uniform(22, 74)
        L(f'{x} {y} Q{x+w*.5} {y+3} {x+w} {y-1}', rng.choice(['b7cac3', 'a5bbb5', '6f8c8b']), 2.5)
    for x, y, k in [(600, 722, .7), (1230, 712, .8), (1340, 726, .7), (1480, 716, .8), (1590, 718, .6), (1850, 708, .8)]:
        song_mua(x, y, k)
    for x, y, k in [(1262, 700, .4), (1400, 708, .34), (640, 712, .42)]:
        tang(x, y, k)


def cau():
    """Cầu ván có tay vịn, chạy dọc theo đường, tụ về điểm tụ chung."""
    rng = Random(16)
    go, y0, y1 = 'a5815c', 636, 772
    def x(u, y): return 915 + (960 - 915) * (772 - y) / 337 * .6 + u * .70 * (y - 435)
    def cao(y): return .40 * (y - 435)
    for px, k in [(x(-1.22, 640), .34), (x(1.24, 640), .36)]:
        co(px, 646, k)
    # Bóng cầu trên nước, trụ chống
    F([(x(-1, 700) - 26, 690), (x(1, 690) + 22, 690), (x(1, 735) + 40, 738), (x(-1, 735) - 34, 738)], '5b7675')
    for u in (-1, 1):
        for y, h in [(678, 26), (728, 34)]:
            R(x(u, y) - 8 + u * 3, y, 16, h, '6e5139', INK, 4)
    # Mặt ván, tấm gần dày hơn tấm xa
    y = y0
    while y < y1 - 2:
        d = min((y - 435) * .068, y1 - y)
        a, b = rng.uniform(-6, 6), rng.uniform(-6, 6)
        yb = y + d
        m = rng.choice([go, '9a7753', 'ae8a65', 'a07d5a'])
        P([(x(-1.04, y) + a, y), (x(1.04, y) + b, y), (x(1.04, yb) + b, yb), (x(-1.04, yb) + a, yb)], m, '4b3726', 3)
        L([(x(-1, y) + a + 6, y + 3.5), (x(1, y) + b - 40, y + 3.5)], mau(m, 1.14, 1.13, 1.1), 2)
        q = rng.uniform(-.6, .4)
        L([(x(q, y), y + d * .62), (x(q + .3, y), y + d * .62)], mau(m, .76, .73, .72), 2)
        for u in (-.86, .86):
            O(x(u, y + d / 2), y + d / 2, 2.6, 2, '4b3726', None)
        y = yb
    # Cạnh trước của cầu gác lên bờ
    P([(x(-1.05, y1), y1), (x(1.05, y1), y1), (x(1.05, y1), y1 + 15), (x(-1.05, y1), y1 + 15)], '765740', INK, 4)
    L([(x(-1, y1), y1 + 5), (x(.6, y1), y1 + 5)], '94714f', 2)
    # Tay vịn hai bên
    for u in (-1, 1):
        for h, d in [(.5, 6), (.94, 9)]:
            a, b = (x(u, y0 + 4), y0 + 4 - cao(y0 + 4) * h), (x(u, y1 - 4), y1 - 4 - cao(y1 - 4) * h)
            L([a, b], INK, d + 6)
            L([a, b], '8b6747', d)
            L([(a[0], a[1] - d * .25), (b[0], b[1] - d * .25)], 'b08c66', 2)
        for y in (y0 + 4, 676, 718, y1 - 4):
            k, h = (y - 435) / 337, cao(y)
            w = 21 * k
            with T(x(u, y), y, 1, rng.uniform(-2, 2)):
                P([(-w / 2, 4), (-w / 2, -h), (0, -h - 7 * k), (w / 2, -h), (w / 2, 4)], '8b6747', INK, 4)
                F([(w * .08, 2), (w * .08, -h - 4 * k), (w / 2 - 2, -h + 1), (w / 2 - 2, 2)], '5f4532')
                for z in (.5, .94):
                    L([(-w / 2, -h * z - 3), (w / 2, -h * z + 3)], 'a78f68', 3)
    for px, py, k in [(x(-1.12, 786), 788, .62), (x(1.12, 786), 790, .7)]:
        co(px, py, k)


def vung_nuoc():
    for x, y, w, h in [(508, 978, 150, 17), (1292, 1012, 186, 18), (836, 866, 74, 8), (1346, 872, 98, 9), (742, 1052, 96, 11)]:
        with T(x, y, -1 if x in (836, 1292) else 1, 0, 1):
            d = f'-{w} 0 Q-{w*.9} -{h} -{w*.4} -{h*.8} Q-{w*.1} -{h*1.5} {w*.3} -{h} Q{w*.95} -{h*1.1} {w} 2 ' \
                f'Q{w*.8} {h} {w*.3} {h*.7} Q-{w*.1} {h*1.4} -{w*.5} {h*.9} Q-{w*.95} {h} -{w} 0'
            P(d, '9fb0aa', '9a7d5e', 3)
            F(f'-{w*.93} -1 Q-{w*.85} -{h*.9} -{w*.4} -{h*.7} Q-{w*.1} -{h*1.35} {w*.3} -{h*.9} Q{w*.9} -{h} {w*.94} 0 '
              f'Q{w*.5} -{h*.5} 0 -{h*.45} Q-{w*.5} -{h*.4} -{w*.93} -1', '7e918e')
            L(f'-{w*.5} {h*.35} Q-{w*.2} {h*.6} {w*.15} {h*.3}', 'c9d4cb', 2.5)
        song_mua(x + w * (.35 if x % 4 else -.2), y + 1, h / 17)
        if w > 95:
            song_mua(x - w * (.42 if x % 4 else .62), y - h * .1, h / 22)


def ven_duong(mua=False):
    rng = Random(29)
    ds = []
    # Cỏ bám theo hai mép đường, nhỏ dần về đèo
    y = 520
    while y < 1075:
        c, w = duong_tai(y)
        k = (y - 435) / 520
        for u in (-1, 1):
            x = c + u * w + rng.uniform(-14, 14) * k
            if -30 < x < 1950 and rng.random() < .82:
                ds.append((y, x, max(.12, k * rng.uniform(.62, 1.05)), rng.choice([0, 0, 1, 2]) if y > 640 else 1))
        y += 24 + 22 * k
    for y, x, k, m in sorted(ds):
        g = rng.uniform(-6, 6)
        if not (mua and 640 < y < 770):
            co(x, y, k, g, m)


def tien_canh(mua=False):
    # Chân vách
    for x, y, k, g in [(372, 744, .72, 0), (438, 716, .5, 5), (316, 782, 1.02, -4), (206, 820, 1.25, 3), (252, 846, .6, 0),
                       (92, 872, 1.35, -3), (10, 922, 1.5, 2), (150, 902, .62, 6)]:
        tang(x, y, k, g)
    for x, y, k in [(404, 738, .55), (346, 770, .62), (262, 806, .8), (156, 856, .95), (300, 800, .45), (56, 908, 1.1),
                    (-4, 966, 1.45), (112, 930, .8), (490, 702, .42)]:
        co(x, y, k)
    if mua:  # đá quây chỗ suối chui ra từ chân vách
        for x, y, k, g in [(520, 716, .5, 0), (476, 742, .72, -4), (528, 762, .5, 4), (584, 764, .34, 0)]:
            tang(x, y, k, g)
        co(556, 768, .5)
        co(440, 762, .6)
    # Lề phải
    for x, y, r, s in ([(1420, 640, 48, 1), (1510, 648, 66, 2), (1900, 776, 118, 3)] if mua else
                       [(1420, 640, 48, 1), (1510, 662, 66, 2), (1900, 742, 118, 3), (1610, 704, 60, 5)]):
        bui_gan(x, y, r, s)
    h = 30 if mua else 0
    tang(1486, 744 + h, .95, -2)
    tang(1540, 752 + h, .5, 4)
    for x, y, k in [(1444, 748 + h, .5), (1530, 752 + h, .6), (1386, 768 if mua else 690, .4)]:
        co(x, y, k)
    cay()
    for x, y, k, g in [(1604, 868, .82, 0), (1660, 898, .5, 6), (1884, 892, 1.2, -3), (1790, 922, .58, 4)]:
        tang(x, y, k, g)
    for x, y, k in [(1560, 872, .72), (1640, 892, .8), (1730, 908, 1.0), (1836, 924, 1.05), (1920, 936, 1.3),
                    (1690, 880, .6), (1780, 880, .7)]:
        co(x, y, k)
    # Lá rụng
    rng = Random(9)
    for x, y in [(1392, 936), (1476, 1004), (1290, 1022), (1560, 1050), (1348, 812), (1622, 984), (1210, 964), (1440, 862)]:
        O(x + 12, y + 5, 15, 3, 'a88b69', None)
        la(x, y, rng.uniform(.4, .56), rng.uniform(-20, 30), rng.choice([3, 0]))


def ban_dem(im):
    """Bản đêm trăng: hệ số chung của bộ, thêm sao và ánh trăng loang trên đèo, dọc mặt đường."""
    goc = np.asarray(im).astype('f')
    p = np.asarray(hau_ky(im, 'dem-trang', TRANG, 560)).astype('f')
    y, x = np.ogrid[:1080, :1920]
    a, b, r = TRANG
    d = np.hypot(x - a, (y - b) * 1.15)
    ngoai = np.clip(np.hypot(x - a, y - b) - r + .5, 0, 1)
    p += (np.exp(-(d / 330) ** 2) * ngoai)[:, :, None] * np.array([20, 21, 15], dtype='f')
    t = np.clip((goc.min(2) - 232) / 20, 0, 1)[:, :, None] * .85
    p = p * (1 - t) + np.array([206, 212, 220]) * t
    return Image.fromarray(np.clip(p.round(), 0, 255).astype('uint8'))


def ban_chieu(im):
    """Hoàng hôn: hệ số ánh cam của bộ, nắng loang từ mặt trời trên đèo."""
    p = np.asarray(im).astype('f') * np.array([1.10, .835, .60], dtype='f')
    y, x = np.ogrid[:1080, :1920]
    a, b, _ = MAT_TROI
    chan = np.exp(-((y - 360) / 170) ** 2)
    p += (chan * .55)[:, :, None] * np.array([26, 4, -10], dtype='f') * np.ones((1, 1920, 1), dtype='f')
    g = np.exp(-np.hypot((x - a) / 430, (y - b) / 260) ** 2)
    p += g[:, :, None] * np.array([44, 22, 8], dtype='f')
    return dv.chot(p)


def ban_u_am(im):
    """Trời mưa: bạc màu theo hệ số xám của bộ, màn mưa xa rồi mưa xiên ba lớp."""
    p = np.asarray(im).astype('f')
    lum = (p @ np.array([.299, .587, .114], dtype='f'))[:, :, None]
    p = (p * .70 + lum * .30) * np.array([.70, .765, .80], dtype='f')
    y, x = np.ogrid[:1080, :1920]
    xa = np.clip(1 - np.abs(y - 360) / 190, 0, 1) * (.5 + .5 * np.sin((x + y * .34) / 61) * np.sin((x + y * .34) / 143))
    p += (xa * 15)[:, :, None]
    anh = dv.chot(p)
    rng, s = Random(88), 2
    mn = Image.new('L', (1920 * s, 1080 * s))
    d = ImageDraw.Draw(mn)
    for n, dai, day, mo in [(230, (26, 48), 1, 58), (150, (52, 90), 1.5, 74), (52, (100, 160), 2.2, 84)]:
        for _ in range(n):
            u, v, l = rng.uniform(-40, 2000), rng.uniform(-80, 1080), rng.uniform(*dai)
            d.line([(u * s, v * s), ((u - l * .30) * s, (v + l) * s)], mo, round(day * s))
    mn = mn.resize((1920, 1080), Image.Resampling.LANCZOS)
    return Image.composite(Image.new('RGB', anh.size, '#dfe7e6'), anh, mn)


def render(kieu='ngay'):
    """Cùng một bản vẽ. Riêng u-am thêm mây nặng, suối, cầu, vũng nước và bỏ bóng nắng."""
    mua = kieu == 'u-am'
    dv.moi('a8c4c0')
    troi(kieu)
    doi()
    mat_duong()
    if mua:
        vung_nuoc()
        suoi()
    else:
        bong_do()
    vach()
    ven_duong(mua)
    if mua:
        cau()
    tien_canh(mua)
    return mau_ngay(dv.xuat())


def dat_thu(im, kieu='ngay'):
    """Đặt thử hai nhân vật mẫu cao 41% khung, gấu áo ở 86%."""
    im = im.convert('RGBA')
    for ten, x, lat in [('nam-mau', 730, False), ('nu-mau', 1190, True)]:
        nv = Image.open(HERE.parents[1] / 'nhan-vat' / ten / f'{ten}_bt.png').convert('RGBA')
        nv = nv.crop(nv.getchannel('A').getbbox())
        h = 443
        nv = nv.resize((round(nv.width * h / nv.height), h), Image.Resampling.LANCZOS)
        if lat:
            nv = nv.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        if kieu != 'ngay':  # gần đúng bộ lọc nhân vật của Remotion
            sg, bh = {'dem': (.84, .86), 'u-am': (.93, .84), 'chieu': (.95, 1.0)}[kieu]
            k = nv.getchannel('A')
            nv = ImageEnhance.Color(ImageEnhance.Brightness(nv.convert('RGB')).enhance(sg)).enhance(bh)
            nv.putalpha(k)
        bg = Image.new('L', im.size)
        ImageDraw.Draw(bg).ellipse((x - nv.width * .55, 916, x + nv.width * .55, 942), fill=72)
        im.paste((0, 0, 0, 255), (0, 0), bg.filter(ImageFilter.GaussianBlur(6)))
        im.alpha_composite(nv, (x - nv.width // 2, 929 - h))
    return im.convert('RGB')


BAN = {'ngay': hau_ky, 'chieu': ban_chieu, 'u-am': ban_u_am, 'dem': ban_dem}

if __name__ == '__main__':
    thu = Path(sys.argv[sys.argv.index('--thu') + 1]) if '--thu' in sys.argv else None
    chon = [k for k in BAN if k in sys.argv] or list(BAN)
    for ten in chon:
        chinh = BAN[ten]
        anh = chinh(render(ten))
        anh.save(HERE / f'duong-nui_{ten}.png', compress_level=4)
        print(ten)
        so_do(anh)
        if thu:
            dat_thu(anh, ten).save(thu / f'thu_{ten}.png')
