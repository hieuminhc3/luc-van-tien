"""Con vật riêng của phim Lục Vân Tiên. Tất cả quay sang phải, cùng nét và cùng khung với ngựa trong con_vat.py."""
from chung import *
from con_vat import KN

# ---------- cọp ----------
LONG, KEM, SOC, HONG = '#DB9445', '#F6E9CF', '#3B2A25', '#D98E7C'
THAN_COP = 'M12 106C6 80 26 62 58 61C88 60 112 68 138 60C160 58 170 84 162 112C154 136 124 142 90 142C52 144 18 138 12 106Z'
# mỗi chân: khớp trên -> gối -> bàn chân. Thứ tự: sau-xa, trước-xa, sau-gần, trước-gần
CHAN_COP = {
 'dung':   [((52, 120), (52, 154), (52, 186)), ((146, 116), (146, 152), (146, 186)), ((32, 116), (28, 152), (30, 188)), ((124, 118), (124, 154), (124, 188))],
 'buoc-1': [((52, 120), (62, 150), (70, 182)), ((146, 116), (138, 150), (122, 178)), ((32, 116), (20, 150), (4, 182)), ((124, 118), (140, 150), (152, 188))],
 'buoc-2': [((52, 120), (40, 150), (24, 178)), ((146, 116), (160, 148), (172, 184)), ((32, 116), (42, 152), (50, 188)), ((124, 118), (116, 152), (100, 182))],
 'phi':    [((52, 116), (24, 138), (-10, 150)), ((146, 112), (180, 128), (206, 142)), ((34, 116), (4, 140), (-32, 146)), ((128, 116), (162, 138), (186, 158))],
}

def chan_cop(k, m):
    (a, b), (c, d), (e, f) = k
    n = ((e-c)**2+(f-d)**2)**.5; u, v = e-(e-c)/n*9, f-(f-d)/n*9
    p = f'M{a} {b}Q{c} {d} {u:.1f} {v:.1f}'
    s = L(p, 25+5)+L(p, 25, m)
    # vằn ngang ống chân, nằm gọn trong bề rộng chân
    for t in (.52, .74):
        x = (1-t)**2*a+2*t*(1-t)*c+t*t*e; y = (1-t)**2*b+2*t*(1-t)*d+t*t*f
        dx, dy = 2*(1-t)*(c-a)+2*t*(e-c), 2*(1-t)*(d-b)+2*t*(f-d); n = (dx*dx+dy*dy)**.5; nx, ny = -dy/n, dx/n
        s += L(f'M{x+nx*11:.1f} {y+ny*11:.1f}L{x-nx*1:.1f} {y-ny*1+2:.1f}', 4.4, SOC)
    ban = P('M-14 2C-15 -9 -4 -12 5 -10C16 -8 20 0 18 7Q2 12 -13 7Z', KEM)+L('M5 1.5V8M11.5 1.5V7.5', 1.6)
    return s+G(ban, f'translate({e} {f})')

def duoi_cop(d):
    s = L(d, 15+5)+L(d, 15, LONG)
    # khoanh vằn: nét đứt cùng đường với đuôi, chóp đuôi sẫm
    return s+L(d, 15, SOC, 'pathLength="100" stroke-dasharray="6 14" stroke-dashoffset="-14" stroke-linecap="butt"')+L(d, 15, SOC, 'pathLength="100" stroke-dasharray="0 93 7"')

def soc_lung(x, y, dai, rong=6, nghieng=4):
    return P(f'M{x-rong} {y}Q{x-rong+1} {y+dai*.55} {x+nghieng} {y+dai}Q{x+rong+1} {y+dai*.5} {x+rong} {y}Z', SOC, 0)

DAU_COP = 'M-45 4C-46 -24 -24 -40 3 -40C30 -40 47 -22 46 3C47 13 50 18 53 23C46 24 43 26 38 29C28 38 14 41 1 41C-14 41 -26 37 -35 30C-41 29 -46 28 -52 27C-47 20 -45 14 -45 4Z'
def dau_cop(net_mat):
    """Đầu quay 3/4 như đầu nhân vật, tâm (0,0). net_mat: hien | lam-li | gam | nham"""
    s = ''
    for x, y, g in ((-31, -31, -14), (30, -33, 14)):
        s += G(P('M-14 8C-17 -8 -8 -17 1 -17C11 -17 17 -7 14 8Z', LONG)+P('M-7 6C-9 -4 -4 -10 1 -10C7 -10 9 -3 7 6Z', HONG, 0), f'translate({x} {y}) rotate({g})')
    t = toi('M-46 -40H-22C-34 -14 -34 20 -6 42H-54Z', .1)
    # mảng kem: hai bên má, trên mắt, quanh mõm
    t += P('M-60 14C-44 12 -36 20 -30 44H-60Z', KEM, 0)+P('M64 12C50 12 45 20 38 44H64Z', KEM, 0)
    t += E(-9, -14, 9.5, 6.5, KEM)+E(32, -14, 8.5, 6.5, KEM)+E(13, 23, 27, 18, KEM)
    # chữ vương trên trán và vằn má
    t += L('M3 -33Q12 -36 21 -33M4 -26Q12 -29 20 -26M6 -19.5Q12 -21.5 18 -19.5M12 -40V-19', 3.4, SOC)
    for d in ('M-48 -12Q-36 -14 -27 -8Q-37 -7 -47 -4Z', 'M-50 4Q-38 1 -29 5Q-39 8 -49 11Z', 'M50 -13Q44 -13 40 -8Q45 -7 50 -5Z', 'M52 3Q46 1 42 5Q46 8 52 10Z'):
        t += P(d, SOC, 0)
    s += hop(DAU_COP, LONG, t, ma='dc')
    # mắt
    for x, k in ((-9, 1), (32, .92)):
        if net_mat == 'nham': s += L(f'M{x-7*k} -2Q{x} 5 {x+7*k} -2', 2.4); continue
        s += E(x, 0, 5.8*k, 7.4, '#241619')+E(x+2*k, -3, 2*k, 2.4, '#FFF')
        if net_mat == 'lam-li': s += L(f'M{x-8*k} {-6 if x < 0 else -4.6}L{x+8*k} {-4.6 if x < 0 else -6}', 2.4)
    if net_mat == 'gam':
        s = s.replace(E(-9, 0, 5.8, 7.4, '#241619')+E(-7, -3, 2, 2.4, '#FFF'), P('M-18 -6L0 1Q-1 9 -9 9Q-17 7 -18 -6Z', '#F4D777', 2)+E(-7.5, 3.6, 2.6, 4, '#241619')+L('M-20 -10L1 -2', 4.2))
        s = s.replace(E(32, 0, 5.8*.92, 7.4, '#241619')+E(32+2*.92, -3, 2*.92, 2.4, '#FFF'), P('M40 -6L24 1Q25 9 32 9Q39 7 40 -6Z', '#F4D777', 2)+E(31, 3.6, 2.4, 4, '#241619')+L('M42 -10L23 -2', 4.2))
    elif net_mat != 'lam-li':
        s += E(-22, 14, 8, 6, '#E58A6C', them='opacity=".5"')
    # mũi, miệng, ria
    if net_mat == 'gam':
        mieng = 'M-4 20Q5 16 14 19Q23 16 32 20C32 36 25 44 14 44C3 44 -4 36 -4 20Z'
        s += hop(mieng, '#7A2B28', E(14, 41, 10, 7, '#DB7D70'), ma='mc')
        s += P('M0 19.5L7 18.5L4.5 28Z', '#FFFBEF', 1.6)+P('M21 18.5L28 19.5L24.5 28Z', '#FFFBEF', 1.6)+P('M5 40.6L8.5 33L11 42.6Z', '#FFFBEF', 1.4)+P('M18 42.6L20.5 33L24 40.4Z', '#FFFBEF', 1.4)
    else:
        s += L('M14 17V22M14 22Q8 28 2 23.5M14 22Q20 28 26 23.5', 2)
        if net_mat == 'lam-li': s += P('M4.5 25L9.5 25.6L7 31Z', '#FFFBEF', 1.3)+P('M18.5 25.6L23.5 25L21 31Z', '#FFFBEF', 1.3)
    s += P('M7 9Q14 6.5 21 9Q20 15 14 17.5Q8 15 7 9Z', '#B4574A', 1.8)+E(12, 10.6, 2.4, 1.2, '#E9A895')
    s += L('M-10 20L-30 17M-10 25L-29 28M37 20L54 16M37 25L54 28', 1.2)
    return s

def cop(dang, mat):
    phi = dang == 'phi'
    k = CHAN_COP[dang]; xa = dam(LONG, .18)
    s = bong(90, 199, 96 if phi else 112, 5 if phi else 7)
    s += chan_cop(k[0], xa)+chan_cop(k[1], xa)
    s += duoi_cop('M22 92C-4 96 -30 92 -44 72C-50 62 -48 54 -42 50' if phi else 'M22 92C-6 98 -30 88 -32 64C-34 42 -22 34 -26 14')
    s += chan_cop(k[2], LONG)+chan_cop(k[3], LONG)
    t = P('M20 122C50 134 96 124 128 122C146 118 160 110 172 96V150H14Z', KEM, 0)+toi('M8 118C40 136 110 138 170 108V150H8Z', .12)
    t += ''.join(soc_lung(x, 56, d, r, n) for x, d, r, n in ((34, 40, 5.5, -5), (54, 50, 6, -3), (76, 42, 6, 1), (98, 52, 6, 3), (119, 42, 5.5, 5)))
    t += L('M48 96Q60 112 50 136', 1.7, dam(LONG, .45))+P('M14 104Q26 104 33 111Q23 113 14 112Z', SOC, 0)
    s += hop(THAN_COP, LONG, t, ma='tc')
    return s+G(dau_cop(mat), 'translate(168 58)' if not phi else 'translate(178 54) rotate(-4)')

def cop_quy():
    """Hai chân trước duỗi sát đất, mông cao, đầu cúi, mắt nhắm."""
    xa = dam(LONG, .18)
    s = bong(96, 199, 116, 7)
    s += chan_cop(((52, 112), (54, 150), (52, 186)), xa)+chan_cop(((140, 150), (160, 178), (196, 184)), xa)
    s += duoi_cop('M24 78C2 74 -16 58 -12 36C-8 20 -24 14 -30 0')
    s += chan_cop(((34, 108), (24, 152), (30, 188)), LONG)
    t = P('M20 122C50 134 96 124 128 122C146 118 160 110 172 96V150H14Z', KEM, 0)+toi('M8 118C40 136 110 138 170 108V150H8Z', .12)
    t += ''.join(soc_lung(x, 56, d, r, n) for x, d, r, n in ((34, 40, 5.5, -5), (54, 50, 6, -3), (76, 42, 6, 1), (98, 52, 6, 3), (119, 42, 5.5, 5)))
    t += L('M48 96Q60 112 50 136', 1.7, dam(LONG, .45))+P('M14 104Q26 104 33 111Q23 113 14 112Z', SOC, 0)
    s += G(hop(THAN_COP, LONG, t, ma='tc'), 'translate(-4 -18) rotate(20 30 100)')
    s += chan_cop(((140, 140), (134, 176), (174, 187)), LONG)
    return s+G(dau_cop('nham'), 'translate(168 132) rotate(9)')

them('con-vat', 'cop', 'Cọp', KN, {'dung': cop('dung', 'hien'), 'buoc-1': cop('buoc-1', 'lam-li'), 'buoc-2': cop('buoc-2', 'lam-li'), 'phi': cop('phi', 'lam-li'), 'gam': cop('dung', 'gam'), 'quy': cop_quy()})

# ---------- dùng chung ----------
MAT_DEN = '#241619'
def mat_tron(x, y, k=1, mi=None):
    """Mắt đen có đốm sáng như mắt ngựa. mi: độ sụp của mí trên."""
    s = E(x, y, 5.6*k, 7.2*k, MAT_DEN)+E(x+1.9*k, y-2.8*k, 1.9*k, 2.3*k, '#FFF')
    return s+(mi or '')
def duong_cong(diem, n=14):
    """Đường cong trơn đi qua các điểm (Catmull-Rom) -> danh sách điểm."""
    d = [diem[0]]+list(diem)+[diem[-1]]; o = []
    for i in range(1, len(d)-2):
        a, b, c, e = d[i-1], d[i], d[i+1], d[i+2]
        for j in range(n):
            t = j/n
            o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-e[k])*t*t+(3*b[k]-a[k]-3*c[k]+e[k])*t**3) for k in (0, 1)))
    return o+[tuple(diem[-1])]
def khuc(ds, rong, lech=0, tu=0, den=1):
    """Dải thân dày mỏng theo rong(t), lệch khỏi tim một đoạn lech(t)*bề rộng. Trả về đường SVG kín."""
    n = len(ds)-1; tren, duoi = [], []
    for i in range(round(tu*n), round(den*n)+1):
        (x0, y0), (x1, y1) = ds[max(0, i-1)], ds[min(n, i+1)]
        dx, dy = x1-x0, y1-y0; l = (dx*dx+dy*dy)**.5 or 1; nx, ny = dy/l, -dx/l; w = rong(i/n)
        a, b = (1, -1) if not lech else lech
        x, y = ds[i]; tren.append((x+nx*w*a, y+ny*w*a)); duoi.append((x+nx*w*b, y+ny*w*b))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in tren+duoi[::-1])+'Z'
def tai_diem(ds, t):
    n = len(ds)-1; i = min(n-1, max(1, round(t*n))); (x0, y0), (x1, y1) = ds[i-1], ds[i+1]
    return ds[i], __import__('math').degrees(__import__('math').atan2(y1-y0, x1-x0))
def bong_mau(s, mau, ma):
    r, g, b = (int(mau[i:i+2], 16)/255 for i in (1, 3, 5))
    return f'<filter id="{ma}" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 {r:.3f} 0 0 0 0 {g:.3f} 0 0 0 0 {b:.3f} 0 0 0 1 0"/></filter>'+G(s, them=f'filter="url(#{ma})"')

# ---------- giao long ----------
def giao_long():
    X, BUNG, VAY, SUNG = '#5E8C74', '#E9D9A0', '#2F6B6C', '#E3C489'
    ds = duong_cong([(-158, -44), (-150, 0), (-112, 34), (-66, 22), (-34, -22), (8, -34), (42, 2), (76, 32), (108, 10), (112, -34)])
    rong = lambda t: 3+19*min(1, t*2.1)**.8-3*max(0, t-.8)/.2
    s = ''
    # vây đuôi
    s += G(''.join(P(f'M4 0C-10 -6 -22 {y} -34 {z}C-30 {z+12} -14 14 4 6Z', VAY, 2.2) for y, z in ((-26, -30), (-8, -8), (12, 14))), 'translate(-156 -40) rotate(62)')
    # vây lưng: cắm từng chiếc theo lưng, nằm sau thân
    for i in range(3, 27):
        t = i/28; (x, y), g = tai_diem(ds, t); w = rong(t)
        s += G(P(f'M-7 {-w+3}C-6 {-w-8} -12 {-w-13} -15 {-w-15}C-3 {-w-16} 7 {-w-8} 8 {-w+3}Z', VAY, 2), f'translate({x:.1f} {y:.1f}) rotate({g:.0f})')
    def chan(x, y, g, m):
        return G(L('M0 0Q10 12 2 26', 17)+L('M0 0Q10 12 2 26', 12, m)+''.join(P(f'M{a} 27Q{a+3} 38 {a+8} 40Q{a+9} 32 {a+6} 25Z', SUNG, 1.8) for a in (-7, -1, 5))+E(2, 26, 9, 6.5, m, 2), f'translate({x} {y}) rotate({g})')
    s += chan(-24, -8, 34, dam(X, .2))+chan(92, 32, 6, dam(X, .2))
    than = khuc(ds, rong)
    vay = ''
    for i in range(2, 40):
        t = i/41; (x, y), g = tai_diem(ds, t); w = rong(t)
        vay += G(''.join(L(f'M-3 {v*w:.1f}q5 {w*.17:.1f} 0 {w*.34:.1f}', 1.3, dam(X, .4)) for v in (-.78, -.36, .02)), f'translate({x:.1f} {y:.1f}) rotate({g:.0f})')
    bung = P(khuc(ds, rong, (-.42, -1.1)), BUNG, 0)+''.join(G(L(f'M0 {rong(i/60)*.45:.1f}V{rong(i/60)+2:.1f}', 1.3, dam(BUNG, .4)), 'translate({:.1f} {:.1f}) rotate({:.0f})'.format(*tai_diem(ds, i/60)[0], tai_diem(ds, i/60)[1])) for i in range(6, 60))
    s += hop(than, X, vay+bung+P(khuc(ds, rong, (-.72, -1.1)), INK, 0, them='opacity=".14"'), ma='gl')
    s += chan(-48, 6, 30, X)+chan(66, 36, -8, X)
    # đầu
    bom = ''.join(P(d, VAY, 2.2) for d in ('M-16 -20C-34 -34 -52 -30 -60 -22C-46 -20 -40 -12 -34 -2Z', 'M-22 -8C-42 -14 -56 -4 -60 8C-48 4 -38 8 -30 14Z', 'M-22 4C-38 6 -46 20 -44 32C-36 24 -26 24 -16 22Z'))
    dau = P('M2 -26C-4 -44 -20 -54 -36 -54C-28 -48 -24 -42 -22 -36L-30 -34C-22 -30 -16 -26 -10 -22Z', SUNG)+bom
    dau += L('M46 2C60 8 70 22 62 38C58 46 50 44 50 38', 5)+L('M46 2C60 8 70 22 62 38C58 46 50 44 50 38', 2.4, SUNG)
    hd = 'M-27 4C-31 -20 -10 -35 12 -30C24 -27 30 -20 40 -19C55 -18 62 -7 57 3C53 13 42 15 30 16C18 26 -21 27 -27 4Z'
    dau += hop(hd, X, P('M-30 14C-6 22 12 10 26 6C40 4 52 6 62 2V34H-30Z', BUNG, 0)+toi('M-30 -34H-14C-22 -14 -20 10 -6 28H-32Z', .12)+E(4, 8, 8, 6, '#E89A7C', them='opacity=".6"'), ma='gd')
    dau += P('M14 -29C8 -46 -2 -56 -16 -62C-12 -54 -11 -48 -12 -42L-19 -43C-12 -36 -4 -30 2 -26Z', SUNG)
    dau += mat_tron(14, -9, 1.05)+L('M5 -19Q14 -26 24 -19', 2.6)+E(50, -9, 2.4, 1.8, dam(X, .6))+L('M57 3Q44 10 27 5Q24 4 22 1', 2)+P('M44 7.4L48 6.4L47 12Z', '#FFF', 1.2)
    s += G(dau, 'translate(118 -52)')
    return s
gl = giao_long()
them('con-vat', 'giao-long', 'Giao long', (-198, -122, 392, 212), {'boi': gl, 'bong': bong_mau(gl, '#1D3B49', 'gb')}, 1.35)

# ---------- chuột ----------
def chuot():
    M, B, H = '#9C8C80', '#EADFCB', '#DDA192'
    s = bong(0, 50, 54, 5)
    s += L('M-40 34C-66 38 -70 10 -56 4C-46 0 -42 12 -50 14', 6)+L('M-40 34C-66 38 -70 10 -56 4C-46 0 -42 12 -50 14', 3, H)
    s += P('M-20 44C-20 38 4 38 6 48H-22Z', H, 2)
    than = 'M-46 28C-46 0 -22 -14 2 -10C12 -20 28 -24 40 -18C52 -14 62 -10 66 -5C66 3 52 8 42 9C40 30 34 48 8 48H-24C-40 48 -46 40 -46 28Z'
    s += hop(than, M, P('M20 6C26 24 14 44 -2 50H40V4Z', B, 0)+P('M34 6Q50 8 68 -4V14H34Z', B, 0)+toi('M-50 24C-34 42 -4 44 10 38V52H-50Z', .14)+L('M-22 46C-34 34 -26 18 -8 20', 1.7, dam(M, .45))+E(36, 1, 6, 4.4, '#E89A8C', them='opacity=".6"'), ma='ch')
    s += P('M2 -12C-4 -34 10 -44 22 -38C34 -32 30 -14 20 -10Z', M)+P('M7 -14C4 -28 12 -36 20 -32C27 -28 25 -17 18 -13Z', H, 0)
    s += P('M-14 -10C-22 -26 -14 -38 -2 -36C6 -34 8 -20 4 -11Z', dam(M, .1))+P('M-9 -13C-14 -24 -9 -31 -2 -30C3 -28 4 -19 1 -13Z', dam(H, .08), 0)
    s += mat_tron(42, -8, .72)+E(66, -5, 4, 3.6, '#7A3E3A', 1.8)+L('M58 5Q52 8 47 5', 1.6)+L('M52 1L70 6M52 3L66 12M54 -1L72 -1', 1)
    s += L('M26 24Q36 26 40 20', 8.5)+L('M26 24Q36 26 40 20', 4.6, H)+L('M32 30Q40 32 45 27', 8.5)+L('M32 30Q40 32 45 27', 4.6, H)
    return s+P('M12 48C12 41 30 42 32 48Z', H, 2)
them('con-vat', 'chuot', 'Chuột nhỏ', (-78, -52, 156, 112), {'': chuot()}, .34)

# ---------- chim hồng ----------
def chim_hong(canh):
    M, T, D = '#8C7B6B', '#F3EAD9', '#4A3D36'
    xa = {'canh-len': 'M-2 -6C-14 -34 -34 -62 -62 -80C-62 -44 -44 -10 -20 6Z', 'canh-xuong': 'M-4 8C-10 34 -24 60 -48 78C-26 78 6 52 16 14Z', 'luon': 'M4 -6C-20 -22 -52 -32 -86 -28C-64 -14 -34 0 -8 6Z'}[canh]
    gan = {'canh-len': 'M22 -4C24 -40 12 -76 -12 -100C-26 -64 -26 -22 -8 6C0 14 20 10 22 -4Z', 'canh-xuong': 'M22 4C22 44 6 78 -26 98C-26 64 -18 28 -8 2C0 -8 20 -8 22 4Z', 'luon': 'M26 2C2 20 -44 32 -92 26C-66 10 -36 -4 -8 -6Z'}[canh]
    long = {'canh-len': 'M12 -8C12 -36 4 -62 -9 -82M3 -4C0 -28 -8 -50 -17 -66M-5 0C-10 -16 -16 -30 -20 -42', 'canh-xuong': 'M14 8C12 40 0 66 -18 82M5 8C2 32 -8 54 -20 66M-4 10C-8 26 -14 38 -19 46', 'luon': 'M16 2C-6 14 -40 23 -74 23M4 -1C-14 10 -40 16 -64 17M-6 -3C-22 4 -40 8 -54 9'}[canh]
    s = P(xa, dam(M, .3))+P('M-38 0C-54 -8 -72 -8 -86 -2C-74 4 -76 10 -84 14C-68 18 -50 14 -36 10Z', D)
    than = 'M-44 4C-34 -14 0 -20 24 -14C42 -12 58 -18 72 -22C82 -30 98 -28 102 -18C104 -10 94 -6 84 -8C66 -2 50 8 34 14C6 24 -34 20 -44 4Z'
    s += hop(than, M, P('M-46 8C-10 16 20 10 44 0C58 -4 70 -8 84 -10L70 30H-46Z', T, 0)+toi('M-46 12C-6 24 26 16 40 6V30H-46Z', .12)+P('M66 -30C62 -14 70 -4 80 -4L110 -10V-34Z', D, 0)+P('M82 -10C76 -14 80 -20 88 -14L92 -4H80Z', T, 0), ma='cho')
    s += P('M100 -22C110 -22 118 -17 121 -13C114 -11 104 -11 99 -12Z', '#D98B3E', 2.2)+E(92, -20, 2.7, 3.3, '#120C10')+E(93, -21.2, 1.1, 1.3, '#FFF')
    return s+P(gan, M)+L(long, 1.6, nhat(M, .4))
them('con-vat', 'chim-hong', 'Chim hồng (ngỗng trời)', (-104, -108, 232, 214), {c: chim_hong(c) for c in ('canh-len', 'canh-xuong', 'luon')}, .42)

# ---------- cá ----------
def ca(lon):
    M, B, V = ('#4E6472', '#B9C4C2', '#38495A') if lon else ('#DE9448', '#F8E8C8', '#C9682F')
    s = P('M-58 0C-78 -14 -92 -34 -100 -40C-102 -20 -94 -6 -88 0C-96 10 -102 26 -98 42C-86 34 -72 16 -58 4Z', V)+L('M-66 -4L-92 -26M-66 4L-90 28M-68 0H-84', 1.5, nhat(V, .3))
    s += P('M-34 -26C-28 -48 6 -56 32 -44C24 -40 22 -34 24 -26Z' if not lon else 'M-40 -24C-30 -50 -4 -60 14 -54C8 -46 10 -36 16 -28Z', V)+L('M-22 -30L-14 -44M-6 -34L0 -48' if lon else 'M-20 -30L-12 -44M-4 -34L4 -48M10 -34L18 -45', 1.5, nhat(V, .3))
    than = 'M-64 0C-46 -28 -6 -40 34 -34C62 -30 86 -14 92 2C84 18 62 30 34 32C-6 38 -44 26 -64 0Z'
    vay = ''.join(L(f'M{x+(6 if j%2 else 0)} {y}q7 5 0 11', 1.5, dam(M, .38)) for j, y in enumerate(range(-30, 26, 11)) for x in range(-46, 34, 13))
    s += hop(than, M, vay+P('M-66 8C-30 26 30 26 60 10C74 6 86 6 96 4V44H-66Z', B, 0)+toi('M-66 16C-30 34 40 34 94 8V44H-66Z', .13)+P('M42 -40C30 -18 32 14 44 38H100V-40Z', nhat(M, .1), 0)+P('M40 14Q66 16 96 2V40H46Z', B, 0)+L('M42 -34C30 -14 32 12 44 34', 2.2, dam(M, .5)), ma='ca')
    s += P('M20 14C10 26 -4 34 -18 34C-12 24 -8 14 4 8Z', V, 2.2)+L('M10 16L-6 28', 1.4, nhat(V, .3))
    s += mat_tron(62, -8, .95)
    if lon: s += L('M52 -20L70 -14', 3)+L('M91 4Q80 12 70 9', 2)
    else: s += L('M91 4Q84 10 77 6', 2)+E(52, 6, 6.5, 5, '#E8735A', them='opacity=".45"')+L('M84 10Q90 18 86 24M78 13Q80 20 76 25', 1.8)
    return s
them('con-vat', 'ca', 'Cá', (-110, -66, 212, 118), {'nho': ca(False), 'lon': ca(True)}, .4)

# ---------- ếch ----------
def ech_ngoi():
    M, B = '#7FA456', '#EFE8BE'; X = dam(M, .16)
    s = bong(0, 76, 82, 7)
    for h in (-1, 1): s += G(P('M34 66C24 34 44 14 66 24C86 34 84 62 70 72Z', X)+P('M30 72C38 62 60 62 86 70C88 76 80 78 74 77H34Z', M)+L('M60 77L64 71M72 77L75 72', 1.6), f'scale({h} 1)')
    than = 'M-48 30C-50 -2 -30 -16 0 -16C30 -16 50 -2 48 30C48 62 30 76 0 76C-30 76 -48 62 -48 30Z'
    s += hop(than, M, P('M-32 24C-34 58 -18 80 0 80C18 80 34 58 32 24Q0 40 -32 24Z', B, 0)+toi('M20 -20C40 20 30 60 10 80H56V-20Z', .12), ma='et')
    for h in (-1, 1): s += G(L('M22 40Q32 56 24 68', 15)+L('M22 40Q32 56 24 68', 10, M)+P('M10 76C10 66 34 64 40 76Z', M, 2.2)+L('M20 76L21 70M29 76L29 70', 1.5), f'scale({h} 1)')
    for h in (-1, 1): s += E(h*28, -52, 18, 18, M, 2.5)
    dau = 'M-58 -20C-60 -42 -34 -54 0 -54C34 -54 60 -42 58 -20C58 4 34 16 0 16C-34 16 -58 4 -58 -20Z'
    s += hop(dau, M, P('M-60 -12C-40 6 40 6 60 -12V20H-60Z', B, 0)+''.join(E(x, y, a, a*.7, X) for x, y, a in ((-12, -44, 5), (6, -40, 3.6), (-2, -34, 2.6))), ma='ed')
    for h in (-1, 1):
        s += E(h*28, -54, 12.5, 12.5, '#FFFDF2', 1.8)+E(h*28+1, -57, 6, 7.2, MAT_DEN)+E(h*28+3, -60, 2, 2.4, '#FFF')+E(h*42, -14, 8.5, 6, '#E58A6C', them='opacity=".55"')
    return s+L('M-34 -14Q0 8 34 -14', 2.6)+E(-5, -26, 1.7, 1.4, dam(M, .6))+E(5, -26, 1.7, 1.4, dam(M, .6))
def ech_gieng():
    D, DA = '#6A4E3A', '#9A948A'
    # lát cắt dọc: đất hai bên, lòng giếng tối dần, vệt trời ở miệng
    s = P('M-88 -70H88V88H-88Z', D, 0)+''.join(E(x, y, a, a*.7, dam(D, .2)) for x, y, a in ((-76, -40, 5), (-66, 10, 4), (-78, 52, 6), (74, -30, 5), (70, 24, 5), (78, 64, 4)))+P('M-88 -78Q-44 -84 0 -78T88 -78V-62Q44 -68 0 -62T-88 -62Z', '#86984F', 2)
    s += P('M-44 -92H44V84H-44Z', '#26313A', 0)+P('M-44 -92H44V-46Q0 -36 -44 -46Z', '#A9CBD0', 0)+P('M-44 -47Q0 -37 44 -47V-8Q0 4 -44 -8Z', '#4C6470', 0)+E(-14, -72, 14, 4.6, '#EEF2EA')+E(-4, -76, 9, 4, '#EEF2EA')
    s += P('M-44 58Q0 50 44 58V84H-44Z', '#3E6A74', 0)+L('M-30 62Q-20 59 -10 62M10 66Q22 63 34 66', 1.6, '#8FB6B8')
    for h in (-1, 1):
        for i, y in enumerate(range(-66, 84, 15)):
            s += P(f'M{h*44} {y}H{h*(60 if i%2 else 56)}V{y+15}H{h*44}Z', DA if i % 3 else dam(DA, .14), 1.8)
        s += P(f'M{h*40} -96H{h*64}V-66H{h*40}Z', nhat(DA, .12), 2.4)+L(f'M{h*44} -81H{h*60}', 1.4, dam(DA, .4))
    s += L('M-88 88H88', 2.5)
    return s+G(ech_ngoi().replace('id="et"', 'id="et2"').replace('#et)', '#et2)').replace('id="ed"', 'id="ed2"').replace('#ed)', '#ed2)').replace('id="bg"', 'id="bg2"').replace('#bg)', '#bg2)'), 'translate(0 46) scale(.42)')
them('con-vat', 'ech', 'Ếch', (-94, -102, 188, 196), {'ngoi': ech_ngoi(), 'gieng': ech_gieng()}, .42)

# ---------- trâu ----------
TRAU, SUNG_T, MOM = '#6E6673', '#B9AE9C', '#A8979A'
def dau_trau(ma):
    s = ''
    for h in (-1, 1):
        sung = 'M8 -28C34 -32 62 -40 70 -68C74 -80 70 -90 62 -96C64 -76 46 -60 8 -52Z'
        s += G(hop(sung, SUNG_T, P('M8 -30C40 -34 66 -42 74 -72L80 -36L20 -22Z', dam(SUNG_T, .25), 0)+L('M24 -54L28 -32M36 -56L42 -37M48 -62L56 -45M57 -70L66 -57', 1.6, dam(SUNG_T, .45)), ma=f'{ma}s{h+1}')+P('M30 -26C46 -32 62 -26 70 -14C58 -8 42 -8 30 -14Z', TRAU)+P('M38 -22C48 -25 58 -21 62 -15C54 -13 46 -13 38 -17Z', '#C99C94', 0), f'scale({h} 1)')
    dau = 'M-36 -30C-34 -54 34 -54 36 -30C38 -8 30 12 28 28C26 46 -26 46 -28 28C-30 12 -38 -8 -36 -30Z'
    s += hop(dau, TRAU, toi('M-40 -56H-20C-30 -20 -22 20 -10 50H-40Z', .13)+E(0, 30, 29, 19, MOM)+P('M-12 -52C-8 -40 -4 -38 0 -30C4 -38 8 -40 12 -52Z', dam(TRAU, .3), 0), ma=f'{ma}d')
    for x in (-17, 19): s += E(x, -14, 6.4, 7.6, MAT_DEN)+E(x+2, -12.4, 1.9, 2.2, '#FFF')+P(f'M{x-9} -14Q{x} -18 {x+9} -14V-24H{x-9}Z', TRAU, 0)+L(f'M{x-9} -14Q{x} -18 {x+9} -14', 2.4)
    s += E(-24, 4, 7, 5, '#D98A84', them='opacity=".5"')+E(-9, 25, 3.6, 4.6, '#3E2F36')+E(11, 25, 3.6, 4.6, '#3E2F36')+L('M-9 38Q1 42 12 37', 2.2)
    return s
def trau():
    from con_vat import DANG, chan
    k = DANG['dung']; xa = dam(TRAU, .2); mg = '#3A3238'
    s = bong(84, 199, 112, 7)
    s += chan(k[0], xa, None, mg)+chan(k[1], xa, None, mg)
    s += L('M12 74C-10 78 -18 104 -14 132', 7.4)+L('M12 74C-10 78 -18 104 -14 132', 3.4, TRAU)+P('M-19 130C-26 144 -22 158 -14 164C-6 156 -4 142 -9 130Z', mg)
    s += chan(k[2], TRAU, None, mg)+chan(k[3], TRAU, None, mg)
    than = 'M6 96C2 66 22 46 56 46C78 44 92 34 116 34C146 34 160 60 158 90C156 126 132 144 90 146C40 148 10 136 6 96Z'
    s += hop(than, TRAU, toi('M4 108C40 134 120 138 162 92V152H4Z', .16)+L('M30 66Q46 84 40 120', 1.9, dam(TRAU, .45))+L('M124 60Q134 92 120 122', 1.9, dam(TRAU, .45))+L('M60 60Q66 90 62 120M76 60Q82 90 78 122', 1.4, dam(TRAU, .3)), ma='tt')
    return s+G(dau_trau('ta'), 'translate(170 70) scale(.86) rotate(4)')
them('con-vat', 'trau', 'Trâu', KN, {'dung': trau(), 'mat': G(dau_trau('tb'), 'translate(88 104) scale(1.55)')})

# ---------- vịt ----------
def vit():
    T, C = '#FBF6E9', '#E39A3C'
    s = bong(0, 58, 50, 5)
    for x in (-8, 10): s += L(f'M{x} 38V52', 7)+L(f'M{x} 38V52', 3.4, C)+P(f'M{x-5} 50H{x+4}L{x+15} 58H{x-7}Z', C, 2.2)
    than = 'M-58 -2C-52 6 -44 6 -34 2C-20 -6 0 -4 10 -8C6 -20 4 -32 10 -44C18 -58 44 -56 48 -38C50 -26 44 -18 40 -12C46 4 44 26 26 38C4 48 -28 44 -44 26C-54 16 -60 6 -58 -2Z'
    s += hop(than, T, P('M-60 14C-30 38 20 36 48 0V50H-60Z', '#D8D3C6', 0), ma='vt')
    s += P('M46 -40C56 -42 68 -40 74 -35C70 -28 56 -26 46 -29Z', C)+L('M48 -34Q60 -33 71 -35', 1.8)
    s += mat_tron(35, -40, .72)+E(29, -28, 6, 4.4, '#EE9C84', them='opacity=".6"')
    s += P('M-34 8C-18 -2 4 0 16 10C8 26 -12 30 -28 24C-22 22 -20 20 -18 17C-26 18 -34 14 -34 8Z', T)+L('M-18 17Q-6 18 2 12', 1.6)
    giot = lambda x, y, k, g=0: G(P('M0 -9C4.6 -2 6.4 1 6.4 4A6.4 6.4 0 0 1 -6.4 4C-6.4 1 -4.6 -2 0 -9Z', '#A9DBEA', 2)+L('M-3 4Q-2.6 7 0 7.4', 1.3, '#FFF'), f'translate({x} {y}) scale({k}) rotate({g})')
    return s+giot(26, -72, 1.1)+giot(2, -44, .85, 34)+giot(56, -58, .8, -34)+L('M14 -60Q8 -58 6 -52M42 -60Q50 -62 54 -68', 1.8, '#7FBCD2')
them('con-vat', 'vit', 'Vịt', (-68, -88, 150, 156), {'': vit()}, .42)

# ---------- ruồi ----------
def ruoi():
    s = ''.join(L(d, 3) for d in ('M6 14L14 32L22 34M-6 16L-6 34L2 38M-18 14L-26 30L-20 36M10 12L26 22L34 20',))
    s += P('M-4 -8C-20 -30 -48 -34 -58 -24C-60 -12 -34 0 -8 0Z', '#DCE6E2', 2)+L('M-10 -6Q-30 -20 -50 -23M-12 -3Q-30 -8 -46 -13', 1.2, '#8FA3A3')
    s += hop('M-46 10C-42 -4 -22 -10 -4 -6C6 -2 6 14 -4 18C-22 24 -42 22 -46 10Z', '#3F5A5C', L('M-34 -4Q-28 8 -34 22M-22 -8Q-16 8 -22 24', 3, '#24383C')+P('M-40 4Q-30 -4 -12 -3Q-28 0 -38 8Z', '#86A8A2', 0), ma='rb')
    s += E(8, 2, 16, 14, '#4A4650', 2.5)+E(26, 0, 13, 13.5, '#4A4650', 2.5)
    s += P('M2 -10C-6 -34 -26 -46 -40 -40C-44 -28 -24 -10 -4 -4Z', '#EEF3EC', 2)+L('M-2 -10Q-16 -28 -34 -36M-5 -6Q-20 -18 -34 -27', 1.2, '#8FA3A3')
    s += E(28, -6, 10, 11, '#B5392E', 2.2)+E(38, -3, 6.5, 9, '#B5392E', 2)+E(25, -10, 3, 3.4, '#F2A28A')+E(37, -7, 1.8, 2.4, '#F2A28A')
    return s+L('M35 10L40 18', 2.6)+E(41, 19, 3, 2, INK)+L('M30 -17L36 -25M34 -15L42 -21', 1.6)
them('con-vat', 'ruoi', 'Ruồi', (-66, -52, 118, 98), {'': ruoi()}, .16)
