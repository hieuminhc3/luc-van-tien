"""Bộ trà mai, bộ rượu sen lam và các nguồn lửa."""
from chat_lieu import *


_SU = Mau('#FFFCEF', '#E6E6D9', '#9DAEB9', '#54687A')
_LAM = Mau('#7291B3', '#345985', '#233D65', '#1D3354')


def _sen_lam():
    """Sen nhìn nghiêng, lá cuộn hai bên. Chừa những nét trắng của nền sứ."""
    sen = P('M0 6C-9 0 -4 -8 0 -13C4 -8 9 0 0 6Z', _LAM.goc, 0)
    sen += P('M-1 1Q-4 -4 0 -10Q-1 -4 -1 1Z', _SU.goc, 0)
    for huong in (-1, 1):
        canh = P('M0 6C1 -1 6 -6 13 -7C11 2 9 5 0 6Z', _LAM.goc, 1.05, _SU.goc)
        canh += P('M3 4Q5 -1 10 -4Q7 0 3 4Z', _SU.goc, 0)
        canh += P('M0 6Q11 1 18 3Q9 12 0 6Z', _LAM.goc, 1.05, _SU.goc)
        canh += L('M1 7C13 13 16 -7 26 -6C35 -5 31 6 25 4C21 3 23 -2 26 0', 1.65, _LAM.goc)
        canh += P('M16 3Q20 7 27 7Q23 12 16 3ZM32 -1Q32 -8 40 -10Q38 -4 32 -1ZM32 1Q37 -3 41 2Q35 5 32 1Z', _LAM.goc, 0)
        canh += E(17, -6, 1.45, 1.5, _LAM.goc)
        sen += G(canh, f'scale({huong} 1) rotate(-5)')
    return sen + P('M-5 10Q0 8 5 10Q0 15 -5 10Z', _LAM.bong, 0)


def binh_ruou():
    """Bình cổ thắt, nắp son có núm, dải lụa thắt lệch bên cổ."""
    chan = su_men('M-22 65H22L25 76C24 82 -24 82 -25 76Z', 'M2 63V82H28V63ZM-27 65V70Q0 80 27 71V65Z',
                  'M-19 72L-15 73L-16 79L-20 78Z', _SU, trong=L('M-26 73C-22 79 22 79 26 73', 1.7, _LAM.bong))
    dai = L('M-24 -33C-20 -26 20 -26 24 -33M-48 4C-32 20 32 20 48 4M-46 39C-28 54 28 54 46 39', 2.4, _LAM.goc)
    dai += L('M-22 -37C-18 -30 18 -30 22 -37M-48 0C-32 16 32 16 48 0M-46 43C-28 58 28 58 46 43', 1.15, _LAM.goc)
    # Vòng lá ngửa dưới chân và lá rủ ở vai, ép ngang dần theo góc quay.
    for i in range(-4, 5):
        goc = radians(i*19)
        x, y = sin(goc), cos(goc)
        la = P('M0 0Q-8 -2 0 -10Q8 -2 0 0Z', _LAM.goc, 0) + L('M0 -2V-6', 1, _SU.goc)
        dai += G(la, f'translate({34*x:.2f} {58+8*y:.2f}) skewX({-x*20:.1f}) scale({1.13*y:.2f} .94)')
        dai += G(la, f'translate({23*x:.2f} {-30.7+5*y:.2f}) skewX({x*32:.1f}) scale({.85*y:.2f} -1.12)')
    dai += G(_sen_lam(), 'translate(0 32) scale(1.04 1)')
    dang = 'M-13 -63C-12 -33 -46 -18 -46 25C-46 61 -28 73 0 73S46 61 46 25C46 -18 12 -33 13 -63Z'
    toi_ = 'M2 -66C2 -30 26 -13 26 21C26 53 -6 68 -40 50L-34 78H50V-66ZM-16 -63V-57Q-1 -54 16 -57V-63Z'
    anh = ('M-36 0C-35 -8 -30 -15 -25 -18Q-29 -10 -30 0ZM-37 4L-30 5L-31 10L-38 9Z'
           'M-11 -40L-7 -53H-4L-8 -39ZM40 20Q44 37 33 48Q39 35 40 20Z')
    than = su_men(dang, toi_, anh, _SU, trong=dai)
    mieng = su_men('M-17 -69H17V-62C17 -56 -17 -56 -17 -62Z', 'M3 -72V-55H20V-72Z',
                   'M-13 -68L-8 -67V-59L-13 -60Z', _SU, trong=L('M-18 -65C-15 -59 15 -59 18 -65', 1.55, _LAM.goc), w=2.2)
    mieng += E(0, -69, 17, 4, _SU.goc, 1.9)
    nap = son_mai('M-13 -70C-12 -84 12 -84 13 -70C13 -66 -13 -66 -13 -70Z',
                  'M0 -82Q10 -73 1 -66H16V-82Z', 'M-10 -73Q-9 -77 -3 -77L-7 -73Z', w=2)
    nap += L('M-12 -72Q0 -68 12 -72', 1.35, DONG.sang)
    nap += E(0, -80, 6, 1.9, DONG.goc, 1.3) + E(0, -84, 4.6, 4.3, SON.goc, 1.85) + E(-1.4, -85, 1.7, 1.2, SON.sang)
    lua_buoc = day('M-14 -52Q0 -46 14 -52', 4.8, LUA_DO.goc, 1.05) + L('M-14 -53Q-10 -51 -3 -50', 1.35, LUA_DO.sang)
    lua_buoc += vai('M12 -51Q15 -46 11 -38L16 -40L19 -36Q22 -45 16 -52Z', 'M16 -51L17 -36H23V-52Z', w=1.55)
    lua_buoc += vai('M16 -52C19 -44 30 -48 34 -36L28 -37L26 -32C23 -43 12 -41 12 -50Z',
                    'M11 -53Q14 -46 24 -43L29 -31H10Z', 'M16 -48Q21 -46 26 -43', anh='M17 -50L24 -46L19 -47Z', w=1.75)
    lua_buoc += E(14, -51, 4.4, 4, LUA_DO.goc, 1.7) + L('M11 -50L15 -54', 1.5, LUA_DO.sang)
    return bong(0, 82, 56, 7) + chan + than + mieng + nap + lua_buoc


def _chen(men, lam, hoa_):
    """Chân và vành chén. Lòng phía trái khuất sáng dưới mép sứ."""
    chan = su_men('M-15 29H15L19 44C19 49 -19 49 -19 44Z',
                  'M2 29V50H20V29ZM-20 28V35Q0 43 20 35V28Z', 'M-13 36L-9 37L-11 46L-16 45Z', men,
                  trong=L('M-20 41C-16 46 16 46 20 41', 2.2, lam.bong), w=2.65)
    dai = L('M-48 -9C-40 6 40 6 48 -9M-39 13C-31 31 31 31 39 13', 2.45, lam.goc)
    dai += L('M-48 -5C-40 10 40 10 48 -5M-39 17C-31 35 31 35 39 17', 1, lam.goc)
    than = su_men('M-46 -14C-42 15 -27 36 0 36S42 15 46 -14Z',
                  'M12 -15C24 10 -2 31 -34 16L-26 39H48V-15Z',
                  'M-41 -5Q-40 0 -36 5L-32 4L-36 -3ZM-35 7L-32 6L-30 9L-33 10ZM38 0Q37 9 30 13Q35 7 38 0Z',
                  men, trong=dai + hoa_, w=2.8)
    mieng = E(0, -14, 46, 12, men.goc, 2.65)
    mieng += E(0, -14, 41, 9, men.bong, 1.25, men.net)
    mieng += P('M-23 -7.3C-15 -20 30 -24 40.4 -14A40.4 8.35 0 0 1 -23 -7.3Z', men.goc, 0)
    mieng += L('M-38 -18Q-30 -22 -14 -23.7M-30 -6.6Q-25 -5.45 -16 -4.45', 1.08, men.sang)
    return bong(0, 45, 40, 6) + chan + than + mieng


def _nuoc(mau, toi_, sang_):
    nuoc = E(0, -12, 38, 6.85, toi_)
    nuoc += P('M-36 -11C-28 -15 0 -19 35 -14C39 -8 7 -5 -13 -6C-27 -7 -34 -9 -36 -11Z', mau, 0)
    nuoc += L('M-26 -12Q-22 -14 -11 -14.6M-6 -14.7H0M20 -8L26 -9', 1.35, sang_)
    return nuoc


def chen_ruou():
    sen = G(_sen_lam(), 'translate(0 15.5) scale(.74 .59)')
    chen = _chen(_SU, _LAM, sen)
    day_ = _nuoc('#E4BC70', '#B18046', '#FFF3C6')
    can = E(0, -10.6, 15, 3.05, 'none', 1.1, _LAM.goc) + L('M21 -11Q29 -12 32 -15', 1.7, _SU.sang)
    return {'day': chen + day_, 'can': chen + can}


def chen_tra():
    mai = P('M-44 5L-28 11L-18 12L-9 16L6 14L17 9L31 6L18 11L7 17L-10 19L-20 15L-31 14Z', LAM.goc, 0)
    mai += L('M-19 13L-13 9L-7 9M-8 17L0 11L7 10M8 15L19 17L25 14M23 9L24 6', 1.3, LAM.goc)
    for x, y, g in ((-22, 12, -39), (-12, 17, -57), (0, 15, 65), (15, 16, 123), (26, 8, 88)):
        mai += G(P('M0 0Q-5 -6 0 -9Q4 -5 0 0Z', LAM.goc, 0), f'translate({x} {y}) rotate({g})')
    for x, y, r in ((-22, 11, 4.4), (-10, 15, 6), (3, 14, 7), (19, 10, 5.2)):
        mai += hoa_mai(x, y, r, MEN_NGOC.goc if x < 15 else '#ACC2B9', LAM.goc, LAM.bong)
    for x, y in ((-7, 9), (25, 14), (24, 6.3)):
        mai += E(x, y, 1.85, 1.85, LAM.goc) + E(x-.5, y-.6, .6, .6, MEN_NGOC.goc)
    hoi = khoi_huong(-10, -28, .79, '#FFFBF2') + G(khoi_huong(-10, -30, .68, '#FFFBF2'), 'scale(-1 1)')
    return _chen(MEN_NGOC, LAM, G(mai, 'translate(0 2.7) scale(.94 .86)')) + _nuoc('#B87734', '#7F4323', '#F7D282') + hoi


do('binh-ruou', 'Bình rượu', (-64, -96, 128, 190), binh_ruou(), .24)
do('chen-ruou', 'Chén rượu', (-58, -38, 116, 96), chen_ruou(), .16)
do('chen-tra', 'Chén trà', (-72, -76, 144, 138), chen_tra(), .17)


def nen_do():
    """Nến song hỷ trên đĩa đồng hứng sáp."""
    de = kim_loai('M-32 84C-32 76 32 76 32 84V87C32 94 -32 94 -32 87Z',
                  'M6 76L4 94H33V76Z', 'M-25 82L-20 82L-22 93H-27Z',
                  trong=L('M-32 84C-30 91 30 91 32 84', 1.25, DONG.net))
    de += kim_loai('M-7 55H7C7 79 25 73 28 83C25 89 -25 89 -28 83C-25 73 -7 79 -7 55Z',
                   'M0 51C8 72 -4 78 3 90H30V51ZM-10 55V68Q0 65 12 70V55Z', 'M-5 68Q-7 75 -22 82L-16 83Q-5 78 -3 68Z',
                   trong=L('M-23 79C-20 85 20 85 23 79', 1, DONG.net), w=2.1)
    de += kim_loai('M-8 59C-14 64 -9 70 0 70S14 64 8 59Z', 'M4 57Q7 68 -9 67V72H14V57Z', 'M-8 65L-6 61H-2Q-3 65 -8 65Z', w=1.8)
    sen = ''
    for i in range(-3, 4):
        goc = radians(23*i)
        sen += canh_sen(round(25*sin(goc), 2), round(54+7*cos(goc), 2), 9*cos(goc), 5.7-.6*abs(i))
    dia = kim_loai('M-34 46C-32 70 32 70 34 46Z', 'M6 45Q15 56 -6 66H37V45Z', 'M-31 48L-26 55L-21 56L-25 49Z', trong=sen)
    dia += E(0, 46, 34, 8, DONG.goc, 2.1) + E(0, 46, 29, 5.45, DONG.bong, 1, DONG.net)
    dia += L('M-30 44.5Q-27 43 -20 41.9M-24 50.5Q-20 51.3 -12 52.1', 1.05, DONG.sang)
    dia += E(3, 46, 21, 4.4, DONG.net)
    sap = Mau('#E78252', '#AD3927', '#76202A', '#652022')
    thep = chu(0, -9, '囍', 23, '#F6CD78')
    for y in (-35, 30):
        vien = L('M-16 0Q0 5 16 0', 1.7, '#E7B366') + L('M-16 3Q0 8 16 3', .85, '#E7B366')
        thep += G(vien, f'translate(0 {y})')
    for huong in (-1, 1):
        la = P('M0 22Q-2 16 0 11Q2 16 0 22ZM1 23Q3 14 9 14Q8 20 1 23ZM3 24Q10 19 13 21Q9 25 3 24Z', '#E8B363', 0)
        thep += G(la, f'scale({huong} 1)')
    thep += E(0, 6, 1.7, 1.7, DONG.sang) + P('M-1.4 26H1.4L0 29Z', DONG.sang, 0)
    nen = khoi('M-15 -62H15V45C15 50 -15 50 -15 45Z', sap, 'M4 -65Q6 -12 4 50H16V-65Z',
               P('M-12 -47L-9 -50L-10.8 -26L-12 -25ZM-12 -21L-10.7 -22L-11 9Z', '#CE5736', 0) + thep)
    # Sáp nguội bám thành từng giọt có độ dài khác nhau.
    giot = ('M-15 -62Q-2 -69 15 -62V-51C15 -46 11 -45 11 -52C10 -55 8 -53 8 -47'
            'C8 -40 3 -41 3 -47C3 -54 -2 -48 -4 -53C-8 -58 -7 -46 -8 -42C-9 -36 -14 -37 -14 -43Z')
    nen += khoi(giot, Mau('#FFC47A', '#CA5535', '#9D3126', sap.net), 'M3 -65L6 -48L3 -38H17V-65Z',
                L('M-12 -54L-11 -45M5 -48V-46M-1 -55L-3 -56', 1.45, sap.sang), w=1.45, net=sap.net)
    nen += L('M-15 -62V-43', 2.4)
    nen += E(0, -62, 15, 3.9, '#DE663B', 2.05) + E(0, -61.6, 9, 2, '#9C3222')
    nen += L('M-11 -62.6Q-9 -64 -3 -64', 1.35, '#FFAD62')
    bac = day('M0 -62Q-2 -68 0 -74', 2.3, GAI.goc, .95) + L('M-1 -70L0 -74', 3.35, TRAC.net)
    return bong(0, 91, 46, 7) + de + dia + nen + bac + lua(0, -74, 1.4, 53)


def duoc():
    """Cán gỗ, bó giẻ tẩm dầu buộc dây gai, lửa lớn tách lưỡi."""
    tho = 'M-3 -6Q-4 8 -2 16T-2 42M-1 2V11M3 32L2 55M-2 65Q-3 75 -2 83M1 74L0 100M-3 93L-2 108'
    can = go('M-7 -24H7L5 111Q0 114 -5 111Z', 'M1 -25L0 114H9V-25ZM-9 -26V-8L9 -5V-26Z', tho,
             trong=L('M-4 -5L-4 9M-3 44L-3 61M-3 86L-3 91', 1.15, GO_DO.sang), w=2.35)
    can += L('M-3.3 107Q0 109 3.3 107', 1.15, GO_DO.net)
    can += kim_loai('M-8 -19H8V-11Q0 -8 -8 -11Z', 'M0 -20V-8H9V-20Z', 'M-6 -18H-3V-9H-6Z', w=1.8)
    vai_chay = Mau('#B16E40', '#80452C', '#47292A', '#362126')
    bo = vai('M-9 -15C-15 -23 -20 -47 -15 -55L-10 -52L-7 -59L0 -55L9 -57L11 -52L16 -54C20 -42 14 -21 9 -15Q0 -11 -9 -15Z',
             'M3 -60Q11 -38 -4 -14L12 -10L23 -55ZM-18 -48L-11 -36L-10 -52Z',
             'M-12 -49L-8 -29M-4 -52L-1 -36M6 -49L2 -26M14 -48L11 -34M-6 -22L-4 -14', vai_chay,
             'M-8 -52L-4 -40L-6 -31ZM-14 -42L-11 -39L-10 -28Z', w=2.25)
    bo += P('M-16 -52L-11 -54L13 -52L16 -43L12 -45L10 -40L7 -46L2 -43L-7 -46L-11 -42Z', TRAC.net, 0)
    for rong, y in ((16, -39), (13, -25), (10, -19)):
        bo += day_thung([(-rong, y-2), (-rong*.5, y-.5), (0, y), (rong*.5, y-.5), (rong, y-2)], 4.15, GAI, 1)
    bo += day_thung([(-16, -38), (-8, -34), (0, -30), (13, -26)], 3.8, GAI, 1)
    bo += day_thung([(-13, -26), (-5, -28), (4, -32), (16, -38)], 3.8, GAI, 1)
    # Cùng ba màu và nét cam của ngọn đèn dầu.
    ngoai = ('M0 -44C-22 -44 -29 -67 -20 -87Q-19 -74 -14 -75C-19 -86 -7 -94 -15 -110Q-3 -104 -3 -90'
             'C7 -102 -5 -114 -3 -127C5 -113 25 -105 19 -79Q26 -84 25 -94C36 -69 22 -45 0 -44Z')
    lua_lon = P(ngoai, '#F58830', 1.5, '#CE5824')
    lua_lon += P('M0 -44C-16 -45 -20 -59 -10 -78Q-11 -70 -7 -69C-9 -84 9 -90 5 -107Q20 -86 12 -67Q18 -69 20 -76C22 -59 12 -44 0 -44Z',
                 '#FFD65C', 0)
    lua_lon += P('M0 -44Q-13 -47 -6 -64Q-4 -58 -2 -60Q-4 -68 6 -80C4 -65 18 -54 0 -44Z', '#FFF6BF', 0)
    for x, y, goc, k in ((-26, -97, 12, .74), (19, -111, -32, 1.1), (-11, -118, -16, .56)):
        lua_lon += G(P('M0 0Q-4 -3 0 -8Q3 -3 0 0Z', '#F58830', .8, '#CE5824'), f'translate({x} {y}) rotate({goc}) scale({k})')
    ma = id_moi()
    quang = (f'<radialGradient id="{ma}"><stop offset="0" stop-color="#FFDC84" stop-opacity=".74"/>'
             '<stop offset=".46" stop-color="#FFAC43" stop-opacity=".37"/>'
             '<stop offset="1" stop-color="#F78C31" stop-opacity="0"/></radialGradient>')
    return can + bo + quang + E(0, -78, 72, 64, f'url(#{ma})') + lua_lon


def nen_huong():
    """Lư đồng có tai cuộn, chân choãi và phù điêu chữ Thọ."""
    chan = ''
    for huong in (-1, 1):
        chan_ = kim_loai('M-7 -9L6 -7C11 -3 6 3 10 10L13 14Q12 18 -4 16Q-9 15 -6 9L-3 4L-9 2Z',
                         'M0 -10Q7 2 1 10L-8 18H15V-10ZM-12 -12V5L13 3V-12Z' if huong == 1 else 'M-1 -11L-3 18H-11V-10ZM-13 -12V3L13 5V-12Z',
                         'M-4 10L-1 5L1 6L-2 11Z' if huong == 1 else 'M5 7L10 13H6L3 9Z',
                         trong=L('M-7 12Q-3 14 12 12', 1.25, DONG.net), w=2.2)
        chan += G(chan_, f'translate({30*huong} 50) scale({huong} 1)')
        tai = 'M48 9C65 -20 72 18 48 19'
        quai = day(tai, 5.5, DONG.bong, 1.15) + L('M50 6C64 -14 69 14 50 17', 3, DONG.goc)
        quai += L('M55 0Q60 -5 63 1', 1.4, DONG.sang)
        chan += G(quai, f'scale({huong} 1)')
    dai = L('M-54 16C-38 30 38 30 54 16', 1.3, DONG.net)
    for huong in (-1, 1):
        may = van_may(30.5, 0, .72, DONG.net if huong < 0 else '#57301F', 1.8)
        dai += G(may, f'translate(0 44) scale({huong} 1) rotate(-13)')
    dai += E(0, 39, 14, 14, DONG.bong, 1.35, DONG.net) + E(-.5, 38, 12, 12, DONG.goc, 1, DONG.sang)
    dai += chu(-.5, 45, '壽', 18.5, '#562D1F')
    than = kim_loai('M-51 4C-57 39 -32 58 0 58S57 39 51 4Z',
                    'M8 2C34 30 4 61 -42 40L-28 63H56V2ZM-55 5V15C-33 25 33 25 55 15V5Z',
                    'M-47 15Q-46 25 -41 29L-36 27L-39 18ZM47 21Q46 29 41 31Q44 27 47 21Z', trong=dai)
    mieng = kim_loai('M-54 4C-54 -11 54 -11 54 4V9C54 24 -54 24 -54 9Z',
                     'M10 -7L7 22H56V-7Z', 'M-43 9L-37 11L-34 19L-41 18Z', w=2.2)
    mieng += E(0, 4, 54, 11.25, DONG.goc, 2.25) + E(0, 4, 46, 8, DONG.net, 1.1, DONG.net)
    mieng += L('M-47 1.7Q-40 -3 -18 -4.9M-38 10.7Q-27 13 -9 13.4', 1.2, DONG.sang)
    tro = E(0, 5.5, 44, 6.3, '#ACA099') + P('M-43 6C-36 -1 25 -3 42 5Q32 9 7 8L-7 10Q-36 10 -43 6Z', '#D9CCB4', 0)
    tro += L('M-34 6l4 -1M-20 4h2M-16 8h1M20 5l4 -1M29 6h1M2 2h4', 1.2, '#98816D')
    que_huong = ''
    for x, dinh_x, cao in ((-9, -21, .98), (0, 1, 1.13), (9, 22, 1.04)):
        tro += E(x+2, 6, 4.6, 1.35, '#827167')
        que = day('M0 5V-86', 2.55, '#B43724', .92)
        que += P('M-1.5 -85H1.5V-47L-1.5 -46Z', GAI.goc, 0)
        que += L('M-.7 -78V-50', .9, GAI.sang)
        que += P('M-2 -81L-2.5 -87Q0 -90 2.5 -87L2 -81L0 -79Z', '#61504C', 1.15, TRAC.net)
        que += E(0, -87, 2.45, 2.1, '#E5682C', 1, '#934328') + E(-.4, -87.5, 1.45, 1.1, '#FFD272')
        do_nghieng = (x - dinh_x) / 93
        que_huong += G(que, f'translate({x} 6) matrix(1 0 {do_nghieng:.5f} 1 0 0) translate(0 -6)')
        que_huong += P(f'M{x-3} 6.5q2 -1 3 0t3 .2l.5 1.2h-6.5Z', '#D9CCB4', 0)
        que_huong += G(khoi_huong(0, 0, cao), f'translate({dinh_x} -89) rotate({x/2}) scale(.8 1)')
    return bong(0, 66, 62, 7) + chan + than + mieng + tro + que_huong


do('nen-do', 'Nến đỏ', (-82, -162, 164, 268), nen_do(), .36)
do('duoc', 'Đuốc', (-76, -146, 152, 270), duoc(), .5)
do('nen-huong', 'Nén hương', (-72, -160, 144, 240), nen_huong(), .34)
