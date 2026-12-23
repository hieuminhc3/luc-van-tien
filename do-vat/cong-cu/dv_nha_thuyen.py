"""Đồ dùng trong nhà, ngư cụ, thuyền và kiệu."""
from math import atan2, degrees, hypot

from chat_lieu import *


def _diem(x, y):
    return f'{x:.2f} {y:.2f}'


def _noi(ds):
    return 'M' + 'L'.join(_diem(x, y) for x, y in ds)


def _cung(a, b, c, d, n=32):
    ds = []
    for i in range(n+1):
        t = i/n
        u = 1-t
        ds.append(tuple(u**3*x + 3*u*u*t*y + 3*u*t*t*z + t**3*v for x, y, z, v in zip(a, b, c, d)))
    return ds


def _ben(ds, rong=9, vien=1.65, truc=None):
    """Hai tao dây xoắn. Xoay nét phân tao theo tiếp tuyến và lùi màu ở nửa vòng xa."""
    d = truc or _noi(ds)
    mat = '#CFA36B'
    sang_ = '#F1D69C'
    hinh = day(d, rong, GAI.bong, vien)
    hinh += L(d, rong*.72, mat)
    vet = P('M-4 4.8C-1.2 3.8 1 -3 1 -4.8L3 -4.8Q1 3 -4 4.8Z', GAI.net, 0)
    vet += P('M-3 -3Q-1 -4 0 -3Q-2 .5 -4 1Z', sang_, 0)
    buoc = .78*rong
    if hypot(ds[0][0]-ds[-1][0], ds[0][1]-ds[-1][1]) < .01:
        dai = sum(hypot(x-a, y-b) for (x, y), (a, b) in zip(ds, ds[1:]))
        buoc = dai/round(dai/buoc)
    le = buoc/2
    for (x, y), (a, b) in zip(ds, ds[1:]):
        dx, dy = a-x, b-y
        dai = hypot(dx, dy)
        while le < dai:
            tam = _diem(x+le*dx/dai, y+le*dy/dai)
            hinh += G(vet, f'translate({tam}) rotate({degrees(atan2(dy, dx)):.2f}) scale({rong/10})')
            le += buoc
        le -= dai
    return hinh


def day_troi():
    hinh = bong(0, 48, 84, 8)
    for y, a in ((22, 62), (9, 60), (-4, 59)):
        ds = [(a*cos(radians(g)), y+23*sin(radians(g))) for g in range(0, 361, 2)]
        hinh += _ben(ds[135:] + ds[1:136])
        sau = _noi(ds[90:])
        hinh += L(sau, 9.2, '#41202A', 'opacity=".24"')
    # Chặn đầu trong bằng ba vòng chỉ gai buộc ngang cả bó.
    for x in (-44, -39, -34):
        hinh += _ben(_cung((x-3, 7), (x+4, 6), (x+10, 35), (x+5, 45)), 4.3, .95)
    hinh += _ben([(-38, 26), (-28, 20)], 3.5, 1)
    duoi = _cung((52, 12), (78, 15), (85, 33), (67, 45))
    duoi += _cung((67, 45), (53, 55), (71, 63), (87, 57))[1:]
    for d in ('M83 58Q90 58 96 51', 'M84 58Q88 55 99 58', 'M83 59Q91 58 96 64'):
        hinh += day(d, 2.8, GAI.goc, 1)
    hinh += _ben(duoi, 9.5)
    for x in (82, 85):
        hinh += day(f'M{x} 53l2 10', 2.4, GAI.sang, .7)
    return hinh


def day_troi_quan_nguoi():
    # Giữ chính xác đường tâm bậc hai, bề rộng và đầu tròn của ba vòng cũ.
    hinh = ''
    for y, a, b in ((116, 8, 102), (131, 6, 104), (146, 5, 105)):
        ds = [(a+(b-a)*i/50, y+28*i*(50-i)/2500) for i in range(51)]
        hinh += _ben(ds, 6.5, 2, truc=f'M{a} {y}Q55 {y+14} {b} {y}')
    hinh += _ben(_cung((74, 138), (70, 148), (72, 158), (68, 164)), 5.4, 2)
    hinh += _ben(_cung((82, 138), (88, 146), (90, 156), (84, 166)), 5.4, 2)
    hinh += _ben(_cung((69, 138), (52, 120), (69, 118), (77, 132)), 5.4, 1.5)
    hinh += _ben(_cung((73, 131), (87, 115), (95, 131), (79, 139)), 5.4, 1.5)
    hinh += _ben(_cung((68, 133), (68, 141), (80, 145), (82, 132)), 5.6, 1.4)
    for x, y, g in ((69.4, 161, 17), (85, 163, 20)):
        hinh += G(day('M-3 0H3M-3 -2H3', 1.3, GAI.sang, .53), f'translate({x} {y}) rotate({g})')
    return hinh + _ben(_cung((71, 139), (71, 134), (75, 131), (80, 131)), 5.6, 1.3)


def goi():
    """Gấm hồng đất thêu cành mai, hai đầu ghép lụa mận."""
    hong = Mau('#E69D82', '#C46B60', '#8C4346', '#682C36')
    man = Mau('#B65A50', '#883441', '#542332', '#411B27')
    hinh = bong(0, 40, 84, 7)
    for huong in (-1, 1):
        for y, g in ((-24, 132), (29, 48)):
            hinh += G(tua(0, 0, .51), f'translate({huong*77} {y}) rotate({-huong*g})')
    than = 'M-78 -26C-51 -37 50 -37 78 -26Q95 3 78 32C53 42 -51 42 -78 32Q-95 3 -78 -26Z'
    bong_vai = 'M-91 10Q-50 27 16 22Q81 20 75 -30H90V45H-91Z'
    theu = ''
    for h in (-1, 1):
        hoa_tiet = L('M11 3C20 8 23 1 29 -3Q39 -9 43 1M19 4Q26 16 38 10', 1.4, '#F2C482')
        hoa_tiet += P('M22 2Q15 -6 24 -11Q27 -5 22 2ZM28 10Q30 3 38 5Q34 12 28 10ZM36 -6Q34 -14 43 -13Q43 -7 36 -6Z', '#E9BE78', 0)
        hoa_tiet += hoa_mai(31, -4, 7.6, '#F3CEAA', man.goc, DONG.goc) + E(40, 9, 2.4, 2.4, '#F5D4A6')
        theu += G(hoa_tiet, f'translate(0 1) scale({h} {h})')
    theu += hoa_mai(0, 1, 15, '#FFE0B7', man.goc, DONG.bong)
    for huong in (-1, 1):
        dau = vai('M51 -38Q62 2 51 44H90V-38Z', bong_vai,
                  'M79 -23L72 -13M79 29L70 21M83 15Q80 21 75 23', man, 'M58 -25Q67 -26 76 -23L59 -20Z', w=0)
        for x, rong, mau in ((52, 8, man.net), (52, 5.5, DONG.goc), (52, 1.8, DONG.sang), (46, 1.1, '#F5CC90')):
            dau += L(f'M{x} -35q10 38 0 75', rong, mau)
        dau += L('M74 -29Q90 2 74 34', 1.15, '#E1A36E', 'stroke-dasharray="3 2"')
        dau += G(hoi_van(0, 0, 5, .74, '#CE8959', 1.45), 'translate(71 -23) rotate(90)')
        theu += G(dau, f'scale({huong} 1)')
    theu += L('M-74 30Q0 42 74 30', 1.1, '#EBA67A', 'stroke-dasharray="3 2.6"')
    return hinh + vai(than, bong_vai, 'M-39 32L-20 29M28 30L40 27', hong,
                       'M-54 -26Q-8 -35 39 -27Q-7 -29 -38 -23Z', trong=theu)


do('day-troi', 'Dây trói', (-88, -46, 194, 118), day_troi(), .36)
do('day-troi-quan-nguoi', 'Dây trói quấn người (lớp phủ)', (-50, -55, 210, 260), day_troi_quan_nguoi(), 1)
do('goi', 'Gối', (-104, -50, 208, 106), goi(), .5)


TRE = Mau('#F1D095', '#CEAB6E', '#93704E', '#755032')


def _thanh_rem():
    thanh = go('M-90 -105H90V-91H-90Z', 'M-92 -98H92V-89H-92Z',
               'M-76 -101Q-67 -103 -61 -101M-47 -99Q-21 -102 -11 -100M17 -101H42M62 -97L74 -98',
               trong=L('M-81 -103H81', 1.1, GO_DO.sang), w=2.2)
    for h in (-1, 1):
        dau = kim_loai('M79 -106H89Q97 -98 89 -90H79Z', 'M78 -97H97V-89H78Z',
                      'M80 -104H89L91 -101H80Z', w=1.9)
        dau += L('M83 -105V-91', 1.3, DONG.net) + dinh(87, -98, 2.5)
        thanh += G(dau, f'scale({h} 1)')
    for x in (-54, 0, 54):
        thanh += G(vai('M-4 -90Q-6 -98 -4 -106H4Q6 -98 4 -90Z', 'M-6 -97H6V-89H-6Z',
                       'M0 -105V-91', anh='M-4 -103H4V-101H-4Z', w=1.4), f'translate({x} 0)')
    return thanh


def _manh(bay):
    def diem(x, i):
        # Mỗi nan là một đoạn thẳng, góc nghiêng tăng dần theo chiều gió.
        t = i/32
        return (x+47*t**1.5*bay, -92+192*t-(28.8+.12*x)*t*bay)

    def doc(x):
        return _noi([diem(x, i) for i in range(33)])

    bien = doc(-80) + 'L' + 'L'.join(_diem(*diem(80, i)) for i in range(32, -1, -1)) + 'Z'
    nan = ''
    for i in range(32):
        nan += L(_noi([diem(-81, i), diem(81, i)]), 1.12, TRE.net)
        nan += L(_noi([diem(-81, i+.24), diem(81, i+.24)]), .82, TRE.sang)
        x = (i*53+i*i*11)%119-69
        nan += L(_noi([diem(x, i+.68), diem(x+13+i%6, i+.65)]), .7, '#A77A48')
        for a in (x-5, x+77):
            nan += L(_noi([diem(a, i), diem(a+.55, i+1)]), .8, '#94643C')
    nan += P(_noi([diem(-81, 0), diem(81, 0), diem(81, 32), diem(68, 32), diem(68, 3), diem(-81, 1)])+'Z',
             '#513032', 0, them='opacity=".32"')
    for x in (-76, -54, 0, 54, 76):
        nan += L(doc(x), 4, TRAC.net) + L(doc(x), 2.5, SON.goc)
        for i in range(1, 32):
            nan += L(_noi([diem(x-1.3, i-.15), diem(x+1.3, i+.15)]), .84, '#DA9959')
    manh = hop(bien, TRE.goc, nan, 2)
    duoi = _noi([diem(-82, 32), diem(82, 32)])
    manh += day(duoi, 7, GO_DO.bong, 1.5)
    manh += G(L(duoi, 3.5, GO_DO.goc), 'translate(0 -1.4)') + G(L(duoi, 1, GO_DO.sang), 'translate(0 -2.4)')
    for x in (-76, -54, 0, 54, 76):
        u, v = diem(x, 32)
        manh += G(day('M-1.3 -4V4M1.3 -4V4', 2, DONG.goc, .74), f'translate({_diem(u, v)}) rotate({-7*bay})')
        if abs(x) == 54:
            manh += G(tua(0, 0, .67), f'translate({_diem(u, v+4)}) rotate({-24*bay})')
    return manh


def rem_tre():
    thanh = _thanh_rem()
    nan = ''
    for y in (-88, -84, -79, -73, -67, -62, -58):
        nan += L(f'M-85 {y}H85', 1, TRE.net) + L(f'M-85 {y+1.25}H85', .9, TRE.sang if y < -72 else TRE.goc)
    for x in (-76, -54, 0, 54, 76):
        nan += day(f'M{x} -91q-3 18 0 36', 2.6, SON.bong, .65)
        for y in (-84, -79, -73, -67, -62):
            a = x-1.5+(y+73)**2/216
            nan += L(f'M{a-1} {y-1}l2 1.6', .82, '#DA9959')
    cuon = khoi('M-79 -91H84V-55H-79C-89 -55 -89 -91 -79 -91Z', TRE, 'M-90 -72H86V-53H-90ZM-89 -92H87V-86H-89Z', nan, 2)
    cuon += E(84, -73, 7.8, 18, TRE.goc, 2) + E(84, -73, 5, 13, TRE.bong)
    cuon += L('M83 -88C94 -87 90 -55 84 -61S82 -86 85 -79Q87 -75 84 -72', 1.6, TRE.sang)
    cuon += E(84, -73, 2, 4, GO_DO.bong, 1, GO_DO.net)
    for x in (-40, 40):
        dai = vai('M-4 -91Q-7 -73 -4 -55H4Q1 -73 4 -91Z', 'M-8 -69H6V-54H-8Z', anh='M-4 -84H3V-81H-4Z', w=1.55)
        dai += L('M-2 -89Q-5 -73 -2 -56', 1, DONG.goc)
        cuon += G(dai+tua(0, -56, .64), f'translate({x} 0)')
    return {'buong': _manh(0)+thanh, 'bay': _manh(1)+thanh, 'cuon': cuon+thanh}


do('rem-tre', 'Rèm tre', (-104, -118, 240, 252), rem_tre(), 1)


LA = Mau('#B0BC77', '#798F52', '#455D43', '#304233')


def _la(x, y, g, k=1):
    la = khoi('M0 0C-12 -9 -8 -21 0 -34C6 -26 15 -11 0 0Z', LA,
              'M0 0Q4 -18 0 -34H12V1Z', L('M0 -1Q3 -12 0 -29M1 -12L6 -19M1 -16L-4 -22', 1, LA.net), 1.7)
    return G(la, f'translate({x} {y}) rotate({g}) scale({k})')


def _hoa(x, y, g, k, nhat_mau=False):
    """Hải đường nở hai lớp. Cánh có mép gập và bóng ở chân."""
    hong = Mau('#FBE1B9', '#EBA587' if nhat_mau else '#DC8274', '#AA5353', '#6A3233')
    bong_hoa = ''
    for i in range(5):
        canh = khoi('M0 0C-6 0 -15 -16 -6 -18Q-3 -21 1 -18Q10 -21 10 -13Q9 -4 0 0Z', hong,
                    'M-11 -11Q0 -2 9 -16L11 1H-11Z',
                    P('M-7 -14Q-5 -18 1 -16Q-4 -16 -7 -12Z', hong.sang, 0), 1.45, '#452422')
        bong_hoa += G(canh, f'rotate({i*72})')
    for i in range(5):
        canh = P('M0 0Q-10 -6 -5 -12Q0 -10 5 -12Q9 -5 0 0Z', '#F3AF8D', 1.1, hong.net)
        canh += L('M0 -1L-2 -7M0 -1L2 -6', .8, hong.bong)
        bong_hoa += G(canh, f'rotate({36+i*72})')
    bong_hoa += E(0, 0, 5, 5, DONG.goc, 1.2, hong.net)
    for i in range(7):
        bong_hoa += G(E(0, -4, 1.55, 1.55, DONG.sang, .57, DONG.net), f'rotate({i*360/7})')
    return G(bong_hoa, f'translate({x} {y}) rotate({g}) scale({k})')


def chau_hoa():
    chau = bong(0, 88, 60, 8)
    chau += su_men('M-29 72H29L32 85Q0 94 -32 85Z', 'M2 70H35V92H2ZM-35 72H34V83Q0 90 -35 82Z',
                   'M-25 80L-27 87H-22L-21 81Z', m=LAM)
    vien = L('M-46 43C-36 57 36 57 46 43M-37 69C-21 80 21 80 37 69', 2, LAM.goc)
    vien += L('M-46 47C-36 61 36 61 46 47M-37 66C-21 77 21 77 37 66', .95, LAM.goc)
    for i in range(-4, 5):
        g = radians(i*18)
        vien += G(canh_sen(0, 0, 10, 12, LAM), f'translate({_diem(36*sin(g), 62+10*cos(g))}) scale({cos(g):.2f} {.69+.31*cos(g):.2f})')
    chau += su_men('M-43 34Q-42 69 -28 78Q0 87 28 78Q42 69 43 34Z',
                   'M8 33Q30 68 -11 84H44V34ZM-45 35H45V48Q-1 63 -45 47Z',
                   'M-38 50Q-36 66 -29 71L-34 52ZM35 57L31 68L34 64Z', trong=vien)
    chau += su_men('M-47 31Q0 19 47 31V40C43 52 -43 52 -47 40Z', 'M8 28V51H50V28Z',
                   'M-40 32L-39 46L-34 47L-35 32Z', m=LAM, trong=L('M-49 36C-42 48 42 48 49 36', 1.6, MEN_NGOC.goc))
    chau += E(0, 31, 47, 9, MEN_NGOC.goc, 2) + E(0, 31, 42, 6.8, LAM.bong, 1, LAM.net)
    chau += E(0, 32, 39, 5.3, '#523229') + L('M-32 33l6 -1M19 34l6 -2M-16 35l4 -1', 1.45, GO_DO.sang)
    canh = 'M0 33Q-12 -8 -5 -52M-5 3Q-30 -9 -45 -32M-3 20Q27 -5 42 -42M-7 -21Q-25 -37 -30 -75M18 -2L19 -25'
    cay = day(canh, 3.5, LA.bong, 1.25) + L(canh, 1.5, LA.goc)
    cay += E(1, 34, 6, 1.75, '#41281F') + E(-4, 34, 3.1, 1.6, '#886143', 1, GO_DO.net)
    for x, y, g, k in ((-8, -26, -50, 1), (-30, -15, -18, .75), (-5, 1, -14, .98), (23, -8, 72, 1.1),
                       (33, -24, -19, .96), (1, 15, 12, .95), (-4, 13, -75, 1.23), (0, 30, 61, 1.18),
                       (-2, 30, -70, .88), (-18, -42, -36, .88), (-26, -62, 35, .89)):
        cay += _la(x, y, g, k)
    cay += _hoa(-30, -75, 18, .62, True) + _hoa(-5, -57, -11, 1.09)
    cay += _hoa(-46, -32, -15, .91, True) + _hoa(42, -43, 17, .98) + _hoa(18, -23, -5, .68, True)
    return chau + cay


def bai_vi():
    dinh_bia = 'M-38 81V-54C-38 -63 -46 -65 -42 -76C-24 -74 -34 -91 -19 -87Q-12 -88 0 -103'
    dinh_bia += 'Q12 -88 19 -87C34 -91 24 -74 42 -76C46 -65 38 -63 38 -54V81Z'
    bia = son_mai(dinh_bia, 'M0 -106L26 -64V85H47V-106ZM-42 68L38 74V85H-42Z',
                  'M-35 -64L-32 -56V58L-35 68ZM-39 -73Q-28 -71 -26 -83L-23 -81Q-29 -68 -39 -70Z')
    for h in (-1, 1):
        net = L('M0 -97Q10 -82 23 -83Q28 -70 38 -72Q32 -65 32 -54V67', 1.45, DONG.goc)
        net += L('M12 -70C24 -66 28 -78 21 -78Q16 -78 19 -74M12 -65Q27 -67 31 -61', 1.6, DONG.sang)
        net += P('M30 -50l4 6l-4 7l-3 -7ZM30 48l4 7l-4 7l-3 -7Z', DONG.goc, 1, SON.net)
        net += L('M29 -35V46', 1.3, DONG.sang)
        bia += G(net, f'scale({h} 1)')
    bia += hoa_mai(0, -76, 11.8, DONG.goc, SON.net, DONG.sang)
    bia += P('M-24 -57H24V70H-24Z', DONG.goc, 1.6) + P('M-21 -54H21V67H-21Z', GIAY_NGA.sang, 1.1, SON.net)
    bia += L('M-18 -51H18V64H-18Z', .87, DONG.goc)
    de = son_mai('M-44 78H44L52 100V105Q0 110 -52 105V100Z', 'M18 74L31 110H55V74ZM-50 77H47V87H-47Z',
                 'M-39 84L-45 102H-40L-36 84Z', trong=L('M-53 100Q0 105 53 100', 1.8, DONG.goc))
    de += hoi_van(-39, 90, 6, .93, DONG.goc, 1.5)
    de += P('M-38 74H38L45 79V86H-45V79Z', TRAC.goc, 2) + P('M-38 74H38L45 79H-45Z', GO_DO.sang, 1.25, TRAC.net)
    de += L('M-44 82H44', 1.65, DONG.goc)
    return bong(0, 104, 60, 8) + bia + de


def mo():
    dem = vai('M-59 34C-59 24 59 24 59 34Q62 45 52 50Q0 60 -52 50Q-62 46 -59 34Z',
              'M18 25Q40 50 -14 56H64V25ZM-62 28H60V40Q0 51 -62 39Z',
              'M-55 39L-47 45M54 39L48 45M-40 50L-29 48', trong=L('M-60 42Q0 58 60 42', 1.7, DONG.goc))
    dem += E(0, 34, 59, 9, LUA_DO.goc, 1.7) + E(4, 34, 48, 7, LUA_DO.net)
    go_mo = Mau('#EDA969', '#B86738', '#813F2D', '#613021')
    van = 'M-43 0Q-41 -22 -19 -31M-41 3Q-27 12 -9 11M12 -32Q32 -29 40 -14M-28 26Q-9 36 19 29M-14 27Q-3 30 6 28'
    than = go('M-50 9C-51 -24 -28 -40 1 -40C35 -40 53 -17 50 9C48 29 23 37 0 37S-48 30 -50 9Z',
              'M8 -43C42 -21 32 40 -40 23L-34 40H55V-43Z', van, go_mo,
              trong=P('M-34 -18Q-25 -32 -7 -31Q-19 -29 -30 -17ZM-36 -14L-32 -14L-34 -11L-38 -11Z', go_mo.sang, 0))
    # Quai chạm nổi, đường xẻ thoát âm chạy vòng theo bụng mõ.
    than += day('M-19 -32C-12 -57 13 -57 21 -32', 6.4, go_mo.goc, 1.7)
    than += L('M4 -49Q15 -47 21 -32', 4.4, go_mo.bong)
    than += L('M-19 -35Q-13 -50 -4 -49', 1.5, go_mo.sang)
    than += P('M-49 6C-31 17 31 17 49 5L46 15C34 25 -34 25 -46 15Z', '#301819', 1.9)
    than += L('M-42 18C-20 28 25 28 42 17', 1.6, go_mo.sang)
    for g in range(0, 360, 45):
        than += G(canh_sen(0, -5, 7, 7.5, NGO_DONG), f'translate(-23 -4) rotate({g})')
    than += E(-23, -4, 8.5, 8.5, go_mo.bong, 1.3, go_mo.net) + E(-23, -4, 6, 6, DONG.goc, 1.4, TRAC.net)
    than += E(-23, -4, 3.5, 3.5, INK) + L('M-28 -7L-25 -9', 1.6, DONG.sang)
    than += L('M-10 -20Q-1 -10 -9 7M-7 -22Q3 -12 -6 7', 1.2, go_mo.net)
    for x, y, n in ((3, -18, 3), (8, -9, 3), (3, 0, 4)):
        d = f'M{x} {y}' + 'q5 -8 10 0'*n
        than += G(L(d, 1.4, GO_DO.sang), 'translate(0 1.2)') + L(d, 1.35, go_mo.net)
    dui = go('M-3 -4L-4 -70Q0 -74 4 -70L3 -4Z', 'M0 -73H5V-3H0Z', 'M-1.8 -37V-20', NGO_DONG, w=1.9)
    dui += day_thung([(0, -63), (0, -47)], 8.2, GAI, 1)
    dui += P('M-5 -15H5V-8H-5Z', DONG.goc, 1.45) + L('M-3 -13H3', 1.2, DONG.sang)
    dui += son_mai('M-11 0C-11 -14 11 -14 11 0C11 14 -11 14 -11 0Z', 'M4 -12Q9 4 -11 4V13H12V-12Z',
                   'M-8 -2Q-7 -8 0 -7Q-3 -3 -8 -2Z', w=2.2)
    return bong(0, 50, 72, 8) + dem + than + G(dui, 'translate(41 -33) rotate(43)')


do('chau-hoa', 'Chậu hoa', (-78, -98, 156, 198), chau_hoa(), .5)
do('bai-vi', 'Bài vị', (-66, -112, 132, 230), bai_vi(), .4)
do('mo', 'Mõ', (-76, -100, 184, 166), mo(), .34)


def _ca(x, y, g, mau):
    vay = P('M-11 -6L-8 -13L6 -7ZM-10 6L-6 13L2 8ZM-18 -2Q-25 -10 -31 -9Q-27 0 -31 9Q-22 8 -18 2Z', mau.bong, 1.35)
    vay += L('M-28 -6L-20 -1M-28 6L-20 1M-7 -10L-5 -6', .9, mau.net)
    vay += khoi('M-20 -2Q4 -19 24 -1L22 0L23 1Q6 18 -20 2Z', mau, 'M-21 -1Q8 7 24 -2V13H-21Z',
                P('M-11 -4Q0 -10 11 -6L3 -5Z', mau.sang, 0), 1.6)
    vay += L('M8 -7Q2 0 8 7M-9 -3q3 2 0 4M-4 -1q3 2 0 4M0 -4q3 2 0 4', .97, mau.net)
    vay += E(15, -2, 2.2, 2.2, mau.sang, .82, mau.net) + E(15, -2, 1.25, 1.25, INK)
    vay += P('M4 2Q1 8 -6 6L0 2Z', mau.bong, .9, mau.net)
    return G(vay, f'translate({x} {y}) rotate({g})')


def _mat_luoi(keo):
    # Hai họ đường chéo qua cùng một hệ nút, thu hẹp dần về đáy túi.
    def diem(i, j):
        t = i/10
        u = j/14
        v = abs(t)
        if keo:
            x = 104*t*(1-.36*u*u)
            y = -58-12*v*v+u*(136-27*v*v)
        else:
            x = t*(92-12*u+1.7*sin(u*6.28))
            y = -70-2*v+26*v*(1-v)+u*(132+6*v*(1-v))
        return x, y

    if keo:
        hinh = _ca(-27, 39, 13, Mau('#E8EBCC', '#85AFB0', '#557987', '#334651'))
        hinh += _ca(25, 31, -30, NGO_DONG) + _ca(4, 58, 6, Mau('#E1E3C4', '#93AA8F', '#51766B', '#334D46'))
    else:
        hinh = ''
    canh = [diem(-10, j/2) for j in range(29)]
    canh += [diem(i, 14) for i in range(-9, 10)]
    canh += [diem(10, j/2) for j in range(28, -1, -1)]
    mieng = [diem(i, 0) for i in range(-10, 11)]
    hinh += P(_noi(canh+mieng[::-1])+'Z', '#BBA97A', 0, them='opacity=".14"')
    luoi = ''
    for h in (-1, 1):
        for a in range(-24, 25, 2):
            ds = [diem(a+h*j, j) for j in range(15) if -10 <= a+h*j <= 10]
            if len(ds) >= 2:
                luoi += _noi(ds)
    hinh += L(luoi, 1.35, '#5F4735') + L(luoi, .48, '#C8A571')
    for j in range(1, 14):
        for i in range(-8-j%2, 10, 2):
            x, y = diem(i, j)
            hinh += E(round(x, 2), round(y, 2), 1.05, .9, '#67482F')
    hinh += day(_noi(canh), 2.1, GAI.bong, .8)
    hinh += day_thung(mieng, 4, GAI, 1)
    for i in (-10, -6, -3, 0, 3, 6, 10):
        x, y = diem(i, 14)
        chi = day('M0 -1V6', 2.2, GAI.goc, .84)
        chi += khoi('M-4 4Q0 1 4 4L5 9Q0 14 -5 9Z', DONG, 'M1 2Q3 8 -5 8V13H6V2Z',
                    L('M-3 6L0 5', 1.35, DONG.sang), 1.45)
        hinh += G(chi, f'translate({_diem(x, y)})')
    for i in (-8, -4, 0, 4, 8):
        x, y = diem(i, 0)
        phao = khoi('M-7 0C-7 -6 7 -6 7 0S-7 6 -7 0Z', NGO_DONG, 'M2 -5Q3 3 -7 1V6H8V-5Z',
                    L('M-5 -1L-3 -2', 1.35, NGO_DONG.sang), 1.4)
        phao += day('M0 -4V4', 1.8, SON.goc, .74)
        hinh += G(phao, f'translate({_diem(x, y)}) rotate({-i*1.3})')
    return hinh


def _coc(dai):
    gio = go(f'M-3.8 0H3.8V{dai}q-4 2 -7.6 0Z', f'M.5 -1H5V{dai+2}H.5Z',
             'M-2 18V40M-1 47V63M-2 89V109M-1 140V152', TRE, w=1.8)
    for i in range(29, dai, 45):
        gio += G(P('M-4 -1Q0 1 4 -1V2Q0 4 -4 2Z', TRE.bong, .85, TRE.net) + L('M-3 0L0 1', .84, TRE.sang), f'translate(0 {i})')
    return gio + E(0, 0, 3.8, 1.65, TRE.sang, 1.3) + E(0, 0, 2.1, .85, TRE.net)


def luoi_danh_ca():
    phoi = bong(0, 98, 118, 7)
    for x in (-94, 0, 94):
        phoi += G(_coc(190 if x else 188), f'translate({x} -94) rotate({-x/78})')
    phoi += G(_coc(210), 'translate(-105 -84) rotate(-90) scale(-1 1)')
    for x in (-94, 0, 94):
        nut = day('M-6 -6L4 6M-3 -7L7 5', 2.3, GAI.goc, .72)
        nut += day('M-6 5L4 -6M-3 7L7 -5', 2.3, GAI.goc, .72)
        nut += L('M-4 5L4 -4', 1, GAI.sang)
        phoi += G(nut, f'translate({x} -84)')
        phoi += day(f'M{x} -79l{-x/47} 9M{x+2} -79l{-x/47} 9', 1.8, GAI.goc, .65)
    for h in (-1, 1):
        phoi += G(day('M80 60L100 55M80 60L96 60', 2, GAI.goc, .8), f'scale({h} 1)')
        phoi += G(day('M93 54H102M93 57H102M93 60H102', 2, GAI.goc, .74), f'scale({h} 1)')
    phoi += _mat_luoi(False)
    keo = ''
    for h in (-1, 1):
        keo += day_thung([(h*112, -92), (h*104, -70)], 4.5)
    keo += _mat_luoi(True)
    for h in (-1, 1):
        nut = day('M-4 -4L4 2M-4 -1L3 5', 2.4, GAI.goc, .84)
        keo += G(nut, f'translate({104*h} -70) scale({h} 1)')
    for x, y, k in ((-42, 77, 1), (14, 84, .9), (45, 75, .7)):
        giot = khoi('M0 0C-1 4 -9 13 0 16C9 14 2 5 0 0Z', Mau('#EAFAEE', '#9DC8CA', '#648794', '#355064'),
                    'M1 3Q4 14 -6 11V17H6V3Z', L('M-2 11L-1 8', 1.55, '#EDF5E3'), 1.5, '#304753')
        keo += G(giot, f'translate({x} {y}) scale({k})')
    return {'phoi': phoi, 'keo-len': keo}


do('luoi-danh-ca', 'Lưới đánh cá', (-126, -106, 252, 214), luoi_danh_ca(), 1)


VAN = Mau('#D8975D', '#A4643E', '#683A2D', '#542C21')


def _boong():
    """Mạn xa, lòng thuyền và sàn gỗ nhìn từ trên xuống."""
    bien = 'M-176 -4C-132 15 -88 12 0 12C96 12 142 10 184 -14L148 40H-146Z'
    sau = go(bien, 'M-176 -4C-125 24 -88 20 0 20C89 20 159 12 184 -14V40H-178Z',
              'M-121 15L-91 17M64 15L95 14', VAN, w=2)
    san = 'M-159 7Q-135 18 -78 18H56Q138 17 169 -1L141 38H-128Z'
    van = L('M-166 12Q-138 21 -89 23L91 22Q138 20 164 5M-103 27H99', .98, GO_DO.net)
    for x in range(-150, 165, 27):
        van += L(f'M{x} 3l-5 29', 1, GO_DO.net)
    return sau + khoi(san, NGO_DONG, 'M-120 14H57L73 32H-114Z', van, 1.28, TRAC.net)


def _man_thuyen():
    mep = 'M-176 -4C-145 24 -101 28 0 28C104 28 150 20 184 -14'
    vo = mep + 'C176 30 140 67 100 70H-100C-140 67 -166 34 -176 -4Z'
    ghep = 'M-176 16C-127 57 127 51 181 8M-164 36C-111 65 116 67 170 26M-144 54C-81 70 111 69 154 46'
    van = 'M-139 32Q-113 41 -84 41M-109 44L-76 46M-63 48Q-44 47 -20 49T14 49M-48 51H-27M-76 60L-42 61'
    van += 'M-132 48Q-108 55 -90 55M12 53Q56 52 76 48M28 60L53 59M83 38Q118 34 132 29M112 48Q137 43 148 35'
    van += 'M82 52L109 48M120 43L130 40M-162 20L-151 26'
    nep = G(L(ghep, .85, '#CB8752'), 'translate(0 1.5)') + L(ghep, 1.52, VAN.net)
    nep += L('M-79 28L-75 42M-34 44L-32 57M48 43L46 56M86 28L83 38M-110 52L-105 60M107 50L103 59', 1.5, VAN.net)
    nep += L('M-20 53H-8M4 52H8M88 42L108 39M-120 42L-110 44', .91, VAN.sang)
    for x, y in ((-81, 39), (-72, 40), (-37, 49), (-29, 50), (42, 49), (51, 49), (80, 34), (89, 33), (102, 54), (110, 53), (-120, 30), (128, 32)):
        nep += E(x, y, 1.29, 1.29, VAN.net) + E(x-.4, y-.4, .58, .58, VAN.sang)
    nep += P('M-177 -9L-153 31L-137 52L-155 50Z M185 -15Q174 13 148 44L135 64H188Z', TRAC.goc, 1.6, TRAC.net)
    nep += L('M-156 26L-146 40M175 9Q169 21 153 39', 1.72, DONG.goc)
    than = go(vo, 'M-172 35Q-80 74 104 49Q151 41 184 4V77H-179Z', van, VAN, trong=nep, w=2.4)
    than += day(mep, 5.6, GO_DO.bong, 1.35) + G(L(mep, 2.7, VAN.sang), 'translate(0 -1.2)')
    for x, y, g in ((-160, 7, 29), (-106, 22, 8), (72, 25, -5), (145, 11, -19), (172, -4, -38)):
        boc = kim_loai('M-4 -4H4V6H-4Z', 'M-5 0H5V7H-5Z', 'M-4 -3H4V-1H-4Z', w=1.2)
        than += G(boc+dinh(0, 2, 1.65), f'translate({x} {y}) rotate({g})')
    return than


def _song():
    nuoc = P('M-152 74Q-143 67 -122 71T-79 70Q-30 73 3 70Q44 73 99 69Q133 74 151 71Q135 80 96 76H-112Z', '#71969B', 0)
    nuoc += L('M-151 74Q-141 69 -117 73T-80 72L-50 73M-33 74Q-18 71 4 73T45 73M65 72Q90 70 107 73T150 71',
              2.45, '#D6E7D9')
    return G(nuoc, 'translate(0 -1.5)') + L('M-112 76H-82M-70 76H-64M29 76H68M109 76H118', 1.35, '#A7C5BD')


def _mui():
    """Nan lồng hai chiều theo cung mui. Mỗi hàng lệch nửa nhịp so với hàng trước."""
    def diem(i, j):
        t = i/16
        g = radians(90*j/16)
        x = -96+128*t+(32-64*t)*(1-cos(g))
        y = 24-(80+6*sin(t*3.14159))*sin(g)
        return x, y

    bien = [diem(0, j) for j in range(17)] + [diem(i, 16) for i in range(1, 16)] + [diem(16, j) for j in range(16, -1, -1)]
    doi = 'M-7 -57C41 -57 62 -27 58 24H-7Z'
    cua = khoi(doi, VAN, 'M4 -58Q47 -47 51 28H63V-57Z', w=2.3)
    cua += P('M6 -50C42 -44 54 -13 52 24H16Z', '#382328', 1.8)
    cua += L('M16 -41Q44 -24 46 17M13 -22L43 -19M25 -2L50 1', 1.6, GO_DO.bong)
    cua += P('M25 18L52 14V23H25Z', GO_DO.goc, 1.4)
    dan = ''
    for j in range(1, 16):
        dan += L(_noi([diem(i, j) for i in range(17)]), .78, '#90673E')
        for i in range(j%2, 16, 2):
            mat = [diem(i+.12, j-.85), diem(i+.9, j-.85), diem(i+.9, j-.16), diem(i+.12, j-.16)]
            dan += P(_noi(mat)+'Z', '#E1BB78' if j < 9 else '#EAC887', 0)
    for i in range(1, 16):
        dan += L(_noi([diem(i, j) for j in range(17)]), .72, '#A16D3F')
    dan += toi('M-106 7Q-46 13 9 -15L51 -57V27H-106Z', .23)
    for i in (0, 4, 8, 12, 16):
        doc = _noi([diem(i, j) for j in range(17)])
        dan += L(doc, 5, GO_DO.net) + L(doc, 3.1, GO_DO.goc) + G(L(doc, .9, VAN.sang), 'translate(-.8 0)')
    for j in (3, 8):
        ngang = _noi([diem(i, j) for i in range(17)])
        dan += L(ngang, 3.6, GO_DO.net) + L(ngang, 1.68, GO_DO.sang)
        for i in (4, 8, 12):
            nut = day('M-4 -2L1 3M-2 -4L3 1', 1.65, GAI.sang, .61)
            dan += G(nut, f'translate({_diem(*diem(i, j))})')
    cua += hop(_noi(bien)+'Z', TRE.goc, dan, 2.15)
    vong = _noi([diem(16, j) for j in range(17)])
    cua += day(vong, 4.6, VAN.goc, 1.23) + G(L(vong, 1.1, VAN.sang), 'translate(-1 0)')
    for j in (3, 8, 13):
        cua += G(day('M-3 -1H3M-3 1H3', 1.5, GAI.goc, .61), f'translate({_diem(*diem(16, j))}) rotate({-j*2})')
    return cua


def thuyen():
    cheo = go('M-3 -83Q0 -86 3 -83L3 3H-3Z', 'M0 -88H4V5H0Z', 'M-1 -60V-19', NGO_DONG, w=1.95)
    cheo += day_thung([(0, -77), (0, -64)], 6.7, GAI, .9)
    sau = _boong() + _mui() + G(cheo, 'translate(-128 14) rotate(-36)')
    luoi = go('M-3 -2H3V20Q8 30 7 56Q0 63 -7 56Q-8 31 -3 20Z', 'M0 -4H8V62H0Z',
              'M-4 35L-3 49M3 28L5 48', NGO_DONG, w=1.95)
    luoi += L('M-7 52H7M-6 49H6', 1.24, GO_DO.net)
    luoi += day('M-6 -2L6 2M-6 1L6 5M-6 4L5 8', 2.5, GAI.goc, .84)
    return sau + _man_thuyen() + G(luoi, 'translate(-128 14) rotate(-15)') + _song()


def thuyen_buom():
    cot = go('M-14 26V-158H-6V26Z', 'M-10 -159H-5V28H-10Z', 'M-12 -138V-98M-12 -74V-23', w=2)
    cot += E(-10, -158, 4, 1.6, NGO_DONG.goc, 1.4)
    cot += vai('M-14 -157Q-27 -158 -43 -148Q-31 -150 -14 -141Z', 'M-42 -149Q-23 -156 -11 -146V-139H-43Z',
               'M-17 -149L-30 -150', anh='M-16 -156L-31 -154L-17 -153Z', w=1.85)
    cot += day('M-12 -146Q-48 -57 -138 13M-9 -157Q63 -125 153 11', 1.32, GAI.goc, .55)
    vai_buom = Mau('#F8E9C1', '#E4CB94', '#B29067', '#815234')
    bien = 'M-4 -150Q63 -130 96 -112Q108 -63 88 -14L-4 -8Z'
    nep = 'M0 -145Q58 -128 92 -110Q103 -63 85 -18L0 -13ZM0 -119Q15 -112 30 -111M0 -89L19 -83M100 -67L84 -66M-4 -34L25 -30'
    bong_buom = 'M68 -134Q98 -93 67 -13L39 -9H108V-135ZM-6 -120Q24 -107 52 -106L-6 -128ZM-5 -65L49 -52L-5 -57Z'
    buom = vai(bien, bong_buom, nep, vai_buom, 'M8 -140L48 -128L23 -133ZM9 -87L63 -75L42 -78Z', w=2)
    for x, y in ((24, -141), (52, -131)):
        buom += L(f'M{x} {y}q16 62 2 {130-(y+141)}', .95, '#A67F50', 'stroke-dasharray="3 2"')
    for i, (x, y) in enumerate(((96, -112), (100, -91), (101, -69), (98, -46), (93, -28), (88, -14))):
        a = -150+28.4*i
        d = f'M-5 {a}Q54 {(a+y)/2-4} {x} {y}'
        buom += day(d, 2.4, TRE.bong, .82) + G(L(d, .82, TRE.sang), 'translate(0 -.6)')
        buom += day(f'M-15 {a-1}L-2 {a+2}M-15 {a+2}L-3 {a+5}', 1.96, GAI.goc, .72)
        buom += day(f'M{x-2} {y-2}l-1 4', 1.85, GAI.goc, .65)
    buom += day('M88 -14L148 12', 1.8, GAI.goc, .64)
    buom += day_thung([(-10, 11), (-10, 22)], 9, GAI, 1.1)
    return _boong() + cot + buom + G(_mui(), 'translate(-56 5) scale(.58 .73)') + _man_thuyen() + _song()


def thuyen_chai():
    sao = G(_coc(108), 'translate(132 -88) rotate(21) scale(.8 1)')
    # Rọ nan ở đuôi thuyền. Vành miệng hơi nhô lên trên vai.
    dan = ''
    for x in range(-122, -77, 5):
        dan += L(f'M{x} -17q{(x+101)*.32} 15 0 31', 1.2, GAI.net)
    for y in range(-12, 13, 4):
        dan += L(f'M-127 {y}q24 6 51 0', 1.22, GAI.net)
    ro = khoi('M-124 12Q-128 -15 -109 -15H-94Q-76 -13 -78 16Z', TRE, 'M-98 -16Q-89 6 -114 14H-75V-16Z', dan, 2)
    ro += E(-101, -15, 12, 3.3, GAI.goc, 1.6) + E(-101, -15, 9, 1.6, GAI.net)
    ro += day('M-116 -11Q-122 0 -117 11M-86 -10Q-80 -1 -85 12', 2.25, VAN.goc, .86)
    ty_le = 'scale(.84 .72)'
    mui = G(_mui(), 'translate(5 1) scale(.74 .63)')
    return G(_boong(), ty_le) + sao + mui + ro + G(_man_thuyen()+_song(), ty_le)


do('thuyen', 'Thuyền', (-196, -76, 392, 164), thuyen(), 1.3)
do('thuyen-buom', 'Thuyền buồm', (-196, -172, 392, 262), thuyen_buom(), 1.6)
do('thuyen-chai', 'Thuyền chài', (-172, -100, 344, 170), thuyen_chai(), 1.15)


def _mai_kieu():
    # Từng múi mái lợp sơn son, sống mái và diềm đồng chạy theo đường cong.
    mai = son_mai('M-93 -49C-61 -58 -35 -90 -13 -104H13C35 -90 61 -58 93 -49Q0 -41 -93 -49Z',
                  'M8 -106Q31 -63 49 -51L-18 -48L-89 -52V-40H96V-106ZM-14 -105Q-17 -95 -26 -85L-9 -102Z',
                  'M-71 -57Q-41 -75 -14 -99Q-36 -74 -56 -58ZM-38 -56L-10 -94L-24 -61Z')
    for h in (-1, 1):
        mai += G(day('M9 -102Q32 -65 53 -50', 2.1, DONG.goc, .85), f'scale({h} 1)')
        mai += G(L('M18 -98Q48 -67 76 -54', 1.22, DONG.goc), f'scale({h} 1)')
    mai += L('M0 -101V-51', 2, SON.net) + L('M-1 -100V-52', 1, SON.sang)
    mai += kim_loai('M-14 -99V-104Q0 -109 14 -104V-99Q0 -96 -14 -99Z', 'M0 -108H16V-95H0Z', 'M-11 -104V-98H-7V-104Z', w=1.7)
    mai += kim_loai('M-6 -104C-18 -113 -3 -117 0 -123C3 -117 18 -113 6 -104Q0 -102 -6 -104Z',
                    'M1 -123Q6 -107 -10 -108V-101H13V-123Z', 'M-7 -110Q-7 -114 -2 -115L-4 -110Z', w=2)
    mai += L('M-8 -106Q0 -103 8 -106', 1, DONG.net)
    for x in (-90, 90):
        mai += day(f'M{x} -50V-33', 2.42, DONG.goc, .86)
        mai += E(x, -32, 4.8, 5.4, '#6D9184', 1.7) + E(x-1.3, -33.5, 2.05, 2, MEN_NGOC.goc)
        mai += tua(x, -27, .93)
    for i in range(-5, 6):
        x = i*15.4
        vat = vai('M-7.7 -40H7.7V-32L0 -25L-7.7 -32Z', 'M0 -39H9V-24H0Z', w=1.35)
        vat += L('M-7 -34L0 -28L7 -34', 1.18, DONG.goc) + dinh(0, -34, 1.55)
        mai += G(vat, f'translate({x} 0)')
    mai += go('M-92 -50Q0 -53 92 -50L86 -37H-86Z', 'M-92 -40H92V-36H-92Z', m=TRAC, w=2)
    mai += L('M-91 -48Q0 -51 91 -48M-87 -39H87', 1.5, DONG.goc)
    for x in range(-80, 81, 16):
        mai += G(L('M-8 0L0 -4L8 0L0 4Z', 1, DONG.goc) + dinh(0, 0, 1.72), f'translate({x} -44)')
    return mai


def _rem_kieu(h):
    gam = Mau('#F18C62', '#C04A34' if h < 0 else '#A8392D', '#78212A', '#591B22')
    nep = 'M-34 -36Q-34 1 -42 33M-14 -32Q-20 11 -39 39M-44 49L-53 77M-38 50Q-36 67 -38 75'
    day_vai = 'M-48 -41H-4Q-9 11 -36 43Q-30 63 -32 81L-56 78Q-56 60 -51 43Z'
    bong_vai = 'M-28 -42Q-30 14 -45 44L-42 82H-53L-47 43Q-36 -5 -39 -42Z'
    bong_vai += 'M-8 -41Q-14 6 -38 43Q-32 65 -38 82H-26L-33 45L1 -41ZM-50 -41H0V-18L-48 -24Z'
    sang_vai = 'M-23 -21Q-24 11 -37 30Q-29 7 -28 -21ZM-48 55L-48 73L-51 73Z'
    chi = L('M-8 -34Q-17 18 -39 42Q-35 59 -35 77L-54 74', 1.85, DONG.sang)
    chi += L('M-11 -34Q-19 16 -41 42M-54 71L-36 74', .92, DONG.goc)
    for x, y, g, k in ((-32, -7, 5, .74), (-31, 13, 21, .56), (-44, 64, -3, .6)):
        chi += G(hoa_mai(0, 0, 7, '#E49953', SON.bong, DONG.sang), f'translate({x} {y}) rotate({g}) scale({k})')
    rem = vai(day_vai, bong_vai, nep, gam, sang_vai, trong=chi, w=1.8)
    rem += day('M-54 39Q-44 45 -35 42M-54 42Q-45 48 -35 45', 2.24, DONG.goc, .84)
    rem += dinh(-36, 44, 3.85) + tua(-34, 46, .55, NGO_DONG)
    return G(rem, f'scale({-h} 1)')


def kieu():
    don = go('M-173 35H173V45H-173Z', 'M-175 40H175V46H-175Z',
             'M-156 38H-121M-113 39L-86 38M103 39Q123 37 147 39', trong=L('M-170 36H170', 1.21, VAN.sang), w=2.1)
    for h in (-1, 1):
        dau = kim_loai('M164 34H174Q178 40 174 46H164Z', 'M163 40H179V48H163Z', 'M165 35H174V38H165Z', w=1.85)
        dau += dinh(169, 40, 2.75)
        dau += day_thung([(78, 40), (92, 40)], 11.3, GAI, 1.1)
        dau += P('M64 30H75V50H64Z', TRAC.goc, 1.85) + dinh(71, 35, 2) + dinh(71, 45, 2)
        don += G(dau, f'scale({h} 1)')
    than = son_mai('M-67 -44H67V95H-67Z', 'M49 -42H70V91H49ZM-68 -45H69V-16L-68 -23Z',
                   'M-65 -21H-62V69L-65 78Z')
    than += P('M-49 -40H49V86H-49Z', '#391D26', 2) + P('M-40 72L-31 58H31L40 72Z', TRAC.goc, 1.45)
    than += P('M-28 -30H28V58H-28Z', '#46212A', 1.5, '#321B24')
    than += L('M-22 -30V51H22V-30M-18 51V47H-22M18 51V47H22', 1.25, '#663335')
    than += P('M-42 72H42V85H-42Z', GO_DO.bong, 1.65) + L('M-39 75H39', 1.32, DONG.goc)
    than += vai('M-36 67L-29 57H29L36 67V71H-36Z', 'M-36 66H36V73H-36Z', m=LUA_DO, w=1.7)
    than += L('M-31 67H31', 1.24, DONG.goc) + L('M-28 60H26', .95, LUA_DO.sang)
    for h in (-1, 1):
        cot = son_mai('M49 -39H62V91H49Z', 'M57 -42H64V92H57ZM48 -45H64V-18H48Z',
                      'M51 -19H53V70H51Z', w=1.7)
        cot += L('M55 -23V79', 1.4, DONG.goc)
        for y in (-20, 38, 80):
            cot += G(P('M-6 -6H6V6H-6Z', TRAC.goc, 1.25) + L('M-5 -4H5M-5 4H5', 1, DONG.goc) + dinh(0, 0, 2.76), f'translate(56 {y})')
        chan = go('M48 101H65V116H50Z', 'M47 100H67V111H47ZM60 107H67V117H60Z', w=2)
        chan += L('M51 113H64', 1.3, DONG.goc)
        than += G(chan+cot, f'scale({h} 1)') + _rem_kieu(h)
    de = go('M-67 84H67L73 91V105H-73V91Z', 'M-75 99H75V107H-75Z', m=TRAC,
            trong=P('M-68 84H68L74 91H-74Z', GO_DO.sang, 1.4, TRAC.net), w=2.2)
    de += L('M-71 93H71M-71 102H71', 1.24, DONG.goc) + hoi_van(-53, 94, 9, .84, DONG.goc, 1.3)
    for x in (-62, 62):
        de += mong(x, 97.5, .93) + dinh(x, 97.5, 2.18)
    return bong(0, 118, 96, 9) + don + than + de + _mai_kieu()


do('kieu', 'Kiệu', (-186, -130, 372, 262), kieu(), 1.05)

