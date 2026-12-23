"""Kiểu tóc, mũ, râu, đạo cụ. Mỗi kiểu tóc trả về (lớp sau thân, (lớp dưới tai, lớp trên tai))."""
from khung import *
from math import cos, sin, radians

# Tóc gọn: một khối liền với đầu, vén sau tai, búi hết lên, không buông lọn (duyệt 22/12/2026)
GAY = 'M12.6 84.4C5 81 -.6 70 -1.4 56C-2 38 8 15 26 6'              # viền sau đầu, từ gáy lên đỉnh
DINH_NU = 'C40 -2 56 -4 70 -1.6C86 -3 100 4 106 15C112 27 113 44 110.6 62'
DINH_NAM = 'C44 -5 76 -5 92 7C107 18 113 38 110.6 58'

def _dau_toc(m, dinh, chan, sang, soi):
    """chan: chân tóc, đi từ mép phải về trước tai (17.6; 58)."""
    d = GAY+dinh+chan+'L13 60V72L14.4 73C14.6 77 14 81 12.6 84.4Z'
    return (P(d, m, 0)+L(soi, 1.4, dam(m, .5))+P(sang, nhat(m, .36), 0)
            + L(GAY+dinh+chan, N)+L('M14.4 73C14.6 77 14 81 12.6 84.4', N))

def re_ngoi(m, bui='', truoc=''):
    """Nữ: mái chia giữa, vén gọn sau tai."""
    s = _dau_toc(m, DINH_NU, 'C107 52 99 46 91 41C83 36 76 30 71 21C65 34 49 43 30 46C24 48 20 52 17.6 58',
                 'M15 34C21 22 35 13.4 52 11C39 17 28 25 22 35.4C20 39 13 38 15 34Z', 'M66 5C56 24 36 34 15 42M77 6C84 20 93 30 103 38')
    return bui, (s+L('M70 -1.6Q70.6 10 71 21', NN), truoc)

def chai_nguoc(m, bui='', truoc=''):
    """Nam: chải ngược hết lên đỉnh đầu."""
    return bui, (_dau_toc(m, DINH_NAM, 'C107 47 101 40 91 37C70 32 46 33 33 42C26 46 21 51 17.6 58',
                 'M13 33C18 23 27 16 37 13C30 19 24 26 20.4 34.4C18.8 38 11 37.4 13 33Z', 'M38 5C28 14 18 27 13 44M46 6C44 16 43 25 43 34M55 5C68 12 81 22 89 33'), truoc)

def quanh_dau(s, dinh):
    """Dải băng quấn quanh đầu: cắt hai đầu dải vừa khít viền tóc."""
    return f'<clipPath id="tt"><path d="{GAY+dinh}Z"/></clipPath><g clip-path="url(#tt)">{s}</g>'+L('M-1.4 56C-2 38 8 15 26 6'+dinh, N)

def bui(x, y, r, m, soi=True):
    s = P(f'M{x-r} {y+r*.2}C{x-r} {y-r*.8} {x-r*.5} {y-r} {x} {y-r}C{x+r*.7} {y-r} {x+r} {y-r*.5} {x+r} {y+r*.1}C{x+r} {y+r*.8} {x+r*.5} {y+r} {x} {y+r}C{x-r*.6} {y+r} {x-r} {y+r*.8} {x-r} {y+r*.2}Z', m)
    if soi: s += L(f'M{x-r*.6} {y+r*.4}Q{x-r*.5} {y-r*.5} {x+r*.2} {y-r*.6}M{x-r*.1} {y+r*.6}Q{x} {y-r*.1} {x+r*.6} {y-r*.2}', 1.2, dam(m, .6))
    return s

def hoa(x, y, r, m, nhuy='#E9B84F', n=5):
    s = ''.join(E(round(r*.62*cos(radians(a)), 2), round(r*.62*sin(radians(a)), 2), r*.5, r*.5, m, 1.2) for a in range(-90, 270, 360//n))
    return G(s+E(0, 0, r*.32, r*.32, nhuy, 1), f'translate({x} {y})')

# ---------- mũ ----------
def _toc_mai(m): return P('M0 40C-3 58 0 76 12.6 84.4C14 81 14.6 77 14.4 73L13 60L17.6 58C19.4 53 22 48 28 42.6L32 28H2Z', m)

def non_la(m='#D9BE85', toc='#5A5052'):
    s = _toc_mai(toc)+P('M20 40C40 30 90 30 108 40L104 24H16Z', toc)
    s += (E(55, 32, 78, 11, dam(m, .35), N)+P('M-24 31C4 8 34 -20 55 -34C76 -20 106 8 134 31C110 43 0 43 -24 31Z', m)
          + L('M-4 21C30 32 80 32 114 21M16 4C38 13 72 13 94 4M34 -13C46 -7 64 -7 76 -13', 1.2, dam(m, .4))
          + L('M55 -34L18 38M55 -34L55 40M55 -34L92 38', 1, dam(m, .25)))
    return '', (s, '')

# ---------- râu, nếp nhăn ----------
def ria(m, k=1.0):
    return (P(f'M73 78.4C66 76.6 58 79 {54-4*k} {84+3*k}C62 84.6 69 83.6 74 81Z', m, 1.2)
            + P(f'M75.5 78.4C81 77 87 79 {88+3*k} {83+3*k}C84 84 79 83.4 75.5 81Z', m, 1.2))
def rau_de(m, dai=14):
    return P(f'M60 94Q68 91 76 94C77 {98+dai*.4} 73 {100+dai*.7} 68 {100+dai}C63 {100+dai*.7} 59 {98+dai*.4} 60 94Z', m, NN)+L(f'M66 97Q67 {100+dai*.3} 67.6 {100+dai*.6}', 1, dam(m, .5))
def rau_dai(m, dai=42):
    d = f'M36 90C48 95 60 90 68 90.5C78 90 90 92 98 84C98 104 88 {100+dai*.6} 68 {100+dai}C48 {100+dai*.6} 36 106 36 90Z'
    return P(d, m)+L(f'M56 97Q58 {100+dai*.4} 64 {100+dai*.75}M70 96Q71 {100+dai*.4} 69 {100+dai*.75}M83 96Q82 {100+dai*.25} 76 {100+dai*.6}', 1.2, dam(m, .35))
def rau_quai_non(m, da, dai=24):
    y = 100+dai
    d = (f'M14 54C12 70 12 88 18 96Q18 104 26 106Q28 114 37 114Q41 {y-3} 50 {y-5}Q58 {y+4} 66 {y-1}Q76 {y+3} 82 {y-6}Q92 {y-6} 95 111Q104 109 105 100Q112 92 109 64'
         'C107 74 101 78 92 79C86 76 80 75.5 75 77.5C70 75.5 60 76 54 80C40 80 28 72 26 49Z')
    return P(d, m)+L(f'M30 90Q34 100 42 104M50 98Q54 108 60 111M88 92Q88 102 82 108M70 100Q71 108 70 114M100 86Q100 92 97 97', 1.2, nhat(m, .22))+E(67, 86.2, 11, 5.6, da, 1.2)
def lun_phun(m='#1C1210'):
    return L('M59 79.4l-1.6 1.8M63 78.6l-1.2 2M80 78.2l1 2M84 78.8l1.4 1.8M68 78.4l-.4 1.8', 1, m)

def nep_nhan(da, tran=True, khoe=True, ma=True):
    c, s = dam(da, .45), ''
    if tran: s += L('M56 44Q68 41 82 44M60 48.4Q69 46.4 78 48.4', 1.1, c)
    if khoe: s += L('M36 63l-4 -1.6M36 66.5l-4 .8M99.6 64l2.6 -1.4', 1.1, c)
    if ma: s += L('M57 76Q52 81 53 87M83.5 77Q87 81 86 86', 1.1, c)
    return s

# ---------- đạo cụ gắn trên người ----------
def quat_xoe(x=36, y=140):
    s = P('M0 0L-19 -15C-12 -27 12 -27 19 -15Z', '#FBF8F0', NN)+L('M0 0L-11 -21M0 0L-3.8 -24M0 0L3.8 -24M0 0L11 -21', 1)+E(0, -1, 1.8, 1.8, '#8A5A3C', 1)
    return G(s, f'translate({x} {y}) rotate(-12)')
def chuoi_hat(m='#7A4E2C', n=17):
    s = L('M44 96C44 122 54 134 66 134C80 134 90 122 90 96', 1.2)
    p = [(44, 96), (44, 122), (54, 134), (66, 134), (80, 134), (90, 122), (90, 96)]
    def bz(a, b, c, d, t):
        r = 1-t
        return tuple(r**3*a[i]+3*r*r*t*b[i]+3*r*t*t*c[i]+t**3*d[i] for i in (0, 1))
    for i in range(n):
        t = i/(n-1)*2
        x, y = bz(*p[:4], t) if t <= 1 else bz(*p[3:], t-1)
        s += E(round(x, 1), round(y, 1), 2.9, 2.9, m, 1.1)
    return s+E(66, 138, 3.6, 3.6, dam(m, .15), 1.2)+L('M66 142V151M64 142L63 150M68 142L69 150', 1.3, '#8A3B32')
def bo_tu(nen='#2F4166', x=69, y=125, con='hac'):
    s = P('M-13 -13H13V13H-13Z', nen, NN)+P('M-11 -11H11V11H-11Z', 'none', .9, '#D8B65A')
    s += L('M-10 8Q-6 5 -3 8Q0 5 3 8Q6 5 10 8', 1, '#9FC3D0')
    s += (P('M-7 1C-4 -5 3 -5 6 -1C3 1 0 4 -4 3Z', '#FFF', .8)+P('M-3 -2C-6 -9 0 -10 3 -8C2 -5 1 -3 0 -1Z', '#FFF', .8)
          + L('M5 -1Q8 -4 6.4 -7', 1.5, '#FFF')+E(6.2, -7.6, 1.2, 1.2, '#C8402F')+L('M7.4 -7.4L9.8 -7', .8)+L('M-1 3L-2 7M1 3L1 7', .8, '#FFF'))
    return G(s, f'translate({x} {y})')
