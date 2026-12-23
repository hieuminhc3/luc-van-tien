"""Tóc, mũ, áo và phụ kiện vẽ riêng cho phim Lục Vân Tiên, dùng chung quy ước với toc_mu.py và trang_phuc.py."""
from khung import *
from toc_mu import *
from toc_mu import _toc_mai, DINH_NU, DINH_NAM
from trang_phuc import *
from trang_phuc import _tua, _bong, _DAY, _nut
from kho_trang_phuc import mu_ni

def bong_xu(pts, r, m):
    """Dải lông xù: chuỗi cụm tròn liền nhau, viền ngoài một khối."""
    s = ''.join(E(x, y, r, r, m, 2*NN+.6) for x, y in pts)+''.join(E(x, y, r, r, m) for x, y in pts)
    return s+L(''.join(f'M{x-1} {y-r*.4:.1f}l-1.6 {r*.75:.1f}M{x+2.4} {y-r*.1:.1f}l-1 {r*.6:.1f}' for x, y in pts), 1.1, dam(m, .4))

# ---------- tóc nam, trẻ con ----------
def toc_tang(m, khan='#F5F1E6', roi=False):
    """Búi quấn dây trắng, khăn tang chít ngang trán."""
    sau, (d, t) = bui_tram(m, khan, tram=None)
    k = 'M-8 48C26 21 88 19 118 40'
    d = d.replace(chai_nguoc(m)[1][0], chai_nguoc(m)[1][0]+quanh_dau(L(k, 8.5+2*NN)+L(k, 8.5, khan)+L(k, 1, dam(khan, .3)), DINH_NAM))
    if roi: d += L('M54 -26Q58 -31.6 64 -31M60 -19Q65.6 -23 71 -20.6M34 -23Q31 -28.6 26 -29', 1.8)+L('M19.6 56Q23.4 62 20.6 69', 1.8)
    return sau, (d, t)
def trai_dao(m, day='#C8402F'):
    """Trẻ nhỏ: cạo đầu, chừa một chỏm trái đào trước trán và một mảng trên tai."""
    s = P('M56 0C46 6 46 20 56 27C62 31 67 31 70 38C73 31 79 30 85 26C95 19 95 5 84 .6C75 -3 65 -3 56 0Z', m, NN)+L('M62 6Q57 14 62 21M73 4Q72 16 71 26M83 7Q86 14 80 21', 1.2, dam(m, .5))
    s += P('M3 42C6 28 15 20 25 22C33 28 29 42 19 52C12 56 5 52 3 42Z', m, NN)+L('M10 42Q12 32 21 28', 1.2, dam(m, .5))
    b = P('M61 -1C54 -14 60 -25 70 -26C81 -25 86 -14 79 -1Z', m, 2.2)+L('M66 -8Q64 -16 69 -20M74 -8Q76 -14 74 -19', 1.2, dam(m, .5))
    return '', (s+b+L('M61 -1Q70 -4.6 79 -1', 4+2*NN)+L('M61 -1Q70 -4.6 79 -1', 4, day), '')
def hai_bui(m, day='#6FBFC2', roi=False):
    """Hai búi nhỏ hai bên đầu của tiểu đồng. roi: một búi tuột, tóc xổ."""
    c = lambda x, y, r: bui(x, y, r, m)
    no = lambda x, y, g: G(P('M0 0C-7 -6 -12 -3 -11 2C-11 6 -5 5 0 0ZM0 0C7 -6 12 -3 11 2C11 6 5 5 0 0Z', day, 1.6)+E(0, .4, 2.8, 2.6, day, 1.5), f'translate({x} {y}) rotate({g})')
    b = c(14, -4, 14)
    if roi: b += P('M76 2C82 -12 100 -14 108 -4C114 6 118 14 124 16C116 20 108 18 104 14C106 20 110 24 112 25C102 26 92 18 88 10Z', m)+L('M84 0Q94 -6 102 4M92 8Q98 12 102 18', 1.3, dam(m, .5))
    else: b += c(88, -7, 13)
    s = chai_nguoc(m)[1][0]+no(20, 9, -34)+(no(82, 4, 22) if not roi else '')
    if roi: s += L('M42 -4Q41 -10 35 -11.6M57 -5Q60 -11 66 -10.4M19.6 56Q23.4 62 20.6 69', 1.8)
    return b, (s, '')
def rau_ham(m, da):
    """Quai nón ngắn, ôm sát hàm."""
    d = ('M15 60C13 80 24 95 40 101C56 107 84 106 98 95C108 86 112 74 109.6 62C106 74 100 82 92 86.4C84 90.6 76 91.6 68 91.4C54 91 38 88 30 80C24 74 21 66 20.6 58Z')
    return P(d, m, 0)+L('M20.6 60C21 68 25 75 30 80C38 88 54 91 68 91.4C76 91.6 84 90.6 92 86.4C100 82 106 74 109.4 64', 1.6)+L('M30 88l3 5M42 94l2 5M56 97l1 5M70 97.4v5M83 95l-1.4 5M95 88l-3 5', 1.2, nhat(m, .25))+P(DAU)

# ---------- mũ ----------
def mu_trang_nguyen():
    """Mũ ô sa cài hai đoá hoa vàng, dải đỏ."""
    sau, (s, t) = mu_o_sa()
    s += L('M16 6Q54 -4 92 6', 4+2*1.4)+L('M16 6Q54 -4 92 6', 4, '#C8372E')+hoa(20, -3, 9, '#F1C552', '#C8402F', 6)+hoa(90, -3, 8, '#F1C552', '#C8402F', 6)+hoa(54, -2, 5.4, '#F1C552', '#C8402F', 6)
    return sau, (s, t)
def mu_mien(m='#2B2530'):
    """Mũ miện của vua: tấm miện bản nằm ngang, chuỗi ngọc rủ trước và sau."""
    chuoi = lambda ds: ''.join(L(f'M{x} {y}V{y+n*5.2}', 1.1)+''.join(E(x, round(y+3+i*5.2, 1), 2.1, 2.1, ('#F6F2E8', '#7FC0A4', '#D9503F')[i % 3], .9) for i in range(n)) for x, y, n in ds)
    s = _toc_mai('#3E373C')+P('M-2 51C-5 24 2 0 12 -14H100C108 0 114 22 112 46'+_DAY+'Z', m)
    s += L('M-2 45Q30 26 112 39', 6+2*NN)+L('M-2 45Q30 26 112 39', 6, VG)+E(72, 31, 5, 5.4, '#C8402F', 1.6)+hoa(40, 6, 7, VG, '#7FC0A4', 6)+hoa(80, 7, 6, VG, '#7FC0A4', 6)
    s += L('M-10 21H8', 5.4)+L('M-10 21H8', 3, VG)+E(-11, 21, 3.6, 3.6, VG, 1.5)
    s += P('M-22 -16L-6 -29L124 -23L133 -9Z', m)+P('M-22 -16L133 -9V-3L-22 -10Z', '#A33A34', NN)+L('M-14 -17.6L-3 -26L119 -20.4', 1.5, VG)
    return chuoi([(-19, -10, 8), (-11, -10, 8)]), (s, chuoi([(104, -5, 6), (113, -5, 7), (122, -4, 7), (130, -4, 7)]))
def khan_quan_am(m='#F9F6EE'):
    """Khăn trùm trắng phủ búi cao, bảo quan nhỏ trước trán."""
    sau, (s, t) = mu_ni(m)
    b = P('M30 4C28 -16 38 -31 53 -31C68 -31 78 -16 78 2Z', m)+L('M40 -6Q40 -20 52 -25', 1.3, dam(m, .3))
    q = P('M50 34C50 22 56 14 62 12C64 16 66 17 68 16C68 9 70 5 72 2C75 5 77 9 77 16C79 17 82 16 84 12C90 15 95 24 95 35C84 30 62 29 50 34Z', VG, 2)+E(72.4, 22, 4, 4.8, '#7FC0A4', 1.4)
    return sau, (b+s+q, t)
def mu_sen_nam(m, mau):
    """Mũ hoa sen của thầy pháp, tóc chải ngược kiểu nam."""
    sau, (s, t) = bui_dao_co(m, mau, '#F1C552')
    return sau, (s.replace(re_ngoi(m)[1][0], chai_nguoc(m)[1][0]).replace(DINH_NU, DINH_NAM), t)
def mu_long(m='#4A4E58', long='#8A7460', tua=None):
    """Mũ sắt viền lông của quân Ô Qua."""
    s = _toc_mai('#3E373C')+P('M4 40C0 2 24 -26 55 -27C88 -26 110 2 107 38Z', m)+L('M55 -27V24M55 -27Q24 -6 20 28M55 -27Q88 -6 92 26', 1.5, dam(m, .5))+L('M20 0Q27 -13 40 -18', 2.6, nhat(m, .45), 'opacity=".6"')
    s += P('M50 -26L55 -46L60 -26Z', VG, 2)
    if tua: s += P('M55 -44C44 -48 34 -42 28 -34C36 -36 40 -34 46 -36C50 -36 53 -38 55 -40Z', tua, 1.8)
    return '', (s+bong_xu([(-1, 42), (9, 35), (20, 30.5), (32, 28), (44, 27), (56, 27), (68, 27.6), (80, 29.6), (92, 32.6), (103, 37), (110, 43)], 7.4, long), '')
def khan_bao_bui(m, khan):
    """Khăn vải bọc kín búi tóc, không trâm."""
    b = P('M28 4C20 -10 26 -28 45 -29C64 -28 70 -10 62 4Z', khan)+L('M36 -4Q34 -16 42 -23M53 -4Q58 -14 52 -22', 1.4, dam(khan, .4))
    return '', (chai_nguoc(m)[1][0]+b+L('M29 2Q45 -4 61 2', 4.5+2*NN)+L('M29 2Q45 -4 61 2', 4.5, dam(khan, .25)), '')

# ---------- tóc nữ ----------
def tram_hoa(x, y, g, hoa_mau='#F2B8C4'):
    """Cây trâm vàng đầu hoa, tua ngọc: vật Nguyệt Nga đem tặng."""
    return G(L('M0 0H34', 5.4)+L('M0 0H34', 3, VG), f'translate({x} {y}) rotate({g})')+_tua(x-1, y+4, '#A9D6BE', 3)+hoa(x-2, y, 8, hoa_mau, VG)
def bui_cao_nu(m):
    """Búi hai tầng cài bộ trâm vàng (áo cống)."""
    b = E(46, -8, 25, 17, m, N)+E(50, -28, 15, 12.5, m, N)+L('M30 -4Q34 -17 50 -18M56 -2Q64 -8 62 -15M43 -26Q47 -34 55 -33', 1.4, dam(m, .5))+L('M27 -10Q31 -19 39 -21', 2.6, nhat(m, .36))
    s = re_ngoi(m)[1][0]+L('M25 11.5C34 2 48 -2 64 -.4', 5+2*1.7)+L('M25 11.5C34 2 48 -2 64 -.4', 5, VG)
    s += hoa(50, -14, 7.5, VG, '#C8402F', 7)+hoa(31, 4, 5, VG, '#3E8E9E')
    s += G(L('M0 0H22', 4)+L('M0 0H22', 1.8, VG)+hoa(0, 0, 5, VG, '#C8402F'), 'translate(9 -19) rotate(12)')+_tua(8, -14, '#F2EFE6', 4)+hoa(100, 17, 4.6, VG, '#C8402F')
    return b, (s, '')
def bui_viet(m):
    """Tóc búi sau gáy của phụ nữ Việt."""
    return E(-9, 66, 13, 12.5, m, N)+L('M-15 72C-19 65 -13 58 -7 60C-2 62 -4 69 -8 68', 1.4, dam(m, .5))+L('M-18 63Q-16.5 57 -11 56', 2.4, nhat(m, .36)), re_ngoi(m)[1]

# ---------- khăn rằn ----------
_o = lambda d, w: L(d, w+2*NN)+L(d, w, '#F1ECE0')+L(d, w, '#3A3640', 'stroke-linecap="butt" stroke-dasharray="2.6 4.6" opacity=".6"')+L(d, w*.3, '#3A3640', 'stroke-linecap="butt" opacity=".45"')
def khan_ran_dau(toc='#3E373C'):
    """Khăn rằn chít đầu, buộc múi phía trước."""
    s = _toc_mai(toc)+P('M0 40C2 -2 34 -8 58 -8C92 -8 112 14 111 40Z', toc)+L('M20 14Q34 0 54 -2M46 20Q52 6 66 -1M84 22Q86 10 80 0', 1.3, nhat(toc, .2))
    d = 'M-3 53C-7 44 -7 34 -3 27C24 14 88 12 110 23C116 30 116 40 112 47C92 35 30 34 -3 53Z'
    s += f'<clipPath id="kr"><path d="{d}"/></clipPath><g clip-path="url(#kr)">{_o("M-10 45C26 20 88 18 122 38", 24)}</g>'+P(d)
    return '', (s+_o('M96 24Q100 8 110 0', 7)+_o('M97 26Q112 16 124 18', 7)+E(96, 25, 6, 5.6, '#F1ECE0', NN), '')
khan_ran_co = _o('M80 116Q86 132 84 146', 9)+_o('M74 114Q70 130 71 142', 9)+_o('M32 94Q64 126 99 96', 11)

# ---------- áo ----------
def ao_ba_ba(c):
    """Áo bà ba: cổ tròn, xẻ giữa cài nút, hai túi, quần dài."""
    ao, q = c['ao'], c.get('quan-mau', '#2A282E'); y = 168
    s = P('M-40 80H150V210H-40Z', q, 0)+L('M66 172Q65 184 65 200', NN)
    h = f'M-40 80H150V{y-3}Q55 {y+7} -40 {y-3}Z'
    s += P(h, ao)+f'<clipPath id="bb"><path d="{h}"/></clipPath><g clip-path="url(#bb)">{_bong(ao)}</g>'
    s += P('M42 88Q67 114 92 89Z', c['da'], 0)+L('M40 90Q67 116 94 91', 3+2*NN)+L('M40 90Q67 116 94 91', 3, dam(ao, .2))
    s += L(f'M70 109Q72 136 71 {y+3}', NN)+_nut([(75, k) for k in (116, 128, 140, 152)], c.get('khuy', '#E6D9BE'))
    s += P('M28 142H52V158Q40 163 28 158Z', dam(ao, .08), 1.4)+P('M84 143H102V158Q94 162 84 159Z', dam(ao, .08), 1.4)
    return s+L(f'M14 {y-14}V{y+1}M99 {y-6}V{y+2}', 1.5)
def ao_long(c):
    """Áo da cổ lông, gấu lông của quân Ô Qua."""
    ao, l = c['ao'], c['long']; y = 144
    s = P('M-40 80H150V210H-40Z', ao, 0)+_bong(ao)+L('M71 112Q73 130 72 144', NN)+L('M66 122l11 6M77 122l-11 6M66 132l11 6M77 132l-11 6', 1.6, '#D8C6A0')
    s += L('M34 156l5 12M90 156l-3 12M56 158v11', 1.3, dam(ao, .45))
    d = f'M-40 {y-3}Q55 {y+7} 150 {y-3}'; s += L(d, 9+2*NN)+L(d, 9, c.get('that', '#3A2E2A'))+P(f'M64 {y-3}H80V{y+8}H64Z', VG, NN)+E(72, y+2.6, 2.6, 2.6, '#C8402F', 1)
    s += bong_xu([(x, 184+(1-((x-55)/70)**2)*4) for x in range(-14, 130, 12)], 8, l)
    return s+bong_xu([(22, 92), (28, 101), (37, 108), (48, 113), (60, 115.6), (72, 115.6), (84, 112), (94, 105), (100, 96)], 8.4, l)
KIEU_AO.update({'ao-ba-ba': ao_ba_ba, 'ao-long': ao_long})

# ---------- phụ kiện vẽ trong khuôn thân ----------
def va_ao(m, ds=((24, 158, 12), (80, 164, 11), (84, 126, 9))):
    """Miếng vá có mũi chỉ."""
    return ''.join(G(P(f'M{-r*.5} {-r*.55}L{r*.55} {-r*.45}L{r*.5} {r*.5}L{-r*.55} {r*.45}Z', m if i % 2 else dam(m, .16), 1.3)
        + L(f'M{-r*.3} {-r*.75}v{r*.4}M{r*.2} {-r*.7}v{r*.4}M{-r*.25} {r*.3}v{r*.36}M{r*.2} {r*.3}v{r*.36}M{r*.32} {-r*.1}h{r*.4}', 1), f'translate({x} {y}) rotate({(-9, 7, -5)[i%3]})') for i, (x, y, r) in enumerate(ds))
def gau_toi(m, y=186):
    """Gấu áo tơi sợi."""
    r = ''.join(f'L{x} {y+(4.5 if i % 2 else -4)-((x-55)/80)**2*3:.1f}' for i, x in enumerate(range(-6, 122, 7)))
    return P(f'M-20 {y+14}V{y}{r}L130 {y+14}Z', m, NN)
tap_de = (P('M34 140Q64 149 98 140L103 181Q62 191 27 181Z', '#EFE6D2', NN)+L('M48 158H82M48 158Q48 172 65 172Q82 172 82 158', 1.4)
          + L('M-40 137Q55 148 150 137', 5+2*NN)+L('M-40 137Q55 148 150 137', 5, '#D9CBB0'))
khan_vai = P('M19 99C22 90 34 86 42 89C46 100 45 122 42 134L22 132C20 120 17 110 19 99Z', '#F4EFE3', NN)+L('M22.6 124Q32 127 43.4 125.6M22 128Q32 131 43 129.6', 1.4, '#C25A48')+L('M30 94Q33 106 31 118', 1.2, '#BDB29C')
def lua_cheo(m='#D9402F', v='#F1C552'):
    """Dải lụa chéo ngực và bông lụa của chú rể."""
    d = 'M26 92Q54 124 112 150'
    s = L(d, 13+2*NN)+L(d, 13, m)+L('M29 88Q58 119 114 144M22 97Q50 129 108 156', 1.3, v)
    return s+P('M64 128L56 158L64 154L69 161L72 130ZM74 130L80 158L86 152L93 156L82 128Z', dam(m, .1), NN)+hoa(71, 124, 14, m, v, 8)
def day_deo_tui(m='#8A5A34'):
    """Dây đeo chéo và túi thư bên hông."""
    d = 'M88 90Q70 122 26 150'
    return L(d, 4+2*NN)+L(d, 4, m)+P('M12 144H46V172Q29 178 12 172Z', m, NN)+P('M12 144H46L41 158Q29 164 17 158Z', dam(m, .18), NN)+E(29, 159, 2.4, 2.4, VG, 1)+P('M30 139L44 136L45 144H31Z', '#F6EFDC', 1.3)
def thuoc_day(m='#F1C552'):
    """Thước dây vắt cổ của thợ may."""
    a, b = 'M44 92Q38 116 42 140', 'M90 93Q94 116 89 132'
    return ''.join(L(d, 6+2*1.4)+L(d, 6, m)+L(d, 3, INK, 'stroke-linecap="butt" stroke-dasharray="1 3.4"') for d in (a, b))
rong_tron = (E(71, 126, 17, 17, '#A33A34', NN)+E(71, 126, 14, 14, 'none', 1.1, '#F1C552')
    + L('M61 131C60 122 68 117 74 120C80 123 77 129 72 128C68 127 66 131 70 134C74 137 80 134 82 130', 3.4, '#F1C552')+L('M62 126l-3 -2M67 119l-1 -3M76 120l2 -3M79 126l3 0M70 134l-2 3M76 135l1 3', 1.4, '#F1C552')+E(61.6, 131.6, 2.6, 2.4, '#F1C552')+E(82, 121, 2, 2, '#F6F2E8', .8))
tan_nhang = ''.join(E(x, y, .95, .95, '#B8765C') for x, y in ((34, 74), (38, 77.4), (43, 75), (41, 80), (96, 75), (99, 78)))
