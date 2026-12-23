"""Điện vua: ngai vàng trên bậc thềm, cột đỏ thếp vàng, thảm đỏ, lư trầm.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *
from noi_that import *


def cot_rong(x, day, cao, k):
    """Cột đỏ có vòng mây vàng."""
    dv.cot(x, day, cao, k, 'a63524')
    with T(x, day, k):
        for v in (-cao + 90, -cao * .52, -110):
            R(-38, v, 76, 26, 'd9a54a', INK, 4)
            for i in (-22, 0, 22):
                O(i, v + 13, 6, 6, 'a63524', '7a5526', 2)
        for v in (-cao * .74, -cao * .33):
            L(f'-30 {v:.0f} Q-6 {v-34:.0f} 6 {v:.0f} Q18 {v+30:.0f} 32 {v-6:.0f}', 'd9a54a', 6)
            L(f'-30 {v+22:.0f} Q-10 {v-4:.0f} 2 {v+24:.0f} Q12 {v+44:.0f} 30 {v+20:.0f}', 'd9a54a', 4)


def ve(kieu):
    phong('gach', 'voi', 'a63524', cots=(), seed=44, mt='b9553f', ms='c9b494')
    # Vách son có ô chạm
    for x0, x1 in ((262, 560), (1360, 1658)):
        song(x0 + 14, 190, x1 - x0 - 28, 260, 'o', 'c08a3a', 'e6cf9a', nk=6)
        R(x0, 486, x1 - x0, 90, '8a2f22', INK, 4)
        for i in range(3):
            w = (x1 - x0) / 3
            R(x0 + i * w + 10, 498, w - 20, 66, 'a63524', 'd9a54a', 3)
    # Bình phong vàng sau ngai
    R(600, 142, 720, 420, 'c08a3a', INK, 6)
    for i in range(5):
        x = 616 + i * 139
        R(x, 160, 131, 390, 'e0b860' if i % 2 else 'd9ac52', '8a6228', 4)
    for x, y, k in ((700, 250, 1), (1220, 250, -1), (690, 420, 1), (1230, 420, -1)):
        with T(x, y, k, 0, abs(k)):
            L('-46 10 Q-50 -20 -20 -22 Q-10 -46 16 -34 Q44 -38 44 -10 Q66 -4 52 14 Q20 20 -46 10', 'a87a32', 6)
            L('-20 -2 Q-6 -16 6 -2 Q18 10 32 -4', 'a87a32', 4)
    # Màn trướng
    P('240 112 L1680 112 1680 150 ' + ' '.join(f'Q{1680-120*(i+.5):.0f} 232 {1680-120*(i+1):.0f} 150' for i in range(12)), 'd9a54a', INK, 5)
    for i in range(12):
        F(f'{1680-120*i-14} 146 Q{1680-120*(i+.5):.0f} 192 {1680-120*(i+1)+14} 146', 'b98438')
        L(f'{1680-120*i-6} 156 Q{1680-120*(i+.5):.0f} 224 {1680-120*(i+1)+6} 156', 'a63524', 4)
    # Bậc ngai
    for w, y in ((390, 556), (460, 596), (530, 638)):
        P([(960 - w, y), (960 + w, y), (960 + w + 14, y + 12), (960 - w - 14, y + 12)], 'd9cbb0', INK, 5)
        R(960 - w - 14, y + 12, 2 * w + 28, 28, 'a89a84', INK, 5)
    # Ngai trước, thảm trải bậc sau để ngai đứng trên bục
    P('830 562 L1090 562 1096 574 824 574', 'b5382a', INK, 4)
    for a, y0, y1, w in ((0, 574, 596, 136), (1, 612, 638, 146), (2, 654, 680, 156)):
        R(960 - w, y0 - (0 if not a else 4), 2 * w, y1 - y0 + 4, '8f2a20', INK, 4)
        P([(960 - w, y1), (960 + w, y1), (960 + w + 8, y1 + 14), (960 - w - 8, y1 + 14)], 'b5382a', INK, 4)
    ngai(960, 572, .86)
    P('792 690 L1128 690 1330 1100 590 1100', 'b5382a', INK, 5)
    for s in (-1, 1):
        L([(960 + s * 150, 694), (960 + s * 338, 1098)], 'd9a54a', 6)
        L([(960 + s * 134, 694), (960 + s * 306, 1098)], 'd9a54a', 3)
    # Quạt lông, lư trầm, hạc đồng
    for s in (-1, 1):
        x = 960 + s * 300
        L([(x, 600), (x, 330)], INK, 13)
        L([(x, 600), (x, 330)], 'd9a54a', 7)
        P(f'{x-14} 340 Q{x-84} 300 {x-60} 214 Q{x} 168 {x+60} 214 Q{x+84} 300 {x+14} 340', 'a63524', INK, 5)
        for a in (-38, -13, 13, 38):
            L([(x + a * .2, 332), (x + a * 1.25, 214)], 'd9a54a', 4)
        O(x, 316, 18, 18, 'd9a54a', INK, 4)
        with T(960 + s * 706, 760, 1.05):
            O(4, 2, 76, 12, '7a6650', None)
            for u in (-38, 38):
                P(f'{u-9} 0 L{u-14} -36 {u+14} -36 {u+9} 0', 'a5803c', INK, 4)
            P('-62 -96 Q-74 -40 -38 -30 L38 -30 Q74 -40 62 -96', 'c08a3a', INK, 5)
            F('10 -96 Q26 -52 4 -30 L38 -30 Q74 -40 62 -96', '855c28')
            P('-74 -108 L74 -108 68 -94 -68 -94', 'd9a54a', INK, 4)
            P('-46 -110 Q-40 -150 0 -154 Q40 -150 46 -110', 'c08a3a', INK, 4)
            for u in (-22, 0, 22):
                O(u, -128, 7, 5, '4b3726', INK, 2.4)
            O(0, -162, 11, 11, 'd9a54a', INK, 4)
            for d, h in ((-10, 60), (12, 90)):
                L(f'{d} -172 Q{d-22} {-190-h*.2} {d} {-200-h*.4} Q{d+22} {-214-h*.6} {d+3} {-230-h}', 'f0ead6', 5)
    # Cột lớn hai bên
    for x, day, cao, k in ((400, 660, 780, .74), (1520, 660, 780, .74), (110, 870, 800, 1.2), (1810, 870, 800, 1.2)):
        cot_rong(x, day, cao, k)


chay(__file__, ve, {'ngay': ngay})
