"""Đồ vật riêng của phim Lục Vân Tiên: món bổ sung sau khi đọc lại storyboard."""
from math import pi

from chat_lieu import *
from dv_lvt import TRE, SANH, LA_XANH, VAI_CHAM
from dv_lvt_nha import VAI_GAI, RAU, _bat, chen_com
from dv_lvt_tran import LUA_VANG

DA = Mau('#D0935C', '#B47D50', '#875B41', '#4A2E22')        # lấy từ đá trước hang trong nền cua-hang_chieu
HONG_DIEU = Mau('#EE8A6A', '#CE4B38', '#94302F', '#641F26')
BE = '#E8DDC6'


def _don_ganh(x0, x1, y, vong=9):
    g = (x0+x1)/2
    return khoi(f'M{x0} {y-3}Q{g} {y-vong-4} {x1} {y-3}Q{x1+4} {y} {x1} {y+4}Q{g} {y-vong+5} {x0} {y+4}Q{x0-4} {y} {x0} {y-3}Z', TRE,
                f'M{x0-3} {y+1}Q{g} {y-vong+1} {x1+3} {y+1}V{y+7}H{x0-3}Z',
                ''.join(L(f'M{x0+(x1-x0)*t:.0f} {y-14}V{y+5}', 1.6, TRE.net) for t in (.08, .22, .38, .55, .7, .84, .94)), 2.3)


def quang_ganh():
    s = bong(-88, 104, 52, 7) + bong(88, 104, 52, 7)
    def thung(x, do_):
        d = day(f'M{x-42} 44L{x} -56L{x+42} 44M{x-14} 48L{x} -56L{x+14} 48', 2.4, GAI.goc, 1)
        ro = f'M{x-46} 42H{x+46}L{x+34} 96Q{x} 106 {x-34} 96Z'
        dan = ''.join(L(f'M{x-50} {y}Q{x} {y+9} {x+50} {y}', 1.6, NGO_DONG.net) for y in range(50, 100, 9)) + ''.join(L(f'M{x+i*9} 40L{x+i*7} 104', 1.6, NGO_DONG.net) for i in range(-5, 6))
        return do_ + khoi(ro, NGO_DONG, f'M{x+14} 40L{x+6} 106H{x+50}V40Z', dan, 2.4) + P(f'M{x-49} 36H{x+49}V46H{x-49}Z', TRE.goc, 2.2) + L(f'M{x-44} 39H{x+30}', 1.5, TRE.sang) + d
    chan = vai('M-128 40C-134 14 -118 -4 -92 -4C-62 -6 -46 12 -48 40Z', 'M-76 -8C-60 14 -60 30 -70 44H-44V-8Z', 'M-120 22Q-96 10 -56 20M-118 32Q-90 22 -52 32', Mau('#9DB0B4', '#6F868E', '#4B5F69', '#303F48'), w=2.3)
    chan += vai('M-116 0C-110 -20 -84 -24 -70 -14C-62 -8 -66 4 -74 6Q-96 -2 -116 0Z', 'M-84 -22L-70 8H-60V-20Z', 'M-106 -6Q-92 -14 -78 -12', HONG_DIEU, w=2.2)
    noi = khoi('M54 12C48 34 54 44 62 46H108C116 40 120 32 114 12Z', SANH, 'M94 10C102 30 96 40 88 48H122V10Z', P('M60 16Q58 28 64 36L68 34Q64 26 66 16Z', SANH.sang, 0), 2.3) + P('M50 6H118V14H50Z', SANH.goc, 2.2) + khoi('M56 6Q84 -14 112 6Z', SANH, 'M92 -8Q102 2 98 8H116Z', '', 2.2) + E(84, -7, 5, 4, SANH.bong, 1.8)
    noi += khoi('M112 40C108 22 124 10 134 22C138 30 132 38 130 42Z', Mau('#F0C98B', '#D3A052', '#9A6E34', '#66451F'), '', '', 2)
    s += thung(-88, chan) + thung(88, noi) + _don_ganh(-116, 116, -58, 12)
    return s


def le_luu():
    LE = Mau('#F6E59A', '#DDBF56', '#A98C38', '#6C5722')
    s = bong(0, 48, 84, 8)
    le = khoi('M-46 -46C-34 -48 -28 -36 -26 -20C-22 -4 -6 6 -8 26C-10 46 -30 50 -46 50C-64 50 -82 44 -84 24C-84 4 -68 -4 -64 -20C-62 -36 -58 -46 -46 -46Z', LE, 'M-34 -50C-34 -20 -16 0 -32 30Q-44 48 -66 48L-60 56H0V-50Z', P('M-70 22C-70 8 -60 0 -56 -10Q-60 8 -62 24Z', LE.sang, 0) + ''.join(E(x, y, 1.2, 1, LE.net) for x, y in ((-46, 6), (-36, 18), (-54, 32), (-28, 30), (-44, -14), (-40, 38), (-66, 34))), 2.5)
    le += L('M-46 -44Q-46 -58 -38 -66', 5) + L('M-46 -44Q-46 -58 -38 -66', 2.4, GO_DO.goc) + G(P('M0 0C8 -14 26 -16 36 -8C26 4 12 6 0 0Z', LA_XANH.goc, 2) + L('M2 -1Q18 -8 32 -7', 1.2, LA_XANH.net), 'translate(-44 -56) rotate(8)')
    LUU = Mau('#EE9A72', '#C9503C', '#8E2F30', '#5E1F25')
    luu = P('M30 -36L24 -54L35 -48L42 -58L49 -48L60 -54L54 -36Z', LUU.goc, 2.3)
    nut = 'M34 -30C24 -12 26 16 44 34C60 22 62 -6 52 -30Q44 -22 34 -30Z'
    luu += khoi('M42 -38C70 -38 88 -20 88 6C88 34 68 50 42 50C16 50 -4 34 -4 6C-4 -20 14 -38 42 -38Z', LUU, 'M62 -40C82 -10 76 34 28 46L40 56H92V-40Z', P('M6 4Q6 -16 22 -26Q14 -10 13 6Z', LUU.sang, 0), 2.5)
    hat = ''.join(P(f'M{x} {y-6}Q{x+5.6} {y-3} {x+4.4} {y+3}Q{x} {y+7} {x-4.4} {y+3}Q{x-5.6} {y-3} {x} {y-6}Z', '#D62F3C', 1.1, '#7A1424') + E(x-1.4, y-1.6, 1.2, 1.5, '#F8A6A0') for x, y in ((39, -18), (48, -17), (35, -7), (44, -6), (53, -6), (36, 5), (45, 6), (53, 5), (40, 16), (49, 16), (44, 26)))
    luu += hop(nut, '#F7E3B4', hat, 2.1, id_moi())
    return s + le + luu


def mam_chao():
    s = bong(0, 48, 124, 9)
    s += go('M-122 14V26Q-110 46 0 46T122 26V14Z', 'M-122 30Q0 50 122 28V50H-122Z', m=GO_DO, w=2.5)
    s += E(0, 14, 122, 28, GO_DO.goc, 2.5) + E(0, 15, 112, 23, GO_DO.bong, 1.3, GO_DO.net) + L('M-88 10Q-40 -2 10 -1M20 34Q60 32 90 22', 1.4, GO_DO.goc)
    def bat(x, y):
        b = _bat(Mau('#E3DCCB', '#C9BFA9', '#988C7A', '#655A4C')) + E(0, -7, 47, 8.6, '#FBF6E6') + E(-12, -8, 10, 2, '#FFFFFF') + ''.join(G(E(0, 0, 2.6, 1.5, '#FFF', .8, '#D3C7A6'), f'translate({a} {c}) rotate({g})') for a, c, g in ((-26, -5, 20), (6, -10, -30), (18, -4, 10), (-4, -3, 50), (30, -8, -10)))
        b += L('M8 -9l5 2M-18 -11l4 -1M22 -10l4 1', 2, RAU) + khoi_huong(-6, -16, .7, '#FFF8EA')
        return G(b, f'translate({x} {y}) scale(.72)')
    s += bat(-58, -8) + bat(60, -8)
    # đĩa rau luộc ở giữa, phía trước
    s += E(0, 24, 42, 12, '#C9BFA9', 2.3) + E(0, 23, 34, 8.5, '#E3DCCB', 1, '#988C7A')
    for x, y, g in ((-20, 20, -60), (-8, 14, -20), (6, 13, 12), (20, 19, 52), (-12, 22, -80), (10, 22, 74), (0, 19, 0)):
        s += G(L('M0 6V-6', 3.6, '#CFE0A8') + P('M0 -4C-9 -6 -9 -17 0 -21C9 -17 9 -6 0 -4Z', RAU if g % 8 else '#8AB05E', 1.6, '#3C5A2E') + L('M0 -5V-17', 1, '#3C5A2E'), f'translate({x} {y}) rotate({g}) scale(.86)')
    return s + G(go('M-2.6 -40H2.6L2 40H-2Z', 'M0 -41H4V41H0Z', m=TRAC, w=1.8), 'translate(98 6) rotate(76) scale(.8)') + G(go('M-2.6 -40H2.6L2 40H-2Z', 'M0 -41H4V41H0Z', m=TRAC, w=1.8), 'translate(100 14) rotate(78) scale(.8)')


def giuong():
    MAN = Mau('#F8F3E2', '#DCD8C4', '#AFAE9E', '#77776C')
    CHAN = Mau('#D9A3A8', '#B8707C', '#85495A', '#57303F')
    s = bong(0, 116, 168, 10)
    s += P('M-138 -92H138V44H-138Z', '#8E8B7C', 0) + ''.join(L(f'M{x} -90V40', 1.5, '#74715F') for x in range(-118, 130, 24))
    s += go('M-140 -8H140V44H-140Z', 'M-140 24H140V46H-140Z', 'M-120 4H-40M-10 10H90', m=TRAC, w=2.2) + ''.join(P(f'M{x} 0H{x+44}V30H{x}Z', GO_DO.goc, 1.6) + hoa_mai(x+22, 15, 8, GO_DO.sang, GO_DO.net) for x in (-118, -50, 6, 74))
    # đệm, gối, chăn
    s += vai('M-140 34Q0 26 140 34V66H-140Z', 'M-142 52H142V68H-142Z', '', VAI_GAI, w=2.3)
    s += vai('M-126 38C-130 16 -112 12 -92 14C-70 12 -62 22 -66 40Q-96 46 -126 38Z', 'M-84 12Q-70 28 -88 44H-60V12Z', 'M-116 22Q-108 30 -116 36', LAM, w=2.2) + L('M-122 34Q-96 40 -70 35', 1.4, LAM.sang)
    s += vai('M-40 38C-20 22 60 24 140 30V70H-44Q-30 54 -40 38Z', 'M-44 58Q40 50 142 60V72H-46Z', 'M-14 34Q0 48 -6 66M40 30Q56 46 48 66M96 30Q108 46 100 66', CHAN, trong=''.join(hoa_mai(x, y, 5.5, '#F6D9D2', CHAN.net) for x, y in ((10, 46), (30, 58), (74, 44), (90, 58), (124, 46))), w=2.3) + vai('M-42 38C-20 24 0 26 14 28Q4 44 10 70H-46Q-32 54 -42 38Z', '', 'M-30 40Q-20 54 -28 68', VAI_GAI, w=2.1)
    s += son_mai('M-152 64H152V84H-152Z', 'M-153 76H153V86H-153Z', 'M-146 67H40V69H-146Z', TRAC, trong=''.join(G(van_may(0, 0, .8, DONG.goc, 1.5), f'translate({x} 74)') for x in range(-120, 140, 48)), w=2.5)
    for h in (-1, 1):
        s += G(go('M136 80H154L150 112H138Z', 'M146 78H156V114H146Z', m=TRAC, w=2.3), f'scale({h} 1)')
        s += G(go('M138 -108H150V66H138Z', 'M144 -110H152V68H144Z', 'M141 -90V-10M141 10V50', m=TRAC, w=2.3), f'scale({h} 1)')
    # màn vén hai bên
    for h in (-1, 1):
        m = vai('M60 -100H142V62H112C104 40 126 20 124 -2C104 -20 70 -50 60 -100Z', 'M112 -102C118 -60 134 -30 134 0V64H146V-102Z', 'M82 -98C90 -60 112 -28 128 -6M104 -98C110 -60 124 -30 132 -6M126 8Q116 34 122 60M134 8V60', MAN, w=2.2)
        m += day('M116 0Q130 8 144 0', 5, LUA_DO.goc, 1.5) + tua(134, 2, .8)
        s += G(m, f'scale({h} 1)')
    s += vai('M-146 -112H146V-86' + ''.join(f'q-9.1 12 -18.25 0' for _ in range(16)) + 'Z', '', ''.join(f'M{x} -100V-86' for x in range(-128, 140, 18)), LUA_DO, w=2.3) + L('M-142 -92H142', 2, DONG.goc)
    return s + go('M-156 -120H156V-108H-156Z', 'M-157 -113H157V-107H-157Z', 'M-140 -117H-20M20 -116H120', m=TRAC, w=2.4)


def rem_chau(ven):
    MAU = ('#F4EFE0', '#8FC3B0', '#D98A7A')
    s = ''
    def hat(x, y, i):
        r = 4.7 if i % 6 == 5 else 3.6
        return E(x, y, r, r, MAU[2] if i % 6 == 5 else MAU[i % 2], 1.3) + E(x-1.2, y-1.3, 1.1, .9, '#FFF')
    def chuoi(f, n):
        ds = [f(i/n) for i in range(n+1)]
        d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in ds)
        x, y = ds[-1]
        return L(d, 1.2, GAI.bong) + ''.join(hat(x_, y_, i) for i, (x_, y_) in enumerate(ds[:-1])) + khoi(f'M{x-3} {y}H{x+3}L{x} {y+12}Z', DONG, f'M{x} {y}H{x+4}V{y+13}H{x}Z', '', 1.4)
    if ven:
        for h in (-1, 1):
            for i in range(10):
                x0 = 100-i*9.6
                def f(t, x0=x0, i=i):
                    if t < .56:
                        u = t/.56
                        return h*(x0+(106-i*3-x0)*u**1.7), -88+118*u
                    u = (t-.56)/.44
                    return h*(106-i*3-(i-4)*.6*u), 30+(80-i*1.5)*u
                # chuỗi lẻ dừng ở nút buộc, để bó hạt bên dưới không bị đặc
                s += chuoi(f, 26) if i % 2 == 0 else chuoi(lambda t, f=f: f(t*.56), 15)
            s += G(day('M80 28Q93 40 106 28', 5.4, LUA_DO.goc, 1.6) + day('M106 28L112 14', 2.4, DONG.goc, 1) + tua(92, 34, .9), f'scale({h} 1)')
    else:
        for i in range(21):
            x = -100+i*10
            s += chuoi(lambda t, x=x, i=i: (x+1.6*sin(t*5+i), -88+(186+8*sin(i*pi/20)+(6 if i % 2 else 0))*t), 25)
    s += vai('M-108 -98H108V-80' + ''.join('q-9 11 -18 0' for _ in range(12)) + 'Z', '', '', LUA_VANG, w=2.2) + L('M-104 -86H104', 1.6, LUA_DO.goc)
    s += son_mai('M-114 -112H114V-98H-114Z', 'M-115 -104H115V-97H-115Z', 'M-108 -109H30V-107H-108Z', w=2.4)
    for h in (-1, 1): s += dinh(h*104, -105, 3.4) + tua(h*113, -100, .9)
    return s


def huong_an():
    """Chừa chỗ giữa, sát phía sau (x -34..34), để Remotion đặt bài vị hoặc bức tranh."""
    s = bong(0, 100, 128, 9)
    for x in (-96, 84): s += go(f'M{x} -10H{x+12}V96H{x}Z', f'M{x+6} -12H{x+13}V97H{x+6}Z', m=TRAC, w=2.3)
    khan_ = 'M-104 -14H104V48' + ''.join('q-13 14 -26 0' for _ in range(8)) + 'Z'
    s += vai(khan_, 'M64 -16V62H106V-16Z', 'M-78 0V44M-26 0V46M26 0V46M78 0V44', LUA_DO, trong=''.join(G(van_may(0, 0, 1.15, LUA_VANG.goc, 1.7), f'translate({x} 24)') for x in (-52, 52)) + E(0, 20, 19, 19, 'none', 2.4, LUA_VANG.goc) + hoa_mai(0, 20, 13, LUA_VANG.goc, LUA_DO.net), w=2.5)
    s += L('M-104 42' + ''.join('q13 14 26 0' for _ in range(8)), 3.2, LUA_VANG.goc) + L('M-104 48' + ''.join('q13 14 26 0' for _ in range(8)), 2.2)
    s += go('M-120 -26H120Q126 -20 120 -10H-120Q-126 -20 -120 -26Z', 'M-124 -17H124V-8H-124Z', 'M-100 -22H-20M10 -21H90', m=TRAC, w=2.5)
    # nến hai bên
    for x in (-92, 92):
        s += kim_loai(f'M{x-12} -26H{x+12}L{x+4} -34V-46H{x+10}V-51H{x-10}V-46H{x-4}V-34Z', f'M{x+1} -52V-25H{x+13}V-52Z', '', w=2) + khoi(f'M{x-5} -78H{x+5}V-51H{x-5}Z', LUA_DO, f'M{x+1} -79V-50H{x+6}V-79Z', '', 1.8) + lua(x, -79, .75, 20)
    # lư hương nằm trước, thấp để không che bài vị
    s += L('M-6 -46V-70M0 -46V-75M6 -46V-70', 1.8, '#A8432F') + ''.join(E(x, y, 1.5, 1.7, '#FF9A4A') for x, y in ((-6, -71), (0, -76), (6, -71)))
    s += kim_loai('M-24 -48H24Q28 -34 16 -26L20 -20H12L8 -25H-8L-12 -20H-20L-16 -26Q-28 -34 -24 -48Z', 'M6 -50Q14 -34 2 -24L20 -18H30V-50Z', 'M-18 -44H-13Q-16 -36 -11 -30Q-20 -34 -18 -44Z', w=2.2) + E(0, -48, 24, 5, DONG.goc, 2) + E(0, -47.5, 19, 3, '#C9C0B4', 1, DONG.net) + khoi_huong(0, -78, .8)
    # đĩa quả, chén rượu
    s += khoi('M-66 -34H-34L-42 -26H-58Z', MEN_NGOC, 'M-48 -35H-32V-25H-48Z', '', 1.9) + ''.join(E(x, y, 7, 7, m, 1.8) + E(x-2, y-2.4, 1.9, 1.6, '#FFE9B0') for x, y, m in ((-58, -39, '#D9822F'), (-43, -39, '#D9822F'), (-50, -48, '#E0983A')))
    for x in (40, 58): s += khoi(f'M{x-7} -38H{x+7}Q{x+6} -27 {x} -27T{x-7} -38Z', MEN_NGOC, f'M{x+1} -39V-26H{x+8}V-39Z', '', 1.8) + E(x, -38, 7, 2.2, '#BFD8D8', 1.5)
    return s


def ao_khong_co():
    A = Mau('#A5C4B8', '#6E9C90', '#486F6A', '#2D4847')
    s = go('M-122 -92H122Q128 -88 122 -84H-122Q-128 -88 -122 -92Z', 'M-126 -88H126V-82H-126Z', 'M-100 -89H-60M50 -88H100', m=NGO_DONG, w=2.3)
    s += day('M-104 -92Q-96 -112 -104 -130M104 -92Q96 -112 104 -130', 3, GAI.goc, 1.2)
    ao = 'M-46 -84L-118 -78V-34L-54 -36C-52 0 -58 50 -68 94Q0 110 68 94C58 50 52 0 54 -36L118 -34V-78L46 -84C42 -44 26 -30 0 -30S-42 -44 -46 -84Z'
    s += vai(ao, 'M56 -90V-34C52 0 40 50 46 106H74V-90ZM-118 -50H-54V-32H-118ZM60 -50H120V-32H60Z', 'M-52 -34Q-46 -20 -30 -14M52 -34Q46 -20 30 -14M-32 10Q-40 50 -38 90M30 20Q38 60 34 94M-100 -74V-40M100 -74V-40', A, w=2.6)
    # mép khoét: chỉ khâu dở, sợi tua ra
    s += L('M-41 -78C-36 -40 -22 -25 0 -25S36 -40 41 -78', 2, '#F2E8CF', 'stroke-dasharray="6 5"') + L('M-46 -84C-42 -44 -26 -30 0 -30S42 -44 46 -84', 2.6)
    s += ''.join(L(d, 1.7, A.net) for d in ('M-34 -46q8 -3 10 -10', 'M-14 -32q4 -8 0 -13', 'M12 -31q-2 -8 4 -13', 'M32 -44q-8 -4 -8 -11'))
    s += L('M0 -25V98', 2.2) + ''.join(G(L('M-9 0H9', 3.4, A.net) + E(0, 0, 3.6, 3.4, DONG.goc, 1.4), f'translate(0 {y})') for y in (-8, 22, 52))
    s += L('M-116 -46H-54M56 -46H116', 3.2, '#E7D3A0') + L('M-66 86Q0 102 66 86', 3.2, '#E7D3A0')
    return s


def trau_khong_cau():
    s = bong(0, 42, 96, 8)
    s += khoi('M-92 6C-80 34 -40 42 0 42S80 34 92 6Z', MEN_NGOC, 'M30 4Q40 34 -20 44H96V4Z', L('M-86 16Q0 44 86 16', 1.8, LAM.goc), 2.5) + E(0, 6, 92, 24, MEN_NGOC.goc, 2.5) + E(0, 7, 80, 19, MEN_NGOC.sang, 1.2, MEN_NGOC.net)
    T = Mau('#9CC274', '#5F9150', '#3E693E', '#28462C')
    def la(x, y, g, k=1):
        return G(khoi('M0 0C-10 -8 -30 -10 -30 -30C-30 -48 -10 -56 0 -74C10 -56 30 -48 30 -30C30 -10 10 -8 0 0Z', T, 'M0 0C6 -30 4 -50 0 -76H34V2Z', L('M0 0V-66M0 -12Q-16 -18 -22 -34M0 -12Q16 -18 22 -34M0 -24Q-10 -34 -14 -48M0 -24Q10 -34 14 -48', 1.3, T.net), 2.2) + L('M0 0V12', 4.6) + L('M0 0V12', 2, T.goc), f'translate({x} {y}) rotate({g}) scale({k})')
    s += la(-22, 8, -62, .78) + la(-20, 6, -36, .84) + la(-16, 8, -10, .88) + la(-26, 14, -84, .72) + la(-18, 16, 14, .74)
    # chỗ trống của quả cau
    s += E(46, 2, 22, 12, '#A9C0B6') + L('M24 0A22 24 0 0 1 68 0A22 13 0 0 1 24 0Z', 2.6, '#7C5B45', 'stroke-dasharray="7 6"')
    return s + khoi('M-6 22Q-12 12 4 10Q20 10 16 22Q6 28 -6 22Z', Mau('#FFFFFF', '#F4F0E4', '#CFC8B8', '#8F877A'), 'M6 10Q14 20 0 26H20V8Z', '', 1.9)


def than_tuyet():
    ma = id_moi()
    TUYET = Mau('#FFFFFF', '#EEF3F4', '#BFD0DA', '#7C94A4')
    s = khoi('M-112 44C-116 22 -92 14 -78 18C-70 -2 -44 -6 -32 4C-14 -4 22 -6 36 4C52 -8 78 0 82 18C98 14 116 26 110 44Q60 58 0 56T-112 44Z', TUYET, 'M-116 44Q-60 30 -20 42T60 36T114 32V60H-116Z', ''.join(E(x, y, 2, 1.6, '#FFF') for x, y in ((-80, 34), (70, 28), (-50, 44))), 2.4)
    s += f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FF8A3A" stop-opacity=".85"/><stop offset="1" stop-color="#FF7A2A" stop-opacity="0"/></radialGradient>' + E(0, 4, 74, 52, f'url(#{ma})')
    s += E(0, 24, 40, 12, '#8E9FAA', 1.6, '#5E7383')
    THAN = Mau('#7A4A40', '#4A2A28', '#2C1A1C', '#1A0F12')
    than = 'M-36 14L-40 -8L-24 -30L-2 -36L22 -30L38 -10L36 12L20 26L-20 28Z'
    nut = P('M-26 -14L-8 -24L4 -10L-10 2L-26 -2Z', '#F2602C', 0) + P('M8 -24L24 -16L28 0L12 -4Z', '#D9432A', 0) + P('M-24 8L-6 6L2 18L-14 22Z', '#D9432A', 0) + P('M8 4L26 6L20 18L8 16Z', '#F2602C', 0) + P('M-20 -12L-8 -18L-2 -10L-12 -3Z', '#FFC25E', 0) + P('M12 8L21 9L18 14L12 13Z', '#FFC25E', 0) + L('M-30 2L-10 4L4 -8L30 4M4 -8L6 -30M-10 4L4 18L8 26', 2, '#FF9A4A')
    s += khoi(than, THAN, 'M24 -36L16 30H44V-36Z', nut, 2.5)
    s += khoi('M-58 40C-54 26 -38 24 -28 30C-14 22 8 24 16 32C30 24 50 28 54 40Q0 50 -58 40Z', TUYET, 'M-60 40Q0 32 56 36V50H-60Z', '', 2.2)
    for x, y, k in ((-64, -40, 1), (58, -48, .8), (-20, -66, .7), (88, -14, .7), (-94, -10, .75), (24, -76, .55)):
        s += G(''.join(G(L('M0 0V-9M0 -6L-3 -9M0 -6L3 -9', 1.7, '#FFFFFF'), f'rotate({i*60})') for i in range(6)), f'translate({x} {y}) scale({k})')
    return s + khoi_huong(4, -40, .8, '#F1E7DC')


def choi():
    CH = Mau('#D8B874', '#AF8748', '#7B5A33', '#4C3622')
    s = khoi('M-5 -134Q0 -138 5 -134L4 30H-4Z', TRE, 'M1 -138H7V32H1Z', '', 2.3) + ''.join(P(f'M-6 {y-2}H6V{y+2}H-6Z', TRE.bong, 1.5) for y in (-108, -76, -44, -14))
    quet = 'M-12 22C-16 50 -44 82 -58 122L-48 118L-44 128L-34 120L-28 131L-18 121L-10 132L-2 122L8 132L16 121L26 131L32 119L42 127L46 117L58 120C44 82 16 50 12 22Z'
    s += khoi(quet, CH, 'M8 20C18 60 30 90 26 136H64V20Z', ''.join(L(f'M{i*1.5} 26C{i*2.4} 56 {i*5.6} 86 {i*7.4} 124', 1.7, CH.net if i % 2 else CH.bong) for i in range(-7, 8)) + L('M-20 60C-30 80 -38 96 -44 112', 2.2, CH.sang), 2.5)
    for y, w in ((26, 14), (34, 16), (42, 19)): s += day_thung([(-w, y-1), (0, y+3), (w, y-1)], 6)
    return G(s, 'rotate(18)')


def bua_doi():
    SAT = Mau('#B9BCC0', '#7D828C', '#51545F', '#2E2F39')
    def mot():
        b = go('M-5 -84H5L6 112Q0 118 -6 112Z', 'M1 -86H8V116H1Z', m=TRAC, w=2.3) + ''.join(day_thung([(-6, y), (6, y+3)], 4.4) for y in (64, 73, 82, 91)) + dinh(0, 112, 6) + tua(0, 114, .8)
        luoi = 'M4 -74C18 -78 24 -92 30 -106C58 -92 66 -34 40 -8C32 -24 20 -34 4 -38Z'
        b += kim_loai(luoi, 'M4 -52Q34 -48 50 -20L36 -4L2 -34Z', 'M12 -72Q24 -78 32 -92L35 -86Q28 -72 14 -66Z', SAT, trong=P('M28 -110C52 -92 58 -34 36 -4L60 -4V-110Z', '#D7D9D6', 0) + L('M29 -100C48 -86 53 -40 38 -16', 1.4, SAT.net), w=2.5)
        b += kim_loai('M-4 -70L-22 -62L-24 -50L-4 -44Z', 'M-6 -56L-26 -54V-42H-4Z', '', SAT, w=2.2) + kim_loai('M-9 -80H9V-34H-9Z', 'M2 -82H11V-32H2Z', 'M-6 -76H-3V-40H-6Z', DONG, w=2.2) + dinh(0, -57, 3.6)
        return b + kim_loai('M-5 -82L0 -104L5 -82Z', 'M0 -106V-80H7V-106Z', '', SAT, w=2)
    return G(mot(), 'translate(-14 6) rotate(-34) scale(-1 1)') + G(mot(), 'translate(14 6) rotate(34)')


def chuy():
    SAT = Mau('#B9BCC0', '#7D828C', '#51545F', '#2E2F39')
    s = go('M-6 -36H6L7 122Q0 128 -7 122Z', 'M1 -38H9V126H1Z', m=TRAC, w=2.4) + ''.join(day_thung([(-7, y), (7, y+3)], 4.8) for y in (62, 72, 82, 92, 102)) + kim_loai('M-10 118H10V128Q0 134 -10 128Z', 'M2 116H12V134H2Z', '', w=2)
    s += kim_loai('M-13 -42H13L10 -26H-10Z', 'M2 -44H15V-24H2Z', '', w=2.2)
    dau = 'M-20 -132C-52 -122 -58 -64 -22 -42H22C58 -64 52 -122 20 -132Q0 -138 -20 -132Z'
    mui = L('M-14 -134C-34 -112 -34 -62 -14 -42M0 -136V-42M14 -134C34 -112 34 -62 14 -42', 2.4, SAT.net)
    s += kim_loai(dau, 'M18 -138C34 -100 22 -60 -10 -40H60V-138Z', 'M-36 -110Q-44 -90 -36 -70L-31 -72Q-37 -90 -30 -110Z', SAT, trong=mui, w=2.6)
    s += ''.join(dinh(x, y, 3.6) for x, y in ((-37, -88), (-12, -88), (12, -88), (37, -88), (-11, -114), (11, -114), (-11, -62), (11, -62)))
    return G(s + kim_loai('M-8 -132H8L0 -152Z', 'M0 -154V-130H10V-154Z', '', w=2), 'rotate(30)')


def mu_thai_su():
    """Chép đúng nét mũ ô sa thái sư đang đội (trang_phuc.mu_o_sa), thêm miệng mũ để đặt rời."""
    m = '#26242A'
    la = E(30, 0, 27, 8, tron(m, '#8A8494', .22), 2) + L('M6 0H54M14 -5Q30 -1 48 -5M14 5Q30 1 48 5', 1, nhat(m, .35))
    s = bong(55, 57, 66, 5)
    s += G(la, 'translate(12 26) scale(-1 1) rotate(-3)') + G(la, 'translate(102 24) rotate(-3)')
    s += P('M18 10C16 -16 30 -30 54 -30C78 -30 90 -16 88 8Z', m)
    s += P('M-2 50C-8 28 4 8 26 4C48 0 76 0 92 5C108 10 115 28 112 48C92 60 20 62 -2 50Z', m)
    s += P('M-1 47C20 38 92 36 111 45C92 57 20 59 -1 47Z', '#4A2F2C', 1.8)
    return s + L('M-3 40Q30 25 112 36', 1.6, nhat(m, .25)) + L('M34 -22Q48 -26 62 -24', 2.4, nhat(m, .45), 'opacity=".7"')


def _long(m, phuong):
    """Lọng cán dài: mặt tán nhìn hơi chếch từ dưới lên, diềm hai tầng."""
    V = LUA_VANG
    s = son_mai('M-4 -84H4V146H-4Z', 'M0 -86H6V148H0Z', 'M-2.6 -40H-1V120H-2.6Z', w=2.3) + bong(0, 147, 22, 4)
    def tang(y, a, cao):
        n = 10; w = 2*a/n
        d = f'M{-a} {y}Q0 {y-9} {a} {y}L{a+3} {y+cao}' + ''.join(f'q{-w/2-.3:.1f} 9 {-w-.6:.1f} 0' for _ in range(n)) + 'Z'
        nep = ''.join(f'M{-a+w*i:.1f} {y-3}V{y+cao}' for i in range(1, n))
        hoa_ = ''.join((G(van_may(0, 0, .55, V.goc, 1.9), f'translate({-a+w*(i+.5):.1f} {y+cao*.55:.1f})') if not phuong else hoa_mai(-a+w*(i+.5), y+cao*.5, 5, V.goc, m.net)) for i in range(n))
        return vai(d, f'M{a*.45} {y-12}V{y+cao+10}H{a+6}V{y-12}Z', nep, m, trong=hoa_ + L(f'M{-a-3} {y+cao-2}H{a+3}', 3, V.goc), w=2.3)
    s += tang(-62, 78, 32)
    dinh_ = 'M-86 -62C-70 -92 -34 -112 0 -116C34 -112 70 -92 86 -62Q0 -80 -86 -62Z'
    nan = L('M0 -116Q-34 -96 -44 -70M0 -116Q34 -96 44 -70M0 -116V-72', 1.7, m.net)
    s += khoi(dinh_, m, 'M20 -116Q54 -90 44 -66H92V-116Z', nan + (_phuong_hoang(V) if phuong else ''), 2.6) + L('M-84 -62Q0 -80 84 -62', 3.4, V.goc) + L('M-86 -60Q0 -77 86 -60', 1.6)
    s += kim_loai('M-6 -114Q-10 -126 0 -140Q10 -126 6 -114Z', 'M1 -142V-112H12V-142Z', 'M-4 -122Q-4 -128 -1 -132V-118Z', w=2.1)
    return s + tua(-84, -58, 1) + tua(84, -58, 1)


def _phuong_hoang(V):
    p = P('M-10 -84C-26 -98 -44 -92 -54 -80C-42 -84 -34 -82 -26 -76Z', V.goc, 1.3, V.net) + P('M10 -84C26 -98 44 -92 54 -80C42 -84 34 -82 26 -76Z', V.goc, 1.3, V.net)
    p += P('M-9 -78C-8 -90 -4 -96 0 -96S8 -90 9 -78Q0 -70 -9 -78Z', V.sang, 1.3, V.net) + E(0, -97, 4.6, 4.8, V.sang, 1.2, V.net) + P('M4 -98L10 -96L4 -94Z', '#D9632F', .9, V.net) + L('M-1 -101Q-4 -107 -7 -106M1 -101Q1 -108 -1 -110', 1.6, V.sang) + E(1.4, -98, 1, 1.1, INK)
    return p


def vong():
    H = HONG_DIEU
    s = bong(0, 84, 120, 8)
    s += L('M-122 -46L-104 -4M122 -46L104 -4', 4.6) + L('M-122 -46L-104 -4M122 -46L104 -4', 2.2, GAI.goc) + L('M-122 -46L-94 6M122 -46L94 6M-122 -46L-110 -10M122 -46L110 -10', 2, GAI.goc)
    s += vai('M-112 -10C-80 -2 80 -2 112 -10C96 20 58 34 0 34S-96 20 -112 -10Z', 'M-110 -10C-60 8 60 8 110 -10L96 -10Q40 0 0 0T-96 -10Z', '', Mau(H.bong, H.bong, H.net, H.net), w=2.4)
    s += vai('M-114 -10C-92 28 -50 40 0 40S92 28 114 -10C108 44 62 72 0 72S-108 44 -114 -10Z', 'M40 34Q96 24 116 -12V40Q60 76 10 74Q44 60 40 34Z', 'M-92 22Q-80 44 -58 60M-52 36Q-46 52 -34 68M0 40V70M52 36Q46 52 34 68M92 22Q80 44 58 60', H, 'M-98 10Q-84 26 -64 32L-68 36Q-88 28 -98 10Z', w=2.6)
    s += L('M-108 14C-84 44 -46 56 0 56S84 44 108 14', 3, LUA_VANG.goc)
    s += ''.join(L(f'M{x:.0f} {y:.0f}v10', 2.2, LUA_VANG.goc) for x, y in [(-60+i*12, 72-((i-5)**2)*.42) for i in range(11)])
    # đòn võng son, mui che nhỏ
    s += son_mai('M-158 -58H158Q164 -52 158 -46H-158Q-164 -52 -158 -58Z', 'M-162 -51H162V-44H-162Z', 'M-140 -56H40V-54H-140Z', w=2.5)
    for h in (-1, 1): s += kim_loai(f'M{h*146} -60h{h*14}v16h{-h*14}Z', '', '', w=2) + day_thung([(h*122-6, -60), (h*122+6, -44)], 5) + day_thung([(h*122+6, -60), (h*122-6, -44)], 5) + tua(h*122, -44, .8)
    che = 'M-88 -62C-60 -96 60 -96 88 -62L96 -50Q0 -66 -96 -50Z'
    return s + vai(che, 'M30 -92Q66 -78 60 -54H98V-92Z', 'M-30 -86Q-44 -72 -48 -58M30 -86Q44 -72 48 -58M0 -88V-60', H, w=2.5) + L('M-94 -52Q0 -68 94 -52', 3.2, LUA_VANG.goc) + L('M-96 -50Q0 -66 96 -50', 1.8)


def da_lap():
    """Đá tảng lấp kín miệng hang: rộng 190, cao 176, chồng theo hình vòm cửa."""
    s = bong(0, 96, 124, 9)
    def hon(x, y, w, h, k):
        a = [(-.5, .1), (-.42, -.3), (-.14, -.5), (.2, -.48), (.46, -.22), (.5, .16), (.34, .46), (-.3, .5)]
        r = lambda i: 1+.14*sin(i*2.3+k*1.9)
        ds = [(x+u*w*r(i), y+v*h*r(i+3)) for i, (u, v) in enumerate(a)]
        d = 'M' + 'L'.join(f'{p:.1f} {q:.1f}' for p, q in ds) + 'Z'
        (ax, ay), (bx, by) = ds[2], ds[3]
        gx, gy = x+w*.1, y-h*.16
        toi_ = f'M{bx:.1f} {by-4:.1f}L{gx:.1f} {gy:.1f}L{x+w*.2:.1f} {y+h*.7:.1f}H{x+w}V{by-4:.1f}Z'
        sang_ = P(f'M{ds[1][0]:.1f} {ds[1][1]:.1f}L{ax:.1f} {ay:.1f}L{bx:.1f} {by:.1f}L{gx:.1f} {gy:.1f}L{x-w*.2:.1f} {y-h*.12:.1f}Z', DA.sang, 0)
        nut = L(f'M{x-w*.24:.1f} {y+h*.1:.1f}l{w*.1:.1f} {h*.1:.1f}l{-w*.03:.1f} {h*.13:.1f}M{x+w*.2:.1f} {y+h*.02:.1f}l{w*.1:.1f} {h*.1:.1f}', 1.6, DA.net)
        return khoi(d, DA, toi_, sang_ + nut, 2.5)
    s += P('M-92 92C-96 -10 -58 -84 2 -84S96 -10 92 92Z', '#2B1F1B', 0)
    for i, (x, y, w, h) in enumerate(((-4, -58, 84, 58), (-52, -24, 76, 60), (46, -26, 82, 62), (-2, -10, 66, 56), (-76, 24, 68, 62), (76, 24, 66, 64), (-24, 32, 78, 62), (36, 34, 74, 60), (-68, 68, 84, 60), (74, 70, 82, 58), (2, 70, 92, 62), (-106, 80, 42, 32), (112, 82, 40, 28))):
        s += hon(x, y, w, h, i)
    for x, y in ((-90, 96), (30, 98), (96, 95)):
        s += ''.join(P(f'M{x+a} {y}Q{x+a+b*.4} {y-9} {x+a+b} {y-16+abs(b)*.5}Q{x+a+b*.3+3} {y-7} {x+a+4} {y}Z', '#7F8A4A', 1.3, '#4A5230') for a, b in ((-9, -9), (-5, -4), (-1, 1), (3, 6), (6, 11)))
    return s


do('quang-ganh', 'Quang gánh chạy giặc', (-148, -84, 296, 200), quang_ganh(), .95)
do('le-luu', 'Lê và lựu', (-94, -76, 192, 136), le_luu(), .24)
do('mam-chao', 'Mâm rau cháo', (-138, -62, 280, 126), mam_chao(), .46)
do('giuong', 'Giường có màn', (-176, -128, 352, 260), giuong(), 1.5)
do('rem-chau', 'Rèm châu', (-126, -120, 252, 250), {'buong': rem_chau(False), 'ven': rem_chau(True)}, 1)
do('huong-an', 'Bàn hương án', (-136, -124, 272, 240), huong_an(), .9)
do('ao-khong-co', 'Áo không cổ', (-134, -138, 268, 252), ao_khong_co(), .72)
do('com-khong-dua', 'Cơm không đũa', (-68, -58, 136, 114), chen_com(dua=False), .24)
do('trau-khong-cau', 'Trầu không cau', (-106, -76, 212, 132), trau_khong_cau(), .26)
do('than-tuyet', 'Than hồng trong tuyết', (-122, -92, 244, 156), than_tuyet(), .34)
do('choi', 'Chổi tre', (-104, -138, 208, 284), choi(), .8)
do('vu-khi-tran', 'Búa đôi, chùy', (-124, -142, 248, 286), {'bua': bua_doi(), 'chuy': chuy()}, .72)
do('mu-thai-su', 'Mũ quan thái sư', (-52, -40, 218, 108), mu_thai_su(), 1)
do('vong-long', 'Võng và lọng', (-172, -146, 344, 300), {'vong': vong(), 'long-xanh': _long(Mau('#8FB6A0', '#4F8A74', '#335F55', '#203F3B'), False), 'long-phuong': _long(LUA_DO, True)}, 1.15)
do('da-lap', 'Đá lấp cửa hang', (-138, -100, 276, 208), da_lap(), .85)
