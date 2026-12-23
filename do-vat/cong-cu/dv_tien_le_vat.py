"""Tiền bạc, ấn, lễ vật và chiếc cân."""
from chat_lieu import *


BAC = Mau('#FFF9E5', '#CCD2CF', '#8993A2', '#525563')
VANG = Mau('#FFE6A4', '#DAA951', '#A36A39', '#754322')
DONG_CO = Mau('#EABD75', '#B57B40', '#774932', '#4E3025')
LUC = Mau('#92B799', '#527E6C', '#335451', '#203939')
TIM = Mau('#B49BAA', '#816780', '#514460', '#382D44')


def nen_kim_loai(x, y, k=1, m=BAC):
    """Nén hình thuyền, lòng trũng, gò đúc nhô cao ở giữa."""
    dang = ('M-35 -12C-37 -23 -29 -24 -20 -16C-11 -10 11 -10 20 -16C29 -24 37 -23 35 -12'
            'Q32 1 24 13C17 20 -17 20 -24 13Q-32 1 -35 -12Z')
    vo = kim_loai(dang, 'M5 -7Q12 12 -17 15L-31 12V22H38V-23H4Z',
                  'M-31 -8L-26 -5Q-23 4 -17 9Q-23 8 -25 6ZM-22 -3L-19 -2L-17 3ZM30 -5Q28 4 21 10L25 1Z',
                  m, trong=L('M-27 7C-17 16 17 16 27 7', .96, m.net), w=2.1)
    mieng = 'M-34 -17C-30 -25 -24 -16 -15 -14Q0 -11 15 -14C24 -16 30 -25 34 -17C33 6 -33 6 -34 -17Z'
    vo += khoi(mieng, m, 'M-36 -23H34L17 -6Q-7 5 -35 -11Z', w=1.22, net=m.net)
    vo += L('M-32 -16Q-29 -21 -22 -15M24 -16Q30 -20 32 -16M-31 -11Q-28 -6 -17 -4', 1.5, m.sang)
    vo += P('M-27 -15Q-21 -10 -10 -10L-15 -6Q-25 -9 -27 -15Z', m.net, 0)
    go_ = kim_loai('M-16 -5C-15 -22 15 -22 16 -5C12 0 -12 0 -16 -5Z',
                   'M1 -19Q13 -9 -8 -2L-8 1H19V-19Z', 'M-13 -7Q-12 -13 -4 -14L-7 -10Z', m, w=1.35, net=m.net)
    go_ += L('M-7 -6Q-5 -5 -2 -5.5', .8, m.bong)
    return G(vo + go_, f'translate({x} {y}) scale({k})')


def bac_nen():
    hai = bong(0, 30, 76, 7) + nen_kim_loai(-36, 6, 1, BAC) + nen_kim_loai(32, 14, 1.06, BAC)
    hinh = bong(0, 36, 84, 7)
    for x, y in ((-44, 18), (44, 18), (0, 26), (-23, -8), (23, -8), (0, -42)):
        hinh += nen_kim_loai(x, y)
    return {'': hinh, 'hai': hai}


def mat_tien():
    """Hai đường bao ngược chiều để khoét xuyên cả vành và mặt đồng tiền."""
    lo = 'M-14 -14V14H14V-14Z'
    ngoai = 'M-60 0A60 60 0 1 1 60 0A60 60 0 1 1 -60 0Z'
    trong = 'M-51 0A51 51 0 1 1 51 0A51 51 0 1 1 -51 0Z'
    vien = kim_loai(ngoai + lo, 'M31 -60L-17 61H62V-60Z',
                    'M-62 -30L-44 -26L-20 -54L-21 -61H-62ZM-61 -15L-50 -13L-49 -21L-60 -24Z', VANG, w=2.6)
    vien += L('M-13 -54L-9 -55M24 50Q43 41 50 24', 2.1, VANG.sang)
    vien += khoi(trong + lo, DONG, 'M35 -54Q54 19 -26 52H55V-54Z', w=1.6, net=DONG.net)
    vien += L('M-48 -1A48 48 0 0 1 18 -44', 2, DONG.bong)
    vien += L('M-38 31A49 49 0 0 0 42 25', 1.2, VANG.sang)
    vien += P('M-19 -19H19V19H-19Z' + lo, VANG.goc, 1.5, DONG.net)
    vien += P('M-14 -14H14L11 -11H-11V14H-14Z', DONG.bong, 1.1, DONG.net)
    vien += L('M-17 14V-17H15M-12 16H16V-11', 1.45, VANG.sang)
    for x, y, tu in ((0, -26, '太'), (0, 43, '平'), (35, 8, '通'), (-35, 8, '寶')):
        vien += chu(x-.65, y-.7, tu, 23, VANG.sang) + chu(x, y, tu, 23, '#523020')
    return vien


def coc_tien(x, so):
    coc = ''
    for i in range(so):
        dong = kim_loai('M-38 0H38V10C38 27 -38 27 -38 10Z', 'M7 -1L4 22H40V-1Z',
                        'M-28 3L-30 24H-25L-22 3ZM-20 5L-22 24H-20L-18 5Z', DONG, w=1.9)
        dong += L('M-36 6C-30 21 30 21 36 6', .8, DONG.net)
        if i == so-1:
            dong += P('M-8 -2.7H8V3H-8Z', DONG.net, 0)
            dong += G(mat_tien(), 'scale(.63 .215)') + L('M-38 0C-38 17 38 17 38 0', 1.6)
        else:
            dong += E(0, 0, 38, 12.8, VANG.goc, 1.05)
        coc += G(dong, f'translate({x} {44-i*10})')
    return coc


def dong_tien():
    chong = bong(0, 62, 90, 8) + coc_tien(-44, 6) + coc_tien(42, 4)
    chong += G(mat_tien(), 'translate(8 26) scale(.62)')
    return {'mot-dong': mat_tien(), 'chong': chong}


do('bac-nen', 'Bạc nén', (-92, -76, 184, 126), bac_nen(), .3)
do('dong-tien', 'Đồng tiền', (-94, -78, 188, 160), dong_tien(), .2)


def nghe_dong():
    """Nghê phủ phục nhìn nghiêng. Bờm, đuôi và bắp đùi chạm xoáy như mây."""
    m = DONG_CO
    duoi = kim_loai('M28 -19C60 -15 37 -49 56 -51C50 -44 64 -42 59 -27Q58 -35 54 -35'
                    'C60 -7 41 -5 29 -6Z', 'M59 -53L56 -26Q50 -12 29 -13V0H64V-52Z',
                    'M42 -19C50 -27 44 -41 53 -46Q49 -40 50 -34Q52 -23 42 -19Z', m, w=2.1)
    duoi += L('M41 -12Q54 -18 52 -33M54 -43Q59 -39 59 -35', 1.25, m.net)
    than = kim_loai('M-35 -4L-29 -40Q-13 -64 11 -44C24 -38 40 -42 44 -23Q47 -6 31 1L17 2L13 -9Q3 -7 -11 -12L-17 1Z',
                    'M-22 -32Q5 -39 20 -21L48 -41V7H-36Z', 'M6 -43Q11 -40 27 -38L21 -35Z', m)
    than += kim_loai('M17 -9C4 -21 14 -39 29 -35C47 -31 43 -7 33 0Q29 6 8 4C1 2 6 -6 17 -5Z',
                     'M25 -38C43 -23 31 -6 20 -4L17 7H47V-38Z',
                     'M14 -23Q15 -32 24 -32Q17 -30 14 -23ZM8 0L12 -3H17Z', m, w=1.9)
    than += L('M18 -12C25 -8 35 -17 30 -24C26 -30 17 -26 20 -20Q23 -16 26 -20M11 4Q10 0 14 -1M17 4L19 0', 1.38, m.net)
    than += P('M-40 -26Q-49 -13 -43 -6Q-54 -6 -53 2Q-48 6 -33 3L-26 -23Z', m.bong, 2)
    than += L('M-48 2Q-49 -1 -46 -3M-42 2L-40 -2', 1.15, m.net)
    chan = kim_loai('M-24 -32C-29 -13 -21 -14 -24 -6C-39 -9 -43 6 -34 7Q-21 9 -10 6L-9 0'
                    'Q-14 -8 -6 -15C5 -27 -13 -38 -24 -32Z',
                    'M-27 -34L-10 -25L-20 -14L-16 -4Q-16 4 -30 9H2V-34Z',
                    'M-22 -19L-20 -14L-20 -9Q-24 -12 -22 -19ZM-35 0Q-32 -5 -27 -3L-31 0Z', m, w=2)
    chan += L('M-32 6Q-34 1 -29 0M-25 6Q-27 1 -23 0M-24 -6Q-20 -6 -18 -4', 1.25, m.net)
    bom = ''
    for x, y, g, k in ((-20, -70, -93, 1), (-4, -65, -55, 1), (4, -52, -25, 1.16),
                        (6, -38, 8, 1.12), (1, -25, 47, .94), (-11, -24, 84, .87)):
        xoay = kim_loai('M-11 -10Q4 -15 15 -4L9 -4Q16 5 11 12Q10 7 7 6C4 13 -11 12 -11 3Z',
                        'M4 -11Q11 3 -9 8V15H17V-10Z', 'M-6 -7Q0 -11 6 -5Q1 -7 -6 -4Z', m, w=1.85)
        xoay += L('M7 6C12 -4 -5 -9 -5 0C-5 6 3 5 2 0', 1.24, m.net)
        bom += G(xoay, f'translate({x} {y}) rotate({g}) scale({k})')
    dau = kim_loai('M-45 -56Q-40 -75 -16 -70Q-4 -64 -7 -47Q-3 -30 -21 -25L-29 -19'
                   'L-30 -25Q-43 -19 -49 -29L-44 -36L-54 -39Q-59 -50 -50 -52Z',
                   'M-12 -75Q-13 -49 -30 -42L-26 -35L-49 -30L-53 -20L-5 -14L1 -75Z',
                   'M-43 -58Q-37 -69 -23 -67L-31 -64ZM-52 -49L-43 -51L-46 -47Z', m, w=2.35)
    dau += P('M-49 -39Q-38 -39 -33 -43Q-29 -31 -46 -30Z', m.net, 1.3, m.net)
    dau += P('M-47 -40L-39 -41L-44 -33ZM-36 -32L-39 -31L-36 -37Z', m.sang, .85, m.net)
    dau += P('M-55 -49Q-45 -51 -47 -45L-52 -42Q-51 -46 -56 -46Z', m.net, 0)
    dau += P('M-43 -55L-27 -60Q-35 -46 -43 -55Z', m.net, 1, m.net)
    dau += L('M-42 -58Q-29 -60 -25 -65M-38 -54L-35 -55M-44 -28L-38 -28', 1.6, m.sang)
    dau += P('M-22 -61Q-18 -75 -3 -70Q-9 -68 -10 -60Q-13 -53 -20 -55Z', m.goc, 1.7, m.net)
    dau += L('M-18 -59Q-17 -64 -11 -66M-31 -48C-20 -57 -11 -44 -18 -39Q-25 -35 -25 -42Q-24 -46 -21 -43', 1.55, m.net)
    dau += L('M-42 -44C-30 -50 -27 -32 -17 -35Q-25 -30 -32 -38', 2, m.sang)
    return duoi + than + chan + bom + dau


def an_trieu_dinh():
    de = son_mai('M-59 35H60V64L49 72H-59Z', 'M8 31L34 75H62V35ZM-60 35H62V50H-60Z',
                 'M-54 48H-50V69H-54Z')
    de += L('M49 44V71M-58 65H49L59 57', 1.48, SON.net)
    de += L('M-56 67H22M-56 52H-26', 1.1, SON.sang)
    mat = kim_loai('M-64 10H51L64 -12V30L51 45H-64Z', 'M51 10L66 -14V46H51ZM-66 10H51V18H-66Z',
                   'M-58 18H-53V42H-58ZM-50 20H-48V40H-50Z', DONG_CO)
    mat += L('M51 10V45M-63 18H51L63 -1M-63 39H51L63 24', 1.45, DONG_CO.net)
    mat += hoi_van(-56, 24, 7, 1.02, DONG_CO.net, 1.55) + L('M-60 41H23M-59 21H44', 1.15, DONG_CO.sang)
    mat += P('M-64 10L-51 -12H64L51 10Z', '#D8A25B', 2.35)
    mat += L('M-59 7L-50 -9H-39M-57 7H43', 1.45, DONG.sang) + E(3, 0, 49, 7, DONG.bong)
    return bong(0, 74, 74, 8) + de + mat + nghe_dong()


def an_trieu_dinh_dau():
    """Mực son hơi sứt dọc mép khuôn. Giữ trống bốn ô chữ."""
    son = '#A33122'
    nga = '#FAEAD0'
    dau = P('M-56 -53Q-56 -56 -52 -56L15 -55.6L53 -56Q56 -56 56 -51V21L55.6 52Q56 56 52 56H-53Q-56 55 -56 51Z', son, 0)
    dau += L('M-48 -48H48V48H-48Z', 3.15, nga)
    dau += L('M-52 -32V-52H-29M30 52H52V30M-52 37V52H-41M41 -52H52V-38', 1.1, nga)
    for x, noi_dung in ((23, '招討'), (-23, '之印')):
        dau += chu_doc(x, -9, noi_dung, 40, nga, 1.1)
    for x, y, g in ((-56, -35, 0), (-56, 19, 0), (16, -56, 90), (-14, 56, -90), (56, 32, 180), (56, -20, 180)):
        vet = P('M.6 .2l.4 -1.6l1.7 -.4l-.4 1l-1.3 1.5ZM2 5l.7 -.5l.2 1ZM1 -6l.3 -2l.7 .5l-.4 1Z', nga, 0)
        dau += G(vet, f'translate({x} {y}) rotate({g})')
    return dau


do('an-trieu-dinh', 'Ấn triều đình', (-86, -96, 172, 182), an_trieu_dinh(), .3)
do('an-trieu-dinh-dau', 'Dấu ấn đóng', (-66, -66, 132, 132), an_trieu_dinh_dau(), .3)


def cuon_gam(x, y, m, k=1):
    """Gấm dệt nhành mai, hai biên kim tuyến và đai lụa thắt nút."""
    dang = 'M-40 -16H39V16H-40C-51 16 -51 -16 -40 -16Z'
    theu = L('M-35 6C-23 8 -22 -6 -13 -3Q-3 0 3 -4M4 6Q12 7 16 1T33 -4', 1.1, GAI.goc)
    for a, b, g in ((-28, 6, 12), (-16, -3, 141), (21, -2, -35), (26, -3, 148)):
        la = P('M0 0Q-6 -4 -1 -7Q2 -4 0 0Z', GAI.goc, .6, m.net)
        theu += G(la, f'translate({a} {b}) rotate({g})')
    for a, b, r in ((-22, 1, 5.4), (-15, -12, 3.2), (18, 2, 5.3), (18, -11, 2.8), (-16, 12, 2.8)):
        theu += G(hoa_mai(0, 0, r, '#EAD09A', m.net, DONG.bong), f'translate({a} {b}) scale(1 {1 if abs(b)<6 else .56})')
    for a in (-37, 29):
        bien = P('M0 -17C-7 -13 -7 13 0 17H6C-1 13 -1 -13 6 -17Z', m.net, .85, m.net)
        bien += L('M1 -16C-6 -11 -6 11 1 16M5 -16C-2 -11 -2 11 5 16', 1, DONG.goc)
        theu += G(bien, f'translate({a} 0)')
    than = vai(dang, 'M-51 4Q-19 2 1 5L44 3V17H-51Z', 'M-47 10Q-23 9 3 11L42 10', m,
               'M-44 -8Q-37 -14 -11 -11L-26 -9ZM7 -9L12 -12H37L36 -10Z', trong=theu, w=2.2)
    than += E(39, 0, 8, 16, m.sang, 2.1)
    than += L('M39 15C46 17 49 -12 39 -12C32 -12 31 10 39 10C44 10 45 -7 39 -7C35 -7 36 5 39 5Q41 5 40 0', 1.1, m.net)
    than += E(39, 0, 1.6, 3.5, m.net)
    dai = vai('M2 -16C-6 -14 -7 13 2 16H9C1 10 2 -11 9 -16Z', 'M-6 0L8 2V18H-6Z', m=GAI,
              anh='M-4 -9L7 -11L6 -7L-3 -6Z', w=1.2)
    dai += day('M0 -2C-17 -12 -12 6 0 -2C13 -12 15 7 0 -2M0 -1L-8 9M0 -1L8 7', 1.7, DONG.sang, .8)
    dai += dinh(0, -2, 3.1)
    return G(than + dai, f'translate({x} {y}) scale({k})')


def gam_voc_vang_bac():
    gam = cuon_gam(-47, -6, LAM) + cuon_gam(45, -6, LUA_DO) + cuon_gam(0, -37, LUC)
    khay = son_mai('M-104 24H104L93 44C79 55 -79 55 -93 44Z', 'M22 30L12 55H105V27Z',
                   'M-92 30L-85 50L-79 51L-84 31Z', TRAC)
    khay += L('M-94 39C-72 51 72 51 94 39', 1.45, DONG.goc)
    khay += E(0, 24, 104, 13, SON.goc, 2.15) + E(0, 24, 97, 10, TRAC.net, 1.25)
    khay += L('M-97 27Q-81 32 -50 34', 1.3, SON.sang)
    for x, y, m in ((-64, 18, VANG), (64, 18, BAC), (-21, 21, BAC), (21, 21, VANG)):
        khay += nen_kim_loai(x, y, .66, m)
    return bong(0, 55, 108, 9) + gam + khay


def ruong_son():
    nap = son_mai('M-77 -35C-77 -74 77 -74 77 -35L71 -7H-71Z', 'M14 -66L9 -5H81V-67Z',
                  'M-73 -36C-73 -47 -56 -58 -20 -60Q-63 -55 -73 -36Z')
    nap += P('M-69 -32C-66 -61 66 -61 69 -32L65 -9H-65Z', TRAC.net, 1.8)
    nap += L('M-57 -34Q-48 -51 0 -50T57 -34', 1.25, TRAC.goc)
    nap += L('M-72 -34C-72 -67 72 -67 72 -34', 1.35, DONG.goc)
    for huong in (-1, 1):
        nap += G(P('M53 -55L63 -51L59 -20H50Z', DONG.goc, 1.3) + dinh(57, -47, 2.4), f'scale({huong} 1)')
    nap += P('M-68 -14H68L76 4H-76Z', GO_DO.bong, 2)
    for x, y, m in ((-40, -18, BAC), (40, -18, VANG), (0, -22, VANG), (-54, -4, VANG), (54, -4, BAC), (-18, -3, BAC), (18, -3, VANG)):
        nap += nen_kim_loai(x, y, .61, m)
    hom = son_mai('M-76 4H76V63L70 66H-70L-76 63Z', 'M24 4L45 66H77V3ZM-80 4H80V20H-80ZM-80 55H80V68H-80Z',
                  'M-61 17H-53L-50 58H-58ZM-49 23H-47L-46 42Z')
    hom += L('M-74 9H74M-75 59H75', 1.4, DONG.goc) + L('M-76 15H76M-76 55H76', 1.65, SON.net)
    for huong in (-1, 1):
        nep = kim_loai('M62 4H76V63L70 66H62V53Q69 47 64 41V27L62 24Z', 'M71 3H78V68H71Z', 'M64 5H67V24H64Z', w=1.6)
        nep += L('M62 15H75M62 55H75', 1.3, DONG.net)
        for y in (9, 21, 49, 60):
            nep += dinh(69, y, 2.6)
        kham = van_may(39, 37, 1.02, '#E7B560', 1.5)
        kham += L('M21 38Q24 32 30 33M37 46H51M48 29H55', 1.1, DONG.goc)
        hom += G(nep + kham, f'scale({huong} 1)')
    khoa = kim_loai('M-13 5H13V17Q23 21 15 31L8 35L0 42L-8 35L-15 31Q-23 21 -13 17Z',
                    'M6 3V19Q10 34 -14 31V45H24V3Z', 'M-11 6H-7V17L-10 19Z', w=1.8)
    khoa += E(0, 24, 10, 10, DONG.goc, 1.1, DONG.net)
    khoa += E(0, 22, 3.4, 3.4, INK) + P('M-1 23H1L2 30H-2Z', INK, 0)
    khoa += R(-11, 1, 22, 8, 2, VANG.goc, 1.5) + L('M-8 3H8M-6 2V8M6 2V8', 1, DONG.net)
    return nap + hom + khoa


def le_vat():
    gam = cuon_gam(-40, 30, LAM) + cuon_gam(44, 30, LUA_DO) + cuon_gam(2, -2, LUC) + cuon_gam(4, -34, TIM)
    return bong(0, 72, 168, 9) + G(ruong_son(), 'translate(-74 6)') + G(gam, 'translate(84 22) scale(.92)')


do('gam-voc-vang-bac', 'Gấm vóc, vàng bạc (quà đền ơn)', (-118, -70, 236, 146), gam_voc_vang_bac(), .55)
do('le-vat', 'Lễ vật: rương vàng bạc, gấm vóc', (-176, -84, 352, 168), le_vat(), .62)


def chuong_vang():
    khoen = E(0, -67, 7.5, 7.5, 'none', 5.8) + E(0, -67, 7.5, 7.5, 'none', 2.6, VANG.goc)
    khoen += L('M-6 -69Q-5 -73 -2 -74', 1.4, VANG.sang)
    khoen += kim_loai('M-5 -61H5L9 -49H-9Z', 'M1 -62L3 -48H10V-62Z', 'M-3 -60L-6 -51H-3Z', w=1.8)
    khoen += E(0, -51, 12, 3.6, VANG.goc, 1.7)
    hoa_van = ''
    for i in range(-3, 4):
        g = radians(i*23)
        a, b = sin(g), cos(g)
        hoa_van += canh_sen(round(24*a, 2), round(-30+5*b, 2), 8.1*b, 7+6*b, VANG)
        hoa_van += G(dinh(0, 0, 3.1, VANG), f'translate({27*a:.2f} {-13+6*b:.2f}) scale({b:.3f} 1)')
    hoa_van += L('M-31 -24C-25 -15 25 -15 31 -24M-32 -2C-25 8 25 8 32 -2', 1.4, VANG.net)
    hoa_van += L('M-29 -21C-21 -12 21 -12 29 -21M-31 1C-25 11 25 11 31 1', .85, VANG.net)
    than = kim_loai('M-34 24C-26 6 -31 -35 -19 -45C-12 -53 12 -53 19 -45C31 -35 26 6 34 24Q0 36 -34 24Z',
                    'M3 -53C16 -29 6 14 4 33H37V-53Z',
                    'M-18 -41Q-13 -47 -4 -46L-13 -43ZM-20 -36Q-25 -28 -26 17L-21 21Q-22 -20 -16 -32ZM-17 -15L-17 -3L-15 -9Z', VANG, trong=hoa_van)
    than += van_may(0, 16, .77, VANG.net, 1.38)
    chan = kim_loai('M-33 20C-19 27 19 27 33 20L36 27C23 35 -23 35 -36 27Z',
                    'M5 20L3 34H38V20Z', 'M-27 21L-30 30L-23 31L-21 23Z', VANG, w=2)
    chan += L('M-32 26Q-9 33 31 26', 1, VANG.net)
    return G(khoen + than + chan, 'translate(-46 26)')


def khanh_bac():
    treo = day('M-18 -15L0 -47L18 -15M0 -11V9', 2.6, LUA_DO.goc, .92)
    treo += L('M-16 -20L-3 -43M4 -39L15 -20', .75, LUA_DO.sang)
    treo += dinh(0, -46, 3.5) + tua(0, 8, 1.03)
    canh = 'M0 -33L54 -1L45 19L0 -5L-45 19L-54 -1Z'
    than = P('M-54 -1L-45 23L0 -1L45 23L54 3V-1L0 -29Z', BAC.bong, 2)
    than += kim_loai(canh, 'M12 -31Q23 -11 12 7L44 24H56V-30Z',
                     'M-49 -2L-11 -25L-16 -18L-43 -1ZM-48 2L-40 -2L-45 5Z', BAC, w=1.65)
    than += L('M-50 0L0 -29L50 0M-44 14L0 -10L44 14', .88, BAC.net)
    for huong in (-1, 1):
        may = van_may(0, 0, .81, BAC.net, 1.55)
        than += G(may, f'scale({huong} 1) translate(27 -2.5) rotate(30)')
        than += dinh(huong*18, -15, 2.65)
    than += E(0, -20, 5.4, 5.4, DONG.bong, 1.2, DONG.net) + dinh(0, -20, 4.2, VANG)
    return G(treo + than, 'translate(48 0)')


def goi_khan():
    tai = ''
    for huong in (-1, 1):
        nut = vai('M-5 -29C-16 -49 -55 -60 -46 -40Q-38 -28 -5 -29Z',
                  'M-46 -45Q-19 -39 -8 -30H-49Z', 'M-40 -44Q-22 -43 -12 -34', TIM,
                  'M-44 -46Q-41 -51 -30 -46Z', w=2.15)
        nut += L('M-34 -48Q-30 -38 -36 -34', 1.55, GAI.goc)
        tai += G(nut, f'scale({huong} 1)')
    dang = 'M0 -36C-37 -33 -82 2 -76 38C-72 60 -39 62 0 62S73 59 76 37C81 2 40 -31 0 -36Z'
    bong_vai = ('M6 -38C35 -19 29 10 54 19C40 50 -13 64 -66 48L-81 68H82V-38Z'
                 'M-8 -30C-22 -14 -37 -8 -50 39Q-46 4 -8 -30ZM-5 -28Q-11 4 -9 18L0 -27Z')
    nep = 'M-11 -26Q-42 -4 -47 29M-20 -14Q-19 -6 -36 9M-8 -21L-10 -6M10 -27Q28 -3 29 26M-62 44Q-41 54 -18 53'
    hoa_ = ''
    for x, y, r in ((-60, 23, 5), (-59, 39, 3), (-31, 26, 6), (-19, 17, 3), (8, 27, 6), (19, 38, 3), (59, 32, 5)):
        hoa_ += hoa_mai(x, y, r, TIM.sang, TIM.bong, GAI.goc)
    than = vai(dang, bong_vai, nep, TIM, 'M-72 26Q-65 -6 -29 -16Q-56 -4 -72 26ZM-22 0L-37 31Q-37 14 -22 0Z', trong=hoa_)
    # Miệng khăn hé, lộ một phần vành chuông.
    than += P('M15 -18Q32 -5 36 25Q55 14 64 19L56 0Q36 -20 15 -18Z', TIM.net, 1, TIM.net)
    than += kim_loai('M34 3C40 -8 53 -14 62 6L42 21Z', 'M43 -11L48 17H66V-11Z',
                     'M36 4Q39 -3 45 -4L40 2Z', VANG, w=1.7)
    than += L('M39 -1Q48 -2 57 9M37 2Q46 1 54 11', 1, VANG.net)
    than += dinh(41, 8, 2.65)
    vat = vai('M4 -31Q33 -10 41 18Q55 4 66 5C76 10 82 40 64 49Q42 64 11 59C64 38 20 -10 4 -31Z',
              'M66 3Q68 34 28 45L8 62H78V0Z', 'M65 25Q56 37 46 38', TIM, 'M42 21L55 10L61 10Z', w=1.8)
    vat += L('M13 -20Q32 1 40 24Q56 9 66 9M20 57Q61 59 72 35', 1.35, GAI.goc)
    nut = vai('M-13 -36Q-4 -50 11 -41Q18 -32 8 -24Q-16 -19 -13 -36Z', 'M-15 -29Q4 -26 8 -46L18 -22H-16Z',
              'M-7 -31Q-6 -38 5 -41M-3 -25Q5 -27 8 -34', TIM, 'M-11 -35Q-7 -41 -1 -41Z', w=2.1)
    return bong(0, 60, 86, 8) + tai + than + vat + nut


def do_tho_vang_bac():
    return {'chuong-khanh': bong(-46, 60, 50, 7) + chuong_vang() + khanh_bac(), 'goi-khan': goi_khan()}


do('do-tho-vang-bac', 'Đồ thờ vàng bạc', (-112, -84, 224, 160), do_tho_vang_bac(), .34)


def tru_can():
    de = go('M-46 80Q-45 69 -23 68H23Q45 69 46 80V87Q0 97 -46 87Z',
            'M7 65L17 94H48V64ZM-49 79Q0 89 49 79V96H-49Z', 'M-37 77Q-24 74 -19 75M15 77L30 78')
    de += L('M-44 79Q0 88 44 79M-43 84Q0 92 43 84', 1.2, DONG.goc)
    de += go('M-6 -74H6L9 67H-9Z', 'M1 -78L3 72H12V-78Z', 'M-3 -41Q-1 -21 -4 7M-3 16L-4 43')
    de += L('M-4.5 -43L-5.4 -4', 1.1, GO_DO.sang)
    de += kim_loai('M-9 47H9C9 72 28 61 28 74C21 81 -21 81 -28 74C-28 61 -9 72 -9 47Z',
                   'M1 45L4 81H30V45Z', 'M-6 54C-6 69 -23 67 -23 74L-17 73Q-2 65 -4 54Z', w=2.15)
    de += L('M-23 70C-20 76 20 76 23 70', 1, DONG.net)
    for y in (-55, 44, 53):
        co = kim_loai('M-11 0Q0 -3 11 0V6Q0 9 -11 6Z', 'M2 -2V9H13V-2Z', 'M-8 0H-4V7H-8Z', w=1.7)
        de += G(co, f'translate(0 {y})')
    de += mong(0, 61, .85, TRAC)
    de += P('M-6 -76L0 -99L6 -76Z', VANG.goc, 2.1)
    de += P('M0 -95L0 -78H4Z', DONG.bong, 0)
    return bong(0, 92, 62, 8) + de


def dia_can(tu, m):
    day_treo = day('M0 5V57M0 4L-35 64M0 4L35 64', 1.4, GAI.goc, .65)
    day_treo += E(0, 2, 4.5, 6, 'none', 3.5) + E(0, 2, 4.5, 6, 'none', 1.6, DONG.goc)
    day_treo += dinh(0, 0, 3.5)
    dia = kim_loai('M-42 62C-38 83 38 83 42 62Z', 'M9 63Q9 73 -2 79H43V61Z',
                   'M-34 63Q-31 73 -14 74L-25 65Z', w=2.15)
    dia += L('M-32 69Q0 80 32 69', 1, DONG.net)
    dia += E(0, 62, 42, 7, DONG.goc, 2) + E(0, 62, 37, 4.7, DONG.bong, 1.05, DONG.net)
    dia += L('M-33 65Q-24 68 -7 67M15 67L22 66', 1.2, DONG.sang)
    for x in (-35, 35):
        dia += dinh(x, 64, 2.7)
        dia += day(f'M{x} 64l{-x/7} -8.57', 1.4, GAI.goc, .65)
        dia += L(f'M{x} 64l{-x/5} -12', 1.4, GAI.goc)
    the = son_mai('M-24 36Q-19 36 -19 31H19Q19 36 24 36V62Q0 65 -24 62Z',
                  'M8 30L20 66H25V29ZM-25 58H25V66H-25Z', 'M-22 39L-16 34H-9L-21 43Z', m, w=1.8)
    the += L('M-21 59V38Q-17 38 -17 34H17Q17 38 21 38V59Q0 61 -21 59Z', .86, DONG.sang)
    the += chu(0, 53.5, tu, 17, '#FFF1D4', VIET)
    return day_treo + dia + (the if tu else '')


def don_can(goc, co_chu=True):
    don = kim_loai('M-92 -5Q0 -27 92 -5V5Q0 -11 -92 5Z', 'M-93 0Q0 -18 93 0V6H-93Z',
                   'M-86 -4Q-44 -13 -15 -12Q-58 -8 -86 -4ZM23 -12L68 -6L26 -10Z', w=2.25)
    for huong in (-1, 1):
        dau = P('M78 -6L90 -7Q102 0 91 7L78 4Z', DONG.bong, 1.7)
        dau += L('M81 -5L80 3M85 -5L84 4', 1.25, VANG.sang)
        for x in range(18, 78, 9):
            y = -13+9*(x/92)**2
            dau += L(f'M{x} {y:.2f}v{4 if x%2 else 2}', .96, DONG.net)
        don += G(dau, f'scale({huong} 1)')
    hinh = G(don, f'translate(0 -73) rotate({goc}) translate(0 9)')
    # Hai điểm treo quay quanh chốt. Đĩa luôn nằm ngang.
    g = radians(goc)
    for x, tu, m in ((-92, 'Tình', LUA_DO), (92, 'Hiếu', LAM)):
        a, b = x*cos(g)-9*sin(g), -73+x*sin(g)+9*cos(g)
        hinh += G(dia_can(tu if co_chu else '', m), f'translate({a:.3f} {b:.3f})')
    return hinh


def can_hai_dia():
    gia = tru_can()
    chot = E(0, -73, 10, 10, SON.bong, 2.25) + E(-1, -74, 7.8, 7.8, SON.goc)
    chot += L('M-7 -75Q-5 -80 -1 -80', 1.5, SON.sang) + dinh(0, -73, 5.2)
    return {'thang-bang': gia + don_can(0) + chot, 'hieu-nang': gia + don_can(16.4) + chot,
            'khong-chu': gia + don_can(0, False) + chot}


do('can-hai-dia', 'Cân hai đĩa', (-146, -108, 292, 212), can_hai_dia(), 1)
