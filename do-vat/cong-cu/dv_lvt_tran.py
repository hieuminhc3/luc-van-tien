"""Đồ vật riêng của phim Lục Vân Tiên: triều đình, trận mạc."""
from chat_lieu import *
from con_vat_lvt import chuot
from dv_lvt import TRE, LUA_TIM, CHI
from dv_tien_le_vat import BAC, VANG, nen_kim_loai, ruong_son
from dv_tran_mac import _kiem

SAM = Mau('#B4473A', '#8C2A28', '#5E1B22', '#3C1318')      # đỏ cờ trận
NGOI = Mau('#7F9C86', '#4F7466', '#335149', '#20352F')     # ngói men lục
LUA_VANG = Mau('#F3D690', '#D3A24C', '#9C6C34', '#6A4423')
BUOM = Mau('#F7EAC8', '#E4CC98', '#B8976A', '#7D6044')
NUOC = '#BFE0E0'


def thuyen_lon():
    s = ''
    # cột buồm và buồm nan, căng gió sang phải
    s += go('M-14 -226H-6L-4 0H-16Z', 'M-10 -228V2H-2V-228Z', m=GO_DO, w=2.3)
    buom = 'M-74 -206L62 -218C92 -190 98 -150 78 -108L-80 -106C-62 -140 -62 -172 -74 -206Z'
    nan = ''.join(L(f'M{-70+[0,3,2,-3][i]} {y}Q14 {y-6} {[84,92,92,86][i]} {y-6}', 2.4, BUOM.net) for i, y in enumerate((-186, -166, -146, -126)))
    s += khoi(buom, BUOM, 'M40 -220C66 -186 70 -146 50 -104H106V-220Z', nan + P('M-66 -200L-10 -205L-14 -196L-62 -191Z', BUOM.sang, 0), 2.6)
    s += day('M-78 -206L64 -219', 4.6, TRE.goc, 1.4) + day('M-82 -105L80 -107', 4.6, TRE.goc, 1.4) + ''.join(day(f'M{x} {y}L150 -8', 1.5, GAI.goc, .8) for x, y in ((84, -186), (90, -146), (78, -108)))
    s += P('M-10 -226C10 -234 20 -222 38 -230C34 -220 38 -214 34 -208C18 -204 8 -214 -10 -210Z', LUA_DO.goc, 2) + dinh(-10, -228, 3.6)
    # nhà lầu hai tầng
    def tang(x0, x1, y0, y1, n):
        t = son_mai(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', f'M{x1-16} {y0-1}H{x1+1}V{y1+1}H{x1-16}Z', '', w=2.4)
        w = (x1-x0-12)/n
        for i in range(n):
            a = x0+6+i*w
            t += P(f'M{a+3:.1f} {y0+7}H{a+w-3:.1f}V{y1-9}H{a+3:.1f}Z', '#33201E', 1.7)
            m = Mau('#F0C4C6', '#D79AA4', '#A56A7C', '#6E4354')
            for h, c in ((a+3, 1), (a+w-3, -1)):
                b = (w-6)*.42*c
                t += vai(f'M{h:.1f} {y0+7}h{b:.1f}Q{h+b*.9:.1f} {(y0+y1)/2:.1f} {h+b*.35:.1f} {y1-9}H{h:.1f}Z', '', f'M{h+b*.5:.1f} {y0+8}Q{h+b*.45:.1f} {(y0+y1)/2:.1f} {h+b*.2:.1f} {y1-10}', m, w=1.4)
            t += L(f'M{a:.1f} {y0}V{y1}', 3.6) + L(f'M{a:.1f} {y0}V{y1}', 1.4, DONG.goc)
        return t
    def mai(x0, x1, y, cao, loi=16):
        g = (x0+x1)/2
        d = f'M{x0-loi} {y-6}Q{x0-2} {y-2} {x0+14} {y-cao}H{x1-14}Q{x1+2} {y-2} {x1+loi} {y-6}Q{x1+loi-4} {y+6} {x1+4} {y+6}H{x0-4}Q{x0-loi+4} {y+6} {x0-loi} {y-6}Z'
        ng = ''.join(L(f'M{x0+14+i*(x1-x0-28)/n:.1f} {y-cao}L{x0-6+i*(x1-x0+12)/n:.1f} {y+6}', 1.3, NGOI.net) for n in (round((x1-x0)/9),) for i in range(1, n))
        m = khoi(d, NGOI, f'M{x1-40} {y-cao-2}Q{x1-30} {y-4} {x1-46} {y+8}H{x1+loi+4}V{y-cao-2}Z', ng, 2.4) + P(f'M{x0+8} {y-cao-5}H{x1-8}V{y-cao+2}H{x0+8}Z', DONG.goc, 1.8)
        return m + tua(x0-loi+3, y-1, .55) + tua(x1+loi-3, y-1, .55)
    s += tang(-104, 76, -44, 12, 4) + mai(-112, 84, -46, 20)
    s += tang(-76, 48, -98, -66, 3) + mai(-84, 56, -100, 20)
    # thân thuyền, mũi bên phải
    than = 'M-190 -34C-182 -10 -168 0 -146 6H138C164 0 184 -18 198 -44C202 -8 178 60 122 72H-116C-166 66 -192 20 -190 -34Z'
    trang_tri = P('M-196 10C-150 30 150 30 200 6V-60H-196Z', LUA_DO.goc, 0) + L('M-186 14C-140 30 140 30 192 8', 5, DONG.goc) + ''.join(G(van_may(0, 0, 1, DONG.goc, 1.6), f'translate({x} 45)') for x in range(-130, 140, 52)) + L('M-170 40H176M-150 58H156', 1.3, SON.net)
    s += khoi(than, SON, 'M-200 40C-120 62 110 60 200 20V80H-200Z', trang_tri, 2.7)
    s += E(158, 14, 11, 9.5, '#FFF6E0', 2) + E(161, 14, 5.4, 5.4, INK) + E(163, 12, 1.7, 1.7, '#FFF')
    # lan can
    s += ''.join(L(f'M{x} -8V8', 3) + L(f'M{x} -8V8', 1.2, DONG.goc) for x in range(-140, 140, 14)) + son_mai('M-150 -13H142V-7H-150Z', '', '', w=1.8)
    # đèn lồng ở mũi, đuôi
    for x, y in ((-172, -60), (180, -74)):
        s += L(f'M{x} {y+42}V{y-10}', 5) + L(f'M{x} {y+42}V{y-10}', 2, GO_DO.goc) + khoi(f'M{x-9} {y-10}H{x+9}Q{x+15} {y+4} {x+9} {y+16}H{x-9}Q{x-15} {y+4} {x-9} {y-10}Z', LUA_DO, f'M{x+4} {y-12}V{y+18}H{x+18}V{y-12}Z', '', 1.9) + L(f'M{x-8} {y-10}H{x+8}M{x-8} {y+16}H{x+8}', 2.6, DONG.goc)
    # mặt nước
    s += P('M-206 64Q-180 56 -154 64T-102 64T-50 64T2 64T54 64T106 64T158 64T206 62Q150 92 0 92T-206 64Z', '#7FAFB4', 0) + L('M-206 64Q-180 56 -154 64T-102 64T-50 64T2 64T54 64T106 64T158 64T206 62', 2.6, '#E6F3EF') + L('M-150 76H-96M-40 80H30M80 75H140', 2, '#C5DFDD')
    return s


def bang_vang():
    """Mặt bảng để trống: Remotion viết tên vào vùng x -58..58, y -74..70."""
    V = Mau('#FBE7A6', '#EFCB68', '#C2923C', '#7C5524')
    s = bong(0, 124, 84, 7)
    for h in (-1, 1):
        s += G(go('M52 60H64V112H52Z', 'M58 58H66V114H58Z', m=TRAC, w=2.2) + go('M36 112H80Q86 122 78 124H38Q30 122 36 112Z', 'M34 118H84V126H34Z', m=TRAC, w=2.2), f'scale({h} 1)')
    s += son_mai('M-78 -92H78V88H-78Z', 'M66 -94H80V90H66ZM-80 78H80V90H-80Z', 'M-74 -84H-70V60H-74Z', w=2.7)
    s += khoi('M-64 -80H64V76H-64Z', V, 'M-66 -82H66V-74H-56V78H-66Z', '', 2) + L('M-58 -74H58V70H-58Z', 1.2, V.bong)
    for a in (-1, 1):
        for b in (-1, 1): s += G(hoi_van_goc(), f'translate({a*58} {-2+b*72}) scale({-a} {-b})') + dinh(a*71, -2+b*83, 3)
    s += son_mai('M-92 -92Q-84 -104 -70 -104Q-40 -106 -26 -118Q0 -136 26 -118Q40 -106 70 -104Q84 -104 92 -92Z', 'M20 -130Q50 -104 40 -90H94V-130Z', '', w=2.6)
    s += L('M-80 -96Q-40 -98 -22 -112Q0 -126 22 -112Q40 -98 80 -96', 1.6, DONG.goc) + E(0, -108, 10, 10, DONG.goc, 2) + E(-2.5, -110.5, 3.4, 3, DONG.sang)
    return s + tua(-86, -90, .95) + tua(86, -90, .95)


def hoi_van_goc(): return L('M0 22V0H22M6 16V6H16V12H11', 1.6, '#A8702C')


def lich():
    to = 'M-66 -96H66V84Q58 98 40 92L22 98L4 92L-16 98L-38 92L-66 96Z'
    s = P('M-60 -92H74V94L60 100H-58Z', '#5B3A2A', 0, them='opacity=".22"') + P('M-63 -94H69V90L50 97H-60Z', GIAY_NGA.bong, 2.2)
    s += khoi(to, GIAY_NGA, 'M50 -98H70V100H50ZM-70 80Q0 92 70 78V104H-70Z', L('M-54 -72H54V78H-54Z', 2.2, CHI) + L('M-49 -67H49V73H-49Z', .9, CHI), 2.4)
    s += son_mai('M-74 -108H74V-90H-74Z', 'M-75 -99H75V-89H-75Z', 'M-70 -105H20V-103H-70Z', TRAC, w=2.3) + dinh(-66, -99, 3) + dinh(66, -99, 3) + day('M-50 -108L0 -128L50 -108', 2.2, GAI.goc, 1) + dinh(0, -128, 3.4)
    # 壬子: Nhâm Tý, đọc từ trên xuống
    s += chu_doc(-14, -20, '壬子', 48)
    s += L('M24 -58V-22M32 -56V-30', 1.6, '#C9AE84')
    return s + G(chuot(), 'translate(20 52) scale(.44)')


def _mat_co(d, vet, nep, w=2.5):
    return vai(d, '', nep, SAM, trong=vet, w=w)


def co_tran(dung_):
    VET = '#54281F'
    if dung_:
        s = go('M-83 -148H-75L-74 132H-84Z', 'M-79 -150V134H-72V-150Z', 'M-81 -120V-60M-81 20V100', w=2.3)
        s = bong(-78, 132, 26, 5) + s
        s += kim_loai('M-79 -186C-68 -172 -68 -164 -74 -152H-84C-90 -164 -90 -172 -79 -186Z', 'M-79 -188V-150H-66V-188Z', 'M-82 -172Q-80 -178 -79 -178V-160H-81Z', THEP, w=2.2) + tua(-79, -150, .9, LUA_DO)
        vien = 'M-74 -140C-40 -156 -6 -122 30 -138C52 -148 70 -142 84 -134L74 -122L90 -112L78 -100L92 -88L78 -78L90 -64L76 -54L86 -40L72 -32L80 -18C56 -28 36 -26 14 -14C-18 0 -44 -28 -74 -14Z'
        long_ = 'M-74 -128C-40 -144 -6 -110 30 -126C46 -132 58 -130 68 -126L62 -36C44 -38 28 -36 10 -26C-18 -12 -44 -40 -74 -26Z'
        s += vai(vien, 'M-20 -146C-8 -100 -16 -50 -26 -6H-2C6 -50 6 -96 6 -140Z', '', LUA_VANG, w=2.5)
        vet = P('M20 -132C14 -118 26 -112 22 -98C18 -86 30 -80 40 -88C46 -78 58 -80 60 -92C68 -98 64 -110 58 -114C66 -124 56 -134 46 -130Z', VET, 0, them='opacity=".72"') + E(12, -84, 4, 5, VET, them='opacity=".6"') + E(34, -68, 3, 5, VET, them='opacity=".6"')
        s += hop(long_, SAM.goc, P('M-34 -140C-22 -100 -30 -60 -38 -14H-12C-4 -50 -4 -90 -4 -136ZM40 -140C36 -100 40 -70 34 -20H54C58 -60 56 -100 58 -140Z', SAM.bong, 0) + vet + P('M-68 -126C-56 -131 -46 -130 -38 -127L-40 -121Q-54 -124 -68 -118Z', SAM.sang, 0), 1.8, id_moi())
        s += E(-30, -78, 24, 24, 'none', 3, LUA_VANG.goc) + L('M-30 -92C-20 -92 -20 -78 -30 -78C-40 -78 -40 -64 -30 -64', 3, LUA_VANG.goc)
        for y in (-134, -100, -66, -24): s += day_thung([(-85, y), (-72, y+2)], 3.6)
        return s
    s = bong(0, 40, 150, 8)
    s += go('M-150 22L140 34V42L-150 31Z', 'M-150 27L140 38V44L-150 33Z', 'M-120 26L-40 29M20 33L90 36', w=2.3)
    s += G(kim_loai('M0 -34C11 -20 11 -12 5 0H-5C-11 -12 -11 -20 0 -34Z', 'M0 -36V2H14V-36Z', '', THEP, w=2.2), 'translate(140 38) rotate(92)')
    vien = 'M-20 24C-24 4 -40 -8 -62 -6L-66 6L-78 -2L-82 12L-96 6L-96 20L-110 16L-108 30C-92 46 -60 40 -36 48C0 56 30 40 60 50C84 56 112 52 122 40C120 20 96 14 78 20C64 -4 34 -8 18 6C6 2 -10 8 -20 24Z'
    s += vai(vien, 'M-114 34C-60 32 20 44 124 34V60H-114Z', '', LUA_VANG, w=2.5)
    long_ = 'M-16 28C-22 12 -40 4 -60 6C-74 10 -88 18 -96 28C-80 38 -56 32 -34 39C0 47 30 32 60 41C82 47 104 44 112 38C106 26 90 24 76 30C60 6 36 2 20 16C8 12 -6 16 -16 28Z'
    s += hop(long_, SAM.goc, P('M-100 32C-50 26 30 38 116 34V56H-100Z', SAM.bong, 0) + P('M24 14C18 24 32 26 38 34C50 38 56 28 66 30C64 18 50 6 38 8Z', VET, 0, them='opacity=".72"') + L('M-16 28Q-10 36 -14 42M20 16Q30 24 28 38M76 30Q72 36 76 42M-58 8Q-50 20 -56 32', 1.7, SAM.net), 1.8, id_moi())
    return s


def ruong_vang():
    s = bong(0, 68, 100, 9) + ruong_son()
    for x, y in ((-92, 62), (-74, 69), (88, 64), (72, 71), (-50, 73)):
        s += E(x, y+2.4, 11, 5, VANG.bong, 1.8) + E(x, y, 11, 5, VANG.goc, 1.8) + P(f'M{x-3} {y}L{x} {y-1.7}L{x+3} {y}L{x} {y+1.7}Z', VANG.net, .9)
    for x, y in ((-98, 48), (96, 50)):
        s += nen_kim_loai(x, y, .55, BAC if x < 0 else VANG)
    return s


def _bat_ngoc(day_):
    s = khoi('M-20 36H20L24 48Q0 54 -24 48Z', MEN_NGOC, 'M6 34H26V54H2Z', w=2.2)
    s += khoi('M-62 -14C-58 20 -36 40 0 40S58 20 62 -14Z', MEN_NGOC, 'M26 -18Q28 26 -20 42H66V-18Z', P('M-52 -4Q-46 18 -32 26Q-42 12 -44 -4Z', MEN_NGOC.sang, 0) + ''.join(L(f'M{x} 36Q{x-10+x*.12} 18 {x+x*.18} 6Q{x+10+x*.24} 18 {x+4} 36', 1.5, MEN_NGOC.bong) for x in (-30, -12, 6, 24)), 2.5)
    s += E(0, -14, 62, 14, MEN_NGOC.goc, 2.5) + E(0, -13, 55, 10.6, MEN_NGOC.net if not day_ else MEN_NGOC.bong, 1.2, MEN_NGOC.net)
    if day_:
        s += E(0, -14.4, 54, 9.8, NUOC) + P('M-46 -15Q-30 -23 4 -24Q-22 -19 -36 -12Z', '#F4FCFA', 0) + L('M-10 -12Q12 -9 32 -13', 1.6, '#8FBFC4')
    return s


def bat_nuoc(day_):
    if day_: return bong(0, 48, 66, 7) + _bat_ngoc(True)
    s = P('M-12 66C-40 60 -52 74 -30 80C-50 90 20 96 40 90C70 98 126 94 122 80C142 72 110 60 88 64C66 54 20 56 -12 66Z', '#9CC9CE', 2.2, '#5E939B')
    s += P('M8 70Q40 62 84 70Q60 72 40 78Q20 76 8 70Z', '#DDF1F0', 0) + L('M60 84Q84 86 104 80', 2, '#E8F7F5')
    dong_ = 'M0 -26C36 -20 54 10 54 66C60 72 78 72 84 65C84 20 58 -8 15 1Z'
    s += P(dong_, NUOC, 2.3, '#5E939B') + P('M22 -14C60 -4 74 24 74 68L83 65C83 20 58 -6 18 1Z', '#8FC1C8', 0) + L('M12 -16C42 -10 58 16 60 60', 2.6, '#F4FCFA')
    for x, y, k in ((40, 56, 1), (104, 52, .9), (112, 66, .6), (30, 70, .7)):
        s += G(P('M0 -9C4.6 -2 6.4 1 6.4 4A6.4 6.4 0 0 1 -6.4 4C-6.4 1 -4.6 -2 0 -9Z', NUOC, 1.8, '#5E939B'), f'translate({x} {y}) scale({k})')
    return G(_bat_ngoc(False), 'translate(-26 -50) rotate(64)') + s


def vang_lua():
    ma = id_moi()
    s = f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FFD27A" stop-opacity=".75"/><stop offset="1" stop-color="#F78C31" stop-opacity="0"/></radialGradient>' + E(0, 0, 118, 112, f'url(#{ma})')
    for x, y, k, g in ((-52, 52, 2.6, -10), (52, 52, 2.5, 11), (-24, 50, 3.4, -5), (28, 50, 3.3, 6), (0, 48, 4, 0)):
        s += G(lua(0, 0, k, 0), f'translate({x} {y}) rotate({g})')
    s += nen_kim_loai(0, 14, 1.72, Mau('#FFF3C2', '#F2C14E', '#C07F2C', '#7A4A1C'))
    for x, y, k, g in ((-46, 62, 1.5, -8), (46, 62, 1.5, 9), (-14, 66, 1.3, -3), (18, 66, 1.4, 5)):
        s += G(lua(0, 0, k, 0), f'translate({x} {y}) rotate({g})')
    for x, y, k in ((-42, -22, 1), (50, -12, .75), (6, -32, .8)):
        s += G(P('M0 -11Q1.6 -1.6 11 0Q1.6 1.6 0 11Q-1.6 1.6 -11 0Q-1.6 -1.6 0 -11Z', '#FFFBE2', 0), f'translate({x} {y}) scale({k})')
    return s


def kiem_vang():
    s = _kiem()
    for a, b in zip((THEP.sang, THEP.goc, THEP.bong, THEP.net), ('#FFF0B8', '#EBBE55', '#B97C33', '#744720')):
        s = s.replace(a, b)
    return G(s, 'rotate(32)')


do('thuyen-lon', 'Thuyền lớn đi cống', (-214, -242, 428, 336), thuyen_lon(), 1.7)
do('bang-vang', 'Bảng vàng', (-104, -136, 208, 270), bang_vang(), .95)
do('lich', 'Tờ lịch Nhâm Tý', (-84, -136, 168, 242), lich(), .5)
do('co-tran', 'Cờ trận', (-178, -194, 366, 338), {'dung': co_tran(True), 'do': co_tran(False)}, .95)
do('ruong-vang', 'Rương vàng bạc', (-120, -84, 240, 168), ruong_vang(), .62)
do('bat-nuoc', 'Bát nước', (-96, -122, 236, 224), {'day': bat_nuoc(True), 'do': bat_nuoc(False)}, .26)
do('vang', 'Thỏi vàng trong lửa', (-122, -116, 244, 232), vang_lua(), .3)
do('kiem-vang', 'Gươm vàng', (-60, -132, 160, 200), kiem_vang(), 1)
