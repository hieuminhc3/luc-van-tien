"""Binh khí, giáp, chiêng và tượng gỗ."""
from chat_lieu import *


def _duoi_ten(dai, lon=False):
    """Gốc tại chỗ cắm. Lông chuốt vát, bó chỉ ở hai đầu sống lông."""
    co = 1.28 if lon else 1
    long = ''
    for ben in (-1, 1):
        phien = vai('M6 0Q2 -6 -6 -9L-17 -10L-14 -7L-20 -10L-26 -10L-19 0Z',
                    'M-26 -11L-14 1H9V-1L-10 -3Z' if ben == 1 else 'M-28 -4L-1 -3H10V2H-28Z',
                    'M-12 -8L-5 -2M-21 -8L-15 -2M-4 -6L1 -2',
                    anh='M-12 -9L-6 -8L-1 -4Z' if ben == 1 else '', w=1.65)
        long += G(phien, f'scale(1 {ben})')
    long += P('M-25 -2H5V2H-25L-23 0Z', NGO_DONG.goc, 1.25)
    long += P('M-22 0H4V1.35H-23Z', NGO_DONG.bong, 0)
    for x in (-20, 4):
        long += P(f'M{x} -2.5h5v5h-5Z', TRAC.goc, 1.1) + L(f'M{x+2} -2l1 4', .9, GAI.goc)
    can = go(f'M{-dai} -2H-1Q1 0 -1 2H{-dai}Z', f'M{-dai} 0H1V3H{-dai}Z', m=NGO_DONG, w=1.7)
    can += L(f'M{-dai+12} -1H-8', .58, NGO_DONG.sang)
    return can + G(long, f'translate({-dai} 0) scale({co})')


def _cam(x, y, goc, k, dai=62):
    # Đảo mặt bắt sáng khi pháp tuyến của thân quay sang phải.
    mat = -1 if sin(radians(goc)) > cos(radians(goc)) else 1
    return G(_duoi_ten(dai), f'translate({x} {y}) rotate({goc}) scale({k}) scale(1 {mat})')


def mui_ten():
    bay = G(_duoi_ten(149, True), 'translate(76 0)')
    bay += kim_loai('M72 -10L105 0L72 10L77 3H70V-3H77Z', 'M69 0H108V12H69Z',
                    'M72 -10L105 0L81 -4ZM80 1L97 1L83 2Z', THEP,
                    trong=L('M77 -3L83 0L77 3M83 0H100', .9, THEP.net), w=2)
    bay += day_thung([(61, 0), (69, 0)], 5.6, GAI, 1.1)
    bay += P('M58 -3H62V3H58ZM70 -3H73V3H70Z', SON.goc, 1.2)
    dat = bong(0, 64, 76, 10)
    for x, y, goc, k, dai in ((-34, 60, 62, 1.15, 78), (44, 60, 106, 1.1, 74), (6, 64, 78, 1.15, 86)):
        dat += _cam(x, y, goc, k, dai)
        vun = khoi('M-11 3L-7 -1L-3 0L1 -4L6 -3L11 3Q3 5 -11 3Z', GAI, 'M2 -5L0 1L-9 4H12V-4Z',
                   L('M-5 1L-2 2M1 -2L4 -2', .9, GAI.sang), w=1.35, net=GAI.net)
        vun += P('M-16 5L-14 3L-12 5ZM12 1L14 -1L16 1Z', GAI.bong, .75, GAI.net)
        dat += G(vun, f'translate({x} {y}) scale({.82 if x == 44 else 1} 1)')
    return {'bay': G(bay, 'rotate(8)'), 'cam-dat': dat}


def mui_ten_tren_nguoi():
    vi_tri = ((20, 128, 24, .8), (8, 156, -8, .8), (38, 164, -14, .75),
              (98, 132, 158, .8), (104, 160, 186, .75), (78, 118, 128, .7, 54))
    return ''.join(_cam(*diem) for diem in vi_tri)


do('mui-ten', 'Mũi tên', (-116, -90, 232, 170), mui_ten(), .5)
do('mui-ten-tren-nguoi', 'Mũi tên trên người (lớp phủ)', (-90, -55, 290, 260), mui_ten_tren_nguoi(), 1)


def _dai_dong(y, k=1):
    nep = kim_loai('M-6 -3Q0 -5 6 -3V3Q0 5 -6 3Z', 'M1 -5V5H7V-5Z', 'M-4 -3H-2V3H-4Z', w=1.5)
    return G(nep, f'translate(0 {y}) scale({k})')


def _can_dai(mau, dau):
    can = son_mai(f'M-4 {dau}H4V121H-4Z', f'M0 {dau}H5V122H0Z',
                  'M-3 -58L-2 -54V-16L-3 -23ZM-3 73H-2V103L-3 95Z', mau, w=2)
    can += day_thung([(0, 16), (0, 44)], 8.2, GO_DO, 1)
    return can + _dai_dong(15, .9) + _dai_dong(45, .9) + _dai_dong(114, .9)


def _giao():
    can = _can_dai(SON, -94)
    can += kim_loai('M-5 116H5V123L3 126H-3L-5 123Z', 'M0 115H6V128H0Z', 'M-3 116H-1V123H-3Z', w=1.8)
    luoi = kim_loai('M0 -148C-5 -137 -12 -122 -10 -111L-5 -92H5L10 -111C12 -122 5 -137 0 -148Z',
                    'M0 -149V-90H12V-149Z', 'M0 -147Q-7 -113 -4 -99L-10 -115ZM8 -122L9 -111L5 -101ZM-6 -116L6 -125L6 -122L-6 -113Z', THEP,
                    trong=L('M0 -141V-93M-6 -110L-3 -101M6 -110L3 -101', 1, THEP.net), w=2.1)
    phat = vai('M-6 -87C-17 -74 -12 -62 -19 -51Q-13 -52 -10 -59L-11 -45L-6 -50L-3 -41Q3 -49 3 -55L6 -46L10 -55L16 -49'
               'C12 -63 18 -68 6 -87Z', 'M0 -86Q7 -65 -6 -48L-6 -39H19V-88ZM-7 -81Q-4 -61 -17 -50L-22 -47Z',
               'M-5 -81Q-7 -67 -11 -62M3 -80Q8 -71 7 -60M-2 -65L-5 -52M9 -70L11 -57',
               anh='M-4 -81Q-1 -68 -8 -60ZM-8 -79L-10 -66L-13 -61Z', w=2)
    return can + phat + luoi + _dai_dong(-90, 1.28) + _dai_dong(-84, 1.04) + dinh(0, -90, 2.3)


def _dai_dao():
    can = _can_dai(TRAC, -55)
    can += kim_loai('M-6 118H6L0 134Z', 'M0 117H7V135H0Z', 'M-5 119H-2L0 132Z', THEP, w=1.8) + _dai_dong(119)
    # Lưỡi mài bên trái, hai khấc ở sống đao, mây khắc chìm dọc rãnh.
    rach = L('M0 -60C-3 -86 2 -110 12 -131M4 -66Q4 -91 10 -106', 1.05, THEP.net)
    rach += G(van_may(0, 0, .59, THEP.net, 1.75), 'translate(14 -109) rotate(-75)')
    rach += dinh(12, -84, 2.3) + dinh(17, -95, 1.85)
    luoi = kim_loai('M-6 -50C-17 -90 -6 -127 13 -147Q15 -132 29 -129Q18 -120 31 -112L25 -105L29 -101Q18 -75 8 -50Z',
                    'M13 -148C4 -111 4 -93 5 -51H35V-149Z', 'M13 -147C-3 -111 -5 -83 -2 -52H-13V-149Z'
                    'M-4 -90L12 -104L11 -99L-4 -86ZM-4 -83L10 -96L10 -94L-4 -81ZM27 -102L12 -67L22 -99Z', THEP, trong=rach, w=2.25)
    chan = kim_loai('M-14 -56Q0 -53 14 -56L12 -49L7 -46L6 -40H-6L-7 -46L-12 -49Z',
                    'M2 -58V-38H17V-58Z', 'M-14 -55H10L-10 -52ZM-5 -48L-3 -48V-42H-5Z', w=2)
    chan += L('M-10 -51L0 -47L10 -51', 1.25, DONG.net)
    chan += E(0, -49, 4, 4, SON.bong, 1.35) + E(-1, -50, 1.8, 1.6, SON.sang)
    return can + luoi + chan + _dai_dong(-39)


def _kiem():
    luoi = kim_loai('M-7 -40L-6 -122L0 -138L6 -122L7 -40Z', 'M0 -139V-38H8V-139Z',
                    'M-7 -40L-6 -122L0 -138L-4 -119L-4 -40ZM-7 -83L7 -97V-92L-7 -78ZM-7 -74L7 -88V-86L-7 -72Z',
                    THEP, trong=L('M0 -129V-41M4 -117L5 -52', .9, THEP.net), w=2.1)
    day_treo = day('M0 17C-7 25 6 28 0 37', 2.2, SON.goc, .88) + dinh(0, 31, 2.8) + tua(0, 34, .92)
    can = son_mai('M-5 -34H5V9H-5Z', 'M0 -35H6V10H0Z', 'M-4 -30H-2V8H-4Z', TRAC, w=2)
    for y in (-26, -18, -10, -2):
        can += P(f'M-5 {y}l10 5v3l-10 -5Z', LUA_DO.goc, .85, TRAC.net) + L(f'M-4.2 {y+6}l8.4 -4.2', 1.55, GAI.goc)
    can += _dai_dong(6) + E(0, 14, 8, 7.5, DONG.goc, 2) + E(0, 14, 5, 4.5, TRAC.goc, 1, DONG.net) + dinh(0, 14, 3.6)
    chan = kim_loai('M-22 -41Q-14 -40 -7 -45L0 -49L7 -45Q14 -40 22 -41Q21 -32 10 -33L6 -29H-6L-10 -33Q-21 -32 -22 -41Z',
                    'M4 -49Q3 -34 -22 -37V-27H24V-49Z', 'M-22 -41Q-12 -39 0 -49L-6 -41Q-12 -37 -19 -38Z', w=2)
    for ben in (-1, 1):
        chan += G(L('M5 -36Q14 -35 15 -38Q15 -40 12 -39', 1.1, DONG.net), f'scale({ben} 1)')
    chan += P('M0 -45L6 -39L0 -32L-6 -39Z', SON.goc, 1.25, TRAC.net) + dinh(0, -39, 2)
    return luoi + day_treo + can + chan + _dai_dong(-29)


def binh_khi():
    dao, giao, kiem = _dai_dao(), _giao(), _kiem()
    bo_lai = bong(0, 106, 100, 9) + G(dao, 'translate(-6 84) rotate(72) scale(.68)')
    bo_lai += G(giao, 'translate(18 78) rotate(-74) scale(-.7 .7)') + G(kiem, 'translate(-30 90) rotate(98) scale(.7)')
    return {'dai-dao': dao, 'giao': giao, 'kiem': G(kiem, 'translate(0 40)'), 'bo-lai': bo_lai}


do('binh-khi', 'Binh khí', (-108, -152, 216, 292), binh_khi(), 1)


_DA_GIAP = Mau('#BCA478', '#867251', '#594939', '#423125')
_VANG = Mau('#FFE5A1', '#D9AC53', '#A16B37', '#734429')


def _vay_giap():
    # Hàng trên đè hàng dưới, vảy thu nhỏ dần ở hai sườn.
    vay = ''
    for i in range(11):
        for j in range(-5, 6):
            a = (j + (i % 2)*.5)*.206
            x, y = 73*sin(a), 35-10*i-8*(1-cos(a))
            toi_mau = x > 25 or y < -47 or x < -52
            m = _DA_GIAP
            la = P('M-7.6 -11H7.6V-2Q0 10 -7.6 -2Z', m.bong if toi_mau else m.goc, 1.28, m.net)
            la += P('M-7 -5Q-3 2 7 -3Q0 8 -7 -2Z', m.net if toi_mau else m.bong, 0)
            la += L('M-5 -2Q-3 0 -1 0', .82, m.goc if toi_mau else m.sang)
            vay += G(la, f'translate({x:.2f} {y:.2f}) rotate({-a*6:.2f}) scale({cos(a):.3f} 1)')
    return vay


def _giap_vai(ben):
    vai_ = ''
    for i in (2, 1, 0):
        # Từng phiến có gờ ép, viền đồng và đinh đầu tròn.
        la = 'M52 -54C71 -55 89 -43 93 -23Q73 -13 54 -23Z'
        if i:
            la = 'M56 -44L87 -40Q93 -34 94 -23Q76 -13 55 -23Z'
        toi_d = 'M72 -58Q87 -40 77 -15H96V-58Z' if ben < 0 else 'M62 -56Q77 -41 67 -16H96V-56Z'
        mat = khoi(la, _DA_GIAP, toi_d, w=2.1)
        mat += L('M57 -26Q74 -18 91 -26', 1.5, _VANG.goc)
        if not i:
            mat += L('M63 -50Q80 -48 87 -34', 1.3, _DA_GIAP.sang)
            mat += van_may(74, -35, .46, _VANG.goc, 2.25)
        vai_ += G(mat, f'scale({ben} 1) translate({3*i} {11*i})')
        vai_ += dinh(ben*(88+3*i), 11*i-29, 2.15)
    return vai_


def _ho_tam():
    guong = Mau('#FFFEF2', '#D8E1DF', '#92A2B0', '#4E5460')
    kinh = E(1, 2, 25, 25, _DA_GIAP.net)
    kinh += kim_loai('M0 -25A25 25 0 1 1 0 25A25 25 0 1 1 0 -25Z', 'M9 -28Q26 6 -24 17V26H26V-28Z',
                      'M-23 -3Q-21 -20 -5 -23L-9 -20Q-18 -16 -23 -3Z', _VANG, w=2.25)
    for a in range(0, 360, 45):
        kinh += dinh(round(21*sin(radians(a)), 2), round(21*cos(radians(a)), 2), 1.75, _VANG)
    kinh += kim_loai('M0 -17A17 17 0 1 1 0 17A17 17 0 1 1 0 -17Z',
                      'M6 -19Q17 5 -16 12V20H21V-19Z', 'M-14 -2Q-12 -13 1 -14Q-1 -9 -6 -9ZM-14 2L-11 0L-11 3L-14 5Z'
                      'M-6 15Q11 12 14 1Q12 13 -6 15Z', guong, w=2)
    return G(kinh, 'translate(0 -12)')


def giap():
    # Lót đỏ ở mặt sau cổ và dưới tà. Bảy tấm che đùi xoè theo gấu áo.
    lot = vai('M-40 -68Q0 -77 40 -68V-32H-40Z', 'M-40 -70Q0 -67 40 -70V-32H-40Z', m=TRAC)
    lot += vai('M-60 34H60L79 91Q0 106 -79 91Z', 'M-65 35H61L79 90Q0 101 -80 90Z', w=2.4)
    ta = ''
    for i in range(-3, 4):
        x = 19.5*i
        y = 44-.53*i*i
        tam = 'M-10 0H10L11.4 45Q0 55 -11.4 45Z'
        toi_d = 'M-13 0H13V13H-13ZM5 0L4 47L-12 44V52H14V0Z' if i < 2 else 'M-12 0H13V51H-12Z'
        mat = khoi(tam, _DA_GIAP, toi_d, w=1.95)
        mat += L('M-8 15L-9 42Q0 49 9 42L8 15', 1, _DA_GIAP.net)
        mat += L('M-8 44Q0 50 8 44', 1.1, _VANG.goc)
        mat += dinh(0, 36, 3.1, _VANG)
        mat += L('M-4 15V20M4 15V20', 2.8, _DA_GIAP.net) + L('M-4 15V20M4 15V20', 1.4, GAI.goc)
        ta += G(mat, f'translate({x} {y}) rotate({-i*3.5})')
    than = 'M-39 -68C-26 -48 26 -48 39 -68L65 -51Q55 -10 63 40Q0 50 -63 40Q-55 -10 -65 -51Z'
    ao = hop(than, _DA_GIAP.bong, _vay_giap())
    for ben in (-1, 1):
        day_da = P('M40 -67L50 -61Q46 -33 21 -19L16 -27Q35 -42 40 -67Z', TRAC.goc, 1.65)
        day_da += L('M45 -58Q41 -40 22 -25', 1, _VANG.goc)
        day_da += day('M62 -52Q53 -18 59 34', 5.8, TRAC.goc, 1.2)
        ao += G(day_da, f'scale({ben} 1)') + dinh(ben*40, -46, 2.75)
    co = 'M-39 -68C-27 -47 27 -47 39 -68'
    ao += day(co, 8.5, SON.goc, 1.8)
    ao += L('M6 -56Q28 -57 39 -68', 4.8, SON.bong)
    ao += L('M-36 -69C-23 -52 23 -52 36 -69', 1.25, LUA_DO.sang)
    dai = 'M-63 37Q0 48 63 37'
    lung = day(dai, 14, TRAC.goc, 1.9)
    for y in (-4, 4):
        lung += G(L(dai, 1.55, _VANG.goc), f'translate(0 {y})')
    for x in (-55, -29, 29, 55):
        lung += dinh(x, round(42.5-5.5*(x/63)**2, 2), 2.05)
    lung += E(0, 42, 15, 11.5, _VANG.goc, 2.15) + E(0, 42, 11.5, 8.25, TRAC.bong, 1.2, DONG.net)
    lung += P('M-10 42Q-3 40 0 35Q3 40 10 42Q3 44 0 49Q-3 44 -10 42Z', _VANG.goc, 0) + dinh(0, 42, 3)
    return bong(0, 96, 92, 9) + lot + ta + _giap_vai(-1) + _giap_vai(1) + ao + _ho_tam() + lung


do('giap', 'Giáp', (-114, -84, 228, 196), giap(), .75)


def _gia_chieng():
    gia = ''
    for x in (-76, 76):
        chan = go('M-6 -97H6V103H-6Z', 'M1 -98H7V105H1ZM-6 -90H6V-68L-6 -72Z',
                  'M-3 -57Q-1 -42 -3 -13M-2 6L-3 42M-3 65V83M3 13Q5 31 3 56', w=2.35)
        chan += go('M-7 91H7Q8 100 18 103L20 110H-20L-18 103Q-8 100 -7 91Z',
                   'M0 89L6 103H22V113H-21V106H0Z', m=TRAC, w=2.35)
        chan += L('M-16 105H16', 1.35, GO_DO.sang)
        for y in (-63, 75):
            chan += G(P('M-7 -4H7V4H-7Z', TRAC.bong, 1.6) + mong(0, 0, .77), f'translate(0 {y})')
        chan += G(P('M-7 -4H7V4H-7Z', TRAC.goc, 1.6) + L('M-6 -1H6', 1.3, DONG.goc), 'translate(0 91)')
        gia += G(chan, f'translate({x} 0)')
        gia += G(_dai_dong(-97, 1.21), f'translate({x} 0)')
    for ben in (-1, 1):
        chong = go('M43 -81Q66 -75 70 -51H73V-82Z', 'M50 -76H74V-82H50Z', m=TRAC, w=2)
        chong += L('M61 -74Q68 -75 68 -66', 1.3, DONG.goc)
        gia += G(chong, f'scale({ben} 1)')
    xa = 'M-101 -99Q-91 -91 -73 -92H73Q91 -91 101 -99L98 -85Q93 -78 74 -78H-74Q-93 -78 -98 -85Z'
    gia += son_mai(xa, 'M-102 -93Q-94 -83 -73 -83H72Q91 -82 103 -96V-76H-102Z',
                   'M-100 -96Q-91 -88 -73 -89H66L-76 -87Q-94 -87 -100 -96Z')
    gia += L('M-96 -88Q-88 -81 -73 -81H73Q88 -81 96 -88', 1.35, DONG.goc)
    for ben in (-1, 1):
        gia += G(van_may(45, -86, .54, _VANG.goc, 2.1), f'scale({ben} 1)')
        gia += dinh(ben*92, -87, 3) + G(mong(0, 0, 1.15, TRAC), f'translate({ben*76} -85)') + dinh(ben*76, -85, 2.4)
    return gia + P('M-11 -85L0 -91L11 -85L0 -79Z', TRAC.goc, 1.15) + dinh(0, -85, 4)


def chieng():
    gia = _gia_chieng()
    for ben in (-1, 1):
        gia += day_thung([(ben*23, -80), (ben*27, -37)], 4.5, GAI, 1.15)
        for x in (19.5, 23, 26.5):
            gia += day(f'M{ben*x} -92l{ben*1.5} 14', 3, GAI.goc, .83)
            gia += L(f'M{ben*x} -91l{ben*.4} 3', 1.15, GAI.sang)
        gia += G(_dai_dong(0, .86), f'translate({23.6*ben} -76)')
    # Thành đúc lùi về bên phải. Ba gờ tiện đồng tâm bao quanh núm chiêng.
    mat = E(3, 12, 60, 60, DONG.bong, 2.5)
    mat += E(0, 10, 58.5, 58.5, _VANG.goc, 2.4) + E(0, 10, 55, 55, DONG.bong, 1.35, DONG.net)
    mat += L('M-56 10A56 56 0 0 1 -12 -45M6 66A56 56 0 0 0 46 42', 1.9, _VANG.sang)
    dong = Mau('#FFE5A3', '#DFB664', '#B77D43', '#764328')
    mat += kim_loai('M0 -41A51 51 0 1 0 0 61A51 51 0 1 0 0 -41Z',
                    'M22 -44C56 -10 14 57 -51 29V66H55V-44Z',
                    'M-48 6Q-44 -19 -32 -24L-33 -20Q-42 -12 -48 6ZM43 27Q37 49 5 57Q29 48 43 27Z',
                    dong, w=1.42, net=dong.net)
    for r in (42, 37, 26, 22):
        mat += E(0, 10, r, r, 'none', .95, '#986335')
    for a in range(0, 360, 45):
        mat += G(P('M-5 -39.5L0 -42L5 -39.5L0 -37Z', DONG.net, 0), f'translate(0 10) rotate({a})')
    mat += E(2, 13, 18.5, 18.5, DONG.bong)
    mat += kim_loai('M0 -8A18 18 0 1 1 0 28A18 18 0 1 1 0 -8Z',
                    'M8 -10C23 12 -7 25 -20 11V30H21V-10Z',
                    'M-14 8Q-11 -6 2 -4L-2 0Q-8 0 -10 7ZM-14 11L-11 10L-11 13L-14 14Z', _VANG, net=DONG.net, w=1.7)
    for x in (-28, 28):
        mat += E(x, -29, 4, 4, TRAC.net, 1.25, DONG.net)
        mat += day_thung([(x*.955, -43.5), (x, -29)], 4.8, GAI, 1)
        mat += G(_dai_dong(0, .68), f'translate({x*.955} -43.5)')
    dui = go('M-3 0H3V55Q0 58 -3 55Z', 'M0 0H4V58H0Z', 'M-1 13V30', NGO_DONG, w=2)
    dui += day_thung([(0, 9), (0, 23)], 7, GAI, 1) + _dai_dong(52, .74)
    dau = vai('M-11 -2C-11 -15 11 -15 11 -2V3C11 14 -11 14 -11 3Z', 'M1 -13Q14 2 -11 5V13H13V-13Z',
              'M-11 -4Q0 -1 11 -4M-11 2Q0 5 11 2', anh='M-8 -5Q-6 -10 -1 -9L-5 -5Z', w=2.15)
    mat += E(28, 47, 11, 11, DONG.net, them='opacity=".4"')
    return bong(0, 112, 95, 8) + gia + mat + G(dui + dau, 'translate(26 45) rotate(-41)')


do('chieng', 'Chiêng', (-110, -112, 220, 238), chieng(), .95)


_MUC = '#605139'
_NUI = Mau('#D3D1A1', '#A7AF82', '#76856A', '#505E4B')


def _son_thuy(x, y, k):
    # Ba lớp đỉnh, sườn núi và thông già vẽ bằng mực lục.
    day_nui = P('M-32 9L-24 1L-21 0L-16 -8L-7 -1L4 -6L13 1L19 -6L29 7Z', '#BFC398', .9, _NUI.net)
    dinh_nui = 'M-22 10L-14 2L-9 -9L-5 -11L0 -21L4 -19L10 -7L13 -4L16 3L25 9Z'
    if x in (-74, 77, -57, -73):
        dinh_nui = 'M-22 10L-12 -3L-7 -5L-3 -16L1 -17L4 -12L9 -11L11 -5L15 -3L17 5L25 9Z'
    day_nui += khoi(dinh_nui, _NUI,
                     'M0 -21L2 -7L-1 -4L4 -5L8 5L3 2L9 10H26V-21Z',
                     L('M-8 -6L-13 4M-2 -12L-4 -4L-8 0M7 -6L11 3M12 1L15 6', .9, _NUI.net),
                     w=1.22, net=_NUI.net)
    day_nui += P('M-33 10L-25 7L-22 8L-15 6L-11 7L-4 1L3 6L10 4L14 8L19 7L28 11Z', '#B5B78A', .96, _NUI.net)
    day_nui += L('M-28 13H-11M-7 13H0M8 14H20M-15 9L-6 8M1 8L9 9', .83, '#7D794F')
    for a, b, c in ((-23, 8, 1), (-18, 10, .7), (21, 11, .8), (25, 11, 1.2)):
        cay = L('M0 0V-10M-2 -6L0 -5L3 -8', .85, _NUI.net)
        cay += P('M-4 -4L-1 -8H-3L0 -13L3 -8H1L4 -5Z', _NUI.net, 0)
        day_nui += G(cay, f'translate({a} {b}) scale({c})')
    return G(day_nui, f'translate({x} {y}) scale({k})')


def _dia_hinh():
    nuoc, bo = '#93B9B0', '#446E6A'
    bien = 'M137 -104L138 -84Q121 -77 130 -64L123 -55L127 -50L121 -41L133 -38Q142 -23 124 -17L118 -2L124 6'
    bien += 'L119 14L127 26L116 34L112 47L119 55L116 70L109 75L117 84L113 104H180V-104Z'
    nen = P(bien, nuoc, 1.3, bo)
    nen += L('M148 -88Q130 -77 136 -64L130 -55L132 -50M133 -45Q153 -31 139 -18L130 -12L126 -3L131 5'
             'M134 26L125 36L120 47L126 55M125 69L123 74L126 84L121 94', .8, '#D5DBB8')
    for x, y in ((146, -70), (143, -52), (151, -20), (137, 13), (143, 44), (145, 62), (142, 81)):
        nen += G(L('M-9 0q4 -4 8 0t8 0M-5 4q4 -4 8 0t8 0', .85, bo), f'translate({x} {y})')
    for x, y in ((151, -33), (144, 30), (132, 37)):
        nen += G(P('M-4 2L-1 -4L4 -1L2 3Z', _NUI.goc, .9, bo) + L('M-5 5H3', .8, bo), f'translate({x} {y})')
    # Lòng sông mở dần ở cửa biển, chừa nền giấy cho chữ dưới bờ nam.
    song = 'M-174 34C-126 18 -116 55 -69 49S-4 66 34 60S76 65 100 61Q115 59 119 55'
    song += 'L116 70Q104 75 84 73C52 70 39 76 12 72S-33 56 -65 59C-121 64 -126 30 -174 43Z'
    nen += P(song, nuoc, 1.26, bo)
    nen += L('M119 55L116 70', 2, nuoc) + L('M115.5 51L119 55L116 56.9M110.5 71L116 70L109 75', 1.25, bo)
    nen += L('M-162 35q15 -4 26 2M-115 46l10 4M-87 54h17M-44 54q11 0 19 4M1 65q14 4 25 2M46 64h14M98 66q11 0 22 -5',
             1.22, '#DDE2C5')
    nen += L('M-81 56H-64M-36 58L-25 61M21 70H34M63 69H71M107 70L119 67', .84, bo)
    for diem in ((-128, -64, 1.08), (-74, -69, .63), (-11, -69, .9), (77, -55, 1.34),
                 (-142, -20, .53), (-57, 30, .7), (4, 35, 1.02), (-73, 80, .7)):
        nen += _son_thuy(*diem)
    for x, y, k in ((-145, -38, .7), (-50, -82, .65), (33, -69, .81), (109, -80, .67), (-92, 23, .54), (-23, 81, .75)):
        nen += van_may(x, y, k, '#B69863', 1.4)
    # Thuyền buồm ngoài khơi.
    thuyen = P('M-11 0Q-1 2 10 -1L6 4H-6Z', '#9C6242', .95, _MUC) + L('M0 0V-17', 1.15, _MUC)
    thuyen += P('M-1 -15Q-9 -12 -9 -3L-1 -2ZM2 -13L8 -4L2 -3Z', GIAY_NGA.sang, .86, _MUC)
    thuyen += L('M-5 -10L-1 -9M-7 -7L-1 -6M-11 6H5M8 6H12', .8, bo)
    return nen + G(thuyen, 'translate(146 3) scale(.86)')


def _la_ban():
    la = E(0, 0, 15, 15, '#F0DDB0', 1.4, _MUC) + E(0, 0, 12, 12, 'none', .85, _MUC)
    for a in range(0, 360, 45):
        la += G(L('M0 -12V-15', 1, _MUC), f'rotate({a})')
    la += P('M-18 0L0 -4L18 0L0 4Z', GAI.goc, 1, _MUC)
    la += P('M0 -19L4 0L0 19L-4 0Z', SON.goc, 1.1, _MUC) + P('M-3 0H3L0 16Z', CHAM.goc, 0)
    la += P('M0 -15L-3 0L0 15Z', GIAY_NGA.sang, 0)
    return G(la + dinh(0, 0, 2.9), 'translate(-140 69)')


def _truc_cuon(x):
    truc = go('M-7 -110Q0 -113 7 -110V110Q0 113 -7 110Z', 'M1 -112V112H8V-112Z',
              'M-2 -81V-53M-1 -25Q-3 2 -1 14M4 34V76M-2 53V86', TRAC, trong=L('M-4 -92V94', 1.3, GO_DO.sang), w=2.2)
    for ben in (-1, 1):
        boc = kim_loai('M-5 106H5V117L3 119H-3L-5 117Z', 'M1 105H6V121H1Z', 'M-4 111H-2V117H-4Z', w=1.6)
        boc += son_mai('M-8 95H8V110H-8Z', 'M1 94H9V112H1Z', 'M-6 96H-4V109H-6Z', w=1.8)
        boc += L('M-7 98H7M-7 107H7', 1.3, _VANG.goc) + dinh(0, 102.5, 3)
        truc += G(boc, f'scale(1 {ben})')
    return G(truc, f'translate({x} 0)')


_VO = Mau('#BB8354', '#865337', '#5E382E', '#472820')
_MOC = Mau('#EBC18B', '#C28653', '#8F553D', '#663925')
_TOC = Mau('#CB8E57', '#995D3B', '#67392B', '#4B281F')


def _go_tron():
    """Giữ cùng thớ dọc, vết nứt và mắt gỗ trên đoạn gốc còn vỏ."""
    vo = ('M-46 -91H46V103C42 112 -41 112 -46 103Z')
    tho = ('M-41 -90Q-38 -61 -41 -29T-41 41M-40 53L-41 83L-39 106M-37 -50Q-32 -28 -35 -4T-35 35L-32 59'
           'M-27 -89Q-22 -58 -26 -35T-24 33M-26 18L-24 40Q-27 66 -23 113M-21 68L-22 88L-19 103'
           'M-9 -74Q-7 -28 -13 -15C-19 10 -10 44 -14 76M-8 94L-7 110M-4 -90Q2 -39 -6 -17C-10 6 -4 36 -8 57'
           'M7 -84Q12 -44 8 0T10 69L8 103M13 84L15 110M21 -90L20 -53L24 -31Q29 19 24 71M34 57Q30 99 32 110'
           'M37 -91L35 -58L38 -5M41 -33Q39 -3 41 35T39 95')
    mat = P('M-25 108L-20 96L-17 98L-13 83L-14 101L-19 100L-22 111ZM29 -81L28 -36L32 -48Z', _VO.net, 0)
    mat += L('M-36 -5L-37 32M-28 54L-29 83M-18 -69Q-17 -41 -20 -30M-1 86L1 105M15 -35L16 18', 1.2, _VO.sang)
    mat += L('M25 -49L22 -6Q28 28 25 51M35 -16L36 31M31 59Q29 84 32 107M36 78L35 96', .95, _VO.net)
    mat += L('M-8 -40C-9 -9 -24 1 -23 15C-21 29 -12 33 -12 49M-2 -8Q-2 21 -10 34', 1.25, _VO.net)
    mat += E(-14, 13, 6, 12, _VO.bong, 1.3, _VO.net) + E(-14, 14, 3, 7, _VO.net)
    mat += L('M-19 21Q-15 32 -10 24', 1.45, _VO.sang)
    return go(vo, 'M10 -95Q21 -26 14 41L18 112H50V-95ZM-50 -92L-42 -92L-43 111H-49Z', tho, _VO, trong=mat)


def _mat_cat(y):
    mat = E(0, y, 46, 13, _MOC.goc, 2.3) + E(0, y, 42, 11, '#E0AA70', 1.35, _MOC.net)
    van = ''
    for i in range(1, 5):
        van += E(-5+i, 0, i*8.85, i*2.23, 'none', .82, '#AD6B3D')
    van += P('M-42 0L-23 -1L-27 0L-11 1L-30 1ZM16 11L9 5L15 7L12 3L20 10Z', _MOC.net, 0)
    return mat + G(van, f'translate(0 {y})')


def _pha_thao():
    vien = 'M-44 82L-41 16L-35 -11L-23 -25L-36 -41L-38 -71L-31 -95L-16 -101L23 -101L31 -97L35 -81L36 -46L24 -24L37 -9L41 24L44 82Q1 93 -44 82Z'
    mat = P('M-39 -72L-31 -95L-16 -102L23 -101L12 -88L-6 -90L-18 -83Z', _MOC.sang, 0)
    mat += P('M-37 -71L-20 -79L-28 -60L-27 -44L-20 -28L-36 -38ZM-37 -5L-19 -23L-26 10L-36 23Z', '#D9A36A', 0)
    mat += P('M-38 -71L-18 -83L-6 -90L12 -88L32 -67L12 -72L-2 -65L-21 -69L-31 -54ZM-32 -44L-8 -31L26 -39L26 -24L-23 -25Z', _MOC.bong, 0)
    mat += P('M-37 21L-5 12L28 16L16 34L4 29L-23 35ZM-17 -24L-3 -6L12 -24Z', _MOC.bong, 0)
    mat += P('M-31 25L-26 36L-36 90L-46 90ZM-4 32L-7 89L-14 89ZM19 33L14 86H25Z', '#A56943', 0)
    mat += L('M-34 -71L-12 -79L-4 -90M-25 -54L-20 -66L-3 -61L14 -66M-7 -62L-10 -39L-5 -32M-35 -44L-17 -32L-7 -30L13 -34'
             'M-23 -25L24 -24M-32 -7L-26 8L-12 14M32 -10L17 10L5 16M-36 21L-21 32L4 28L17 35L38 21M-4 31L-8 86', 1.3, _MOC.net)
    for x, y, a in ((-28, -82, 32), (24, -70, -33), (-22, 6, -9), (31, 11, 18), (-19, 60, 14), (28, 77, -6)):
        mat += G(P('M0 0L3 -14L6 -12L4 -1ZM-4 -1L-3 -8L-1 -11L-2 -1Z', '#E8B67B', 0), f'translate({x} {y}) rotate({a})')
    mat += L('M-26 42Q-29 56 -28 68M-33 62L-35 76M1 44L-1 63M4 59V76M15 47Q15 67 19 75'
             'M-12 -56L-14 -47M10 -61L9 -46M-9 -10L-11 5', .86, '#A56943')
    return khoi(vien, _MOC, 'M14 -104L11 -85L19 -65L15 -35L27 -26L20 -17L28 6L16 34L28 90H46V-104Z', mat)


def _dam_go():
    vun = ''
    for x, y, goc, k in ((-59, 99, 13, 1), (57, 102, -17, .88), (63, 89, -4, 1.12), (-47, 110, -9, .58)):
        dam_ = P('M-9 0L-3 -5L7 -2L9 2L2 3Z', _MOC.sang, 1.25, _MOC.net) + P('M-9 0L5 0L7 -2L9 2L2 3Z', _MOC.bong, 0)
        vun += G(E(0, 3, 9*k, 1.8*k, _VO.net, them='opacity=".28"'), f'translate({x} {y}) rotate({goc})')
        vun += G(dam_, f'translate({x} {y}) rotate({goc}) scale({k})')
    return vun


def _ao_tuong(xong):
    # Tay áo vòng vào giữa, hai bàn tay xếp lên nhau trước đai.
    dang = ('M-14 -34Q-14 -25 -22 -22C-38 -17 -40 6 -35 23L-41 80C-31 89 24 91 41 80L34 24'
            'C40 10 39 -16 22 -22Q14 -25 14 -34Z')
    van = L('M-31 72L-27 52M-24 59L-21 40M20 50L22 63M-2 66Q0 74 -1 78M-5 44L-7 62M4 32L5 42', .89, '#A56943')
    van += P('M-21 16L-35 29L-40 78L-27 39L-13 30L-19 82L-8 35L6 25L15 86L16 37L36 28L32 13Z', _MOC.bong, 0)
    van += L('M-11 28Q-10 55 -16 86M9 23Q8 46 14 86M31 64L35 81', 1.25, _MOC.net)
    # Áo trong cổ tròn thấp, hai nẹp đối khâm chạy thẳng xuống sau tay áo.
    co = P('M-11 -31H11V-18Q0 -10 -11 -18Z', _MOC.bong, 0)
    co += P('M-11 -20Q0 -11 11 -20V-17Q0 -8 -11 -17Z', _MOC.sang, 1.1, _MOC.net)
    for ben in (-1, 1):
        nep_ao = P('M9 -31H15V11H9Z', '#DDA46A', 1.38, _MOC.net)
        if xong:
            nep_ao += L('M12 -22V-4', 1.35, _MOC.bong, 'stroke-dasharray="1 3"')
        co += G(nep_ao, f'scale({ben} 1)')
    than = khoi(dang, _MOC, 'M17 -31L21 11L25 88H45V-36H17Z', van + co)
    # Chốt cài chạm nổi hình thoi.
    than += L('M-9 -6H9', 2.35, _MOC.net)
    than += P('M-4.5 -6L0 -10L4.5 -6L0 -2Z', _MOC.sang, 1.35, _MOC.net)
    than += P('M-26 10Q0 17 26 10V21Q0 29 -26 21Z', _TOC.goc, 1.65, _MOC.net)
    if xong:
        than += L('M-38 74Q-6 85 38 75M-39 78Q-6 89 39 79M-9 27L-13 77M7 26Q7 57 11 77', 1.3, _MOC.net)
        than += L('M0 18Q2 31 0 47', 3.1, _MOC.net) + L('M0 18Q2 31 0 47', 1.75, _MOC.sang)
        than += G(canh_sen(0, 0, 8, 12, _MOC), 'translate(0 45) rotate(180)')
        than += van_may(-26, 69, .47, _MOC.net, 1.93) + van_may(26, 69, .47, _MOC.net, 1.93)
    for ben in (-1, 1):
        nep = L('M31 10Q26 17 20 20M31 -12Q32 -10 33 -7', 1.2, _MOC.net)
        if xong:
            nep += L('M17 -1C22 4 22 19 15 25M34 -3Q31 4 25 5', 1.2, _MOC.net)
            nep += L('M14 1Q18 8 15 17', 1.4, _MOC.sang)
        tay = 'M25 -19C40 -9 41 16 31 23Q22 29 10 27C16 15 13 3 8 -2Q19 -2 25 -9'
        bong_tay = 'M8 6Q35 22 39 -10V30H9Z' if ben < 0 else 'M8 -1L16 8Q36 4 32 -17H42V30H8Z'
        ong = khoi(tay, _MOC, bong_tay, nep, w=1.75, net=_MOC.net)
        ong += P('M9 -2Q21 10 10 27L5 10Z', _TOC.bong, 1.23, _MOC.net)
        than += G(ong, f'scale({ben} 1)')
    than += P('M-12 5Q-2 1 8 7L9 12Q5 16 -10 13Z', _MOC.goc, 1.55, _MOC.net)
    than += P('M11 3Q4 4 0 1Q-7 0 -11 6Q-6 11 11 9Z', '#DA9F66', 1.55, _MOC.net)
    if xong:
        than += L('M-9 5Q-4 8 0 7M-7 4Q-4 5 -2 5M-7 11L0 12', .88, _MOC.net)
        than += hoa_mai(0, 19, 5.7, _MOC.sang, _MOC.net, _TOC.net)
    return than


def _dau_tuong(xong):
    toc = ''
    for ben in (-1, 1):
        bui = khoi('M-11 1C-12 -16 9 -16 11 -3Q14 12 0 13Q-11 11 -11 1Z', _TOC,
                   'M0 -14Q13 2 -12 6V15H14V-14Z', w=2.1)
        if xong:
            bui += L('M-7 2Q-7 -7 1 -8M-4 6Q-4 -2 5 -5M0 9Q1 2 8 0', 1.1, _TOC.net)
            bui += L('M-8 -2Q-6 -7 -2 -8', 1.2, _TOC.sang)
        toc += G(bui, f'translate({18*ben} -89)')
    toc += khoi('M0 -91C-27 -91 -37 -69 -30 -48Q-27 -35 -18 -30H18Q34 -43 31 -65C29 -79 15 -91 0 -91Z',
                _TOC, 'M3 -93Q15 -66 -35 -48V-26H35V-95Z')
    for x in (-26, 26):
        toc += E(x, -48, 5, 7, _MOC.goc, 1.55, _MOC.net)
        if xong:
            toc += E(x, -40, 2.45, 3.1, _MOC.sang, 1.1, _MOC.net)
    mat = ('M-26 -57Q-27 -32 0 -26Q27 -32 26 -57L23 -70Q9 -71 0 -81Q-8 -71 -23 -70Z')
    khac = L('M-21 -60L-22 -54M-19 -44L-17 -40M11 -66L12 -61M-10 -66L-11 -63', .65, '#B3754B')
    if xong:
        for ben in (-1, 1):
            mi = P('M5 -57Q12 -63 19 -57Q13 -60 5 -55ZM5 -51Q13 -47 19 -52Q13 -44 5 -51Z', _TOC.net, .53, _TOC.net)
            mi += L('M8 -47Q12 -45 15 -47', .95, '#E2AA74')
            khac += G(mi, f'scale({ben} 1)')
        khac += P('M1 -49L4 -44L0 -42L2 -45Z', _MOC.bong, 0) + L('M-2 -43L0 -42L3 -43', .93, _MOC.net)
        khac += L('M-6 -37Q0 -33 6 -37', 1.34, _TOC.net) + L('M-2 -33Q0 -32 2 -33', .95, _MOC.sang)
    else:
        khac += P('M-21 -56L-10 -60L2 -59L13 -61L21 -57L3 -57L4 -45L0 -43L1 -57Z', '#B4794A', 0)
        khac += L('M-15 -44L-12 -38M-12 -46L-10 -43M9 -40L12 -45', .9, '#AC7049')
    toc += khoi(mat, _MOC, 'M-30 -62Q-16 -59 -2 -73L14 -64Q29 -41 -7 -26H29V-82H-30Z', khac, w=1.75, net=_TOC.net)
    if xong:
        for ben in (-1, 1):
            loi = L('M3 -86Q8 -76 23 -74M11 -85Q19 -79 23 -79M20 -73Q29 -66 28 -56', 1.18, _TOC.net)
            toc += G(loi, f'scale({ben} 1)')
        toc += L('M-22 -79Q-15 -87 -5 -87M-19 -77L-14 -80', 1.65, _TOC.sang)
        toc += G(canh_sen(0, 0, 8, 13, _TOC), 'translate(-21 -74) rotate(-32)')
        toc += hoa_mai(-23, -71, 7.6, _MOC.sang, _MOC.net, _TOC.goc)
    return toc


def khuc_go_buc_tuong():
    bong_de = bong(0, 112, 70, 8)
    vo = _go_tron()
    de = bong_de + cat_vien('M-50 84H50V114H-50Z', vo) + _mat_cat(84)
    return {'1-khuc-go': bong_de + vo + _mat_cat(-91),
            '2-pha-thao': de + _pha_thao() + _dam_go(),
            '3-thanh-hinh': de + _ao_tuong(False) + _dau_tuong(False),
            '4-hoan-thien': de + _ao_tuong(True) + _dau_tuong(True)}


do('khuc-go-buc-tuong', 'Khúc gỗ, tượng', (-86, -116, 172, 240), khuc_go_buc_tuong(), .8)
