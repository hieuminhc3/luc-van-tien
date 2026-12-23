"""Năm mẫu vẽ rời. Nạp module để đăng ký sáu hình trong chung.DS."""
from chung import *
from chat_lieu import *


def den_dau():
    """Đèn đồng chân sen. Dùng chung cả bấc cháy dở ở hai trạng thái."""
    de = kim_loai('M-38 74C-38 64 38 64 38 74V81C38 91 -38 91 -38 81Z',
                  'M7 64L5 90H42V64Z', 'M-28 68L-30 86L-24 87L-22 68Z',
                  trong=L('M-38 77C-37 86 37 86 38 77', 1.3, DONG.net))
    de += E(0, 74, 38, 7.6, DONG.goc, 1.6) + E(2, 74, 31, 5.6, DONG.bong)
    de += L('M-34 74Q-31 78 -12 79', 1.9, DONG.sang)
    de += kim_loai('M-7 39H7C7 69 26 61 29 72C26 80 -26 80 -29 72C-26 61 -7 69 -7 39Z',
                   'M0 36C6 60 -4 63 2 80H32V37ZM-14 37H12V51Q0 47 -14 49Z',
                   'M-5 50C-5 66 -23 65 -24 72L-17 73C-16 68 -2 66 -3 50Z',
                   trong=L('M-25 69C-19 75 18 75 25 69', 1.05, DONG.net))
    de += E(0, 57, 10, 3.1, DONG.bong, 1.3, DONG.net) + L('M-8 56Q-6 58 -1 58', 1.6, DONG.sang)
    tru = kim_loai('M-7 10H7L5 31H-5Z', 'M1 9V32H9V9ZM-9 10H9V21L-9 19Z', 'M-4 20L-4 29H-2V20Z', w=2)
    tru += kim_loai('M-7 26C-19 32 -10 46 0 46C10 46 19 32 7 26Q0 23 -7 26Z',
                    'M3 23C10 37 1 43 -11 39L-6 48H14V23Z', 'M-9 36Q-10 30 -3 30Q-4 34 -9 36ZM-8 37L-6 36L-6 38L-8 39Z', w=2)
    for y in (14, 25, 45):
        go_ = kim_loai('M-10 0C-10 -3 10 -3 10 0V2C10 5 -10 5 -10 2Z',
                       'M1 -4V6H12V-4Z', 'M-8 0L-4 -1V3L-8 2Z', w=1.7)
        tru += G(go_, f'translate(0 {y}) scale({1.23 if y == 14 else .87} 1)')
    # Cánh ngoài hẹp dần, chân cánh chạy theo vành dưới đĩa.
    dai = ''
    for i in range(-3, 4):
        g = radians(i*22)
        dai += canh_sen(round(31*sin(g), 2), round(10*cos(g), 2), round(11*cos(g), 2), 8.6-abs(i)*.9, DONG)
    dia = kim_loai('M-46 -16C-42 1 -24 13 0 13S42 1 46 -16Z', 'M5 -18Q17 2 -5 15H49V-18Z',
                   'M-40 -9Q-37 -3 -32 -1Q-34 -4 -35 -10Z', trong=dai)
    dia += kim_loai('M-47 -16C-47 -30 47 -30 47 -16V-13C47 2 -47 2 -47 -13Z',
                    'M8 -26V0H49V-26Z', 'M-32 -14L-30 -3H-23L-26 -14Z', w=2)
    dia += E(0, -16, 47, 10.6, DONG.goc, 2.3) + E(0, -16, 40, 7.3, DONG.net, 1.25, DONG.net)
    dia += L('M-43 -17Q-39 -22 -13 -24M-33 -10Q-28 -8 -15 -8', 1.6, DONG.sang)
    dia += E(0, -14.6, 37.5, 5.65, '#B8742F') + P('M-36 -14Q-29 -19 26 -15C11 -13 6 -8 -23 -11Z', '#DA9B41', 0)
    dia += L('M-26 -13Q-19 -15 -8 -14M4 -12H10', 1.45, '#F8D882')
    bac = E(16, -14, 7, 1.5, DONG.net) + day('M13 -14C21 -15 24 -22 26 -30', 3.5, GAI.goc, 1.3)
    bac += L('M16 -16L17 -14M20 -19L22 -17M23 -23L25 -22', 1, GAI.net) + L('M25 -27L26 -31', 4, '#392424')
    than = bong(0, 88, 54, 7) + de + tru + dia + bac
    return {'sang': than + lua(26, -30, 1.37, 45), 'tat': than + khoi_huong(26, -32)}


def am_tra():
    """Ấm men ngọc vẽ mai lam, quai mây buộc qua hai tai sứ."""
    quai = 'M-41 -19C-52 -84 48 -84 39 -19'
    tay = day(quai, 6.7, GO_DO.goc, 1.6) + L('M-43 -28Q-44 -41 -36 -50', 1.6, GO_DO.sang)
    # Lấy điểm trên cung quai để dây quấn bám sát cả hai đầu.
    cung = []
    for i in range(11, 50):
        t = i/60
        u = 1-t
        cung.append((-41*u**3-156*u*u*t+144*u*t*t+39*t**3, -19-195*u*t))
    tay += day_thung(cung, 8.2, GAI, 1.25)
    for x, g in ((-40, 15), (38, -15)):
        tay += G(P('M-5 -4H5V7H-5Z', DONG.goc, 1.6) + L('M-4 -1H4M-4 4H4', 1, DONG.net), f'translate({x} -34) rotate({g})')
    voi = su_men('M42 3C70 1 64 -25 77 -30L93 -25C82 -15 84 27 46 34Z',
                 'M85 -31C75 7 68 12 41 17V38H94V-30Z', 'M58 5C70 2 69 -20 78 -24Q71 5 58 5Z',
                 trong=L('M72 -23Q79 -17 89 -18M67 -21Q78 -13 87 -14', 1.9, LAM.goc))
    voi += G(E(0, 0, 9.1, 4.25, MEN_NGOC.goc, 2) + E(0, .2, 6.2, 2.1, LAM.net), 'translate(85 -28) rotate(16)')
    chan = su_men('M-28 49H28L31 58Q0 67 -31 58Z', 'M4 48V65H34V48ZM-33 48L32 48V56Q0 65 -33 55Z',
                  'M-23 53L-24 61L-18 62L-17 54Z', trong=L('M-31 56Q0 65 31 56', 1.8, LAM.bong))
    # Cành mai già, chồi non và những chỗ ngắt nét như mực dưới men.
    lam = P('M-54 28L-39 28L-23 23L-10 24L10 11L23 9L39 1L25 11L12 13L-8 27L-21 27L-37 33L-51 34Z', LAM.goc, 0)
    lam += L('M-31 28L-18 16L-15 8L-3 1M-10 24L7 28L20 23L34 25M13 26L16.5 32M5 15L9 6L15 0M-22 20L-28 11', 1.55, LAM.goc)
    lam += L('M-35 31L-26 29M-7 24L6 16M-17 13L-9 9', .9, LAM.bong)
    for x, y, g in ((-11, 14, 45), (4, 27, 165), (31, 9, -6), (-27, 27, 195), (32, 25, 65), (-3, 22, -57)):
        lam += G(P('M0 0Q-6 -8 1 -12Q5 -5 0 0Z', LAM.goc, 0), f'translate({x} {y}) rotate({g})')
    for x, y, r in ((-31, 23, 6.5), (-15, 8, 8), (9, 15, 10), (24, 24, 6.5), (29, 5, 5.3)):
        lam += hoa_mai(x, y, r, MEN_NGOC.goc if x < 15 else '#ACC2B9', LAM.goc, LAM.bong)
    for x, y in ((-3, 1), (-28, 11), (15, 0), (38, 1), (16.5, 32)):
        lam += E(x, y, 2.45, 2.55, LAM.goc) + E(x-.7, y-.8, .86, .7, MEN_NGOC.goc)
    dai = L('M-56 -18C-36 -1 36 -1 56 -18M-55 31C-40 53 40 53 55 31', 2.7, LAM.goc)
    dai += L('M-54 -22C-36 -6 36 -6 54 -22M-52 36C-36 57 36 57 52 36', 1.28, LAM.goc)
    bung = su_men('M-56 12C-56 -17 -31 -33 0 -33S56 -17 56 12C56 44 33 57 0 57S-56 44 -56 12Z',
                  'M8 -36C46 -13 27 43 -22 43Q-46 42 -53 32L-37 62H62V-36ZM-31 -34C-26 -13 41 -16 36 -30Z',
                  'M-49 0Q-47 -10 -36 -13Q-39 -7 -43 0ZM-50 4L-44 4L-45 9L-51 10ZM48 14Q48 29 35 36Q44 27 48 14Z',
                  trong=dai + lam)
    for x in (-40, 38):
        bung += E(x, -23, 6.6, 8, MEN_NGOC.goc, 2) + E(x, -24, 3.3, 4.5, LAM.net)
        bung += day(f'M{x} -30v6', 3.4, GO_DO.goc, .75) + L(f'M{x-1} -29v4', .75, GO_DO.sang)
    nap = su_men('M-29 -31C-20 -46 20 -46 29 -31V-27C29 -20 -29 -20 -29 -27Z',
                 'M0 -45Q21 -34 8 -21H30V-45Z', 'M-21 -33Q-18 -38 -8 -38L-16 -32Z',
                 trong=L('M-30 -32C-25 -24 25 -24 30 -32', 2.2, LAM.goc), w=2.2)
    nap += E(16, -34, 1.65, 1.03, LAM.bong) + L('M15 -32.8Q16 -32 17 -32.8', .75, MEN_NGOC.sang)
    nap += E(0, -41, 9, 2.35, LAM.goc) + E(0, -46, 6.5, 5.8, LAM.bong, 2)
    nap += E(-1.5, -47, 4.3, 3.8, LAM.goc) + E(-2.4, -48, 2.1, 1.2, MEN_NGOC.sang)
    return bong(0, 64, 74, 8) + tay + voi + chan + bung + nap


do('den-dau', 'Đèn dầu', (-66, -112, 160, 212), den_dau(), .33)
do('am-tra', 'Ấm trà', (-80, -88, 184, 166), am_tra(), .27)


def dan_ty_ba():
    """Tỳ bà gỗ trắc, mặt ngô đồng, bốn dây qua lược xuống ngựa đàn."""
    dau = go('M-10 -104C-14 -123 -9 -136 7 -139Q5 -135 11 -133C20 -129 19 -118 10 -115L10 -103Z',
             'M0 -141Q10 -123 -5 -116L-9 -103H20V-140Z', m=TRAC, w=2.35)
    dau += P('M-7 -118Q-7 -130 3 -134Q3 -131 9 -130C16 -126 12 -118 6 -119C0 -120 3 -127 7 -125Q0 -130 -7 -118Z',
             DONG.goc, .9, TRAC.net)
    dau += dinh(-1, -115, 2.6)
    # Trục gỗ lắp xuyên hộp đàn, chốt vát có khoen đồng và đầu ngà.
    truc = ((-101, -1), (-94, 1), (-84, -1), (-77, 1))
    for y, huong in truc:
        chot = P('M8 -3H20V3H8Z', TRAC.bong, 1.8)
        chot += go('M17 -3L29 -5Q34 0 29 5L17 3Z', 'M16 0L35 1V6H16Z', 'M20 -1L27 -2', w=1.8)
        chot += P('M28 -5Q33 -7 33 0T28 5Q30 0 28 -5Z', GIAY_NGA.goc, 1.35)
        chot += P('M14 -4H18V4H14Z', DONG.goc, 1.25) + L('M15 -2H17', .9, DONG.sang)
        dau += G(chot, f'translate(0 {y}) scale({huong} 1) rotate(-7)')
    vien = ('M-10 -109H10L12 -45C13 -26 56 9 56 58C56 96 33 116 0 116S-56 96 -56 58'
            'C-56 9 -13 -26 -12 -45Z')
    than = go(vien, 'M1 -115L7 -34Q97 105 -41 107L-36 120H60V-115Z', m=TRAC, w=2.4)
    than += L('M-9 -44C-11 -22 -53 13 -53 57M-50 76Q-46 96 -25 106', 1.35, GO_DO.sang)
    mat = ('M-8 -42H8C12 -23 49 14 49 56C49 90 29 108 0 108S-49 90 -49 56C-49 14 -12 -23 -8 -42Z')
    tho = ('M-24 4Q-21 19 -22 43T-22 76M-19 66Q-19 71 -18 73M-27 21V31M-27 72L-26 76'
           'M24 9Q26 28 24 51M19 49L20 72M-40 48Q-42 63 -39 73M39 40L40 58M24 78L23 85')
    than += go(mat, 'M4 -45C11 2 37 79 -12 109L-11 119H57V-48Z', m=NGO_DONG,
               trong=L(tho, .76, '#BD905B'), w=1.5, net=TRAC.net)
    than += L('M-6 -35C-16 -9 -46 18 -46 56C-46 89 -26 105 0 105S46 89 46 56C46 19 16 -9 6 -35', .95, NGO_DONG.net)
    # Lỗ thoát âm hình trăng khuyết và cành hoa khảm dưới ngựa.
    for huong in (-1, 1):
        lo = P('M29 40C41 47 39 61 29 68Q35 55 29 40Z', TRAC.net, 1.1, GO_DO.net)
        lo += L('M31 43Q39 52 33 62', .85, GO_DO.sang)
        la = L('M5 96C17 98 33 88 30 81C28 77 23 81 26 84', 1.25, TRAC.goc)
        la += P('M14 95Q21 87 25 89Q22 94 14 95ZM9 96Q17 91 13 89Q8 91 9 96Z', TRAC.goc, 0)
        than += G(lo+la, f'scale({huong} 1)')
    than += hoa_mai(0, 95, 7, TRAC.goc, GO_DO.net, DONG.sang)
    can = P('M-9 -108H9L10 -41L7 -35H-7L-10 -41Z', TRAC.bong, 1.3, TRAC.net)
    can += L('M-8 -105L-9 -45', 1, GO_DO.sang)
    can += L('M-6 -71L-5 -101M-2 -71L-4 -84M2 -71L4 -94M6 -71L5 -77', .9, GAI.goc)
    for y, huong in truc:
        can += dinh(huong*4.5, y, 2.15)
    can += P('M-10 -72H10V-68H-10Z', GIAY_NGA.goc, 1.35)
    for i, y in enumerate((-61, -53, -45, -37, -28, -19, -11, -3, 4, 11, 17, 23, 28, 33, 38, 43)):
        rong = round(9.5 + .56*i, 2)
        phim = P(f'M{-rong} 0h{2*rong}v2.35h{-2*rong}Z', NGO_DONG.bong if i >= 4 else GIAY_NGA.goc, .87, GO_DO.net)
        phim += L(f'M{1-rong} .45H{rong-1}', .75, GIAY_NGA.sang)
        can += G(phim, f'translate(0 {y})')
    ngua = go('M-21 75Q0 72 21 75L19 84Q0 87 -19 84Z', 'M-21 79H21V87H-21Z', m=TRAC, w=1.5)
    ngua += L('M-17 76H17', 1.45, DONG.goc)
    for i in (-3, -1, 1, 3):
        x = 4*i
        ngua += E(x, 81, 1.9, 1.8, TRAC.net)
        ngua += L(f'M{2*i} -72L{x} 81', 1.2, '#533827') + L(f'M{2*i-.22} -72L{x-.22} 81', .45, GIAY_NGA.sang)
        ngua += L(f'M{x-1} 81l2 -1', 1.15, GIAY_NGA.goc)
    day_do = day('M-9 -118C-33 -118 -41 -110 -41 -92', 2.2, LUA_DO.goc, .92)
    day_do += dinh(-9, -118, 2.25) + E(-41, -92, 3.4, 4, MEN_NGOC.bong, 1.35) + E(-42, -93, 1.4, 1.5, MEN_NGOC.sang)
    return dau + than + can + ngua + day_do + tua(-41, -89, .88)


def sach_co():
    """Bìa chàm gấm mây, bốn lỗ khâu xuyên, hai góc gáy bọc lụa."""
    sau = P('M-66 83H60V-92L74 -80V96H-54Z', CHAM.bong, 2.5)
    ruot = giay(-65, -91, 126, 174, 11, 11, 4, w=1.5)
    ruot += L('M-43 88H-29M-14 90H11M21 92H45', .7, GIAY_NGA.sang)
    # Vải dệt hoa chìm. Hàng so le, lặn dưới sống gấp và nhãn giấy.
    gam = ''
    for i in range(8):
        for x in range(-68+(i%2)*21, 61, 42):
            gam += van_may(x, -81+i*21, .9, '#547489', 1.2)
    gam += P('M39 -94L42 86H65V-94Z', CHAM.bong, 0)
    gam += L('M-63 80V-89H59M37 -90L40 82', 1.1, CHAM.sang)
    gam += L('M39 -91L42 83M-64 81H61', 1.35, CHAM.net)
    bia = vai('M-66 -92H62V84H-66Z', 'M-67 81L62 81V85H-67Z', m=CHAM, trong=gam)
    goc = ''
    for y, huong in ((-92, 1), (84, -1)):
        boc = P('M42 0H62V15H56Q54 7 42 7Z', '#89513A', 1.2, GO_DO.net)
        boc += L('M43 2H60V13', 1.15, DONG.goc)
        goc += G(boc, f'translate(0 {y}) scale(1 {huong})')
        goc += P(f'M62 {y}l11 11v{15*huong}l-11 -11Z', GO_DO.bong, 1.25, GO_DO.net)
    # Chỉ ôm cả cạnh phải và hai đầu. Bóng dưới sợi chỉ làm rõ lỗ đục.
    mui = 'M48 -92Q47 -85 48 -76Q47 -53 48 -28Q49 -4 48 20Q47 46 48 68L48 84Q54 88 59 95'
    for y in (-76, -28, 20, 68):
        goc += E(48, y, 3.2, 3.2, CHAM.sang) + E(48, y, 2.65, 2.65, '#121B28')
        mui += f'M48 {y}Q55 {y-1} 62 {y}Q68 {y+4} 73 {y+11}'
    chi = L(mui, 2.85, CHAM.net) + L(mui, 2.1, GAI.goc) + L(mui, 1.02, GIAY_NGA.sang)
    for y in (-76, -28, 20, 68):
        chi += L(f'M63 {y+.8}Q68 {y+4} 73 {y+11}', 1.38, '#D4AA69')
        chi += L(f'M48 {y}q1.6 1.4 4 0', 1.15, GIAY_NGA.sang)
    nhan = P('M-53 -79H-13V35H-53Z', CHAM.net, 0)
    nhan += P('M-55 -81H-15V33H-55Z', GIAY_NGA.goc, 1.35, GO_DO.net)
    nhan += P('M-52 -78H-18V30H-52Z', '#F3E5C3', 1, '#985032')
    nhan += L('M-50 -76H-20V28H-50Z', .5, '#985032')
    trang = bong(6, 96, 80, 7) + sau + ruot + bia + goc + chi + nhan
    # tên truyện viết dọc bằng quốc ngữ, mỗi tiếng một dòng, vừa lòng nhãn rộng 30
    ten = ''.join(chu(-35, y, t, 13.2, '#3A2C28', VIET) for y, t in ((-48, 'Lục'), (-18, 'Vân'), (12, 'Tiên')))
    return {'': trang, 'luc-van-tien': trang + ten}


do('dan-ty-ba', 'Đàn tỳ bà', (-68, -148, 136, 274), dan_ty_ba(), .62)
do('sach-co', 'Sách cổ bìa chàm', (-84, -104, 172, 214), sach_co(), .42)


def trong():
    """Trống trận trên giá mộng gỗ, đinh đồng ép theo độ cong của tang."""
    gia = go('M-62 82H62V92H-62Z', 'M-62 89H62V93H-62Z', 'M-39 86Q-27 84 8 86M21 87H33', w=2)
    for huong in (-1, 1):
        # Dựng từng chân để mặt vát luôn ở bên phải theo ánh sáng.
        goc = -huong*20
        chan = go('M-7 -10H7V56H-7Z', 'M2 -11H8V57H2ZM-8 -11H8V16L-8 20Z',
                  'M-4 21Q-2 28 -4 34M-1 39L-2 47', w=2.35)
        chan += mong(0, 33, .88)
        chan += P('M-8 48H8V57H-8Z', TRAC.goc, 1.7) + L('M-7 50H7', 1, DONG.goc)
        gia += G(chan, f'translate({44*huong} 56) rotate({goc})')
        gia += P(f'M{huong*53} 105l{huong*16} -6l{huong*4} 8l{-huong*2} 5h{-huong*19}Z', TRAC.goc, 2)
        gia += L(f'M{huong*54} 108h{huong*15}', 1.1, GO_DO.sang)
    gia += go('M-63 48H63V61Q0 75 -63 61Z', 'M-64 49H64V58Q0 74 -64 58Z', 'M-46 60L-21 63', w=2.25)
    # Hai vành da gập và hàng đinh cùng chạy theo một cung elip.
    dang = 'M-66 -44C-77 -14 -78 21 -64 54C-41 68 41 68 64 54C78 21 77 -14 66 -44Z'
    ghep = ''
    for i in range(-3, 4):
        x = round(66*sin(radians(i*24)), 2)
        ghep += L(f'M{x} -44Q{1.25*x:.2f} 8 {x*.96:.2f} 58', .82, '#80281E' if i < 1 else '#59201D')
    nep = P('M-70 -47H70V-30C55 -8 -55 -8 -70 -30Z', TRAC.goc, 1.5, TRAC.net)
    nep += P('M-68 44C-45 59 45 59 68 44V66H-68Z', TRAC.goc, 1.5, TRAC.net)
    nep += L('M-71 -25C-54 -4 54 -4 71 -25M-70 40C-46 55 46 55 70 40', 1.6, DONG.goc)
    for i in range(-8, 9):
        g = radians(i*9.8)
        x, v = sin(g), cos(g)
        for y, a, b in ((-38, 66, 19), (49, 62, 10.3)):
            tan = G(dinh(0, 0, 2.55), f'translate({a*x:.2f} {y+b*v:.2f}) scale({.28+.72*v:.3f} 1)')
            nep += tan
    # Khoen treo hình bầu dục ở hai vai tang trống.
    quai = ''
    for huong in (-1, 1):
        moc = P('M-5 4L0 -3L6 4V17L0 22L-5 17Z', TRAC.goc, 1.2, TRAC.net)
        moc += E(0, 16, 7, 10, 'none', 4.6, TRAC.net) + E(0, 16, 7, 10, 'none', 2.5, DONG.goc)
        moc += dinh(0, 5, 3.7)
        quai += G(moc, f'translate({huong*65} -5) scale(.82 1)')
        nep += G(van_may(0, 0, .91, '#D5A157', 1.55), f'translate({huong*32} 18) scale({huong} 1) rotate(-6)')
    nep += P('M-8 19Q-3 17 0 10Q3 17 8 19Q3 21 0 28Q-3 21 -8 19Z', DONG.goc, 1.1, SON.net)
    nep += dinh(0, 19, 3.25)
    tang = son_mai(dang, 'M6 -48Q17 -1 8 48Q-40 51 -75 36V70H83V-48Z',
                   'M-49 -35Q-58 -6 -51 28Q-53 -4 -42 -31ZM-39 -25L-45 0L-43 -17Z',
                   trong=ghep + nep + quai, w=2.3)
    mat = E(0, -44, 66, 19.6, GO_DO.goc, 2.4) + E(0, -44.5, 62.5, 17.4, DA_TRONG.goc, 1.4, TRAC.net)
    mat += P('M-60 -44C-58 -64 58 -66 61 -44C55 -58 -43 -63 -60 -44Z', DA_TRONG.bong, 0)
    mat += E(0, -44, 55.5, 14, 'none', 1, '#AC805B') + E(0, -44, 30, 7.5, 'none', .9, '#AC805B')
    mat += E(0, -44, 26, 6.2, '#E8CD9C') + L('M-58 -42Q-52 -34 -24 -31', 1.25, DA_TRONG.sang)
    for x, y, goc in ((-8, -50, -35), (14, -48, 39)):
        mat += E(x+3, y+2.6, 11, 3.6, DA_TRONG.bong)
        can = go('M-3 -65Q0 -68 3 -65L2.5 0H-2.5Z', 'M0 -68H4V0H0Z', 'M-1 -32L-1 -17', NGO_DONG, w=1.8)
        can += P('M-3.5 -66Q0 -69 3.5 -66V-48H-3.5Z', SON.bong, 1.35)
        can += L('M-2.6 -62H2.6M-2.6 -51H2.6', 1.2, DONG.goc)
        can += day_thung([(0, -18), (0, -8)], 6.5, GAI, .94)
        duong_may = L('M-7 -4Q0 -1 7 -4', 1, LUA_DO.net, f'transform="rotate({goc} 0 -1)"')
        dau_dui = vai('M-8 -1C-8 -12 8 -12 8 -1C8 10 -8 10 -8 -1Z',
                      'M1 -10Q10 3 -9 2V9H10V-10Z', anh='M-6 -3Q-5 -6 -1 -6Q-3 -3 -6 -3Z', trong=duong_may, w=2)
        mat += G(can, f'translate({x} {y}) rotate({goc})')
        mat += G(dau_dui, f'translate({x} {y})')
    return bong(0, 112, 80, 8) + gia + tang + mat


do('trong', 'Trống trận', (-92, -124, 184, 250), trong(), .95)
