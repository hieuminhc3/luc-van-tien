"""Đồ vật riêng của phim Lục Vân Tiên, không có trong kho chung."""
import re
from chat_lieu import *

# Lấy đúng hình đã duyệt trên đĩa, không gọi lại bộ vẽ nhân vật
VAN_TIEN = Path(__file__).resolve().parents[2]/'nhan-vat'/'van-tien'/'van-tien_bt.svg'

LUA_TIM = Mau('#CDBBD6', '#A995B8', '#7E6C93', '#574965')      # màu áo Nguyệt Nga, ngả trầm
LUA_TIM_CU = Mau('#B9AAB6', '#93849A', '#6D6078', '#51465A')
GIAY_CU = Mau('#E8D3A2', '#D8BE8A', '#A98A60', '#7A5B3E')


def _chan_dung(x, y, k, bao_hoa, mo):
    """Vân Tiên đã duyệt, vẽ lại như tranh màu nước: bớt đậm, không bóng chân. (x,y) là điểm giữa gấu áo."""
    s = VAN_TIEN.read_text('utf-8')
    s = re.sub(r'<ellipse[^>]*id="bong"[^>]*/>', '', s)
    trong = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    ma = id_moi()
    loc = f'<filter id="{ma}" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="{bao_hoa}"/></filter>'
    return loc + G(G(trong, them=f'filter="url(#{ma})"'), f'translate({x-55*k:.2f} {y-192*k:.2f}) scale({k})', f'opacity="{mo}"')


def _truc_go(y, ngan=0):
    """Thanh gỗ ngang có hai núm."""
    s = ''
    for h in (-1, 1):
        s += G(kim_loai('M74 -5H82Q86 0 82 5H74Z', 'M73 1H87V6H73Z', 'M76 -3H80V-1H76Z', w=1.8), f'translate(0 {y}) scale({h} 1)')
    return s + go(f'M-75 {y-5}H75V{y+5}H-75Z', f'M-76 {y+1}H76V{y+6}H-76Z', f'M-60 {y-2}H-20M8 {y-1}H52', m=TRAC, w=2.2)


def _tranh(cu):
    lua, nen = (LUA_TIM_CU, GIAY_CU) if cu else (LUA_TIM, GIAY_NGA)
    s = L('M-46 -112L0 -134L46 -112', 4.6) + L('M-46 -112L0 -134L46 -112', 2, GAI.goc if cu else LUA_DO.goc) + dinh(0, -133, 3.4)
    # nền lụa bồi; bản cũ sờn mép, rách một góc dưới
    d = ('M-68 -110H68V-40L66 -34L68 -28V52L65 57L68 62V104L58 112H-68V70L-65 64L-68 60V-14L-66 -20L-68 -26Z' if cu else 'M-68 -110H68V112H-68Z')
    hoa_van = ''.join(van_may(x, yy, .62, lua.bong, 1.3) for yy in (-99, 98) for x in (-48, -16, 16, 48))
    toi_lua = P('M56 -112H70V114H56Z', lua.bong, 0, them='opacity=".55"')
    s += khoi(d, lua, trong=hoa_van + toi_lua, w=2.4)
    # tờ tranh
    g = 'M-56 -87H56V86H-56Z'
    trong = P('M-58 60C-30 52 10 60 58 50V90H-58Z', nen.goc, 0)
    if cu:
        # vết nước loang, nếp gấp, mép ố
        trong += P('M58 -90V-34C40 -30 34 -48 20 -52C6 -56 4 -76 14 -90Z', '#C6A66E', 0, them='opacity=".5"') + L('M58 -34C40 -30 34 -48 20 -52C6 -56 4 -76 14 -90', 1.3, '#A07F4C', 'opacity=".7"')
        trong += P('M-58 88V44C-46 40 -38 52 -30 58C-18 64 -20 80 -24 90Z', '#C6A66E', 0, them='opacity=".55"') + L('M-58 44C-46 40 -38 52 -30 58C-18 64 -20 80 -24 90', 1.3, '#A07F4C', 'opacity=".7"')
    trong += _chan_dung(4, 76, .63, .42 if cu else .72, .8 if cu else .96)
    if cu:
        trong += L('M-58 -30Q0 -27 58 -31M-58 31Q0 34 58 30', 1.5, '#8E6E46', 'opacity=".75"') + L('M-58 -28.4Q0 -25.4 58 -29.4M-58 32.6Q0 35.6 58 31.6', 1.1, '#F5E6C0', 'opacity=".8"')
    s += P(g, nen.sang, 0) + cat_vien(g, trong) + L(g, 1.6, lua.net)
    if cu:
        s += P('M56 86L38 86L43 80L47 81L50 73L56 70Z', lua.goc, 1.3, lua.net)
    return s + _truc_go(-110) + _truc_go(112) + G(tua(-79, 0, .8, LUA_TIM_CU if cu else LUA_DO), 'translate(0 114)')


def _cuon():
    """Cuộn lại, buộc dải lụa, có quai đeo vai."""
    s = L('M-84 -8C-62 -66 52 -72 86 -8', 7.6) + L('M-84 -8C-62 -66 52 -72 86 -8', 4, LUA_TIM.bong)
    for h in (-1, 1):
        s += G(go('M88 -9H104Q109 0 104 9H88Z', 'M86 2H110V11H86Z', m=TRAC, w=2.2) + dinh(107, 0, 3.6), f'scale({h} 1)')
    than = 'M-90 -19H90C98 -12 98 12 90 19H-90C-98 12 -98 -12 -90 -19Z'
    hv = ''.join(van_may(x, -5, .7, LUA_TIM.bong, 1.4) for x in (-66, 0, 66))
    s += khoi(than, LUA_TIM, 'M-100 6H100V22H-100Z', hv + L('M-94 -12H92', 2, LUA_TIM.sang), 2.5)
    s += P('M90 -19C98 -12 98 12 90 19C84 12 84 -12 90 -19Z', GIAY_NGA.sang, 1.8) + L('M90 -11C94 -6 94 6 90 10C87 5 87 -4 90 -5', 1.1, GIAY_NGA.net)
    for x in (-34, 34):
        s += vai(f'M{x-6} -20Q{x-2} 0 {x-6} 20H{x+6}Q{x+10} 0 {x+6} -20Z', f'M{x-8} 6H{x+12}V22H{x-8}Z', w=1.9)
    s += day('M34 0Q24 -13 17 -5Q18 5 34 0Q46 -13 52 -4Q48 6 34 0M34 0L27 17M34 0L43 16', 4, LUA_DO.goc, 1.4) + E(34, 0, 4.6, 4.4, LUA_DO.bong, 1.6)
    return G(s, 'rotate(-32)')


do('buc-tuong', 'Bức chân dung Vân Tiên', (-110, -142, 220, 296), {'moi': _tranh(False), 'cu': _tranh(True), 'cuon': _cuon()}, .36)

# ========== vật theo suốt chuyện ==========
TRE = Mau('#EBD08A', '#CFAE5E', '#97763C', '#5E4526')
VAI_CHAM = Mau('#98806A', '#75604F', '#503F38', '#32292A')      # nâu chàm
LA_XANH = Mau('#A9C07A', '#73924F', '#4C6A3E', '#2F4430')
SANH = Mau('#B98A62', '#8A5E42', '#5C3D30', '#3C2822')          # sành nâu
CHI = '#B23A2C'


def _la_cay(x, y, g, k=1, m=LA_XANH):
    la = khoi('M0 0C-12 -9 -9 -22 0 -36C9 -22 12 -9 0 0Z', m, 'M0 0Q4 -18 0 -36H14V1Z', L('M0 -1V-29M0 -10L-5 -16M0 -10L5 -16M0 -18L-4 -24M0 -18L4 -24', .9, m.net), 1.8)
    return G(la, f'translate({x} {y}) rotate({g}) scale({k})')


def canh_cay():
    """Cành tươi vừa bẻ: đầu gãy trắng xơ ở dưới, ngọn còn lá."""
    s = L('M8 -52Q26 -66 34 -84M-4 -14Q-20 -26 -28 -30', 8.6) + L('M8 -52Q26 -66 34 -84M-4 -14Q-20 -26 -28 -30', 4.4, GO_DO.goc)
    s += _la_cay(34, -82, 24, .95) + _la_cay(30, -74, 78, .8) + _la_cay(24, -68, -34, .75) + _la_cay(-27, -29, -58, .8) + _la_cay(-22, -26, -6, .7)
    than = 'M-12 122L-10 60C-11 20 -8 -10 -4 -50L-3 -96Q1 -101 5 -96L8 -50C8 -10 6 20 6 60L7 114L3 126L-1 116L-6 128Z'
    s += go(than, 'M1 -100L2 60L0 130H12V-100Z', 'M-6 100Q-5 60 -5 30M-3 10Q0 -20 0 -60M-7 74q3 -5 1 -10', w=2.4)
    s += P('M-12 122L-11 104L-7 110L-3 102L1 109L7 103L7 114L3 126L-1 116L-6 128Z', '#F2E2BC', 1.6) + L('M-8 114V122M-3 109V116M3 112V120', 1, '#B79561')
    s += E(-2, 36, 3.2, 4.4, GO_DO.bong, 1.1, GO_DO.net) + _la_cay(1, -94, -4, 1) + _la_cay(5, -88, 42, .8) + _la_cay(-3, -88, -46, .8)
    return G(s, 'rotate(24)')


def gay():
    """Gậy tre: đốt đều, đầu cầm bóng, đầu chống mòn."""
    s = khoi('M-6 -128Q0 -133 6 -128L5 124Q0 130 -5 124Z', TRE, 'M1 -134H8V130H1Z', L('M-3 -120V-70M-3 -50V-4M-3 14V60', 1.5, TRE.sang), 2.4)
    s += P('M-5.2 106H5.2L5 124Q0 130 -5 124Z', TRE.net, 0) + L('M-6 -128Q0 -133 6 -128L5 124Q0 130 -5 124Z', 2.4)
    for y in (-92, -56, -18, 22, 62, 100):
        s += P(f'M-7.4 {y-2.6}H7.4V{y+2.6}H-7.4Z', TRE.bong, 1.6) + L(f'M-5.4 {y-.8}H1', 1.2, TRE.sang)
    s += day_thung([(-6, -112), (6, -110)], 4.4) + day_thung([(-6, -107), (6, -105)], 4.4)
    return G(s, 'rotate(14)')


def gay_ba_lao():
    """Gậy gỗ nâu, đầu cong xoắn, thân sần."""
    s = L('M4 118C-4 70 8 40 0 -6C-8 -44 -8 -78 14 -92C36 -104 48 -82 34 -72C26 -67 18 -74 24 -80', 15) + L('M4 118C-4 70 8 40 0 -6C-8 -44 -8 -78 14 -92C36 -104 48 -82 34 -72C26 -67 18 -74 24 -80', 10, TRAC.goc)
    s += L('M8 116C1 70 12 40 4 -6C-4 -44 -4 -74 16 -88', 3.4, TRAC.bong) + L('M0 106C-6 70 4 40 -4 -6C-10 -40 -11 -74 8 -90', 1.7, TRAC.sang)
    for x, y in ((3, 62), (1, 14), (-6, -44)):
        s += E(x, y, 3.4, 4.6, TRAC.bong, 1.3, TRAC.net) + E(x, y, 1.2, 1.8, TRAC.net)
    s += day_thung([(-8, -30), (4, -28)], 4.2) + day('M4 -28Q14 -20 10 -8', 2, GAI.goc, .9) + _hat_go(10, -4)
    return s


def _hat_go(x, y): return E(x, y, 4, 4, SON.goc, 1.5) + E(x-1.2, y-1.3, 1.2, 1, SON.sang)


def _bua(ngay_ngan, bien=0):
    """Một lá bùa đứng, cao 150. Nét phù giả, không phải chữ thật."""
    if ngay_ngan:
        s = P('M-20 -72H20V72H-20Z', '#F4E8CB', 2.2) + P('M9 -71H19V71H9Z', '#DCC79C', 0, them='opacity=".6"') + L('M-15 -66H15V66H-15Z', 1.3, CHI)
        s += L('M-8 -54H8M0 -58V-40M-9 -46H9M-7 -38Q0 -32 7 -38', 2.4, CHI) + E(0, -20, 8, 8, 'none', 2.4, CHI) + E(0, -20, 2.2, 2.2, CHI)
        s += L('M0 -8V10M-9 0H9M-9 0V12H9V0M-7 20H7M-7 27H7M-7 34H7M0 20V44M-8 50Q0 42 8 50M-4 58H4', 2.4, CHI)
        return s
    r = ('M-22 -70L-14 -74L-4 -70L6 -75L14 -70L22 -73L20 -40L23 -20L20 10L23 40L20 72L10 68L2 75L-8 69L-16 74L-22 69L-19 40L-23 14L-20 -20L-23 -44Z',
         'M-20 -74L-8 -70L2 -74L12 -69L22 -74L23 -50L19 -26L22 0L20 30L23 56L19 71L8 74L-2 69L-12 74L-21 70L-23 46L-19 20L-22 -10L-19 -40Z')[bien % 2]
    s = P(r, '#F1C63F', 2.2) + cat_vien(r, P('M8 -80H26V80H8Z', '#CF9A2A', 0, them='opacity=".55"'))
    d = ('M-12 -58Q8 -66 10 -52Q-14 -48 -8 -38Q14 -44 12 -30Q-12 -26 -10 -14L12 -18M-2 -12Q6 4 -10 10Q14 6 10 22Q-14 20 -8 36Q6 44 12 34M-10 48Q0 60 12 46',
         'M-10 -60L12 -54L-12 -44L12 -36L-8 -28M4 -28Q-14 -8 8 -6Q16 6 -6 8Q-16 22 6 22L12 14M-12 34Q10 28 8 42Q-10 44 -6 58L10 54')[bien % 2]
    s += L(d, 3.6, '#C22A1E') + E(9, 62, 2.6, 2.2, '#C22A1E') + E(-13, -66, 1.8, 1.6, '#C22A1E')
    return s


def bua():
    s = G(_bua(True), 'translate(20 4) rotate(9)') + G(_bua(True), 'translate(-18 0) rotate(-7)')
    ch = '#6FBFC2'
    s += day('M-42 -6Q0 8 44 2', 3, ch, 1.1) + day('M0 2Q-14 -12 -18 -2Q-14 8 0 2Q14 -10 18 0Q14 10 0 2M0 2L-8 24M0 2L9 26', 2.6, ch, 1.1) + E(0, 2, 3.6, 3.4, ch, 1.4)
    return s


def bua_phap():
    return G(_bua(False, 0), 'translate(-36 6) rotate(-22)') + G(_bua(False, 1), 'translate(38 8) rotate(25)') + G(_bua(False, 0), 'translate(2 -4) rotate(3)')


def vien_thuoc(con):
    giay_ = 'M-74 6L-58 -34L-12 -44L40 -40L76 -18L70 24L26 44L-34 42Z'
    s = bong(0, 40, 72, 7) + khoi(giay_, GIAY_NGA, 'M-80 20Q0 52 78 10L70 60H-60Z', L('M-58 -34L-20 -4L-34 42M40 -40L22 -8L26 44M-20 -4H22M-74 6L-20 -4M76 -18L22 -8', 1.2, GIAY_NGA.bong), 2.2)
    for i, (x, y) in enumerate(((-26, 2), (24, 0), (0, 22))):
        if i < con:
            s += E(x+2, y+11, 16, 5, '#8E7450', them='opacity=".5"') + khoi(f'M{x-16} {y-2}A16 16 0 1 1 {x+16} {y-2}A16 16 0 1 1 {x-16} {y-2}Z', SANH, f'M{x+4} {y-20}Q{x+10} {y+6} {x-14} {y+8}L{x} {y+20}H{x+20}V{y-20}Z', P(f'M{x-10} {y-6}Q{x-8} {y-13} {x} {y-14}Q{x-6} {y-9} {x-8} {y-4}Z', SANH.sang, 0), 2.2)
        else:
            s += E(x, y+4, 13, 7, GIAY_NGA.bong, 1.2, GIAY_NGA.net) + E(x+1, y+5.4, 10, 4.6, GIAY_NGA.goc)
    return s


def goi_khan_lvt(day_):
    V = VAI_CHAM
    quai = 'M-44 -24C-46 -78 46 -80 48 -22' if day_ else 'M-50 14C-66 -34 40 -52 52 8'
    s = day(quai, 11, V.goc, 2.2) + L(quai, 2, V.sang)
    if day_:
        d = 'M0 -30C-42 -30 -76 -4 -76 26C-76 52 -44 58 0 58S76 52 76 26C76 -4 42 -30 0 -30Z'
        s += bong(0, 58, 78, 7) + vai(d, 'M14 -34C50 -14 40 36 -40 46L-76 40V64H80V-34Z', 'M-10 -26Q-40 -8 -46 24M10 -26Q36 -8 42 22M-2 -24Q-10 0 -8 20M-60 38Q-30 50 0 48', V, 'M-52 -6Q-42 -18 -24 -22Q-42 -10 -48 2Z', w=2.4)
        s += R(16, 14, 24, 22, 2, '#8FA9A6', 1.6) + L('M19 17H37V33H19Z', 1.1, '#46605E', 'stroke-dasharray="3 2.4"')
        for h in (-1, 1):
            s += G(vai('M4 -30C16 -54 52 -58 46 -40Q34 -26 4 -26Z', 'M10 -28Q36 -34 48 -44V-22H8Z', 'M10 -32Q26 -44 40 -46', V, w=2.2), f'scale({h} 1)')
        s += vai('M-13 -38Q0 -46 13 -38Q16 -26 10 -20Q0 -16 -10 -20Q-16 -26 -13 -38Z', 'M4 -46Q8 -30 0 -16H20V-46Z', 'M-6 -36Q-4 -28 -6 -22M4 -38Q6 -30 4 -21', V, w=2.2)
    else:
        d = 'M-80 40C-84 20 -56 8 -30 16C-12 6 22 4 40 14C64 8 88 26 80 42C74 56 40 58 0 56C-42 60 -76 56 -80 40Z'
        s += bong(0, 56, 86, 7) + vai(d, 'M-84 44C-40 54 50 50 84 34V62H-84Z', 'M-62 44Q-50 32 -30 34M20 48Q44 42 60 32M-6 52Q0 44 12 42', V, w=2.4)
        s += P('M-30 18C-12 8 22 6 38 16C26 30 -14 34 -30 18Z', V.net, 2) + P('M-22 19C-6 14 18 13 30 18C16 26 -8 27 -22 19Z', '#1E1917', 0)
        s += vai('M34 14Q58 -6 70 4Q64 16 42 20Z', 'M44 18L70 6V24H40Z', 'M42 14L60 6', V, w=2) + vai('M-26 16Q-52 0 -62 10Q-54 20 -34 22Z', 'M-36 20L-60 12V26H-34Z', 'M-34 16L-52 10', V, w=2)
        s += R(-62, 34, 20, 17, 2, '#8FA9A6', 1.6) + L('M-59 37H-45V48H-59Z', 1.1, '#46605E', 'stroke-dasharray="3 2.4"')
    return s


def tram():
    """Giống cây trên tóc Nguyệt Nga: thân vàng một chân, đầu hoa hồng, hai hạt ngọc."""
    than = kim_loai('M-5 -58H5L4 78Q2 104 0 112Q-2 104 -4 78Z', 'M1 -60V114H8V-60Z', 'M-3.4 -50H-1.6L-1.6 70H-2.6Z', w=2.2)
    than += kim_loai('M-8 -46H8V-39H-8ZM-7 -32H7V-27H-7Z', 'M1 -47H9V-26H1Z', 'M-6 -44H-2V-41H-6Z', w=1.5)
    tua_ = L('M-14 -62Q-26 -50 -26 -40V-2', 3.6) + L('M-14 -62Q-26 -50 -26 -40V-2', 1.5, DONG.goc)
    for y in (-28, -8):
        tua_ += E(-26, y, 7, 7.4, '#A9D6BE', 2) + E(-28, y-2.6, 2, 1.7, '#F2FBF1')
    s = than + tua_
    for i in range(5):
        c = 'M0 -4C-16 -8 -20 -28 -8 -34C-3 -36 3 -36 8 -34C20 -28 16 -8 0 -4Z'
        s += G(hop(c, '#F2B8C4', P('M3 -38C10 -20 6 -8 0 -2H24V-38Z', '#D98E9F', 0) + P('M-9 -28Q-8 -32 -2 -32Q-7 -27 -8 -22Z', '#FCE3E7', 0), 2.3, id_moi()), f'translate(0 -76) rotate({i*72})')
    s += ''.join(G(L('M0 -9V-16', 1.2, DONG.net) + E(0, -17, 1.6, 1.6, DONG.sang, .7, DONG.net), f'translate(0 -76) rotate({36+i*72})') for i in range(5))
    s += E(0, -76, 9, 9, DONG.goc, 2) + E(-2.6, -79, 3, 2.4, DONG.sang)
    return G(s, 'rotate(32)')


def xe(mo):
    """Xe hai bánh có mui cong, càng đẩy chìa ra bên trái (phía sau), rèm mặt bên. Quay sang phải."""
    HT = Mau('#F0C4C6', '#D79AA4', '#A56A7C', '#6E4354')
    s = bong(10, 118, 168, 9)
    def banh(x, y, r, xa=False):
        m = Mau(GO_DO.goc, GO_DO.bong, GO_DO.net, GO_DO.net) if xa else GO_DO
        b = E(x, y, r, r, m.bong, 2.6) + E(x, y, r-3, r-3, m.goc) + E(x, y, r-9, r-9, 'none', 1.8) + (E(x, y, r-10, r-10, '#2B201C') if xa else '')
        b += ''.join(G(L(f'M0 0V{-(r-9)}', 7) + L(f'M0 0V{-(r-9)}', 3.4, m.goc), f'translate({x} {y}) rotate({i*45+10})') for i in range(8))
        return b + E(x, y, 11, 11, m.bong, 2.2) + dinh(x, y, 5.5)
    s += banh(34, 66, 50, True)
    # càng đẩy phía sau và càng trước
    for y in (34, 44):
        s += go(f'M-176 {y-16}Q-182 {y-14} -178 {y-10}L-90 {y+4}H150Q156 {y} 150 {y-5}H-88Z', f'M-180 {y-9}L-90 {y}H156V{y+6}H-180Z', w=2.2)
    s += go('M-176 14V40H-168V14Z', 'M-171 12V42H-166V12Z', w=2)
    # thùng xe
    thung = 'M-84 -70H100V34H-84Z'
    s += son_mai(thung, 'M64 -72H102V36H64ZM-86 22H102V38H-86Z', 'M-80 -66H-74V18H-80Z', trong='', w=2.6)
    cua = 'M-58 -66H66V22H-58Z'
    s += P(cua, '#2A1B1C', 2)
    def rem(x0, x1, thu=0):
        n = 6 if not thu else 3; w = (x1-x0)/n
        d = f'M{x0} -66H{x1}V20' + ''.join(f'q{-w/2:.1f} 6 {-w:.1f} 0' for _ in range(n)) + 'Z'
        nep = ''.join(f'M{x0+w*(i+.5):.1f} -62Q{x0+w*(i+.5)+3:.1f} -20 {x0+w*(i+.5):.1f} 20' for i in range(n))
        b = ''.join(f'M{x0+w*(i+.62):.1f} -66H{x0+w*(i+1):.1f}V26H{x0+w*(i+.62):.1f}Z' for i in range(n))
        v = L(f'M{x0} 12H{x1}', 3.4, '#F6E3C0') + ''.join(hoa_mai(x0+w*(i+.5), -10-(i % 2)*26, 5, '#F8DDD8', HT.net) for i in range(n))
        return vai(d, b, nep, HT, trong=v, w=2.2)
    if mo:
        s += P('M-58 -8H66V22H-58Z', '#5A3A34', 0) + P('M-50 4Q4 -8 58 4V22H-50Z', LUA_DO.goc, 1.8)
        s += rem(-58, -30, 1) + rem(40, 66, 1)
        for x in (-44, 53): s += day(f'M{x-15} -14Q{x} -6 {x+14} -14', 4.4, DONG.goc, 1.4)
    else: s += rem(-58, 66)
    s += L(cua, 2.4)
    for x in (-84, 78):
        s += go(f'M{x} -72H{x+18}V34H{x}Z', f'M{x+11} -73H{x+19}V35H{x+11}Z', f'M{x+5} -60V-10M{x+7} 0V28', m=TRAC, w=2.2)
        s += L(f'M{x+3} -64H{x+15}M{x+3} 26H{x+15}', 1.6, DONG.goc)
    s += son_mai('M-92 28H108V42H-92Z', 'M-93 36H109V44H-93Z', 'M-88 30H10V32H-88Z', w=2.4) + ''.join(dinh(x, 35, 2.8) for x in range(-80, 105, 23))
    # mui cong
    mui = 'M-108 -66C-96 -78 -84 -112 8 -116C100 -112 112 -78 124 -66Q8 -78 -108 -66Z'
    s += khoi(mui, CHAM, 'M50 -120C70 -96 60 -74 40 -70H130V-120Z', L('M8 -116V-74M-34 -110Q-46 -92 -50 -72M50 -110Q62 -92 66 -72M-68 -96Q-84 -84 -88 -70M84 -96Q100 -84 104 -70', 1.6, CHAM.net) + L('M-74 -96Q-40 -110 0 -111', 2.2, CHAM.sang), 2.6)
    s += P('M-110 -66Q8 -80 126 -66V-57Q8 -70 -110 -57Z', DONG.goc, 2) + L('M-104 -64Q8 -77 120 -64', 1.4, DONG.sang)
    s += kim_loai('M-4 -116Q8 -136 20 -116Z', 'M9 -136V-114H24V-136Z', 'M2 -118Q6 -126 9 -127L7 -118Z', w=2)
    s += tua(-104, -58, .8) + tua(120, -58, .8)
    return s + banh(6, 68, 50)


do('canh-cay', 'Cành cây làm gậy', (-104, -140, 208, 280), canh_cay(), .62)
do('gay', 'Gậy người mù', (-50, -136, 100, 272), gay(), .72)
do('gay-ba-lao', 'Gậy bà lão', (-50, -112, 110, 242), gay_ba_lao(), .74)
do('bua', 'Hai đạo bùa của thầy', (-66, -88, 132, 176), bua(), .22)
do('bua-phap', 'Ba lá bùa thầy pháp', (-96, -92, 194, 184), bua_phap(), .24)
do('vien-thuoc', 'Ba viên thuốc', (-86, -56, 172, 112), {'ba': vien_thuoc(3), 'mot': vien_thuoc(1)}, .22)
do('goi-khan', 'Tay nải', (-96, -84, 192, 158), {'day': goi_khan_lvt(True), 'rong': goi_khan_lvt(False)}, .42)
do('tram', 'Cây trâm', (-90, -126, 180, 240), tram(), .24)
do('xe', 'Cỗ xe có rèm', (-190, -142, 380, 276), {'dong': xe(False), 'mo': xe(True)}, 1.55)
