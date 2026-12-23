"""Dưới nước, ánh trăng rọi xuống thành vệt, rong và đá hai bên.
Chạy: python -B ve.py [biến thể ...] [--thu <thư mục>]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'cong-cu'))
from dung_canh import *
from nha_cua import *


def rong(x, y, h, seed, m='4f7a6a'):
    """Rong dải uốn theo nước."""
    rng = Random(seed)
    for i in range(6):
        dx, hh, g = rng.randint(-50, 50), h * rng.uniform(.55, 1), rng.uniform(-1, 1)
        p = [(x + dx + 26 * sin(j * .9 + g * 3) * (j / 6), y - hh * j / 6) for j in range(7)]
        thuon(p, 22, 3, rng.choice([m, mau(m, .85, .88, .9), sang(m, 1.12)]), 3)


def ve(kieu):
    R(-10, -10, 1940, 1100, '7fb0b8', None)
    for y, k in [(0, 1.12), (170, 1.0), (380, .88), (600, .76), (800, .66)]:
        s, x = f'-20 {y}', -20
        rng = Random(y)
        while x < 1960:
            w = rng.randint(160, 340)
            s += f' Q{x+w*.5} {y+rng.choice([-1, 1])*16} {x+w} {y}'
            x += w
        F(s + ' L1980 1100 -20 1100', mau('7fb0b8', k, k, k))
    # Vệt trăng xuyên nước
    for a, b, c, d in [(840, 900, 420, 640), (930, 1010, 760, 1010), (1040, 1090, 1140, 1330), (1120, 1150, 1450, 1560)]:
        bong_phang([[(a, -10), (b, -10), (d, 930), (c, 930)]], he=(1.12, 1.12, 1.10))
    bong_phang(tron=[(990, -14, 330, 60)], he=(1.35, 1.32, 1.25))
    for i in range(14):
        x = 560 + i * 66
        L(f'{x} {12+(i%3)*9} Q{x+24} {4+(i%3)*9} {x+52} {14+(i%3)*9}', 'd9ece6', 3)
    # Đá xa
    for x, w, t in [(330, 300, 700), (760, 240, 790), (1180, 260, 780), (1600, 320, 690)]:
        P(f'{x-w} 940 Q{x-w*.7} {t+60} {x-w*.2} {t} Q{x+w*.5} {t+20} {x+w} 940', '55828a', '456e77', 3)
    P('-20 900 Q300 850 640 880 Q1000 910 1300 876 Q1600 850 1940 890 L1940 1100 -20 1100', 'a3ad97', '56695f', 4)
    F('-20 980 Q400 940 800 970 Q1300 1000 1940 960 L1940 1100 -20 1100', '8f9b87')
    rng = Random(3)
    for _ in range(60):
        O(rng.uniform(0, 1920), rng.uniform(910, 1070), rng.uniform(4, 16), rng.uniform(2, 5), rng.choice(['7f8b79', 'b6bfa6']), None)
    rong(420, 900, 300, 5)
    rong(1470, 895, 340, 6)
    rong(560, 890, 180, 8, '5b8574')
    for x, y, k, g in [(120, 960, 3.6, 0), (330, 950, 1.9, 4), (1780, 960, 3.8, -3), (1560, 944, 2.0, 0), (480, 930, 1.0, 0), (1400, 934, .9, 0), (700, 900, .6, 0)]:
        tang(x, y, k, g, '8b9488')
    rong(60, 1000, 520, 11)
    rong(230, 1000, 420, 12, '587f58')
    rong(1690, 1000, 460, 13, '587f58')
    rong(1870, 1000, 560, 14)
    for x, y, r in [(700, 620, 13), (724, 560, 9), (712, 500, 15), (1230, 700, 11), (1246, 640, 16), (1222, 590, 8), (520, 420, 9), (1380, 380, 11), (980, 300, 9), (960, 240, 13)]:
        O(x, y, r, r, None, 'cfe6e2', 3)
        L([(x - r * .45, y - r * .3), (x - r * .1, y - r * .6)], 'eaf6f2', 2.5)
    # Vài con cá nhỏ ở xa
    for x, y, s in [(300, 520, 1), (370, 560, 1), (1640, 470, -1), (1560, 500, -1), (1610, 540, -1)]:
        with T(x, y, s * .8, 0, .8):
            P('-34 0 Q-6 -20 30 0 Q-6 18 -34 0', '6f9aa0', '456e77', 3)
            P('-30 0 L-54 -15 -48 0 -54 14', '6f9aa0', '456e77', 3)


chay(__file__, ve, {'dem': dem(None, loa=1, he=(.40, .56, .74))})
