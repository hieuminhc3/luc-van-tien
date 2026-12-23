"""Trang phục, mũ, tóc: kiểu Trung Hoa cổ. Riêng ngu_than và khan_xep là đồ Việt.
Mỗi kiểu áo là hàm(c) trả về nét vẽ bên trong khuôn thân; mỗi kiểu tóc, mũ trả về (lớp sau, (lớp dưới tai, lớp trên tai))."""
from khung import *
from toc_mu import *
from toc_mu import _toc_mai
VG = '#D9AE52'

# ---------- hoa văn ----------
def _tron(x, y, r, m, m2):
    return E(x, y, r, r, m, .9, m2)+L(f'M{x-r*.55} {y}H{x+r*.55}M{x} {y-r*.55}V{y+r*.55}M{x-r*.4} {y-r*.45}H{x+r*.4}M{x-r*.4} {y+r*.45}H{x+r*.4}', .9, m2)
def hoa_van(kieu, m, m2=None):
    m2 = m2 or dam(m, .35)
    p = [(24, 132), (50, 146), (22, 164), (78, 136), (100, 150), (74, 166), (46, 120), (96, 122)]
    if kieu == 'tho': return ''.join(_tron(x, y, 5.6, m, m2) for x, y in p)
    if kieu == 'hoa': return ''.join(hoa(x, y, 5, m, m2) for x, y in p)
    if kieu == 'cham': return ''.join(P(f'M{x} {y-3}L{x+3} {y}L{x} {y+3}L{x-3} {y}Z', m, 0) for x, y in p)
    if kieu == 'may': return ''.join(L(f'M{x-7} {y+2}H{x+7}M{x-5} {y+2}C{x-8} {y-4} {x-1} {y-5} {x} {y-1}C{x+1} {y-6} {x+8} {y-4} {x+5} {y+2}', 1.2, m) for x, y in p)
    return ''

def _nut(ds, m=VG): return ''.join(E(x, y, 1.9, 1.9, m, 1.1) for x, y in ds)
def _co(c, m, w=6.5):   # cổ đứng ôm sát cằm
    return L('M38 90Q66 118 94 91', w+2*NN+3)+L('M38 90Q66 118 94 91', w+3, '#F7F1E4')+L('M37 92Q66 122 95 93', w+2*NN)+L('M37 92Q66 122 95 93', w, m)

# ---------- kiểu áo ----------
def ngu_than(c):
    """Áo ngũ thân cổ đứng, cài khuy lệch, vạt dài trên quần."""
    ao = c['ao']; q = c.get('quan-mau', '#EFE9DC'); yh = 178
    s = P('M-40 80H150V210H-40Z', ao, 0)
    s += P('M-40 80H30C16 110 10 150 10 205H-40Z', dam(ao, .5), 0, them='opacity=".14"')
    if c.get('van'): s += f'<g opacity="{c.get("van-dam", .9)}">{hoa_van(*c["van"])}</g>'
    if c.get('than') == 'chu-a': n = [(68, 110), (54, 114), (42, 118.5), (31, 126), (24.5, 138)]; v = 'M70 109C58 115 40 114 30 126C24 134 20 150 17 184'
    else: n = [(68, 110), (52, 115), (37, 120), (24, 129), (17, 143)]; v = 'M70 109C56 116 34 116 22 129C14 138 12 156 11 184'
    s += L(v, NN)+(L(v, 1, c['nep-ao'], 'transform="translate(-3 1.6)"') if c.get('nep-ao') else '')
    s += L('M92 150Q95 166 95 176', 1.3, dam(ao, .4))+L('M44 158Q42 168 42 176', 1.3, dam(ao, .4))
    s += _co(c, c.get('co', ao))+_nut(n, c.get('khuy', VG))
    s += P(f'M-40 {yh-2}Q55 {yh+7} 150 {yh-2}V212H-40Z', q)+L(f'M66 {yh+4}V200', NN)
    if c.get('gau'):
        g = f'M-40 {yh-6}Q55 {yh+3} 150 {yh-6}'; s += L(g, 5+2*1.1)+L(g, 5, c['gau'])
    return s

def ao_canh(c):
    """Áo cánh ngắn xẻ giữa, thắt lưng vải, quần (hoặc váy) sẫm."""
    ao, q, t = c['ao'], c.get('quan-mau', '#3A3436'), c.get('that', dam(c['ao'], .3)); y = 152 if c['than'] != 'chu-a' else 148
    s = P('M-40 80H150V210H-40Z', ao, 0)+P('M-40 80H32C18 110 12 150 12 205H-40Z', dam(ao, .5), 0, them='opacity=".14"')
    if c.get('ho-nguc'): s += P('M46 86L70 128L92 86Z', c['da'], NN)+L('M66 112Q70 115 74 111', 1.1, dam(c['da'], .4))+L('M44 86L70 129L94 86', 5+2*NN)+L('M44 86L70 129L94 86', 5, dam(ao, .15))
    else: s += P('M42 88Q67 116 92 89Z', c['da'], 0)+L('M39 90Q67 119 95 91', 4+2*NN)+L('M39 90Q67 119 95 91', 4, c.get('co', dam(ao, .15)))
    y0 = 129 if c.get('ho-nguc') else 111
    s += L(f'M70 {y0}Q71.5 135 71 {y}', NN)+_nut([(74.5, y0+4+i*(y-y0-6)/3) for i in range(3)], c.get('khuy', '#E6D9BE'))
    s += c.get('va', '')
    s += P(f'M-40 {y}Q55 {y+9} 150 {y}V212H-40Z', q)+(L(f'M69 {y+10}Q67 176 66 200', NN) if not c.get('vay') else L(f'M40 {y+14}Q37 175 36 185M84 {y+14}Q87 174 88 185', 1.3, nhat(q, .2)))
    d = f'M-40 {y-1}Q55 {y+8} 150 {y-1}'; s += L(d, 6+2*NN)+L(d, 6, t)
    return s+P(f'M80 {y+3}C78 {y+12} 77 {y+18} 75 {y+25}L83 {y+26}C85 {y+18} 86 {y+10} 86 {y+3}Z', t, NN)+E(83, y+3, 4.6, 4.2, t, NN)

def ao_trang(c):
    """Áo tràng nhà chùa, hai nẹp cổ thẳng; ca-sa: khoác thêm vạt chéo có ô."""
    ao, v = c['ao'], c.get('vien', nhat(c['ao'], .15))
    s = P('M-40 80H150V210H-40Z', ao, 0)+P('M-40 80H34C18 110 14 150 14 205H-40Z', dam(ao, .5), 0, them='opacity=".14"')
    s += P('M44 88L68 118L90 88Z', c.get('lot', '#EFE6D2'), NN)
    d1, d2 = 'M88 88Q80 108 68 122Q64 150 62 200', 'M46 88Q56 108 68 122'
    s += L(d2, 6+2*NN)+L(d2, 6, v)+L(d1, 6+2*NN)+L(d1, 6, v)
    s += L('M32 150Q29 170 28 186M88 146Q91 168 91 186', 1.3, dam(ao, .4))+c.get('hoa-ao', '')
    if c.get('ca-sa'):
        k = c['ca-sa']
        s += P('M28 84C40 112 70 134 112 146V205H-40V84Z', k)+L('M4 100L20 200M26 108L44 200M50 128L64 200M76 140L84 200M-10 130Q30 146 60 150T120 160M-10 158Q40 172 120 176', 1.3, dam(k, .35))+L('M28 84C40 112 70 134 112 146', 5+2*NN)+L('M28 84C40 112 70 134 112 146', 5, nhat(k, .25))+E(48, 116, 5, 5, VG, NN)+E(48, 116, 2, 2, k, 1)
    return s

def ao_giap(c):
    """Giáp trụ của võ tướng: vảy, hộ tâm kính, đai mặt hổ."""
    ao, v = c['ao'], c['vien']
    s = P('M-40 80H150V210H-40Z', ao, 0)
    s += ''.join(L(f'M{x} {y}q5 7 10 0', 1.2, dam(ao, .45)) for y in range(98, 192, 8) for x in range(-20+(y//8 % 2)*5, 130, 10))
    s += P('M-40 160Q55 170 150 160V212H-40Z', v)+''.join(P(f'M{x} 158H{x+20}V178Q{x+10} 186 {x} 178Z', nhat(ao, .08), NN)+E(x+10, 172, 2, 2, VG, 1) for x in range(-16, 122, 21))
    s += L('M36 88Q66 122 98 90', 9+2*NN)+L('M36 88Q66 122 98 90', 9, v)
    s += E(72, 128, 13, 13, VG, NN)+E(72, 128, 9, 9, '#E9EDF0', 1.4)+L('M67 124Q70 120.5 74 121', 1.8, '#FFFFFF')
    d = 'M-40 147Q55 156 150 147'; s += L(d, 9+2*NN)+L(d, 9, '#5A3426')+L('M-40 144.6Q55 153.6 150 144.6M-40 149.6Q55 158.6 150 149.6', 1, VG)
    s += E(74, 151, 9, 7.5, VG, NN)+E(71, 149.6, 1.1, 1.3, INK)+E(77.4, 149.4, 1.1, 1.3, INK)+L('M70 154Q74 156.6 78.4 153.6M72.6 151.6H76', 1.2)
    return s

def ao_toi(c):
    """Áo tơi lá của người chèo đò."""
    m = c['ao']; s = P('M-40 80H150V210H-40Z', '#4E4A3A', 0)
    for i, y in enumerate((190, 166, 142, 118)):
        k = nhat(m, .06*i); r = ''.join(f'L{x} {y+(6 if (x//7+i) % 2 else -2)}' for x in range(-34, 146, 7))
        s += P(f'M-40 70L-40 {y}{r}L150 70Z', k)+L(''.join(f'M{x} {y-16}L{x-1} {y-4}' for x in range(-30, 140, 9)), 1.1, dam(k, .35))
    return s+L('M36 92Q66 118 96 93', 5+2*NN)+L('M36 92Q66 118 96 93', 5, '#7A5A34')+L('M66 108L60 122M69 108L74 121', 2.4, '#7A5A34')

# ---------- tóc, khăn nữ ----------
def _vong(m, day=1.0, soc=True, chi=None):
    """Vành khăn vấn cuộn quanh đầu."""
    t = 15*day
    d = f'M4 54C-14 40 {-9-4*day} {4-t*.5} 32 {-6-t*.55}C58 {-12-t*.5} 90 {-10-t*.4} 106 {8-t*.4}C{118+2*day} 18 121 38 112 47C104 24 90 11 71 8C42 3 16 20 4 54Z'
    s = P(d, m)
    if soc: s += L(f'M-3 37Q4 34 9 36M-3 18Q6 18 15 24M8 0Q18 6 25 14M31 {-4-t*.4}Q38 0 40 7M56 {-8-t*.4}Q61 -2 58 4M79 {-5-t*.35}Q81 0 77 7M100 {5-t*.3}Q98 8 92 14M112 21Q110 20 105 28', 1.3, dam(m, .5))
    s += L(f'M4 6Q18 -8 40 {-10-t*.2}', 2.6, nhat(m, .4), 'opacity=".55"')
    if chi: s += L('M5 51C17 21 42 5 71 10C89 13 102 25 111 45', 2, chi)
    return s
def toc_may(m, truoc=''):
    """Búi mây: ba múi tròn liền nhau trên đỉnh (Thuý Vân)."""
    o = ((17, -5, 13), (37, -14, 16), (57, -8, 12.5))
    b = ''.join(E(*k[:2], k[2], k[2], m, 2*N) for k in o)+''.join(E(*k[:2], k[2], k[2], m) for k in o)
    b += L('M27 -3C22 -10 25 -15 28 -17M47 -4C50 -9 49 -14 47 -17', 1.4, dam(m, .5))+L('M29 -20Q33 -26 41 -26M8 -8Q11 -14 17 -14', 2.6, nhat(m, .36))
    return b, (re_ngoi(m)[1][0], truoc)
def khan_vuong(m, toc):
    """Khăn vuông chít đầu của người hầu, để lộ mái trước và đuôi gà."""
    s = P('M0 50C-10 14 22 -10 56 -9C94 -9 118 16 113 48C104 24 90 11 71 8C42 3 16 20 0 50Z', m)+L('M8 20Q30 -2 62 -4M92 2Q106 14 110 30', 1.3, dam(m, .5))
    return bui_gay(toc, m), (re_ngoi(toc)[1][0]+s, '')

# ---------- khăn, nón nam ----------
def khan_xep(m, toc='#3E373C', truoc=''):
    """Khăn xếp nhiều nếp, chữ nhân trước trán, hở đỉnh đầu."""
    s = _toc_mai(toc)+P('M8 14C20 -16 92 -18 104 14Z', toc)+L('M40 -7Q56 -11 72 -7', 1.3, nhat(toc, .25))
    s += P('M-3 52C-10 30 -4 10 10 2C34 -9 84 -9 102 4C115 14 117 30 112 46C92 34 28 33 -3 52Z', m)
    k = dam(m, .5)
    s += L('M110 37C98 30 84 25 71 15M111 27C100 22 88 17 78 7M108 16C102 12 94 8 87 1', 1.5, k)+L('M-4 41C22 26 52 27 71 15C80 9 84 4 86 1M-5 30C18 16 46 17 62 9C68 6 71 3 73 -1M-2 18C16 8 36 8 48 2C52 0 54 -1 56 -3', 1.5, k)
    return '', (s+L('M2 10Q12 3 24 0', 2.4, nhat(m, .4), 'opacity=".6"'), truoc)
def khan_dau_riu(m, toc='#3E373C'):
    """Khăn đầu rìu: quấn thấp, buộc múi vểnh trước trán."""
    s = _toc_mai(toc)+P('M0 40C2 -2 34 -8 58 -8C92 -8 112 14 111 40Z', toc)+L('M20 14Q34 0 54 -2M46 20Q52 6 66 -1M84 22Q86 10 80 0', 1.3, nhat(toc, .2))
    s += P('M-3 53C-7 44 -7 34 -3 27C24 14 88 12 110 23C116 30 116 40 112 47C92 35 30 34 -3 53Z', m)+L('M-5 40Q46 20 113 35', 1.4, dam(m, .5))
    s += P('M88 24C86 10 94 -2 106 -6C108 6 104 16 98 25Z', m)+P('M94 24C102 12 114 8 126 12C122 22 112 28 100 30Z', dam(m, .1))+E(95, 26, 6, 5.4, m, NN)
    return '', (s, '')
# ---------- tóc nam ----------
def bui_cao(m, khan='#A8322E'):
    """Búi cao buộc khăn đỏ, chít khăn ngang trán."""
    b = P('M27 6C16 -10 22 -34 46 -35C70 -34 76 -10 64 6Z', m)+L('M36 -6C32 -16 36 -26 44 -29M54 -6C59 -14 58 -22 54 -27', 1.4, dam(m, .5))+L('M29 -14Q30 -25 39 -30', 2.6, nhat(m, .36))
    b += L('M29 1Q46 -7 63 1', 7+2*NN)+L('M29 1Q46 -7 63 1', 7, khan)
    k = 'M-8 50C26 23 88 21 118 42'
    s = chai_nguoc(m)[1][0]+quanh_dau(L(k, 9+2*NN)+L(k, 9, khan)+L(k, 1, dam(khan, .4)), DINH_NAM)
    return P('M4 42C-8 42 -16 48 -22 56L-12 59C-6 54 0 52 8 53Z', khan, NN)+P('M4 47C-6 52 -12 60 -14 69L-4 68C-2 60 4 56 10 55Z', dam(khan, .15), NN), (s+b, '')
def rau_hum(m, da):
    """Râu hùm: tua nhọn quanh hàm, ria vểnh."""
    d = ('M14 54L12 76L20 82L13 92L25 94L22 107L35 104L37 117L48 109L55 122L63 111L74 122L79 109L91 113L92 101L104 100L101 89L111 83L105 75L109 64'
         'C105 74 100 79 92 80C86 77 80 76 75 78C70 76 60 77 53 81C40 80 29 72 26 49Z')
    return P(d, m)+L('M32 90L38 100M50 98L56 109M88 92L84 102M70 101V111M98 86L95 93', 1.2, nhat(m, .25))+E(67, 86.4, 11, 5.6, da, 1.2)+P('M74 79C62 74 50 78 42 70C44 82 58 86 74 82Z', m, 1.4)+P('M76 79C84 75 94 77 101 69C101 80 90 85 76 82Z', m, 1.4)
def ao_choang(m):
    return P('M34 90C6 100 -14 130 -26 178C-28 186 -34 190 -38 192Q-10 198 20 190L96 188Q118 198 142 190C136 186 134 180 132 172C126 134 108 104 80 90Z', m)+L('M-6 140Q-16 164 -20 188M124 150Q128 172 130 188', 1.4, dam(m, .45))

# ================= ĐỜI MINH =================
def _bong(ao): return P('M-40 80H32C16 110 10 150 10 205H-40Z', dam(ao, .5), 0, them='opacity=".14"')
def _van(c): return f'<g opacity="{c.get("van-dam", .9)}">{hoa_van(*c["van"])}</g>' if c.get('van') else ''
def _vay(y, m, vien, m2=None):
    """Váy mã diện: xếp ly hai bên, mặt phẳng giữa, dải thêu ngang."""
    s = P(f'M-40 {y}H150V210H-40Z', m, 0)
    s += L(''.join(f'M{x} {y}L{x-(70-x)*.16:.1f} 200' for x in (8, 15, 22, 29, 36, 43, 96, 103)), 1.3, dam(m, .4))
    s += P(f'M52 {y-4}L48 205H94L88 {y-4}Z', nhat(m, .1), NN)
    g = 'M-40 172Q55 181 150 172'; s += L(g, 6+2*1.1)+L(g, 6, vien)+L('M-40 172Q55 181 150 172', 1.4, m2 or dam(vien, .3), 'stroke-dasharray="1 5"')
    return s
def _co_dung(m='#F7F1E4', khuy=VG):
    """Cổ đứng cài khuy kim loại."""
    return L('M40 90Q66 114 94 91', 8+2*NN)+L('M40 90Q66 114 94 91', 8, m)+L('M69 99V108', NN)+P('M69 105.5L64 102.5V108.5ZM69 105.5L74 102.5V108.5Z', khuy, 1)

def doi_kham(c):
    """Áo khoác đối khâm (phi phong): hai vạt song song, nẹp thêu, cài ngọc trước ngực."""
    ao, v, tr = c['ao'], c['vien'], c.get('trong', '#F3EADB'); nam = c['than'] in ('tru', 'to'); yh = 178 if nam else 164
    s = P('M-40 80H150V210H-40Z', tr, 0)
    if nam: s += L('M71 112Q72 150 70 200', 1.3, dam(tr, .3))
    else: s += _vay(148, c.get('vay', '#C7D3C2'), c.get('vay-vien', VG))
    s += _co_dung(c.get('co', '#F7F1E4'))+c.get('trong-hoa', '')
    a = f'M-40 80H50Q58 104 60 128Q61 150 57 {yh+4}Q20 {yh+3} -40 {yh-4}Z'; b = f'M150 80H88Q82 104 81 128Q82 150 85 {yh+3}Q110 {yh+2} 150 {yh-4}Z'
    s += P(a, ao)+P(b, ao)+f'<clipPath id="dk"><path d="{a}{b}"/></clipPath><g clip-path="url(#dk)">{_bong(ao)}{_van(c)}'
    s += L('M40 80Q50 104 53 128Q54 150 50 200M96 80Q89 104 88 128Q89 150 92 200', 10.5)+L('M43 80Q53 104 56 128Q57 150 53 200M93 80Q86 104 85 128Q86 150 89 200', 8, v)
    if c.get('vien-hoa'): s += L('M43 80Q53 104 56 128Q57 150 53 200M93 80Q86 104 85 128Q86 150 89 200', 2, c['vien-hoa'], 'stroke-dasharray=".5 6"')
    s += (L(f'M-40 {yh-8}Q55 {yh+1} 150 {yh-8}', 5+2*1.1)+L(f'M-40 {yh-8}Q55 {yh+1} 150 {yh-8}', 5, c['gau']) if c.get('gau') else '')+'</g>'+P(a)+P(b)
    if c.get('day'): s += L('M62 122Q70 127 79 122', 2.6+2)+L('M62 122Q70 127 79 122', 2.4, c['day'])+L('M69 125L64 148M72 125L76 146', 2.4+2.2)+L('M69 125L64 148M72 125L76 146', 2.4, c['day'])
    else: s += L('M59 121H82', 3.6)+P('M70.5 115L77 121L70.5 127L64 121Z', c.get('ngoc', '#A9D6BE'), 1.7)
    if c.get('van-kien'): s += van_kien(*c['van-kien'])
    return s

def van_kien(m, vien):
    """Vân kiên: cổ mây thêu trùm vai."""
    d = 'M14 86C6 96 10 106 20 106C18 116 32 120 40 113C42 124 58 126 64 116C70 126 86 124 88 112C96 116 106 110 102 102C110 98 108 88 102 84Z'
    return P(d, m)+L('M20 90C16 98 22 101 27 99C27 108 36 110 42 105C46 116 58 117 64 108C71 117 83 114 86 105C92 107 98 104 96 98', 1.8, vien)+''.join(hoa(x, y, 3.4, vien, m) for x, y in ((31, 103), (53, 110), (76, 109)))+_co_dung('#F7F1E4')

def vay_ao(c):
    """Áo ngắn cổ đứng cài khuy giữa, váy mã diện; có thể khoác bỉ giáp hoặc vân kiên."""
    ao = c['ao']; y = 142
    s = _vay(y, c['vay'], c.get('vay-vien', VG))+P(f'M-40 80H150V{y}Q55 {y+9} -40 {y}Z', ao)+f'<clipPath id="va"><path d="M-40 80H150V{y}Q55 {y+9} -40 {y}Z"/></clipPath><g clip-path="url(#va)">{_bong(ao)}{_van(c)}</g>'
    s += L(f'M70 106Q71.5 126 71 {y+4}', NN)+''.join(P(f'M71 {k}l-5 -2.6v5.2ZM71 {k}l5 -2.6v5.2Z', c.get('khuy', VG), 1) for k in (116, 126, 136))+_co_dung(c.get('co', nhat(ao, .7)), c.get('khuy', VG))
    if c.get('giap'):
        g, v = c['giap'], c['giap-vien']; yh = 166
        a = f'M-40 80H46Q51 110 52 130Q51 150 47 {yh+3}Q10 {yh+2} -40 {yh-4}Z'; b = f'M150 80H86Q82 110 82 130Q84 150 88 {yh+3}Q120 {yh} 150 {yh-4}Z'
        s += P(a, g)+P(b, g)+f'<clipPath id="bg2"><path d="{a}{b}"/></clipPath><g clip-path="url(#bg2)">{_bong(g)}{c.get("giap-hoa", "")}'+L(f'M45 80Q50 110 51 130Q50 150 46 {yh+3}Q10 {yh+2} -40 {yh-4}M87 80Q83 110 83 130Q85 150 89 {yh+3}Q120 {yh} 150 {yh-4}', 8, v)+'</g>'+P(a)+P(b)+L('M52 126H82', 3.8)+L('M52 126H82', 1.8, v)+E(70, 126, 3.6, 3.6, VG, 1.4)
    if c.get('van-kien'): s += van_kien(*c['van-kien'])
    return s+c.get('them-ao', '')

def lan_sam(c):
    """Lan sam cổ tròn của sinh viên: thân nhạt, viền sẫm ở cổ, nách và gấu, dây tơ thắt lưng."""
    ao, v = c['ao'], c['vien']
    s = P('M-40 80H150V210H-40Z', ao, 0)+_bong(ao)+_van(c)
    s += L('M90 152Q94 168 94 176M42 156Q40 168 40 176', 1.3, dam(ao, .4))
    s += L('M38 91Q66 121 95 92', 10+2*NN)+L('M38 91Q66 121 95 92', 10, '#F7F1E4')+L('M36 93Q66 126 97 94', 6+2*NN)+L('M36 93Q66 126 97 94', 6, v)
    s += L('M36 100Q22 128 19 176', 5.5+2*NN)+L('M36 100Q22 128 19 176', 5.5, v)+E(38, 103, 2.6, 2.6, VG, 1.2)
    if c.get('gau', True): s += L('M-40 177Q55 187 150 177', 9+2*NN)+L('M-40 177Q55 187 150 177', 9, v)+P('M-40 184Q55 194 150 184V212H-40Z', '#2C282C', NN)
    y = 141; d = f'M-40 {y-3}Q55 {y+6} 150 {y-3}'
    if c.get('that-lung'):
        t = c['that-lung']; s += L(d, 10+2*NN)+L(d, 10, t)+L(f'M-40 {y-4.5}Q55 {y+4.5} 150 {y-4.5}', 1, dam(t, .35))+P(f'M74 {y+4}L70 {y+34}L79 {y+35}L82 {y+4}Z', t, NN)+P(f'M80 {y+4}L84 {y+28}L92 {y+26}L87 {y+3}Z', dam(t, .12), NN)+E(80, y+2.4, 6, 6, t, NN)
    else:
        t = c.get('day', '#E8DCC0'); q = f'M72 {y+2}Q66 {y+14} 67 {y+26}M76 {y+2}Q80 {y+12} 79 {y+21}'
        s += L(d, 2.6+2.6)+L(d, 2.6, t)+L(q, 2.2+2.4)+L(q, 2.2, t)+P(f'M64 {y+25}H70L71 {y+34}H63ZM76 {y+20}H82L83 {y+29}H75Z', t, 1.3)+E(74, y+2, 3.6, 3.2, t, 1.6)
    return s

def giao_linh(c):
    """Áo giao lĩnh của học trò chưa đỗ đạt: cổ chéo hữu nhậm, lót trắng, thắt lưng vải buộc dây tơ. canh-truc: cành trúc chìm trên vạt."""
    ao, v = c['ao'], c['vien']; y = 141
    s = P('M-40 80H150V210H-40Z', ao, 0)+_bong(ao)+_van(c)
    if c.get('canh-truc'):
        m = c['canh-truc']; la = lambda x, y, g, k=1: G(P('M0 0C3 -3.4 9 -4 14 0C9 2.6 3 2.6 0 0Z', m, 0), f'translate({x} {y}) rotate({g}) scale({k})')
        s += L('M44 176Q43 164 36 154', 1.6, m)+la(38.6, 158, -70, .8)+la(38.6, 158, -16, .95)+la(42.4, 165, 192, .9)+la(42.8, 167, -24, .95)
    s += L('M91 154Q95 166 95 176', 1.3, dam(ao, .4))
    s += L('M20 146Q15 162 13 200', 4.5+2*NN)+L('M20 146Q15 162 13 200', 4.5, v)                      # mép vạt dưới đai
    s += P('M42 84L66 121L94 84Z', '#F7F1E4', 0)
    t, n = 'M41 86Q50 102 61 112', 'M95 87Q84 107 62 119Q38 130 16 142'                               # vạt trong, vạt ngoài
    s += L('M88 86Q80 99 61 111', NN)+L(t, 6.5+2*NN)+L(t, 6.5, v)+L(n, 7.5+2*NN)+L(n, 7.5, v)
    g = 'M-40 175Q55 185 150 175'; s += L(g, 6+2*NN)+L(g, 6, v)+P('M-40 179Q55 189 150 179V212H-40Z', '#F3EDE0', NN)
    k, w = c.get('that-lung', v), c.get('day', '#F3E3B8'); d = f'M-40 {y-3}Q55 {y+6} 150 {y-3}'
    if c.get('day-rom'): return s+day_rom(c['day-rom'], y)
    s += L(d, 11+2*NN)+L(d, 11, k)+L(d, 2.2+2)+L(d, 2.2, w)
    q = f'M70 {y+3}Q64 {y+14} 64 {y+25}M74 {y+3}Q77 {y+12} 76 {y+20}'
    return s+L(q, 2.2+2.4)+L(q, 2.2, w)+P(f'M61 {y+24}H67L68 {y+33}H60ZM73 {y+19}H79L80 {y+28}H72Z', w, 1.3)+E(72, y+2.2, 4, 3.6, w, 1.6)

def day_rom(m, y=141):
    """Dây rơm bện thắt lưng áo tang."""
    d = f'M-40 {y-3}Q55 {y+6} 150 {y-3}'; s = L(d, 7+2*NN)+L(d, 7, m)
    s += L(''.join(f'M{x} {y+4.6-((x-55)/95)**2*4.5:.1f}l5 -6' for x in range(2, 108, 7)), 1.3, dam(m, .45))
    for q in (f'M71 {y+3}Q64 {y+14} 63 {y+26}', f'M75 {y+3}Q79 {y+12} 79 {y+22}'): s += L(q, 3.6+2.6)+L(q, 3.6, m)
    s += L(f'M63 {y+26}l-4 6M63 {y+26}l0 7M63 {y+26}l4 6M79 {y+22}l-3.4 6M79 {y+22}l.6 7M79 {y+22}l4 5.4', 1.5, dam(m, .3))
    return s+E(73, y+2.4, 5.4, 4.8, m, NN)+L(f'M70 {y+4.4}l5 -4.4', 1.2, dam(m, .45))

def doan_linh(c):
    """Áo đoàn lĩnh của quan: cổ tròn, bổ tử lớn, đai thẻ rộng. ha-bi: hai dải thêu của mệnh phụ."""
    ao = c['ao']
    s = P('M-40 80H150V210H-40Z', ao, 0)+_bong(ao)+f'<g opacity=".55">{hoa_van("may", nhat(ao, .3))}</g>'
    s += L('M38 91Q66 121 95 92', 9+2*NN)+L('M38 91Q66 121 95 92', 9, '#F7F1E4')+L('M36 93Q66 126 97 94', 4.5+2*NN)+L('M36 93Q66 126 97 94', 4.5, c.get('vien', dam(ao, .25)))
    if c.get('ha-bi'):
        m, v = c['ha-bi']; d = 'M46 86Q56 120 62 176M92 86Q86 120 80 176'
        s += L(d, 12+2*NN)+L(d, 12, m)+L('M41 88Q51 120 57 176M97 88Q91 120 85 176', 1.6, v)+''.join(hoa(x, y, 3.8, v, '#C8402F') for x, y in ((51, 112), (56, 134), (60, 158), (88, 112), (84, 134), (81, 158)))
        s += P('M58 172Q71 182 84 172L78 186Q71 191 64 186Z', VG, NN)+E(71, 180, 2.4, 2.4, '#B5362C', 1)
    else: s += c.get('bo-tu', '')
    y = 149; t = c.get('dai', '#2F3A5C'); d = f'M-40 {y-4}Q55 {y+8} 150 {y-4}'
    if not c.get('ha-bi'):
        s += L(d, 6.5+2*NN)+L(d, 6.5, t)+''.join(P(f'M{x} {y-1.6+(1-((x-51)/70)**2)*2.8:.1f}h7v5h-7Z', c.get('the', VG), 1.1) for x in range(-8, 118, 14))
    return s+L('M94 160Q97 174 97 184M34 160Q32 174 32 184', 1.3, dam(ao, .4))+P('M-40 184Q55 194 150 184V212H-40Z', c.get('chan', '#F3EDE0'), NN)

def chieu_giap(c):
    """Chiếu giáp không tay cài khuy giữa, gấu tua, mặc ngoài áo dài."""
    ao, g, v = c['ao'], c['giap'], c['giap-vien']; y = 160
    s = P('M-40 80H150V210H-40Z', ao, 0)+L('M70 160Q70 180 69 200M30 164Q28 178 28 186M94 164Q97 176 97 186', 1.3, dam(ao, .4))
    s += L(''.join(f'M{x} {y}V{y+9+(1-((x-55)/80)**2)*3:.1f}' for x in range(-4, 116, 4)), 2, v)
    h = f'M-40 80H150V{y-3}Q55 {y+8} -40 {y-3}Z'
    s += P(h, g)+f'<clipPath id="cg"><path d="{h}"/></clipPath><g clip-path="url(#cg)">{_bong(g)}{_van(c)}</g>'
    s += L(f'M-40 {y-5}Q55 {y+6} 150 {y-5}', 5+2.4)+L(f'M-40 {y-5}Q55 {y+6} 150 {y-5}', 5, v)
    s += L('M42 90Q66 116 93 91', 8+2*NN)+L('M42 90Q66 116 93 91', 8, '#F7F1E4')+L('M39 93Q66 122 95 94', 4+2*NN)+L('M39 93Q66 122 95 94', 4, v)
    return s+L(f'M71 109Q72.5 134 72 {y}', NN)+''.join(L(f'M65 {k}H78', 3.4)+L(f'M65 {k}H78', 1.5, v)+E(71.6, k, 2.2, 2.2, VG, 1.1) for k in (117, 128, 139, 150))

def bo_giap(c):
    """Giáp vải đinh tán của lính: hàng đinh đồng, tà xẻ viền màu."""
    ao, v = c['ao'], c['vien']; dinh = c.get('dinh', VG)
    s = P('M-40 80H150V210H-40Z', ao, 0)+_bong(ao)+''.join(E(x, y, 1.7, 1.7, dinh, .9) for y in range(110, 188, 10) for x in range(-14+(y//10 % 2)*6, 128, 12))
    s += L('M71 106Q73 130 72 150', 5+2*NN)+L('M71 106Q73 130 72 150', 5, v)
    s += L('M-40 182Q55 192 150 182', 5+2*NN)+L('M-40 182Q55 192 150 182', 5, v)
    s += L('M72 150Q71 176 66 200M72 150Q75 176 82 200', 5+2*NN)+P('M72 150Q71 176 66 205H82Q75 176 72 150Z', '#3A3436', 0)+L('M72 150Q71 176 66 200M72 150Q75 176 82 200', 5, v)
    d = 'M-40 145Q55 155 150 145'; s += L(d, 8+2*NN)+L(d, 8, c.get('that', '#5A3426'))+P('M64 146.5H80V157H64Z', dinh, NN)
    return s+P('M34 86Q38 112 66 114Q94 112 100 86Z', v, NN)+L('M42 98Q56 108 70 107M92 100Q84 107 76 108', 1.3, dam(v, .35))
KIEU_AO.update({'ngu-than': ngu_than, 'ao-canh': ao_canh, 'ao-trang': ao_trang, 'ao-giap': ao_giap, 'ao-toi': ao_toi, 'doi-kham': doi_kham, 'vay-ao': vay_ao, 'lan-sam': lan_sam, 'giao-linh': giao_linh, 'doan-linh': doan_linh, 'chieu-giap': chieu_giap, 'bo-giap': bo_giap})

# ---------- tóc nữ ----------
def bui_gay(toc, day):
    """Búi tròn nhỏ sát gáy, buộc dải vải."""
    return (E(-14, 63, 14, 13.5, toc, N)+L('M-20 70C-25 62 -19 54 -12 56C-6 58 -8 66 -13 65', 1.4, dam(toc, .5))+L('M-23.6 60Q-22 53.6 -16 52.6', 2.4, nhat(toc, .36))
            + L('M-1 51Q-6.4 63 1 76', 5+2*NN)+L('M-1 51Q-6.4 63 1 76', 5, day))
def _vong_toc(x, y, k, goc, m):
    """Vòng tóc thuôn, chân cắm vào búi."""
    d = 'M-6 4C-17 -8 -17 -33 0 -35C17 -33 17 -8 6 4ZM0 -9C-5 -13 -6.5 -24 0 -25.5C6.5 -24 5 -13 0 -9Z'
    return G(P(d, m, them='fill-rule="evenodd"')+P('M-10.5 -14C-11.5 -22 -8.5 -29 -2.5 -31C-6.5 -27 -8.6 -21 -8.2 -14C-8.4 -12 -10.2 -12 -10.5 -14Z', nhat(m, .36), 0), f'translate({x} {y}) rotate({goc}) scale({k})')
def _tua(x, y, m, n=3): return L(f'M{x} {y}V{y+n*5}', 1)+''.join(E(x, y+3+i*5, 1.8, 1.8, m, .9) for i in range(n))
def song_hoan(m, truoc=''):
    """Hai vòng tóc trên đỉnh, tóc vấn gọn hết lên (thiếu nữ chưa chồng)."""
    luoc = 'M23 13.5C31 4.5 43 .5 56 2'
    return _vong_toc(27, 7, .98, -36, m)+_vong_toc(45, 1, 1.02, 7, m), (re_ngoi(m)[1][0]+L(luoc, 5.4+2*1.7)+L(luoc, 5.4, VG), truoc)
def doa_ma(m, truoc=''):
    """Đoạ mã kế: một búi tròn ôm sát phía sau đỉnh đầu."""
    b = G(E(0, 0, 19, 17, m, N)+L('M-8 7C-15 -1 -7 -11 2 -9C10 -7 9 3 2 3C-2 3 -3 -1 0 -3', 1.4, dam(m, .5))+L('M-13.6 -3Q-11 -11.6 -2 -13', 2.6, nhat(m, .36)), 'translate(4 1) rotate(-12)')
    k = 'M4 25Q10 12 25 6'
    return b, (re_ngoi(m)[1][0]+L(k, 3+2*1.6)+L(k, 3, VG), truoc)
def bui_dao_co(m, day, ngoc='#A9D6BE'):
    """Búi nhỏ đội liên hoa quan (mũ hoa sen của đạo gia), cài trâm ngang, dải băng ngang trán."""
    b = P('M31 4C27 -12 34 -25 46 -25C58 -25 65 -12 61 4Z', m)
    q = P('M29 4C22 -4 22 -12 25 -17C31 -15 34 -11 35 -7C36 -14 41 -19 46 -22C51 -19 56 -14 57 -7C58 -11 61 -15 67 -17C70 -12 70 -4 63 4Q46 -3 29 4Z', day, 2)+L('M35 -7Q36 -2 39 0M57 -7Q56 -2 53 0', 1.4, nhat(day, .4))
    k = 'M-8 50C24 14 88 8 118 42'
    s = re_ngoi(m)[1][0]+quanh_dau(L(k, 3.6+2*NN)+L(k, 3.6, day), DINH_NU)+E(71, 19, 4, 4.4, ngoc, 1.5)
    return '', (s+b+q+L('M21 -2.6H71', 4.8)+L('M21 -2.6H71', 2.4, VG), '')
def mi_lac(m, vien, ngoc='#A9D6BE'):
    """Dải mi lặc quấn ngang trán, hai đầu khít viền tóc."""
    d = 'M-8 56C18 20 50 24 71 20C90 23 108 34 118 48'
    return quanh_dau(L(d, 8+2*NN)+L(d, 8, m)+L(d, 1.2, vien)+''.join(E(x, y, 1.6, 1.6, vien, .9) for x, y in ((29, 27.6), (50, 23.6), (89, 24.8), (102, 33))), DINH_NU)+E(71, 20.5, 4, 4.8, ngoc, 1.5)
def dich_ke(m, luoi, truoc=''):
    """Địch kế: chụp tóc hình chóp của phụ nữ đã có chồng, cài bộ trâm vàng."""
    s = re_ngoi(m)[1][0]+P('M22 12C26 -14 38 -40 52 -42C66 -40 82 -16 88 8C68 -2 40 0 22 12Z', luoi)
    s += L('M30 -8Q52 -20 78 -10M36 -24Q52 -32 68 -26M36 6Q40 -22 50 -40M54 2Q56 -22 53 -41M74 4Q70 -24 56 -40', 1.2, nhat(luoi, .3))
    s += P('M22 14C40 -1 70 -3 90 10L88 2C68 -10 40 -8 24 5Z', VG, 1.7)+hoa(56, -14, 8, VG, '#C8402F', 7)+hoa(33, 2, 5, VG, '#3E8E9E')+hoa(79, 0, 5, VG, '#3E8E9E')+hoa(53, -32, 4.6, VG, '#C8402F')
    return G(L('M0 0H-20', 4)+L('M0 0H-20', 1.8, VG)+hoa(-22, 0, 4.6, VG, '#C8402F')+_tua(-22, 5, '#F2EFE6', 4), 'translate(28 0)'), (s, truoc)
def mau_don(m, truoc=''):
    """Mẫu đơn đầu: tóc độn phồng nhiều cuộn, cài hoa lớn."""
    c = lambda x, y, a, b, g: G(E(0, 0, a, b, m, N)+L(f'M{-a*.6} {b*.3}C{-a*.6} {-b*.6} {a*.5} {-b*.7} {a*.55} 0C{a*.5} {b*.5} {-a*.1} {b*.4} 0 0', 1.4, nhat(m, .25)), f'translate({x} {y}) rotate({g})')
    return c(8, 8, 22, 18, -30)+c(100, 4, 19, 16, 30)+c(30, -14, 22, 18, -14)+c(80, -14, 20, 17, 14)+c(55, -22, 22, 19, 0), (re_ngoi(m)[1][0], truoc)
def phuong_quan(m):
    """Phượng quan của mệnh phụ: nền lam thuý, phượng vàng, tua ngọc."""
    x1 = '#2F7FA6'
    s = P('M-2 48C-14 6 14 -36 56 -38C98 -36 124 4 113 46C104 24 90 11 71 8C42 3 16 20 -2 48Z', '#25405E')
    for x, y, r in ((6, 22, 8), (16, 4, 9), (30, -12, 9), (50, -22, 9), (71, -20, 9), (90, -8, 9), (103, 10, 8), (108, 28, 6), (38, 3, 7), (60, -5, 8), (82, 3, 7)): s += E(x, y, r, r*.85, x1, 1.4)+L(f'M{x-r*.4} {y+r*.2}Q{x-r*.4} {y-r*.4} {x+r*.1} {y-r*.35}Q{x+r*.5} {y-r*.2} {x+r*.2} {y+r*.1}', 1.1, '#9AD0E2')
    ph = P('M0 0C4 -8 12 -8 15 -3L20 -2L16 1C14 7 6 8 0 4Z', VG, 1.3)+L('M1 1Q-8 -8 -14 -6M1 2Q-9 0 -14 3M1 4Q-7 7 -11 12', 3.2)+L('M1 1Q-8 -8 -14 -6M1 2Q-9 0 -14 3M1 4Q-7 7 -11 12', 1.4, VG)+E(13, -3, .9, .9, INK)+_tua(20, -1, '#F6F2E8', 3)
    s += G(ph, 'translate(62 -10) scale(1.15)')+G(ph, 'translate(22 -2) scale(.8)')+hoa(56, -34, 6, VG, '#C8402F', 6)
    s += L('M0 46C17 20 42 6 71 11C89 14 102 26 111 44', 4.4)+L('M0 46C17 20 42 6 71 11C89 14 102 26 111 44', 2.4, VG)+''.join(E(x, y, 1.9, 1.9, '#F6F2E8', .9) for x, y in ((9, 33), (22, 20), (38, 12.5), (55, 10), (72, 11.4), (88, 17), (101, 29)))
    return _tua(-4, 44, '#F6F2E8', 9)+_tua(2, 46, '#C8402F', 8)+_tua(113, 44, '#F6F2E8', 8), (re_ngoi(m)[1][0]+s, '')
def bao_dau(m, toc, truoc=''):
    """Khăn bao đầu của phụ nữ lớn tuổi, buộc sau gáy."""
    return P('M4 46C-10 42 -22 50 -26 62L-14 66C-8 58 0 56 10 58Z', m)+P('M4 50C-8 54 -16 68 -16 80L-6 78C-4 68 2 62 12 62Z', dam(m, .12)), (re_ngoi(toc)[1][0]+P('M0 52C-12 12 22 -12 56 -11C94 -11 120 16 113 48C104 28 90 18 71 16C42 12 16 26 0 52Z', m)+L('M6 24Q30 0 64 -4M90 2Q104 14 109 30', 1.3, dam(m, .5)), truoc)

# ---------- mũ, khăn nam ----------
_DAY = 'C92 33 28 32 -3 51'
def mu_vuong(m, cao=26, truoc=''):
    """Tứ phương bình định cân: mũ vuông bốn góc."""
    h = -cao; toc = '#3E373C'
    s = _toc_mai(toc)+P(f'M-9 {h+7}L46 {h-5}L119 {h+5}L34 {h+16}Z', dam(m, .45))
    s += P(f'M-3 51L-9 {h+7}L34 {h+16}L32 37Q12 41 -3 51Z', dam(m, .15))+P(f'M32 37L34 {h+16}L119 {h+5}L112 46Q92 33 32 37Z', m)
    return '', (s+L('M-3 43Q12 32 32 28Q92 24 113 37', 1.5, nhat(m, .25))+L(f'M42 {h+20}L108 {h+12}', 1.8, nhat(m, .3), 'opacity=".7"'), truoc)
def nho_can(m, truoc=''):
    """Nho cân: thân vuông thấp dần ra trước, hai dải mềm sau gáy."""
    sau = P('M4 44C-12 60 -20 82 -22 108L-12 111C-10 90 -2 72 12 58Z', m)+P('M8 48C-4 64 -8 84 -8 104L2 103C2 86 8 70 18 60Z', dam(m, .15))
    s = _toc_mai('#3E373C')+P('M-3 51L2 -14Q4 -26 18 -28L66 -26Q76 -25 82 -14L100 8Q112 24 112 46'+_DAY+'Z', m)+L('M-2 40Q30 22 112 35M6 -12Q40 -20 78 -14L98 10M78 -14L74 24', 1.6, dam(m, .5))+L('M16 -21L60 -20', 2, nhat(m, .35), 'opacity=".7"')
    return sau, (s, truoc)
def quan_ngoc(m, vang=VG, ngoc='#A9D6BE'):
    """Tóc chải ngược, búi hết lên, chụp quan ngọc (công tử trẻ)."""
    k = P('M30 4C26 -12 32 -26 45 -26C58 -26 64 -12 60 4Z', m)
    k += P('M27 5C28 -1 29.4 -6 31 -11C34 -7 38 -9 40 -14C41.6 -18.6 43 -21 45 -23C47 -21 48.4 -18.6 50 -14C52 -9 56 -7 59 -11C60.6 -6 62 -1 63 5C52 -.6 38 -.6 27 5Z', vang, 2)
    k += E(45, -9.6, 3.6, 4.6, ngoc, 1.5)+L('M19 -3.4H71', 5)+L('M19 -3.4H71', 2.6, ngoc)+L('M32 -3.4H58', 5)+L('M32 -3.4H58', 2.6, vang)
    return '', (chai_nguoc(m)[1][0]+k, '')
def bui_tram(m, day, tram='#A9D6BE', dai=True):
    """Tóc chải ngược, một búi tròn quấn dây vải, cài trâm ngang; hai đầu dây bay sau gáy (học trò)."""
    b = '' if not tram else G(L('M-29 0H29', 5.2)+L('M-29 0H29', 2.8, tram)+E(-30, 0, 4.2, 4.2, tram, 1.7), 'translate(45 -12) rotate(-9)')     # trâm xuyên qua búi
    b += P('M31 1C22 -8 24 -27 44 -28C64 -28 68 -8 59 1Z', m)+L('M36 -5C31 -13 34 -20 41 -22M52 -5C57 -11 56 -18 51 -21', 1.4, dam(m, .5))+L('M29.6 -12Q31 -21 39 -24', 2.6, nhat(m, .36))
    b += L('M30 1Q45 -5 60 1', 5.5+2*NN)+L('M30 1Q45 -5 60 1', 5.5, day)
    sau = ''
    if dai: sau = P('M33 -2C18 -8 2 -4 -10 8C-16 14 -22 16 -30 15L-25 23C-15 24 -8 20 -2 14C8 5 20 3 33 5Z', day, NN)+P('M33 0C18 0 6 8 -2 22C-6 30 -12 35 -20 37L-12 43C-3 40 3 34 7 27C14 15 22 8 34 7Z', dam(day, .18), NN)
    return sau, (chai_nguoc(m)[1][0]+b, '')
def mu_dong_pha(m, truoc=''):
    """Đông Pha cân: ống cao bên trong, vách thấp bên ngoài hở góc trước."""
    s = _toc_mai('#3E373C')+P('M12 40L7 -30Q56 -38 105 -30L102 38Z', m)+P('M7 -30Q56 -38 105 -30Q56 -23 7 -30Z', dam(m, .45), NN)+L('M66 -26L68 34', 1.4, dam(m, .45))
    s += P('M-3 51L-10 -6Q24 -12 56 -8L66 35Q24 35 -3 51Z', nhat(m, .1))+P('M112 46L119 -6Q98 -10 80 -8L74 34Q96 36 112 46Z', nhat(m, .1))+L('M-4 0Q24 -5 51 -2L60 30M113 0Q98 -3 85 -2L80 30', 1.3, nhat(m, .4))
    return '', (s, truoc)
def mu_luc_hop(m, nut='#C8402F', toc='#3E373C', vien=None, truoc=''):
    """Lục hợp mạo: mũ quả dưa sáu múi của thương nhân."""
    s = _toc_mai(toc)+E(56, -25, 5.6, 5.4, nut, 2)+P('M-2 50C-8 4 22 -21 55 -21C90 -21 118 4 112 45'+_DAY+'Z', m)+L('M55 -21Q26 0 20 38M55 -21Q50 6 52 33M55 -21Q88 0 92 36', 1.5, dam(m, .5))+L('M14 8Q24 -8 40 -13', 2.6, nhat(m, .4), 'opacity=".6"')
    return '', (s+L('M-3 45Q30 26 112 39', 7+2*NN)+L('M-3 45Q30 26 112 39', 7, vien or dam(m, .25)), truoc)
def mu_dai(m, tua=None, day='#A63A2E', toc='#3E373C', bang=None):
    """Đại mạo: chóp tròn, vành rộng, tua đỏ hoặc chuỗi quai."""
    s = _toc_mai(toc)+P('M20 46C40 36 90 36 108 46L104 26H16Z', toc)+E(55, 34, 73, 12, dam(m, .35), N)+P('M-18 32C-10 26 4 24 14 24H96C108 24 122 26 128 32C108 42 4 42 -18 32Z', m)
    s += P('M14 28C10 -6 26 -24 55 -24C86 -24 100 -6 96 28Q55 38 14 28Z', m)+L('M13 24Q55 34 97 24', 7+2*NN)+L('M13 24Q55 34 97 24', 7, bang or dam(m, .4))+L('M22 0Q30 -14 44 -18', 2.6, nhat(m, .45), 'opacity=".6"')
    if tua: s += P('M54 -26C40 -30 24 -20 18 -2C24 -4 26 0 30 -4C32 0 36 -2 38 -6C42 0 46 -4 50 -8C54 -2 60 -4 64 -10C70 -4 74 -10 74 -14C70 -22 62 -28 54 -26Z', tua, 2)+L('M52 -22Q38 -16 32 -8M56 -22Q54 -14 52 -10M60 -22Q66 -18 68 -12', 1.2, dam(tua, .4))+E(55, -27, 4.4, 4.4, VG, 1.8)
    return '', (s, L('M14 74C18 96 42 110 66 102', 3.4)+L('M14 74C18 96 42 110 66 102', 1.8, day))
def mu_tao_le(m='#26242A', long='#4E8C86'):
    """Mũ tạo lệ của nha dịch: chụp cao, giắt lông công."""
    s = _toc_mai('#3E373C')+P('M-3 51L8 -18Q12 -36 54 -37Q92 -36 98 -16L112 46'+_DAY+'Z', m)+L('M8 -18Q54 -30 98 -16M-2 41Q30 24 111 36', 1.6, nhat(m, .3))+L('M20 -27Q34 -31 46 -31', 2, nhat(m, .4), 'opacity=".7"')
    sau = G(P('M0 0C-14 -10 -34 -14 -46 -6C-44 6 -24 10 0 8Z', long)+L('M0 4Q-20 2 -38 -3', 1.2)+E(-34, -3, 6, 5, '#D9AE52', 1.4)+E(-34, -3, 3, 2.6, '#2F4A8C', 1), 'translate(12 8) rotate(24)')
    return sau, (s, '')
def mu_o_sa(canh=True, m='#26242A', toc='#3E373C'):
    """Mũ ô sa đời Minh: hai tầng tròn, cánh bầu dục dài."""
    la = lambda: E(30, 0, 27, 8, tron(m, '#8A8494', .22), 2)+L('M6 0H54M14 -5Q30 -1 48 -5M14 5Q30 1 48 5', 1, nhat(m, .35))
    s = _toc_mai(toc)+P('M18 10C16 -16 30 -30 54 -30C78 -30 90 -16 88 8Z', m)+P('M-2 51C-8 28 4 8 26 4C48 0 76 0 92 5C108 10 115 28 112 46'+_DAY+'Z', m)+L('M-2 42Q30 25 112 37', 1.6, nhat(m, .25))+L('M34 -22Q48 -26 62 -24', 2.4, nhat(m, .45), 'opacity=".7"')
    return (G(la(), 'translate(12 26) scale(-1 1) rotate(-3)') if canh else ''), (s, G(la(), 'translate(102 24) rotate(-3) scale(.86 1)') if canh else '')
def bo_tu_lon(nen, con='hac'): return G(bo_tu(nen, 0, 0), 'translate(71 125) scale(1.25)')
def rau_ba_chom(m, dai=26): return ria(m, 1)+rau_de(m, dai)
