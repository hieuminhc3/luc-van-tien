"""Đồ vật riêng của phim Lục Vân Tiên: nhà cửa, việc làm."""
from chat_lieu import *
from dv_lvt import TRE, SANH, LA_XANH, VAI_CHAM, CHI, _la_cay, _bua

THAN = Mau('#6B5A55', '#453A3A', '#2C2528', '#1C1618')
VAI_LAM = Mau('#C3CDD3', '#97A5AE', '#6E7C8A', '#48535F')       # màu áo vải Nguyệt Nga
VAI_GAI = Mau('#FBF5E6', '#EFE8D6', '#C9BFA8', '#8C7F68')       # vải tang
COM, RAU = '#FFFBEF', '#6E9A4C'


def khung_cui(dap):
    """Khung cửi nhìn chếch: giàn sợi, tấm vải đang dệt, thoi. dap: 0/1 đổi go và khổ dập."""
    s = bong(0, 118, 158, 9)
    def cot(x, y0, y1, w=12, **k):
        return go(f'M{x-w/2} {y0}H{x+w/2}V{y1}H{x-w/2}Z', f'M{x+1} {y0-1}H{x+w/2+1}V{y1+1}H{x+1}Z', f'M{x-2} {y0+12}V{y1-14}', w=2.3, **k)
    # chân sau, thanh dọc
    X = Mau(GO_DO.goc, GO_DO.bong, GO_DO.net, GO_DO.net)
    s += cot(-92, -84, 104, 10, m=X) + cot(104, -110, 104, 10, m=X) + go('M-96 86H110V96H-96Z', 'M-97 91H111V97H-97Z', m=X, w=2)
    # sợi dọc từ trục sau (phải, cao) xuống trục vải (trái)
    nang = -7 if dap else 7
    soi = 'M-104 14L92 -34L128 -26L-68 26Z'
    s += P(soi, '#E9DEC3', 0) + cat_vien(soi, ''.join(L(f'M{-104+i*3.4:.1f} {14+i*1.15:.1f}L{92+i*3.4:.1f} {-34+i*.8:.1f}', 1, '#B7A98A') for i in range(12))) + L(soi, 1.6, '#8C7F68')
    v = 'M-104 14L-20 -7L16 4L-68 26Z'
    s += khoi(v, VAI_LAM, '', ''.join(L(f'M{-104+i*8} {14-i*2}l36 12', 1.1, VAI_LAM.bong) for i in range(1, 11)) + L('M-98 16L-16 -5', 1.6, VAI_LAM.sang), 2)
    s += go('M88 -44L136 -32V-20L88 -32Z', 'M88 -36L136 -24V-18L88 -30Z', m=TRAC, w=2)
    # go: hai khung lên xuống so le
    for x, dy in ((44, nang), (62, -nang)):
        y = -30+dy
        s += day(f'M{x-12} -92V{y-20}M{x+22} -84V{y-10}', 2, GAI.goc, .9)
        s += P(f'M{x-14} {y-22}L{x+24} {y-10}V{y+34}L{x-14} {y+22}Z', '#F3E7C8', 0, them='opacity=".35"') + ''.join(L(f'M{x-12+i*5} {y-20+i*1.6}v42', .9, '#A8946E') for i in range(8))
        for b in (-22, 22): s += go(f'M{x-16} {y+b-3}L{x+26} {y+b+10}V{y+b+16}L{x-16} {y+b+3}Z', f'M{x-16} {y+b+1}L{x+26} {y+b+13}V{y+b+18}H{x-16}Z', m=NGO_DONG, w=1.8)
    # khổ dập
    x = 8 if dap else 24
    s += go(f'M{x-16} -26L{x+26} -13V24L{x-16} 11Z', f'M{x-16} 4L{x+26} 17V26L{x-16} 13Z', ' '.join(f'M{x-12+i*5} -20v26' for i in range(8)), w=2.2) + day(f'M{x-12} -26L30 -100M{x+22} -14L64 -94', 2, GAI.goc, .9)
    # thoi
    tx = -34 if dap else -56
    s += go(f'M{tx-26} 6Q{tx} -8 {tx+26} 4Q{tx} 14 {tx-26} 6Z', f'M{tx-26} 7Q{tx} 8 {tx+26} 4L{tx} 16Z', m=NGO_DONG, w=2) + E(tx, 3, 9, 3, LUA_DO.goc, 1.3)
    # khung trước
    s += go('M-130 -96L62 -108V-97L-130 -85Z', 'M-130 -90L62 -102V-95H-130Z', 'M-116 -92L-60 -95', w=2.3) + go('M-98 -88L108 -114V-104L-98 -78Z', 'M-98 -82L108 -108V-102H-98Z', w=2.2)
    s += cot(-124, -98, 116) + cot(56, -110, 116)
    s += go('M-130 88H64V100H-130Z', 'M-131 94H65V101H-131Z', 'M-110 91H-50M-20 92H30', w=2.3)
    s += go('M-134 6H-60Q-54 18 -60 30H-134Q-140 18 -134 6Z', 'M-140 20H-54V32H-140Z', 'M-122 12H-76', m=TRAC, w=2.3)
    s += vai('M-126 5H-68V31H-126Z', 'M-127 20H-67V32H-127Z', 'M-112 6V30M-96 6V30M-82 6V30', VAI_LAM, w=2) + mong(-124, -80, .9) + mong(56, -90, .9)
    # bàn đạp, ghế
    for i, x in enumerate((-22, 2)):
        d = 8 if (i == dap) else 0
        s += day(f'M{x+30} 26V{88+d}', 1.8, GAI.goc, .8) + go(f'M{x-14} {104+d*.8}L{x+44} {90+d}V{97+d}L{x-14} {111+d*.5}Z', f'M{x-14} {109+d*.6}L{x+44} {95+d}V{99+d}L{x-14} {113+d*.5}Z', w=1.9)
    return s


def bep_lua(to):
    s = bong(0, 48, 92, 9)
    tro = 'M-84 42Q-60 26 0 26T84 42Q60 54 0 54T-84 42Z'
    s += khoi(tro, Mau('#C9C0B4', '#A59B90', '#7E756E', '#57504C'), 'M-86 46Q0 40 86 46V56H-86Z', w=2.2)
    def rau(x, y, k=1):
        return G(khoi('M-19 24C-24 -2 -14 -24 0 -24C14 -24 24 -2 19 24Q0 30 -19 24Z', Mau('#A89C92', '#7C726C', '#544C4C', '#37302F'), 'M4 -26C10 -4 10 14 -4 30H26V-26Z', P('M-12 -6Q-10 -17 -3 -18Q-8 -10 -9 0Z', '#BDB2A6', 0) + E(6, 12, 7, 8, '#3A2F2E', them='opacity=".5"'), 2.4), f'translate({x} {y}) scale({k})')
    s += rau(0, 4, .92)
    if to:
        ma = id_moi()
        s += f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FFC25E" stop-opacity=".7"/><stop offset="1" stop-color="#F78C31" stop-opacity="0"/></radialGradient>' + E(0, -18, 104, 88, f'url(#{ma})')
    for d, g in (('M-70 -7H8V7H-70Z', 22), ('M-70 -7H8V7H-70Z', 158), ('M-62 -6H6V6H-62Z', 92)):
        if not to and g == 92: continue
        cu = go(d, 'M-72 1H10V8H-72Z', 'M-58 -3H-20M-50 2H-6', w=2.2) + E(-70 if g != 92 else -62, 0, 4, 7, NGO_DONG.goc, 1.8) + P('M-10 -7H8V7H-14L-8 2L-14 -2Z', THAN.goc, 1.6) + P('M2 -6H8V6H4Z', '#F0853A', 0)
        s += G(cu, f'translate(0 32) scale(1 {1 if g != 158 else -1}) rotate({g if g != 158 else -158})' if g != 158 else 'translate(0 32) scale(-1 1) rotate(-22)' if g == 158 else '') if g != 22 else G(cu, 'translate(0 32) rotate(-22)')
    for x, y, a in ((-18, 34, 9), (2, 38, 11), (20, 33, 8), (-6, 29, 8), (12, 28, 7)):
        s += P(f'M{x-a} {y+3}L{x-a*.5} {y-6}L{x+a*.6} {y-5}L{x+a} {y+3}L{x} {y+7}Z', '#D9512B', 1.6) + P(f'M{x-a*.5} {y+1}L{x-a*.2} {y-4}L{x+a*.4} {y-3}L{x+a*.3} {y+2}Z', '#FFC25E', 0)
    if to:
        for x, y, k, g in ((-20, 30, 1.7, -8), (22, 30, 1.6, 9), (0, 34, 2.9, 0)): s += G(lua(0, 0, k, 0), f'translate({x} {y}) rotate({g})')
        s += ''.join(E(x, y, 1.9, 1.9, '#FFC25E') for x, y in ((-26, -34), (20, -48), (34, -22), (-8, -62)))
    else:
        ma = id_moi()
        s += f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FF9A4A" stop-opacity=".6"/><stop offset="1" stop-color="#F06A2A" stop-opacity="0"/></radialGradient>' + E(0, 28, 58, 34, f'url(#{ma})')
        s += lua(-6, 32, .8, 0) + lua(12, 31, .6, 0) + khoi_huong(4, 8, .9)
    return s + rau(-58, 22) + rau(58, 22)


def leu():
    RA = Mau('#D8BE82', '#B1935A', '#7E663F', '#513F28')
    s = bong(0, 98, 138, 9)
    s += P('M-82 94L4 -84H8L94 94Z', '#2E2420', 2.2) + P('M-60 94Q0 78 80 94Z', RA.bong, 0) + ''.join(L(f'M{x} 94l{d} -9', 1.6, RA.goc) for x, d in ((-40, -6), (-20, 5), (0, -5), (24, 6), (46, -4)))
    # mái lá phủ hai bên, nhiều lớp tua
    def lop(diem, mau=RA, k=0):
        (a, b), (c, e) = diem; n = 13; d = f'M{a[0]} {a[1]}L{b[0]} {b[1]}L{e[0]} {e[1]}'
        for i in range(1, n+1):
            t = i/n; x, y = e[0]+(c[0]-e[0])*t, e[1]+(c[1]-e[1])*t; x1, y1 = e[0]+(c[0]-e[0])*(t-.5/n), e[1]+(c[1]-e[1])*(t-.5/n)
            d += f'L{x1:.1f} {y1+9:.1f}L{x:.1f} {y-(0 if i == n else 1):.1f}'
        soi = ''.join(L(f'M{a[0]+(b[0]-a[0])*t:.1f} {a[1]+(b[1]-a[1])*t:.1f}L{c[0]+(e[0]-c[0])*t:.1f} {c[1]+(e[1]-c[1])*t:.1f}', 1.2, mau.bong if i % 2 else mau.net) for i, t in enumerate(j/16 for j in range(1, 16)))
        return khoi(d+'Z', mau, '', soi, 2.2)
    toi_ = Mau(RA.goc, '#94794A', '#6A5535', RA.net)
    for i in (2, 1, 0):
        y0, y1 = -84+i*56, -84+(i+1)*62
        f = lambda y, dau: (dau*(10+(y+84)*.44))
        s += lop((((4+f(y0, .9), y0), (4+f(y0, .9)+28, y0)), ((4+f(y1, 1), y1), (4+f(y1, 1)+46, y1))), toi_)
        s += lop((((10-f(y0, .9)-34, y0), (10-f(y0, .9), y0)), ((10-f(y1, 1)-54, y1), (10-f(y1, 1), y1))))
    s += L('M-84 100L22 -110M96 100L-16 -110M-30 -84H40', 9.4) + L('M-84 100L22 -110M96 100L-16 -110M-30 -84H40', 5, GO_DO.goc) + L('M-82 95L18 -104', 1.4, GO_DO.sang)
    return s + day_thung([(-10, -90), (18, -78)], 6) + day_thung([(-8, -78), (16, -91)], 6)


def riu():
    s = go('M-6 -96Q0 -100 6 -96L5 40C6 80 12 108 10 124Q2 130 -5 124C-6 100 -5 70 -6 40Z', 'M1 -98V40Q2 90 4 128H14V-98Z', 'M-3 -40V30M-2 50Q0 80 2 104', w=2.4)
    s += kim_loai('M-12 -84L12 -86C30 -90 46 -104 58 -110C70 -84 70 -58 60 -34C44 -44 30 -54 12 -58L-12 -58Q-18 -71 -12 -84Z', 'M-16 -70H12Q40 -66 70 -56L60 -30L10 -56H-16Z', 'M-8 -80L10 -82L12 -78L-8 -76ZM22 -84Q40 -92 52 -102L54 -96Q40 -86 24 -80Z', THEP, trong=P('M58 -112C62 -84 60 -58 50 -36L64 -28L76 -70Z', THEP.sang, 0) + L('M50 -105C54 -82 53 -60 46 -42', 1.3, THEP.net), w=2.5)
    return G(s + P('M-6 -98H6V-92H-6Z', NGO_DONG.goc, 1.8), 'rotate(28)')


def bo_cui():
    s = bong(0, 50, 104, 8)
    mau = (GO_DO, SANH, Mau('#C9AD86', '#A3845F', '#735A44', '#4A3729'))
    ds = [(-2, -34, 4), (-22, -24, -3), (20, -24, 5), (-34, -8, 2), (0, -12, -2), (34, -8, -4), (-40, 10, -3), (-14, 6, 3), (14, 6, -2), (40, 10, 3), (-28, 26, 2), (0, 26, -3), (28, 26, 2)]
    for i, (_, y, g) in enumerate(ds):
        m = mau[i % 3]; x = (i*37 % 23)-11; r = 9
        s += G(khoi(f'M-88 -{r}H84Q90 0 84 {r}H-88Q-94 0 -88 -{r}Z', m, f'M-96 2H92V{r+2}H-96Z', van_go('M-70 -4H-30M-10 -3H40M50 1H72', m), 2.2) + E(-87, 0, 6, r, NGO_DONG.goc, 2) + E(-87, 0, 2.6, r*.45, 'none', 1.1, NGO_DONG.net), f'translate({x} {y}) rotate({g})')
    for x in (-42, 44):
        s += day_thung([(x-4+6*sin(radians(i*18)), -46+i*8.6) for i in range(11)], 7)
    s += day_thung([(-42, -46), (-30, -56), (-20, -52)], 5) + day_thung([(44, -46), (56, -58), (64, -50)], 5)
    s += _la_cay(82, -30, 62, .6) + _la_cay(84, -26, 100, .5)
    # đòn gánh tre xỏ dưới dây, chìa hai đầu
    return s + G(khoi('M-128 -4Q0 -12 128 -4Q132 0 128 4Q0 -3 -128 4Q-132 0 -128 -4Z', TRE, 'M-130 1Q0 -7 130 1V6H-130Z', ''.join(L(f'M{x} -8V2', 1.6, TRE.net) for x in (-96, -62, -20, 24, 66, 98)), 2.2), 'translate(0 -50) rotate(-3)')


def _hat_com(ds, k=1):
    return ''.join(G(E(0, 0, 3.4*k, 1.9*k, COM, 1, '#C9BB97'), f'translate({x} {y}) rotate({g})') for x, y, g in ds)


def goi_com():
    LC = Mau('#A7C27C', '#6F9A56', '#47703F', '#2E4A30')
    s = bong(0, 48, 98, 8)
    for h, g in ((1, 0), (-1, 0)):
        la = 'M0 -20C30 -44 74 -44 100 -20C108 2 84 40 40 46C20 48 0 44 0 40Z'
        s += G(khoi(la, LC, 'M0 18C40 30 80 14 104 -14L96 50H0Z', L('M4 14L92 -18', 2, LC.sang) + ''.join(L(f'M{x} {14-(x-4)*.36:.0f}l10 {-20+x*.06:.0f}M{x} {14-(x-4)*.36:.0f}l16 {18-x*.08:.0f}', 1.1, LC.net) for x in range(12, 90, 11)), 2.4), f'scale({h} 1)')
    def nam(x, y, g):
        t = khoi('M-32 14C-36 -12 -18 -26 0 -26C18 -26 36 -12 32 14Q0 26 -32 14Z', Mau('#FFFFFF', '#FBF5E4', '#D9CDAF', '#A8976F'), 'M12 -28C24 -4 14 14 -20 18L0 30H38V-28Z', _hat_com([(-18, -8, 20), (-6, -16, -30), (8, -10, 40), (-14, 6, -10), (4, 2, 15), (16, 4, -40), (-2, 12, 5), (20, -10, 70)]), 2.4)
        t += P('M-30 6Q0 18 31 6L32 14Q0 26 -32 14Z', '#3F5A3C', 1.8)
        return G(t, f'translate({x} {y}) rotate({g})')
    s += nam(-28, 2, -6) + nam(30, 6, 7)
    s += E(-2, 28, 8, 5, '#E3C27A', 1.6) + ''.join(E(x, y, 1.1, 1, '#7A5B2E') for x, y in ((-5, 27), (0, 29), (2, 26)))
    return s + day('M-94 30Q-70 48 -48 44', 3, TRE.goc, 1.2) + day('M96 26Q74 46 52 44', 3, TRE.goc, 1.2)


def _bat(m=SANH):
    s = khoi('M-18 34H18L22 44Q0 50 -22 44Z', m, 'M4 33H24V50H0Z', w=2.2)
    return s + khoi('M-56 -8C-54 20 -34 38 0 38S54 20 56 -8Z', m, 'M22 -12Q26 26 -20 40H60V-12Z', P('M-46 0Q-40 18 -26 26Q-36 12 -38 0Z', m.sang, 0) + L('M-55 2Q0 20 55 2', 2.2, m.net) + ''.join(L(f'M{x} 14q6 8 14 6', 1.7, '#3F5F7A') for x in (-34, -8, 16)), 2.5) + E(0, -8, 56, 13, m.goc, 2.5) + E(0, -7.4, 49, 9.6, m.net)


def chen_com(dua=True, bo=False):
    s = bong(0, 46, 60, 7) + _bat(Mau('#E3DCCB', '#C9BFA9', '#988C7A', '#655A4C'))
    d = 'M-49 -7C-46 -24 -34 -38 -16 -42Q0 -48 16 -42C36 -36 46 -22 49 -7Q0 8 -49 -7Z'
    hat = [(-34, -14, 20), (-22, -24, -30), (-8, -32, 10), (6, -36, -20), (18, -28, 40), (30, -18, -15), (-14, -12, 60), (2, -20, -5), (14, -10, 25), (-28, -4, 0), (0, -4, -20), (28, -5, 10), (-4, -40, 30)]
    s += khoi(d, Mau('#FFFFFF', '#FBF5E4', '#D9CDAF', '#A8976F'), 'M18 -46C34 -24 20 -8 -10 0L0 10H54V-46Z', _hat_com(hat), 2.3)
    if dua:
        for a, g in ((-6, 0), (4, 3)):
            s += G(go('M-2.8 -92L2.8 -92L2 0H-2Z', 'M0 -93H4V1H0Z', m=TRAC, w=1.8) + P('M-2.9 -92H2.9L2.7 -80H-2.7Z', DONG.goc, 1.5), f'translate({14+a} -20) rotate({34+g})')
    return s


def chen_thuoc(day_):
    s = bong(0, 46, 60, 7) + _bat()
    if day_:
        s += E(0, -6, 47, 8.4, '#2E1D18') + P('M-40 -6Q-30 -12 0 -13Q-20 -8 -34 -4Z', '#6B4534', 0) + E(16, -4, 7, 1.8, '#5A3A2C')
        s += khoi_huong(-14, -16, .9, '#EDE4D8') + G(khoi_huong(-12, -14, 1.05, '#EDE4D8'), 'scale(-1 1)')
    else:
        s += E(0, -4.6, 40, 6, SANH.bong) + E(4, -2.6, 20, 3, '#2E1D18') + L('M-14 -3Q-4 0 4 0', 1.4, '#6B4534') + ''.join(L(f'M{x} -9q2 4 {d} 6', 1.6, '#3A241C') for x, d in ((-30, 6), (28, -6)))
    return s


def khan_lau():
    V = Mau('#FFFFFF', '#F2EEE2', '#CBC6BB', '#7F7B74'); XL = '#4A6A94'
    d = 'M-46 -58C-20 -66 24 -66 48 -58C54 -30 52 10 58 54L30 60L22 52L6 62L-8 54L-26 62L-52 54C-46 10 -52 -30 -46 -58Z'
    soc = L('M-54 30Q0 42 58 30M-54 38Q0 50 58 38', 3.2, XL) + L('M-50 -40Q0 -30 52 -40', 3.2, XL)
    s = vai(d, 'M20 -66C30 -30 14 10 24 60H64V-66ZM-20 -62C-10 -20 -24 20 -14 60L-28 64C-32 20 -24 -20 -34 -60Z', 'M20 -60C28 -26 14 12 22 50M-22 -60C-12 -20 -26 20 -16 56M0 -62C4 -30 -4 0 -4 50', V, trong=soc, w=2.5)
    s += ''.join(L(f'M{x} {y}v7', 1.6) for x, y in ((-46, 57), (-38, 60), (-30, 62), (34, 60), (42, 58), (50, 57)))
    return s + E(-24, 8, 7, 5, '#D8C9A4', them='opacity=".7"') + E(30, -14, 5, 4, '#D8C9A4', them='opacity=".7"')


def guong():
    s = bong(0, 104, 84, 8)
    s += go('M-58 92H58L64 102H-64Z', 'M-60 98H66V104H-66Z', m=TRAC, w=2.3) + son_mai('M-50 72H50V92H-50Z', 'M20 71H52V93H20ZM-52 86H52V93H-52Z', 'M-46 75H-14V77H-46Z', w=2.3) + L('M-26 76H26V88H-26Z', 1.5, SON.net) + dinh(0, 82, 3.6)
    for h in (-1, 1):
        s += G(go('M26 72C30 40 60 30 60 -10C60 -20 70 -22 70 -12C72 34 42 46 38 72Z', 'M34 72C36 44 66 36 65 -20H74V72Z', m=TRAC, w=2.3), f'scale({h} 1)')
    ngoai = ''.join(G(canh_sen(0, -64, 24, 13), f'translate(0 -18) rotate({i*22.5})') for i in range(16))
    s += ngoai + E(0, -18, 66, 66, DONG.bong, 2.5) + E(-1.5, -19.5, 62, 62, DONG.goc) + L('M-48 -56A60 60 0 0 1 6 -78', 3, DONG.sang) + E(0, -18, 53, 53, DONG.net, 1.8)
    # mặt gương để trống cho Remotion lồng người
    s += E(0, -18, 50, 50, '#C9D3CB') + P('M-44 6A50 50 0 0 1 -6 -67L8 -67A50 50 0 0 0 -36 16Z', '#E8EEE6', 0) + P('M12 30A50 50 0 0 0 48 -28L49 -14A50 50 0 0 1 22 26Z', '#AEBBB6', 0)
    s += tua(-66, -6, .72) + tua(66, -6, .72)
    # hộp phấn, bông thoa
    h = su_men('M54 82H98V100Q76 110 54 100Z', 'M82 80H100V108H74Z', 'M58 86H61V98H58Z', trong=hoa_mai(74, 94, 6.5, '#F2B8C4', LAM.goc) + L('M54 87H98', 1.6, LAM.goc), w=2.2)
    h += E(76, 82, 22, 6.5, MEN_NGOC.goc, 2.2) + E(76, 82, 17, 4.4, '#F6D3D0', 1.2, LAM.net) + E(80, 76, 11, 8, '#FBE9E4', 2) + L('M74 72Q79 69 84 72', 1.4, '#E2B4B0') + dinh(80, 68, 3)
    return s + bong(76, 106, 28, 4) + h


def ao_tang():
    V = VAI_GAI
    s = bong(0, 58, 96, 8)
    for i, (y, w) in enumerate(((38, 84), (20, 82), (2, 80))):
        d = f'M{-w} {y-12}Q{-w-8} {y+4} {-w} {y+18}H{w}Q{w+8} {y+4} {w} {y-12}Z'
        s += vai(d, f'M-96 {y+8}H96V{y+20}H-96ZM{w-22} {y-14}H{w+10}V{y+20}H{w-14}Z', f'M{-w+6} {y+4}H{w-30}M{-w+20} {y-3}H10', V, w=2.4)
    mat_ = 'M-80 -10L-58 -40H62L80 -10Z'
    s += vai(mat_, 'M30 -41L52 -9H84L64 -42Z', 'M-50 -34Q-20 -24 -30 -12M14 -36Q6 -24 16 -12', V, w=2.4)
    s += P('M-22 -40L0 -14L24 -40H14L0 -24L-12 -40Z', V.bong, 1.8) + ''.join(L(f'M{x} {y}l4 3', 1, V.net) for x, y in ((-60, -18), (-44, -26), (40, -30), (52, -20), (-66, 8), (30, 12), (-20, 30), (56, 34)))
    # khăn tang và dây rơm
    s += vai('M-54 -52Q0 -68 54 -52L58 -38Q0 -54 -58 -38Z', 'M10 -62L58 -52L62 -36L10 -48Z', 'M-46 -46Q0 -60 46 -46', Mau('#FFFFFF', '#FBF8EE', '#D5CDBB', V.net), w=2.4)
    s += vai('M50 -50C74 -44 84 -20 80 6L68 2C70 -18 62 -34 46 -40Z', 'M66 -40C78 -20 76 -6 74 8H86V-44Z', 'M60 -42Q74 -22 74 2', Mau('#FFFFFF', '#FBF8EE', '#D5CDBB', V.net), w=2.3)
    rom = [(-70+i*3.4, 6+5*sin(i*.5)) for i in range(0, 22)]
    s += day_thung(rom, 9, Mau('#EBD59A', '#C9AE72', '#94793F', '#5F4A26')) + day_thung([(2, 6), (10, 20), (2, 34), (10, 48)], 8, Mau('#EBD59A', '#C9AE72', '#94793F', '#5F4A26'))
    return s + L('M8 50l-6 10M11 50v11M14 49l6 9', 1.6, '#94793F')


def do_dang():
    """Cái đó (ống tre thắt eo) nằm trước, tấm đăng (mành tre cắm nước) dựng sau."""
    s = bong(0, 94, 132, 9)
    # đăng
    for i in range(17):
        x = -118+i*13.4; y = -78+7*sin(i*.8)
        s += khoi(f'M{x-4} {y}L{x} {y-9}L{x+4} {y}V84H{x-4}Z', TRE, f'M{x+.6} {y-10}H{x+5}V86H{x+.6}Z', L(f'M{x-3} {y+44}H{x+3}M{x-3} {y+98}H{x+3}', 1.3, TRE.net), 1.9)
    for y in (-52, -10, 34):
        s += day_thung([(-124+i*13.4, y+(2 if i % 2 else -2)) for i in range(18)], 6)
    # đó
    d = 'M-84 -8C-66 -30 -30 -34 -4 -20C16 -10 24 -12 40 -20C58 -28 78 -18 82 0C78 18 58 28 40 20C24 12 16 10 -4 20C-30 34 -66 30 -84 8Z'
    nan = ''.join(L(f'M-84 {k*8:.1f}C-66 {k*30:.1f} -30 {k*34:.1f} -4 {k*20:.1f}C16 {k*10:.1f} 24 {k*12:.1f} 40 {k*20:.1f}C58 {k*28:.1f} 78 {k*18:.1f} 82 0', 1.7, TRE.net) for k in (-.72, -.44, -.16, .16, .44, .72))
    o = khoi(d, TRE, 'M-90 6C-40 22 20 4 88 6V40H-90Z', nan, 2.5)
    for x, r in ((-60, 27), (-30, 31), (0, 19), (22, 12), (46, 23)): o += L(f'M{x} {-r}Q{x+7} 0 {x} {r}', 6) + L(f'M{x} {-r}Q{x+7} 0 {x} {r}', 3, GAI.goc)
    o += E(-85, 0, 8, 12, TRE.bong, 2.4) + E(-85, 0, 4.6, 8, '#2E2218') + day('M80 -6Q98 -18 100 0Q98 12 80 6', 2.6, GAI.goc, 1.2)
    return s + G(o, 'translate(2 60) rotate(-7) scale(1.12)')


def que_boi():
    MAI = Mau('#C6A46A', '#927044', '#5F4530', '#3D2B20')
    s = bong(0, 68, 118, 9)
    # ống quẻ
    for i, (g, h) in enumerate(((-16, 0), (-8, 10), (0, 4), (9, 14), (17, 2))):
        s += G(khoi('M-4.5 -100Q0 -106 4.5 -100V0H-4.5Z', TRE, 'M1 -106H6V0H1Z', P('M-4.5 -92H4.5V-82H-4.5Z', LUA_DO.goc, 0) + L('M-1 -76V-60M1.6 -72V-64', 1.2, INK), 1.9), f'translate({-58+i*4-8} {22-h}) rotate({g})')
    s += son_mai('M-88 -22H-28V56Q-58 68 -88 56Z', 'M-46 -24H-26V66H-54Z', 'M-82 -10H-77V48H-82Z', trong=L('M-88 -8Q-58 4 -28 -8M-88 42Q-58 54 -28 42', 2, DONG.goc) + G(van_may(0, 0, 1, DONG.goc, 1.8), 'translate(-60 22)'), w=2.5) + L('M-88 -22Q-58 -10 -28 -22', 2.4)
    # mai rùa
    d = 'M-14 44C-14 6 10 -16 44 -16C80 -16 104 8 104 44Q44 60 -14 44Z'
    o = khoi('M-22 44Q44 74 112 44L106 56Q44 78 -16 56Z', MAI, 'M40 60H114V76H40Z', ''.join(L(f'M{x} 50v14', 1.4, MAI.net) for x in range(-6, 104, 14)), 2.4)
    luc = ''.join(P(p, 'none', 2, MAI.net) for p in ('M26 -2L62 -2L72 18L58 34H32L16 18Z', 'M26 -2L18 -14M62 -2L70 -14M72 18L104 22M16 18L-14 24M32 34L26 54M58 34L64 54'))
    o += khoi(d, MAI, 'M60 -20C84 10 70 40 20 56H110V-20Z', P('M30 2H52L46 12H26Z', MAI.sang, 0) + luc, 2.6)
    s += G(o, 'translate(4 0)')
    # ba đồng tiền
    for x, y in ((-34, 66), (0, 72), (32, 68)):
        s += E(x, y+2.5, 14, 6.6, DONG.bong, 2) + E(x, y, 14, 6.6, DONG.goc, 2) + P(f'M{x-4} {y}L{x} {y-2.2}L{x+4} {y}L{x} {y+2.2}Z', DONG.net, 1.2)
    return s


def kiem_go():
    D = Mau('#E6B078', '#C07F4C', '#8A5236', '#5A3225')          # gỗ đào
    s = go('M-8 -30L-9 -112L0 -132L9 -112L8 -30Z', 'M0 -133V-29H11V-133Z', 'M-5 -100V-60M-4 -50V-36M4 -90Q6 -70 4 -52', m=D, w=2.4) + L('M0 -124V-34', 1.5, D.net)
    s += go('M-26 -34Q-14 -28 0 -36Q14 -28 26 -34L22 -20Q0 -14 -22 -20Z', 'M0 -26L26 -34V-12H-22Z', m=D, w=2.3) + go('M-6 -18H6V30H-6Z', 'M1 -19H7V31H1Z', m=D, w=2.2)
    s += day_thung([(-6, -10), (6, -6)], 4.4) + day_thung([(-6, 0), (6, 4)], 4.4) + day_thung([(-6, 10), (6, 14)], 4.4)
    s += go('M-10 30Q0 24 10 30Q12 42 0 46Q-12 42 -10 30Z', 'M2 26Q8 38 -6 46H14V26Z', m=D, w=2.2) + day('M0 44V54', 2.4, '#E3B35A', 1) + tua(0, 50, 1.05, Mau('#F7DE95', '#E0B040', '#A87A2C', '#6E4E20'))
    return G(s + G(_bua(False, 1), 'translate(2 -66) rotate(-6) scale(.4)'), 'rotate(28)')


do('khung-cui', 'Khung cửi', (-168, -126, 336, 260), {'dap-1': khung_cui(0), 'dap-2': khung_cui(1)}, 1.35)
do('bep-lua', 'Bếp lửa', (-112, -112, 224, 192), {'to': bep_lua(True), 'nho': bep_lua(False)}, .8)
do('leu', 'Túp lều nhỏ', (-150, -122, 300, 238), leu(), 1.45)
do('riu', 'Rìu', (-76, -116, 204, 240), riu(), .52)
do('bo-cui', 'Bó củi', (-140, -76, 280, 142), bo_cui(), .8)
do('goi-com', 'Gói cơm nắm', (-114, -52, 228, 112), goi_com(), .3)
do('chen-com', 'Bát cơm', (-68, -112, 156, 168), chen_com(), .24)
do('chen-thuoc', 'Chén thuốc', (-68, -80, 136, 136), {'day': chen_thuoc(True), 'can': chen_thuoc(False)}, .24)
do('khan-lau', 'Khăn lau của ông quán', (-66, -74, 134, 150), khan_lau(), .34)
do('guong', 'Gương đồng', (-92, -106, 204, 222), guong(), .55)
do('ao-tang', 'Áo tang gấp', (-106, -74, 212, 144), ao_tang(), .4)
do('do-dang', 'Cái đó, cái đăng', (-142, -102, 284, 212), do_dang(), .8)
do('que-boi', 'Mai rùa và ống quẻ', (-126, -106, 252, 194), que_boi(), .42)
do('kiem-go', 'Kiếm gỗ', (-86, -132, 172, 246), kiem_go(), .72)
