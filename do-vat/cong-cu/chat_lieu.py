"""Vật liệu và chi tiết dùng chung cho đồ vật.

Trong tệp vẽ, dùng 'from chat_lieu import *' (đã gồm chung). Các hàm vẽ trả
chuỗi SVG để ghép bằng + theo thứ tự xa tới gần. Đơn vị theo khung của món.
d, toi_d, anh, van, nep là đường SVG (M...Z), còn trong là chuỗi SVG đã vẽ.
Ánh sáng từ trên trái. Đặt mảng tối bên phải, chừa chỗ cho phản quang hẹp.

Ví dụ:
    than = go('M-20 0H20V60H-20Z', 'M5 -1H21V61H5Z', van='M-12 3Q-9 24 -13 51')
    hinh = bong(0, 60, 32) + than + mong(0, 12)
    do('cot-mau', 'Cột mẫu', (-40, -10, 80, 80), hinh, .5)

Mỗi lần gọi hàm sẽ cấp id mới. Trong cùng một hình hãy gọi lại hàm khi
lặp chi tiết có clip/gradient. Có thể dùng chung một chuỗi giữa các biến thể.
"""
from itertools import count as _count
from math import atan2 as _atan2, degrees as _degrees, hypot as _hypot
from typing import NamedTuple as _NamedTuple
from xml.sax.saxutils import escape as _escape

from chung import *
from chung import bong as _bong


def do(ma, ten, khung, bt, tl):
    """Đăng ký khi nạp module. bt là SVG hoặc dict {tên biến thể: SVG} theo thứ tự phát."""
    them('do-vat', ma, ten, khung, bt if isinstance(bt, dict) else {'': bt}, tl)


class Mau(_NamedTuple):
    """Dùng DONG.goc, DONG.bong... hoặc tạo Mau(sáng, gốc, bóng, nét) bằng bốn mã #RRGGBB."""
    sang: str
    goc: str
    bong: str
    net: str


GO_DO = Mau('#BD8051', '#8B5034', '#60352B', '#49281F')
TRAC = Mau('#A26040', '#63332A', '#43232A', '#342023')
NGO_DONG = Mau('#F1DCA8', '#DDB77C', '#AC805F', '#875336')
DONG = Mau('#F5CF82', '#C48A43', '#895536', '#643820')
THEP = Mau('#E0DFD1', '#A9B3B5', '#72798A', '#454453')
MEN_NGOC = Mau('#F5F5DD', '#C9DCD0', '#88A19E', '#4B6263')
LAM = Mau('#70939D', '#375D79', '#243C55', '#1C3043')
SON = Mau('#D16643', '#9E3021', '#6F201C', '#501E1A')
CHAM = Mau('#657F93', '#3D5B72', '#293E56', '#1D2B3A')
LUA_DO = Mau('#D77651', '#A3382B', '#70212A', '#541B22')
GIAY_NGA = Mau('#FAEED1', '#EAD6AB', '#B39A79', '#836343')
GAI = Mau('#F0D6A0', '#C49A62', '#896849', '#64412C')
DA_TRONG = Mau('#F3DDAE', '#DEBD8D', '#AD896B', '#80553A')

_so = _count(1)


def id_moi():
    """Cấp một id duy nhất. Tham chiếu bằng f'url(#{ma})' với ma = id_moi()."""
    return f'dv{next(_so)}'


def cat_vien(d, trong):
    """Cắt chuỗi SVG theo đường kín d, ví dụ cat_vien(d, L('M0 0H40'))."""
    return cat(id_moi(), d, trong) if trong else ''


def hop(d, m, trong='', w=N, ma=None):
    """Như chung.hop cho màu đơn, tự cấp id nếu không truyền ma."""
    lop = cat(ma, d, trong) if ma else cat_vien(d, trong)
    return P(d, m, 0) + lop + (L(d, w) if w else '')


def bong(x, y, a, b=6):
    """Bóng chân như chung.bong với id riêng. a, b là hai bán kính."""
    ma = id_moi()
    return _bong(x, y, a, b).replace('id="bg"', f'id="{ma}"').replace('url(#bg)', f'url(#{ma})')


def khoi(d, m, toi_d='', trong='', w=N, net=INK):
    """Phủ Mau m, cắt mảng kín toi_d và lớp trong theo d rồi viền lại. w=0 bỏ viền."""
    lop = (P(toi_d, m.bong, 0) if toi_d else '') + trong
    return P(d, m.goc, 0) + cat_vien(d, lop) + (L(d, w, net) if w else '')


def van_go(van, m=GO_DO, w=.95):
    """Nét thớ gỗ theo đường van (có thể nhiều M), dùng ngay trong lớp trong của khoi."""
    return L(van, w, tron(m.goc, m.net, .6)) if van else ''


def go(d, toi_d, van='', m=GO_DO, **k):
    """Tấm gỗ có vân. Thêm trong=..., w=..., net=... như khoi, cũng áp dụng cho các vật liệu dưới."""
    return khoi(d, m, toi_d, van_go(van, m) + k.pop('trong', ''), **k)


def mong(x, y, k=1, m=GO_DO):
    """Đầu mộng vuông vát có chốt giữa, tâm (x,y), cỡ 12×9 nhân k."""
    dau = P('M-6 -4H6V5H-6Z', m.bong, 1.1, m.net)
    dau += P('M-6 -4H6L4 -2H-4V3L-6 5Z', m.sang, 0)
    dau += P('M-4 -2H4V3H-4Z', m.goc, .7, m.net) + E(0, .5, 1.45, 1.45, m.net)
    return G(dau, f'translate({x} {y}) scale({k})')


def kim_loai(d, toi_d, anh, m=DONG, **k):
    """Đồng đúc hoặc m=THEP. anh là mảng phản quang kín, có thể ghép nhiều đường kín."""
    return khoi(d, m, toi_d, P(anh, m.sang, 0) + k.pop('trong', ''), **k)


def su_men(d, toi_d, anh, m=MEN_NGOC, **k):
    """Men bóng. Vẽ hoa lam bằng trong=..., anh là vệt sáng kín phủ lên hoa."""
    return khoi(d, m, toi_d, k.pop('trong', '') + P(anh, m.sang, 0), **k)


def son_mai(d, toi_d, anh, m=SON, **k):
    """Sơn son. anh là vệt bóng kín dưới các nét thếp vàng trong=..."""
    return khoi(d, m, toi_d, P(anh, m.sang, 0) + k.pop('trong', ''), **k)


def vai(d, toi_d, nep='', m=LUA_DO, anh='', **k):
    """Nếp vải gồm bóng hình nêm trong toi_d, đường gấp nep và mảng bắt sáng anh nếu là lụa."""
    lop = (P(anh, m.sang, 0) if anh else '') + (L(nep, .95, m.net) if nep else '')
    return khoi(d, m, toi_d, lop + k.pop('trong', ''), **k)


def giay(x, y, rong, cao, dx=3, dy=4, lop=2, m=GIAY_NGA, w=NN, trong=''):
    """Xấp giấy mặt chữ nhật từ góc trên trái (x,y), dày về phải và xuống (dx,dy >= 0).
    lop là số vạch phân trang. trong dùng toạ độ gốc, được cắt theo mặt trên.
    """
    a, b = x + rong, y + cao
    day_d = f'M{x} {y}H{a}l{dx} {dy}V{b+dy}H{x+dx}L{x} {b}Z'
    canh = P(f'M{a} {y}l{dx} {dy}V{b+dy}L{a} {b}Z', m.bong, 0)
    for i in range(1, lop+1):
        u, v = dx*i/(lop+1), dy*i/(lop+1)
        canh += L(f'M{x+u} {b+v}H{a+u}V{y+v}', .6, m.net)
    canh += L(f'M{a} {b}l{dx} {dy}', .9, m.net)
    mat = f'M{x} {y}H{a}V{b}H{x}Z'
    return P(day_d, m.goc, 0) + cat_vien(day_d, canh) + P(mat, m.sang, w*.65, m.net) + cat_vien(mat, trong) + L(day_d, w)


def dinh(x, y, r=3, m=DONG):
    """Đinh tán đầu tròn bán kính r, ép ngang bằng G khi đặt sát rìa vật cong."""
    tan = E(0, 0, 3, 3, m.bong, 1, m.net) + E(-.4, -.45, 2.42, 2.34, m.goc) + E(-1, -1.1, 1, .72, m.sang)
    return G(tan, f'translate({x} {y}) scale({r/3:.4f})')


def day_thung(diem, rong=6, m=GAI, vien=1.3):
    """Dây bện theo tim gấp khúc, ví dụ day_thung([(2,6),(4,9),(8,11)], 4).
    Cho nhiều điểm sát nhau ở đoạn cong. rong chưa gồm viền hai bên.
    """
    ds = list(diem)
    if rong <= 0 or len(ds) < 2:
        raise ValueError("Dây cần ít nhất hai điểm và bề rộng dương.")
    truc = 'M' + 'L'.join(f'{x:.3f} {y:.3f}' for x, y in ds)
    day_ = day(truc, rong, m.bong, vien) + L(truc, rong*.77, m.goc)
    buoc = rong*.79
    le = buoc/2
    ben = L('M-2.5 4.5Q-1 -2 2.5 -4.5', 1.25, m.net) + L('M-2 -1Q-1.5 -3 0 -4', 1.3, m.sang)
    for (x, y), (a, b) in zip(ds, ds[1:]):
        dx, dy = a-x, b-y
        dai = _hypot(dx, dy)
        goc = _degrees(_atan2(dy, dx))
        while le < dai:
            u, v = x + le*dx/dai, y + le*dy/dai
            day_ += G(ben, f'translate({u:.3f} {v:.3f}) rotate({goc:.2f}) scale({rong/10})')
            le += buoc
        le -= dai
    return day_


def tua(x, y, k=1, m=LUA_DO):
    """Tua lụa từ đỉnh nút (x,y) xuống 36 đơn vị nhân k. Nối dây vào đỉnh trước khi đặt tua."""
    tua_ = vai('M-4 10H4C3 22 8 30 7 34Q0 37 -7 34C-5 27 -4 19 -4 10Z',
               'M0 9Q4 21 2 30L0 37H9V8ZM-3 12L-2 37H-4Z',
               'M-2 17Q-2 27 -4 33M1 18L1 34M3 24L5 33', m, 'M-3 13L-1 13L-2 25Z', w=1.55)
    tua_ += E(0, 6, 4.7, 5.2, m.bong, 1.4)
    tua_ += L('M-3 3Q0 4 3 8M-3 8Q-1 4 3 3', 2.5, m.goc) + L('M-3 7L2 3', 1, m.sang)
    tua_ += P('M-4.5 10Q0 9 4.5 10V14Q0 15 -4.5 14Z', DONG.goc, 1.3) + L('M-3 11.5H1', 1, DONG.sang)
    return G(tua_, f'translate({x} {y}) scale({k})')


def hoi_van(x, y, n, k=1, m=DONG.sang, w=1.2):
    """Diềm n ô hồi văn rộng 14*n, cao 8, nhân k. (x,y) là góc trên trái."""
    duong = 'M0 8' + 'h11v-6h-8v3h5m-8 3v-8h14v8'*n
    return G(L(duong, w, m), f'translate({x} {y}) scale({k})')


def van_may(x, y, k=1, m=DONG.goc, w=1.2):
    """Mây cuộn quanh (x,y), rộng 38, cao 14 nhân k. Lật bằng G(..., 'scale(-1 1)')."""
    d = 'M-19 6H5C14 6 14 -3 8 -3C3 -3 2 3 7 2M10 -2Q14 0 19 -4'
    d += 'M-13 3Q-11 -1 -7 0C-8 -8 3 -10 4 -4C5 1 -2 2 -1 -3M-7 3H0'
    return G(L(d, w, m), f'translate({x} {y}) scale({k})')


def canh_sen(x, y, rong, cao, m=DONG):
    """Một cánh sen từ chân (x,y) hướng lên. Thay đổi rong, cao để ôm mặt cong."""
    canh = P('M0 0C-9 -2 -4 -7 0 -12C4 -7 9 -2 0 0Z', m.goc, .85, m.net)
    canh += P('M0 -1Q-6 -2 0 -10Q-3 -4 0 -1Z', m.sang, 0) + L('M0 -1Q3 -3 2 -5', .8, m.bong)
    return G(canh, f'translate({x} {y}) scale({rong/10:.3f} {cao/12:.3f})')


def hoa_mai(x, y, r, mau=GIAY_NGA.goc, net=GO_DO.net, nhuy=DONG.goc):
    """Mai năm cánh bán kính r. Dùng cùng màu net, nhuy cho tranh đơn sắc."""
    canh = P('M0 0C-8 -5 -3 -12 0 -9.5C4 -11 7 -5 0 0Z', mau, 1.05, net)
    nhi = L('M0 0L0 -4', .65, net) + E(0, -4, .76, .76, nhuy)
    hoa_ = ''.join(G(canh, f'rotate({i})') for i in range(0, 360, 72))
    hoa_ += ''.join(G(nhi, f'rotate({i})') for i in range(0, 360, 72)) + E(0, 0, 1.9, 1.9, nhuy, .7, net)
    return G(hoa_, f'translate({x} {y}) scale({r/10})')


def lua(x, y, k=1, quang=26):
    """Chân lửa tại đầu bấc (x,y), cao 28*k. Quầng tâm (x,y-9*k), bán kính quang*k, tắt bằng quang=0."""
    sang_ = ''
    if quang:
        ma = id_moi()
        sang_ = (f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FFDC84" stop-opacity=".74"/>'
                 '<stop offset=".46" stop-color="#FFAC43" stop-opacity=".37"/>'
                 '<stop offset="1" stop-color="#F78C31" stop-opacity="0"/></radialGradient>')
        sang_ += E(0, -9, quang, quang, f'url(#{ma})')
    ngon = P('M0 0C-6 -1 -9 -8 -5 -15C-3 -19 0 -21 -1 -28C1 -26 9 -15 7 -8Q6 -2 0 0Z', '#F58830', 1, '#CE5824')
    ngon += P('M0 0C-8 -4 -2 -12 1 -20C1 -15 5 -13 5 -8Q5 -2 0 0Z', '#FFD65C', 0)
    ngon += P('M0 0C-4 -1 -3 -7 1 -12Q6 -2 0 0Z', '#FFF6BF', 0)
    return G(sang_ + ngon, f'translate({x} {y}) scale({k})')


def khoi_huong(x, y, k=1, m='#B9B3AE'):
    """Khói hương hoặc bấc vừa tắt. Chân (x,y), cao 52*k, hai lọn nhạt dần."""
    d = 'M0 0C-9 -12 7 -16 1 -28C-4 -37 -5 -43 5 -52C-1 -43 0 -39 6 -30C14 -15 -4 -12 0 0Z'
    duoi = 'M0 -16C5 -25 -12 -29 -5 -40C-7 -30 9 -23 0 -16Z'
    return G(P(d, m, 0, them='opacity=".77"') + P(duoi, m, 0, them='opacity=".48"'), f'translate({x} {y}) scale({k})')


HAN = "'Songti TC','MingLiU','SimSun',serif"


def chu(x, y, t, c, m=INK, font=HAN, dam_=True, them=''):
    """Chữ căn giữa tại x, chân chữ y, c là cỡ. Với chữ Việt truyền font=VIET."""
    dam_chu = 'bold' if dam_ else 'normal'
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{c}" font-weight="{dam_chu}" '
            f'fill="{m}" text-anchor="middle" {them}>{_escape(t)}</text>')


def chu_doc(x, y, t, c, m=INK, cach=1.12, **k):
    """Chữ Hán dọc. y là chân chữ đầu, khoảng giữa hai chân chữ là c*cach."""
    return ''.join(chu(x, round(y+i*c*cach, 2), z, c, m, **k) for i, z in enumerate(t))


def cot_chu(cac_cot, x0, y0, dx, c, m='#3A2C28', **k):
    """Các cột từ phải sang trái, ví dụ cot_chu(['百年','好合'], 16, 0, 26, 20)."""
    return ''.join(chu_doc(x0-i*dx, y0, t, c, m, **k) for i, t in enumerate(cac_cot))
