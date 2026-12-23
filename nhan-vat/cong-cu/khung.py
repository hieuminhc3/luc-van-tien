"""Khung chung vẽ nhân vật theo QUY-TAC-VE-NHAN-VAT.md.

Đơn vị: H (chiều cao đầu) = 100. Đỉnh sọ y=0, cằm y=100, mặt đất y=192.
Khối đầu rộng W=110: mép sau (trái) x=0, mép trước (phải) x=110.
"""
INK, MAT = '#1C1210', '#241619'
VB = (-50, -55, 210, 260)            # khung hình chung của mọi nhân vật
DAT = 192
N, NN, NM = 2.5, 1.7, 1.5            # viền ngoài, nét trong, nét mặt
GAN, XA, MIENG, MUI, TAI = 48, 89, 67, 76, 13

def tron(c, d, t):
    a, b = [[int(x[i:i+2], 16) for i in (1, 3, 5)] for x in (c, d)]
    return '#' + ''.join('%02X' % round(p+(q-p)*t) for p, q in zip(a, b))
def dam(c, t=.15): return tron(c, '#1C1210', t)
def nhat(c, t=.15): return tron(c, '#FFFFFF', t)

def P(d, fill='none', w=N, net=INK, them=''):
    s = f'stroke="{net}" stroke-width="{w}"' if w else 'stroke="none"'
    return f'<path d="{d}" fill="{fill}" {s} {them}/>'
def L(d, w=NN, net=INK, them=''): return P(d, 'none', w, net, them)
def E(x, y, a, b, fill, w=0, net=INK, them=''):
    s = f'stroke="{net}" stroke-width="{w}"' if w else ''
    return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{fill}" {s} {them}/>'
def G(s, t='', them=''): return f'<g transform="{t}" {them}>{s}</g>' if t else f'<g {them}>{s}</g>'

DAU = 'M55 0C90 0 110 24 110 54C110 82 92 100 62 100C26 100 0 84 0 52C0 22 22 0 55 0Z'

# ---------- thân ----------
THAN = {   # đường viền, y đai, bề rộng đáy
 'chu-a': ('M34 90C25 108 16 150 11 184Q10 188 14 188.5Q55 196 96 188.5Q100 188 99 184C94 150 85 108 76 90Z', 128, 88),
 'tru':   ('M30 88C13 102 8 134 5 172C4 186 9 189 20 190.5Q55 195 90 190.5C101 189 106 186 105 172C102 134 97 102 80 88Z', 142, 100),
 'thon':  ('M33 88C19 102 16 134 13 174C12 186 16 189 25 190.5Q55 195 85 190.5C94 189 98 186 97 174C94 134 91 102 77 88Z', 142, 84),
 'to':    ('M26 86C0 98 -6 134 -10 172C-11 186 -6 189 6 190.5Q55 196 104 190.5C116 189 121 186 120 172C116 134 110 98 84 86Z', 141, 130),
 'chuong':('M34 88C2 98 -16 132 -17 176C-17 180 -22 183 -22 187Q-20 190 -8 189.5Q55 195 118 189.5Q130 190 132 187C132 183 127 180 127 176C126 132 108 98 76 88Z', None, 150),
}

KIEU_AO = {}      # nạp từ trang_phuc.py
def than(c):
    d = THAN[c['than']][0]
    s = KIEU_AO[c['kieu-ao']](c)+c.get('trong-than', '')
    return (f'<clipPath id="ct"><path d="{d}"/></clipPath><g clip-path="url(#ct)">{s}</g>'
            + P(d, w=N/.8 if c.get('tre') else N) + c.get('tren-than', ''))

# ---------- mặt ----------
def may(x, k, trong, ngoai, cong=2.5, w=NM, y=55):
    """k=+1: đầu trong nằm bên phải (mắt gần), -1: bên trái (mắt xa)."""
    r = 6 if k > 0 else 5.4
    return L(f'M{x-k*r} {y+ngoai}Q{x} {y+(trong+ngoai)/2-cong*2} {x+k*r} {y+trong}', w)

def mat(i, x, k, kieu, c):
    m = .9 if k < 0 else 1
    y = 65
    if kieu == 'khep':      # người mù: mí khép, cong xuống
        return L(f'M{x-6.2*m} {y+.4}Q{x} {y+5.8} {x+6*m} {y}', 2.2)
    if kieu in ('nham', 'hip'):
        if kieu == 'hip':
            s = L(f'M{x-5.5*m} {y+2.5}Q{x} {y-6.5} {x+5.5*m} {y+2.5}', 2.3)
        else:   # khóc: mí nhắm, chúc xuống phía ngoài
            s = L(f'M{x-6*k*m} {y+2.5}Q{x-k} {y-3.5} {x+6*k*m} {y-1.5}', 2.3)
        return s
    if kieu in ('tron', 'so'):
        r = 6.6 if kieu == 'tron' else 6
        t = 3.3 if kieu == 'tron' else 2.1
        return (E(x, y, r*m, r, '#FFFFFF', NM) + E(x+1*m, y, t*m, t*1.08, MAT)
                + (E(x+2.1*m, y-1.3, .9, .9, '#FFF') if kieu == 'tron' else ''))
    trang = c.get('mat-trang', True)
    s = (E(x-.2*m, y+.3, 6.8*m, 5.8, '#FFFFFF') if trang else '')
    dx = .8
    if kieu == 'gian': s += E(x+dx*m, y+.6, 3.7*m, 4, MAT)
    elif kieu == 'xao': s += E(x+2.6*m, y+.8, 3.6*m, 4.5, MAT)
    else: s += E(x+dx*m, y+.1, 4.6*m, 5.5, MAT)
    s += E(x+(dx+1.3)*m, y-1.8, 1.35, 1.6, '#FFFFFF')
    # mí trên: đường cắt (y trái, y phải)
    cat = {'bt': (-9, -9), 'buon': (-1.7, -5) if k > 0 else (-5, -1.7),
           'gian': (-4.6, -1.8) if k > 0 else (-1.8, -4.6), 'xao': (-2, -1.4)}[kieu]
    if kieu == 'bt' and c.get('mi-sup'): cat = (-2.4, -2.4)
    if cat[0] > -9:
        a, b = y+cat[0], y+cat[1]
        s = (f'<clipPath id="m{i}"><path d="M{x-9} {a}L{x+9} {b}V80H{x-9}Z"/></clipPath><g clip-path="url(#m{i})">{s}</g>'
             + L(f'M{x-7*m} {a+.4}L{x+7*m} {b+.2}', 1.8))
        ym = a
    else:
        s += L(f'M{x-6.6*m} {y-3}Q{x-1} {y-7.6} {x+5.8*m} {y-4}', 1.6)
        ym = y-3
    if c.get('mi'):
        n = -1 if k > 0 else 1
        s += L(f'M{x+n*6.3*m} {ym}l{n*3} -1.8M{x+n*5*m} {ym-1.6}l{n*2.2} -2.8', 1.2)
    if c.get('bong-mat'): s += L(f'M{x-5*m} {y+8}Q{x} {y+10.4} {x+4.5*m} {y+8.4}', 1, dam(c['da'], .35))
    return s

def mieng(b, c):
    x, y = MIENG, 83 + c.get('mieng-y', 0)
    moi = c.get('moi')
    if b == 'bt':
        if moi: return P(f'M{x-6} {y}Q{x-2} {y-2.6} {x} {y-1.4}Q{x+2} {y-2.6} {x+5.5} {y}Q{x} {y+4.4} {x-6} {y}Z', moi, 1)
        return L(f'M{x-4.2} {y}Q{x} {y+1} {x+4.2} {y-.2}', NM+.2)
    if b == 'vui':
        if c.get('cuoi-to'):
            return (P(f'M{x-8} {y-2.5}Q{x} {y} {x+8} {y-3}Q{x+7} {y+7} {x} {y+7}Q{x-7} {y+6.5} {x-8} {y-2.5}Z', '#7A2F28', NM)
                    + P(f'M{x-6.8} {y-1.6}Q{x} {y+.6} {x+7} {y-2}L{x+6.3} {y+.8}Q{x} {y+2.6} {x-6} {y+.9}Z', '#FFF', 0)
                    + E(x+.3, y+5, 3.6, 1.6, '#D9796B'))
        s = L(f'M{x-6.8} {y-1.5}Q{x} {y+5} {x+6.6} {y-2}', NM+.3)
        if moi: s = P(f'M{x-7} {y-2}Q{x} {y+.6} {x+7} {y-2.6}Q{x} {y+7} {x-7} {y-2}Z', moi, 1.1)
        return s
    if b == 'buon': return L(f'M{x-5} {y+2}Q{x} {y-2.8} {x+5} {y+1.6}', NM+.3, moi and dam(moi, .3) or INK)
    if b == 'gian':
        d = f'M{x-7} {y-1.6}Q{x} {y-4} {x+7} {y-2.4}Q{x+8} {y+.5} {x+6.6} {y+2.8}Q{x} {y+2} {x-6.6} {y+3.4}Q{x-8.2} {y+.8} {x-7} {y-1.6}Z'
        return P(d, '#FFF', NM) + L(f'M{x-7.4} {y+.6}Q{x} {y-1} {x+7.4} {y+.2}M{x-3.6} {y-2.6}V{y+2.7}M{x} {y-3}V{y+2.4}M{x+3.6} {y-2.8}V{y+2.4}', .9)
    if b == 'gian-xao':
        s = L(f'M{x-7} {y+1.6}Q{x+2} {y+3.2} {x+7.4} {y-3.4}', NM+.4)+L(f'M{x+6.2} {y-5}Q{x+9} {y-3.8} {x+8.8} {y-1.6}', 1.2)
        if moi: s = P(f'M{x-7} {y+1.2}Q{x-1} {y-1.4} {x+7.6} {y-3.6}Q{x+3} {y+5} {x-7} {y+1.2}Z', moi, 1.1)+L(f'M{x+7} {y-5}Q{x+9.4} {y-3.8} {x+9.2} {y-1.8}', 1.2)
        return s
    if b == 'ngac-nhien': return E(x, y+.6, 2.7, 3.5, '#9C3F33', NM)
    if b == 'so': return P(f'M{x-5} {y+2.6}Q{x-4} {y-2} {x+.5} {y-1.6}Q{x+4.6} {y-1.6} {x+4.4} {y+2.4}Q{x+2} {y+.8} {x} {y+2.2}Q{x-2.4} {y+3.6} {x-5} {y+2.6}Z', '#5E2A26', NM)
    if b == 'khoc':
        return (P(f'M{x-7.4} {y+3.4}Q{x-6} {y-4.4} {x} {y-4.2}Q{x+6.4} {y-4.4} {x+7} {y+2.8}Q{x} {y+5.6} {x-7.4} {y+3.4}Z', '#6E2B27', NM)
                + E(x, y+2.2, 4, 1.7, '#D9796B'))

def mat_mui(b, c):
    da, w = c['da'], NM*c.get('may', 1)
    mm = c.get('mau-may', INK)
    may_ = lambda *a, **k: may(*a, **k).replace(INK, mm)
    ma = c.get('ma', '#EBA08E')
    s = ''
    if c.get('ma-cung'): s += E(39, 78, 9.5, 9.5, '#E67A53', 1.3)
    elif ma:
        o = {'vui': .95, 'gian': .75, 'khoc': .8, 'so': .2, 'ngac-nhien': .55}.get(b, .5)*c.get('ma-dam', 1)
        s += E(39, 77.5, 10, 8, 'url(#ma)', them=f'opacity="{min(o,1):.2f}"')
    if b in ('so',) and not c.get('ma-cung'):   # tái mặt
        s += P(DAU, '#DCE6EA', 0, them='opacity=".22"')
    s += c.get('nep', '')
    s += P(DAU)          # viền cằm nằm dưới râu
    s += c.get('rau', '')
    kieu = {'bt': 'bt', 'vui': c.get('mat-vui', 'bt'), 'buon': 'buon', 'gian': 'gian', 'gian-xao': 'xao',
            'ngac-nhien': 'tron', 'so': 'so', 'khoc': 'nham'}[b]
    if c.get('mat-nham') and b != 'khoc': kieu = 'hip' if b == 'vui' else 'khep'
    if b == 'khoc':
        le = 'M{0} 67C{1} 78 {1} 88 {2} {3}H{4}C{5} 88 {5} 78 {6} 67Z'
        s += (f'<g clip-path="url(#cd)">'+P(le.format(43.5, 42.5, 43, 104, 51, 51, 51), '#8FCADF', 1.1)
              + L('M46.3 72V94', 1.3, '#D8F0F7')
              + P(le.format(86, 86.5, 86, 104, 92.5, 93, 92.5), '#8FCADF', 1.1)+'</g>'+('' if c.get('rau') else P(DAU)))
    s += mat(1, GAN, 1, kieu, c)+mat(2, XA, -1, kieu, c)
    m = {'bt': (0, .6, 2, 1), 'vui': (-1, -.4, 2.8, 1), 'buon': (-3.2, 1, 1, 1), 'gian': (3.6, -2.2, 0, 1.6),
         'ngac-nhien': (-4, -3.4, 3, 1), 'so': (-5, -1, 1.2, 1), 'khoc': (-4, .4, 1, 1)}
    if b == 'gian-xao':
        s += may_(GAN, 1, .8, -4.4, 2, w*1.25)+may_(XA, -1, 3.2, -1, .6, w*1.25)
    else:
        t, n, cg, dk = m[b]
        if b == 'bt' and c.get('may-gat'): t, n, cg = 1.8, -1.6, .8
        s += may_(GAN, 1, t, n, cg, w*dk)+may_(XA, -1, t, n, cg, w*dk)
        if b == 'gian': s += L('M64.5 56.5l1 4M69.5 56l-.6 4', 1.1)
    if c.get('mui-do'): s += E(76, 74.5, 6, 5, '#D8705C', them='opacity=".55"')
    s += L('M76 70.8Q80.4 74.6 77.6 76Q75.6 76.8 74.6 75.6', NM)
    s += mieng(b, c)
    return s

def hieu_ung(b, c):
    if b == 'so':
        x, y = c.get('mo-hoi', (99, 44))
        return G(P('M0 -6.5C3.4 -1.6 4.6 .6 4.6 2.6A4.6 4.6 0 0 1 -4.6 2.6C-4.6 .6 -3.4 -1.6 0 -6.5Z', '#B8E3F1', 1.3)+L('M-2.2 2.8Q-1.8 4.8 0 5', 1, '#FFF'), f'translate({x} {y})')
    if b == 'gian':
        x, y = c.get('gan', (34, 45))
        return G(L('M-4.4 -1.6Q-1.2 -1.2 -1.4 -4.6M1.6 -4.4Q1.4 -1.2 4.6 -1.4M4.4 1.8Q1.2 1.4 1.4 4.6M-1.6 4.4Q-1.4 1.4 -4.6 1.6', 3.4)
                 + L('M-4.4 -1.6Q-1.2 -1.2 -1.4 -4.6M1.6 -4.4Q1.4 -1.2 4.6 -1.4M4.4 1.8Q1.2 1.4 1.4 4.6M-1.6 4.4Q-1.4 1.4 -4.6 1.6', 1.7, '#77AED4'), f'translate({x} {y})')
    return ''

def tai(c):
    return (P('M17 58C10 54 4 58 5 65C5.6 71 9 74.5 13.4 73.6C16 73 17 70 17 68', c['da'], 2)
            + L('M13.6 62.5Q9.4 61 9.2 65Q9.4 68.6 12 69', 1.2) + c.get('hoa-tai', ''))

def nhan_vat(c, b, bong_den=False):
    """Trả về SVG hoàn chỉnh của nhân vật c với biểu cảm b."""
    sau, truoc = c['toc']
    bong_den = bong_den or c.get('bong-den-het', False)
    day = THAN[c['than']][2]*(.8 if c.get('tre') else 1)
    defs = (f'<clipPath id="cd"><path d="{DAU}"/></clipPath>'
            f'<radialGradient id="ma"><stop offset="0" stop-color="{c.get("ma") or "#EBA08E"}"/><stop offset=".45" stop-color="{c.get("ma") or "#EBA08E"}" stop-opacity=".75"/><stop offset="1" stop-color="{c.get("ma") or "#EBA08E"}" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="bg"><stop offset="0" stop-color="#1C1210" stop-opacity=".42"/><stop offset=".6" stop-color="#1C1210" stop-opacity=".28"/><stop offset="1" stop-color="#1C1210" stop-opacity="0"/></radialGradient>')
    bong = E(55, DAT-1, day*.66, 6.5, 'url(#bg)', them='id="bong"')
    dau = (P(DAU, c['da'])
           + '<g clip-path="url(#cd)">'+P('M-5 40H14C10 66 24 92 60 104H-5Z', dam(c['da'], .4), 0, them='opacity=".13"')+c.get('da-dau', '')+'</g>')
    mat_ = mat_mui(b, c)
    # tre: thân thu 0.8 quanh chân, đầu giữ cỡ và hạ xuống theo. dich-dau: đầu cúi (lưng còng)
    dx, dy = c.get('dich-dau', (0, 20.8) if c.get('tre') else (0, 0)); td = f'translate({dx} {dy})' if dx or dy else ''
    lop = lambda x, ma: G(x, '' if ma == 'than' else td, f'id="{ma}"')
    than_ = than(c)
    if c.get('tre'): than_ = G(than_, 'translate(11 38.4) scale(.8)')
    s = (lop(c.get('sau-lung', '')+sau, 'sau')+lop(than_, 'than')
         + lop(dau, 'dau')+lop(mat_, 'mat')
         + lop(truoc[0]+('' if c.get('kin-tai') else tai(c))+truoc[1], 'toc')
         + lop(hieu_ung(b, c)+c.get('tren-cung', ''), 'hieu-ung'))
    if c.get('hao-quang'):      # quầng sáng thần phật
        m = c['hao-quang']
        defs += f'<radialGradient id="hq"><stop offset="0" stop-color="{m}" stop-opacity=".95"/><stop offset=".62" stop-color="{m}" stop-opacity=".5"/><stop offset="1" stop-color="{m}" stop-opacity="0"/></radialGradient>'
        s = E(55, 86, 104, 118, 'url(#hq)')+E(55, 46, 76, 76, 'none', 2.4, m)+s
    if c.get('hon-ma'):
        defs += ('<filter id="ma-xanh" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">'
                 '<feColorMatrix in="SourceGraphic" result="x" values=".34 .34 .14 0 .05 .34 .42 .16 0 .10 .34 .40 .30 0 .19 0 0 0 1 0"/>'
                 '<feMorphology in="SourceAlpha" operator="dilate" radius="1.2"/><feGaussianBlur stdDeviation="5"/>'
                 '<feColorMatrix values="0 0 0 0 .72 0 0 0 0 .88 0 0 0 0 1 0 0 0 1 0" result="g"/>'
                 '<feMerge><feMergeNode in="g"/><feMergeNode in="x"/></feMerge></filter>')
        s = G(G(s, them='filter="url(#ma-xanh)"'), them='opacity=".66"'); bong = ''
    if bong_den:
        defs += '<filter id="den" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .09 0 0 0 0 .07 0 0 0 0 .10 0 0 0 1 0"/></filter>'
        s = G(s, them='filter="url(#den)"')
    return svg(defs, bong+s)

def svg(defs, s, vb=VB):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{vb[2]*6}" height="{vb[3]*6}">'
            f'<defs>{defs}</defs><g stroke-linecap="round" stroke-linejoin="round">{s}</g></svg>')
