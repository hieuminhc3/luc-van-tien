"""Kỷ vật, đàn và bàn cờ."""
from chat_lieu import *


BICH = Mau('#E4F3D3', '#87BAA2', '#46756C', '#304D45')
DAO_HONG = Mau('#FFE0C9', '#D68B7D', '#A4504C', '#753A36')


def _hat(x, y, r, mau=BICH):
    hat = E(0, 0, 5, 5, mau.bong, 1.35)
    hat += E(-.8, -1, 3.95, 3.72, mau.goc) + E(-1.95, -2, 1.35, 1, mau.sang)
    hat += L('M3.3 .6Q3 2.6 1 3.2', .68, mau.goc)
    return G(hat, f'translate({x} {y}) scale({r/5})')


def thoa():
    """Thoa hai chân, cánh hoa bọc vàng, lá ngọc và ba chuỗi rủ."""
    chan = ''
    for x, dai in ((-4, 99), (11, 93)):
        kim = kim_loai(f'M-4 -40H4L2.5 {dai-18}Q2 {dai-2} 0 {dai}Q-2 {dai-2} -2.5 {dai-18}Z',
                       f'M0 -42L-.45 {dai}H6V-42ZM-5 -41H5V-17L-5 -15Z',
                       'M-2.8 -17L-1.25 -17L-1.45 54ZM-1.65 58L-1 58L-1.5 69Z', w=2.1)
        kim += kim_loai('M-5 -32H5L4 -19Q0 -17 -4 -19Z', 'M0 -33H6V-17H0Z', 'M-4 -31H-2V-18H-3Z',
                        trong=L('M-5 -23Q0 -21 5 -23M-5 -26Q0 -24 5 -26', 1, DONG.net), w=1.5)
        chan += G(kim, f'translate({x} 0)')
    chuoi = ''
    for x, y, goc, so in ((-27, -36, 0, 3), (-15, -34, 2, 2), (32, -36, -21, 3)):
        dai = 9*so+5
        hat = day(f'M0 0V{dai}', 1.5, DONG.goc, .75)
        hat += E(0, 1, 3.1, 4.2, 'none', 3.5) + E(0, 1, 3.1, 4.2, 'none', 1.4, DONG.goc)
        for i in range(so):
            hat += _hat(0, 9+i*9, 3.5, MEN_NGOC if i % 2 == 0 else LUA_DO)
        giot = su_men('M0 0C-2 3 -5 7 -5 10A5 5 0 1 0 5 10Q5 6 0 0Z',
                      'M0 0Q5 11 -6 11L-5 17H6V0Z', 'M-3 10Q-3 6 0 5L-1 9Z', BICH, w=1.55)
        giot += P('M-3 2Q0 0 3 2L4 5Q0 3 -4 5Z', DONG.goc, 1.1)
        chuoi += G(hat + G(giot, f'translate(0 {dai})'), f'translate({x} {y}) rotate({goc})')
    dai = kim_loai('M-30 -47Q4 -32 37 -47L35 -37Q4 -20 -28 -37Z',
                   'M-31 -42Q4 -26 37 -43V-22H-31Z', 'M-27 -40Q-12 -33 5 -33L-4 -31Q-17 -32 -27 -40Z', w=2)
    for ben in (-1, 1):
        la = su_men('M10 -47C9 -62 25 -68 34 -67C32 -55 26 -44 10 -47Z',
                    'M10 -47Q23 -52 34 -67V-45H10Z', 'M15 -56Q18 -62 27 -63Q20 -60 15 -56Z', BICH,
                    trong=L('M12 -48Q21 -53 29 -62M22 -55L23 -60M18 -52L25 -52', 1, BICH.net), w=1.9)
        la += day('M8 -43Q19 -31 33 -45C43 -55 30 -60 29 -52', 2.4, DONG.goc, 1)
        la += _hat(29, -52, 3.7, MEN_NGOC) + hoa_mai(24.5, -43, 7.2, GIAY_NGA.sang, DONG.net)
        dai += G(la, f'translate(4 0) scale({ben} 1)')
    hoa = ''
    for goc in range(0, 360, 60):
        canh = 'M0 0C-6 -4 -17 -18 -7 -23Q-3 -25 0 -22Q5 -26 9 -21C14 -14 6 -4 0 0Z'
        vien = P(canh, DONG.goc, 2)
        men = khoi(canh, DAO_HONG, 'M-11 -21Q-1 -9 9 -20L9 1H-11Z',
                   L('M-8 -17Q-9 -23 -3 -22', 1.8, DAO_HONG.sang) + L('M-1 -7L-4 -14M1 -8L3 -16', .85, DAO_HONG.net),
                   w=1.1, net=DONG.net)
        hoa += G(vien + G(men, 'scale(.83 .87)'), f'rotate({goc})')
    for goc in range(30, 360, 60):
        hoa += G(canh_sen(0, -3, 9, 11), f'rotate({goc})')
    hoa += E(0, 0, 7.8, 7.8, DONG.sang, 1.2, DONG.net) + _hat(0, 0, 6.2)
    return G(chan + chuoi + dai + G(hoa, 'translate(4 -53)'), 'rotate(24)')


def _theu():
    """Cành mai thêu dọc góc khăn, cuống và gân lá bằng chỉ xanh rêu."""
    la = Mau('#A6B492', '#728567', '#496150', '#405548')
    nhanh = L('M0 0C-22 -11 -18 -33 -4 -45M-11 -11Q-8 -23 9 -24M-14 -20Q-22 -24 -21 -32', 1.8, la.bong)
    nhanh += L('M-5 -5Q-12 -11 -13 -18M-5 -20L2 -23', .75, la.sang)
    for x, y, goc in ((-10, -9, -73), (-5, -4, 30), (-7, -17, 95), (1, -22, 49), (-15, -31, -21), (-10, -39, 11)):
        canh_la = P('M0 0Q-8 -5 0 -12Q5 -5 0 0Z', la.goc, .75, la.net)
        canh_la += P('M0 0L0 -12Q5 -5 0 0Z', la.bong, 0) + L('M-1 -3L-1 -8', .7, la.sang)
        nhanh += G(canh_la, f'translate({x} {y}) rotate({goc})')
    for x, y, r, m in ((-15, -30, 11.8, '#BC6057'), (8, -24, 8, GIAY_NGA.sang), (-4, -45, 5, DAO_HONG.goc)):
        nhanh += hoa_mai(x, y, r, m, '#8C4844', DONG.sang)
    nhanh += E(-22, -17, 2.2, 2.2, '#BB615B') + E(-2, -34, 1.6, 1.6, '#BB615B')
    return nhanh


def khan():
    lua_dao = Mau('#FFF0D9', '#F0CFBE', '#C2948B', '#91584D')
    chi = '#AA5D54'

    def vien(mep, mui):
        return L(mep, 2.25, chi) + L(mui, .88, chi, 'stroke-dasharray="2.2 2.8"')

    sau = vien('M-55 -53Q-6 -60 43 -60Q49 -25 52 23', 'M-52 -50Q-6 -57 40 -57Q46 -24 49 21')
    sau += G(_theu(), 'translate(28 -19) rotate(5) scale(.68)')
    sau = vai('M-62 -58C-33 -60 8 -68 48 -66C50 -33 57 -11 58 31L-49 43Z',
              'M-62 -58Q-23 -43 22 -14L62 8V44H-61ZM-13 -66Q-5 -47 19 -24Q-8 -42 -13 -66Z',
              m=lua_dao, anh='M-18 -62Q-16 -50 4 -35Q-12 -53 -14 -62Z', trong=sau)
    # Diềm dưới uốn theo ba nếp lụa đổ xuống từ sống gấp.
    dang = ('M-62 -58C-29 -29 17 -5 58 30C62 42 53 53 60 66C46 61 36 73 23 64'
            'C7 74 -1 59 -15 66C-26 72 -34 60 -49 64C-42 54 -53 47 -50 35Z')
    toi_ = ('M-55 -43Q-38 7 -40 42L-35 69H-56ZM-10 -4Q-2 36 -18 70L-4 67Q4 36 -10 -4Z'
            'M12 13Q27 30 19 68L34 68Q25 56 29 42Q30 29 12 13ZM58 27Q47 46 51 68H65V27Z')
    nep = 'M-9 35Q-10 46 -14 54M19 22Q28 37 23 63M-49 37Q-46 40 -45 49M50 50L51 59'
    anh = 'M-54 -46Q-13 -14 47 26L-2 -3ZM-20 -8Q-9 20 -21 56Q-15 27 -20 -8ZM8 14Q21 35 13 51Z'
    mep = 'M-55 -45L-45 35Q-45 44 -42 49L-41 58C-30 58 -24 65 -15 60C-2 53 9 68 23 58C36 67 42 56 52 59Q50 51 53 33Z'
    mui = 'M-51 -39L-42 34Q-42 44 -39 48L-38 55C-30 55 -24 62 -15 57C-2 50 9 65 23 55C36 64 42 53 49 56Q47 51 50 35Z'
    mat = vien(mep, mui) + G(_theu(), 'translate(-17 52) rotate(5) scale(.89)')
    return sau + vai(dang, toi_, nep, lua_dao, anh, trong=mat, w=2.35)


do('thoa', 'Thoa cài tóc', (-72, -92, 144, 190), thoa(), .24)
do('khan', 'Khăn', (-76, -78, 152, 158), khan(), .3)



def quat():
    """Quạt giấy vẽ sơn thủy. Cả hai mép giấy gấp theo cùng các nan."""
    def diem(r, i):
        g = radians(-70 + i*140/24)
        return f'{r*sin(g):.3f} {-r*cos(g):.3f}'

    def cung(r):
        return 'L'.join(diem(r-i%2*1.35, i) for i in range(25))

    def nan(ngoai):
        d = 'M-3 0L-4 -98Q0 -102 4 -98L3 0Z' if ngoai else 'M-2.2 0L-1.65 -51H1.65L2.2 0Z'
        m = TRAC if ngoai else GAI
        tre = go(d, 'M0 1V-101H5V1Z', m=m, w=1.75 if ngoai else 1.18)
        if ngoai:
            tre += L('M-2 -91L-1.5 -48M-1.5 -31V-13', 1.15, GO_DO.sang)
            tre += L('M-3 -93H3M-3 -41H3M-3 -38H3', 1.5, DONG.goc) + dinh(0, -97, 1.65)
        else:
            tre += L('M-1 -39L-.9 -19', .68, GAI.sang)
        return tre

    xuong = ''.join(G(nan(False), f'rotate({i*70/6})') for i in range(-5, 6))
    tranh = E(-17, -78, 8, 8, '#BC6042')
    tranh += L('M-42 -75H-15M-23 -73H-6M-10 -86H7', 1.2, '#FFF2D1')
    tranh += P('M-92 -38L-49 -63L-41 -59L-28 -68L-23 -67L-18 -61L-11 -65L9 -55L28 -71L33 -68L39 -70L84 -34V0H-90Z', '#A1B4A6', 0)
    tranh += P('M-94 -32L-53 -50L-37 -58L-31 -54L-24 -55L-13 -47L23 -60L48 -47L61 -52L92 -30V0H-94Z', '#688B81', 0)
    tranh += P('M-37 -58L-31 -54L-24 -55L-13 -47L-26 -50L-32 -49ZM23 -60L48 -47L30 -50Z', '#496D68', 0)
    tranh += P('M-90 -37Q-44 -34 -32 -42L-54 -45Q-31 -47 0 -45L44 -47L88 -29V0H-89Z', '#BAC9B5', 0)
    tranh += L('M-64 -32H-46M-48 -36H-34M-56 -30H-53M-30 -42H-14M13 -43H32M34 -35H57M59 -30H72', 1, GIAY_NGA.sang)
    tranh += L('M-8 -69q4 -2 6 2q1 -5 5 -5M4 -75q3 -1 5 1q1 -4 4 -4', 1.25, '#435750')
    # Cành mai từ nan cái bên phải, ngọn nhỏ dần về giữa.
    tranh += P('M81 -25L63 -40L57 -53L39 -57L27 -68L41 -60L60 -57L67 -42L91 -30Z', TRAC.net, 0)
    tranh += L('M57 -54L49 -65L48 -72M43 -58L30 -52L18 -55M66 -42L54 -40L43 -45M62 -51L72 -55M41 -59L38 -70M53 -60L57 -64M30 -52V-50', 1.6, TRAC.net)
    for x, y, r in ((28, -68, 5), (42, -59, 7.6), (48, -70, 5.4), (24, -54, 4.5), (60, -52, 6), (51, -41, 5.2)):
        tranh += hoa_mai(x, y, r, '#C77160', '#7B3B32', GIAY_NGA.sang)
    for x, y in ((18, -55), (38, -70), (71, -55), (44, -45), (57, -64), (30, -50)):
        tranh += E(x, y, 2, 2, SON.goc)
    tranh += L('M'+cung(95)+'M'+cung(46), 2, DONG.goc) + L('M'+cung(92), .76, GO_DO.goc)
    for i in range(1, 25, 2):
        nep = 'M'+diem(39, i)+'L'+diem(102, i)+'L'+diem(102, i+1)+'L'+diem(39, i+1)+'Z'
        tranh += toi(nep, .16) + L('M'+diem(40, i)+'L'+diem(101, i), .7, '#89694E', 'opacity=".55"')
        tranh += L('M'+diem(41, i-1)+'L'+diem(101, i-1), .66, '#FFF5D8', 'opacity=".42"')
    bien = 'M'+cung(100)+'L'+'L'.join(diem(42-i%2*1.35, i) for i in reversed(range(25)))+'Z'
    mat = hop(bien, GIAY_NGA.sang, tranh, w=2.15)
    mat += G(nan(True), 'rotate(-70)') + G(nan(True), 'rotate(70)')
    nut = day('M0 0C-8 12 6 10 0 22', 2, LUA_DO.goc, .95) + _hat(0, 15, 3.95) + tua(0, 19, .68)
    nut += E(0, -1, 6.9, 6.9, TRAC.goc, 2) + dinh(0, -1, 5.2) + E(0, -1, 2, 2, DONG.net)
    return xuong + mat + nut


def _chuoi_dao(vang):
    """Dây lụa quấn chéo, hai đai đồng chặn hai đầu cán."""
    lua_ = LUA_DO if vang else Mau('#AC6770', '#6F3743', '#46222E', '#331923')
    day_quan = ''
    for y in range(3, 44, 9):
        vong = P('M-10 -6.5L10 1.5V6L-10 -2Z', lua_.bong, .95, lua_.net)
        vong += P('M-10 1.5L10 -6.5V-2L-10 6Z', lua_.goc, .95, lua_.net)
        vong += L('M-6.5 2L-2 .2M-7 -3.5L-4 -2.3', 1, lua_.sang)
        day_quan += G(vong, f'translate(0 {y})')
    day_quan += toi('M3 -1Q1 25 3 47H10V-1Z', .34)
    can = hop('M-9 -4H9Q6 19 9 47H-9Q-6 19 -9 -4Z', GAI.goc, day_quan, w=2.1)
    for y in (-2, 40):
        dai = kim_loai('M-9 0Q0 -2 9 0V6Q0 8 -9 6Z', 'M1 -2V9H11V-2Z', 'M-7 0H-4V7H-7Z',
                       trong=L('M-9 4Q0 6 9 4', 1, DONG.net), w=1.65)
        can += G(dai, f'translate(0 {y})')
    doc = kim_loai('M-9 46Q0 48 9 46Q14 51 8 54Q0 57 -8 54Q-14 51 -9 46Z',
                   'M3 45Q6 53 -10 53V57H13V45Z', 'M-9 51L-7 48H-4L-6 52Z', w=2.1)
    doc += dinh(0, 51, 2.7)
    if vang:
        doc = E(0, 57, 3.5, 4, 'none', 4) + E(0, 57, 3.5, 4, 'none', 1.85, DONG.goc) + doc
        doc += day('M0 60C-4 64 2 64 0 67', 1.8, SON.goc, .85) + tua(0, 66, .43)
    # Hai đầu chắn tay uốn mây, mộng lưỡi khuất sau đai.
    chan = kim_loai('M-10 -19H10L11 -10H-11Z', 'M1 -20L0 -9H12V-20Z', 'M-8 -20H-5V-10H-9Z', w=1.7)
    chan += L('M-9 -16H9', 1, DONG.net)
    chan += kim_loai('M-7 -13C-13 -12 -16 -19 -20 -14C-25 -8 -18 -3 -11 -4Q0 0 11 -4C18 -3 25 -8 20 -14C16 -19 13 -12 7 -13Z',
                     'M-23 -13Q-19 -5 -10 -9L18 -10L22 -15V0H-23Z',
                     'M-20 -11Q-19 -16 -14 -13L-18 -12ZM10 -11L17 -14L14 -11Z', w=2.15)
    for ben in (1, -1):
        chan += G(L('M6 -8C10 -11 16 -4 18 -10Q18 -13 15 -11', 1.35, DONG.net), f'scale({ben} 1)')
    chan += P('M-9 -9L0 -16L9 -9L0 -1Z', DONG.sang, 1.35, DONG.net)
    chan += _hat(0, -8.7, 4.7) if vang else dinh(0, -8.7, 4.2)
    return can + doc + chan


def dao_nho():
    thep = kim_loai('M-10 -12L-8 -72Q-7 -95 12 -108Q14 -65 10 -12Z',
                    'M11 -107Q3 -87 3 -71L1 -12H14V-109Z',
                    'M-10 -12L-8 -75Q-6 -96 12 -108Q-3 -91 -3 -71L-5 -12ZM-6 -60L5 -71L5 -66L-6 -54ZM-6 -50L2 -58L2 -56L-6 -47Z',
                    THEP, trong=L('M8 -90Q8 -61 6 -28', 1.25, THEP.net) + L('M9 -87L7.6 -38', .7, THEP.sang), w=2.2)
    return G(thep + _chuoi_dao(False), 'translate(-8 14) rotate(38)')


def dao_vang():
    vang = Mau('#FFEBAB', '#D6A352', '#9C643B', '#744328')
    luoi = kim_loai('M-10 -12L-9 -80L0 -104L9 -80L10 -12Z',
                    'M0 -104V-12H12V-104Z', 'M-10 -12L-9 -80L0 -104L-5 -79L-6 -12ZM-6 -54L0 -62V-53L-6 -44Z',
                    vang, trong=L('M0 -96V-38M6 -77L7 -22', 1.2, vang.goc) + L('M0 -84V-43', .86, vang.net), w=2.35)
    luoi += G(van_may(0, 0, .48, vang.net, 1.9), 'translate(0 -31) rotate(-90)')
    return G(luoi + _chuoi_dao(True), 'translate(-8 10) rotate(38) scale(.94)')


do('quat', 'Quạt', (-112, -112, 224, 164), quat(), .36)
do('dao-nho', 'Dao nhỏ', (-72, -92, 144, 172), dao_nho(), .3)
do('dao-vang', 'Dao vàng', (-72, -92, 144, 172), dao_vang(), .28)



def _lon_toc(x, goc, ti_le):
    toc = Mau('#75626E', '#473943', '#2C2430', '#211A24')
    # Chỏm cắt bằng và đuôi lọn chung một viền. Bóng, bốn nét sợi và ánh lụa đều nằm trong đó.
    vien = ('M-13 -69Q0 -72 13 -69L9 -57C8 -25 13 -8 21 16C30 43 31 71 8 88'
            'Q15 74 12 59Q6 78 -17 86C-4 68 -1 51 -8 30C-17 3 -25 -18 -9 -57Z')
    bong_toc = ('M3 -73L2 -55C-3 -19 5 1 11 21C21 54 10 78 -20 87V92H35V-73Z')
    soi = ('M-10 -39C-21 -4 -3 18 0 43'
           'M-3 -45C-10 -6 6 15 8 39Q10 58 -1 71'
           'M4 -40C3 -8 13 9 15 28'
           'M15 7C24 34 27 58 16 74')
    anh = 'M-8 -37C-17 -11 -7 12 0 24C-5 6 -11 -10 -8 -37Z'
    lon = khoi(vien, toc, bong_toc, L(soi, .94, toc.net) + P(anh, toc.sang, 0), w=2.35)

    # Dải lụa vòng qua eo tóc. Hai đuôi nơ phủ lên mép vòng quấn.
    dai = vai('M-9 -62Q0 -64 9 -62L11 -47Q0 -43 -11 -47Z',
              'M2 -64Q4 -53 3 -44H13V-64Z', 'M-9 -51Q-1 -48 9 -51', w=1.85)
    no = ''
    for ben in (-1, 1):
        duoi = vai('M1 0C12 0 11 12 24 15L18 18L19 24C8 21 9 10 1 4Z',
                   'M0 0Q9 3 13 13Q16 18 21 17L20 26H1Z',
                   'M8 6Q11 16 17 19', anh='M11 6Q16 13 21 15Q16 16 11 6Z', w=1.85)
        tai = vai('M1 -2C14 -15 27 -15 27 -5C27 5 16 8 1 2Z',
                  'M0 0Q24 4 27 -8V9H0Z', anh='M9 -6Q18 -14 24 -9Q18 -11 9 -6Z', w=2)
        tai += P('M6 0C12 -4 23 -8 22 -3Q20 2 6 0Z', LUA_DO.net, .9, LUA_DO.net)
        no += G(duoi + tai, f'translate(0 -59) scale({ben} 1)')
    no += vai('M-6 -63Q0 -67 6 -63L5 -55Q0 -51 -5 -55Z', 'M2 -66Q4 -56 -6 -56V-52H8V-66Z',
              anh='M-4 -62Q-2 -64 2 -63Q-2 -62 -4 -59Z', w=1.85)
    return G(lon + dai + no, f'translate({x} 0) rotate({goc}) scale({ti_le} 1)')


def mon_toc():
    """Mỗi nửa dùng lại dáng lượn và nút thắt của lọn nguyên."""
    return {'nguyen': _lon_toc(-4, 0, 1), 'chia-doi': _lon_toc(-44, 6, .83) + _lon_toc(40, -8, .83)}


do('mon-toc', 'Món tóc', (-90, -90, 184, 190), mon_toc(), .24)



def _kham_dan(x, y, k=1):
    """Mai và dây lá khảm trên gỗ trắc ở đầu đàn."""
    kham = hoa_mai(0, 0, 5.2, NGO_DONG.goc, TRAC.net, TRAC.goc)
    for ben in (-1, 1):
        la = L('M-3 4Q6 6 4 10C3 13 -3 11 -1 9', .86, DONG.goc)
        la += P('M1 6Q-5 4 -6 8Q-2 9 1 6Z', DONG.goc, 0)
        kham += G(la, f'rotate({90+90*ben})')
    return G(kham, f'translate({x} {y}) scale({k})')


def _chan_dan(x, y):
    chan = go('M-8 -5H8L6 3Q0 5 -6 3Z', 'M0 -6H9V5H0Z', m=TRAC, w=1.65)
    chan += L('M-6 1Q0 2 6 1', .95, DONG.goc)
    return G(chan, f'translate({x} {y})')


def _cam():
    # Cầm thắt eo và vai. Hàng huy khảm trai lùi về mép sau của mặt đàn.
    lung = ('M-134 -14Q-126 -18 -109 -16L-83 -16C-75 -16 -76 -13 -70 -13H-47Q-43 -13 -40 -17'
            'L71 -21Q75 -16 82 -16H95Q100 -16 103 -22H124Q135 -22 135 -13V5Q135 12 123 12'
            'H103Q100 8 94 8H83Q75 8 71 12L-40 10Q-43 7 -47 7H-70Q-76 7 -83 10L-124 9Q-134 9 -134 5Z')
    than = _chan_dan(-98, 16) + _chan_dan(111, 18)
    than += G(P(lung, TRAC.bong, 2.15), 'translate(0 6)')
    than += P('M-134 4V11Q-134 15 -124 15L-83 16Q-76 13 -70 13H-47Q-43 13 -40 16L71 18Q75 14 83 14H95'
              'Q100 14 103 18H123Q135 18 135 11V2Z', TRAC.bong, 1.8)
    than += L('M-131 11L-84 13Q-76 10 -70 10H-47Q-42 10 -40 13L71 15M103 15H124', .95, TRAC.sang)
    tho = 'M-102 -13Q-91 -12 -88 -13M-36 -14Q-6 -16 18 -15M37 -16L65 -17M-23 6Q22 4 45 7'
    mat = go(lung, 'M-136 4L115 6L110 -24H137V14H-136Z', tho, TRAC, w=2.1)
    mat += L('M-120 -13H-111M-37 -15L68 -19M106 -19H119', 1.05, GO_DO.sang)
    mat += _kham_dan(-125, -4, .82) + _kham_dan(125, -5, 1.06)
    for x in (-113, 110):
        mat += P(f'M{x-2} -13L{x+2} -14V6H{x-2}Z', NGO_DONG.goc, 1.15, TRAC.net)
        mat += L(f'M{x-1} -12V5', .8, GIAY_NGA.sang)
    for i, vi_tri in enumerate((1/8, 1/6, 1/5, 1/4, 1/3, 2/5, 1/2, 3/5, 2/3, 3/4, 4/5, 5/6, 7/8)):
        r = 2 if i == 6 else 1.35
        mat += E(-113+223*vi_tri, -10.65-2.9*vi_tri, r, r*.78, GIAY_NGA.sang, .68, TRAC.net)
    for i in range(7):
        a, b = -7.6+i*1.93, -10.6+i*2.38
        for x, y in ((-118, a), (115, b)):
            mat += E(x, y, 1.23, 1.03, TRAC.net)
        soi = f'M-118 {a}l5 -1L110 {b-1}l5 1'
        mat += L(soi, 1.48, TRAC.net) + L(soi, .95-i*.048, GIAY_NGA.goc)
    return than + mat


def _sat():
    # Thân sắt rộng, ván mặt ngô đồng ghép vào thành trắc cong.
    than = _chan_dan(-101, 24) + _chan_dan(106, 24)
    than += go('M-135 -6H136V11Q136 22 125 22H-123Q-135 22 -135 11Z', 'M-135 18H99L116 10H138V24H-135Z',
               'M-77 17Q-53 16 -44 17M2 18L29 17M55 17H65', TRAC, w=2.1)
    than += L('M-131 17Q-129 19 -122 19H-100M99 19H125Q130 19 132 16', 1.1, DONG.goc)
    for x in (-91, 91):
        than += mong(x, 17.5, .67)
    mat = go('M-135 -11Q-135 -21 -124 -21L124 -23Q136 -23 136 -12V5Q136 13 125 13H-124Q-135 13 -135 5Z',
             'M-136 6H138V14H-136ZM112 -24H138V12H115Z', m=TRAC, w=2.15)
    mat += L('M-132 -10Q-132 -18 -122 -18H-117M113 -20H124Q133 -20 133 -12', 1, TRAC.sang)
    mat += _kham_dan(-125, -4) + _kham_dan(125, -5, 1.12)
    tho = 'M-90 -16L-51 -17M-17 -17Q4 -16 38 -18M52 -18H85M-80 7Q-24 8 -15 7M21 7H42'
    mat += go('M-112 -18L110 -20V10H-112Z', 'M-113 6L52 6L66 -21H112V12H-113Z',
              m=NGO_DONG, trong=L(tho, .65, '#B5855C'), w=1.2, net=TRAC.net)
    for x in (-112, 110):
        mat += P(f'M{x-2.4} -19H{x+2.4}V10H{x-2.4}Z', GO_DO.goc, 1.1, TRAC.net)
        mat += L(f'M{x-1} -18V9', 1.3, GIAY_NGA.goc)
    # Đỉnh từng nhạn nằm trên dây, chân chẻ đôi tì xuống ván.
    day_dan = ''
    nhan = ''
    for i in range(12):
        x = -77 + i*13.8
        y = -15.15 + i*1.53
        soi = f'M-118 {y+2}l6 -1L{x} {y}L110 {y-.4}l6 1'
        mat += E(x+2, y+5.8, 5.4, 1.18, '#A47650')
        for a, b in ((-118, y+2), (116, y+.6)):
            mat += E(a, b, 1.26, .92, TRAC.net)
        day_dan += L(soi, .96, '#69452D') + G(L(soi, .38, GIAY_NGA.sang), 'translate(0 -.24)')
        cau = P('M-4.8 6L-1 -1H1L4.8 6H2L0 3L-2 6Z', TRAC.goc, .88, TRAC.net)
        cau += P('M0 0L1 0L4 5.6H2.2L0 2Z', TRAC.bong, 0)
        cau += L('M-3.4 5L-.7 .6', .73, GO_DO.sang) + P('M-1.4 -1H1.4V.8H-1.4Z', GIAY_NGA.sang, .64, TRAC.net)
        nhan += G(cau, f'translate({x} {y})')
    return than + mat + day_dan + nhan


def dan_cam_sat():
    return bong(0, 62, 140, 8) + G(_cam(), 'translate(0 -34)') + G(_sat(), 'translate(0 28)')


do('dan-cam-sat', 'Đàn cầm sắt', (-150, -72, 296, 150), dan_cam_sat(), .85)



def _quan(trang):
    """Tâm viên đá ở gốc tọa độ, bóng tiếp xúc lệch sang phải."""
    mau = Mau('#FFFBE6', '#F2E8D1', '#B0A99E', '#695952') if trang else Mau('#A4ACAC', '#43424A', '#24212A', '#19171D')
    da = E(0, 0, 7.5, 4.2, mau.bong, 1.25)
    da += E(-1, -.93, 6.05, 2.95, mau.goc)
    da += E(-2.5, -1.9, 2.25, .78, mau.sang)
    da += L('M5 1Q4 2 2 2.5', .63, mau.goc)
    return da


def _hu_co(x, trang):
    hu = go('M-16 -9C-21 8 -13 15 0 15S21 8 16 -9Z', 'M4 -11Q11 9 -13 10V16H21V-11Z',
            'M-15 -3Q-13 0 -13 3M-12 2L-11 5M11 -5Q14 1 10 6', w=2)
    hu += L('M-14.5 6Q0 15 14.5 6M-15.5 3Q0 12 15.5 3', 1.1, DONG.goc)
    hu += P('M-17 -10C-17 -18 17 -18 17 -10V-7C17 1 -17 1 -17 -7Z', TRAC.goc, 1.5)
    hu += E(0, -10, 17, 5.8, GO_DO.sang, 1.7) + E(0, -10, 14, 4.55, TRAC.net, .8, TRAC.bong)
    da = ''
    for a, b in ((-7.8, -12.6), (7.8, -12.6), (0, -14), (-6, -10), (6, -10), (0, -8)):
        da += G(_quan(trang), f'translate({a} {b}) scale(.74)')
    hu += cat_vien('M-14 -10V-20H14V-10C14 -4 -14 -4 -14 -10Z', da)
    hu += L('M-14 -8Q-11 -6 -5 -6', .86, DONG.sang)
    return bong(x, 2, 22, 4) + G(hu, f'translate({x} -13)')


def ban_co():
    """Giữ thế cờ 9 đường của bản gốc. Chiếu cả quân và lưới từ cùng hệ tọa độ."""
    chan = ''
    for ben in (-1, 1):
        toi_ = 'M74 39H103V62H87Q85 55 88 50H74Z' if ben > 0 else 'M74 39H103V50H88Q85 55 87 62H74Z'
        tho = 'M81 53Q84 55 81 58' if ben > 0 else 'M95 52Q92 55 93 58'
        de = go('M75 39H101V48Q94 52 98 57L96 61H78L76 58Q81 53 75 48Z', toi_, tho, m=TRAC, w=2)
        de += P('M76 58L80 56H95L98 58L96 61H78Z', GO_DO.goc, 1.35) + L('M79 58H95', .85, DONG.goc)
        chan += G(de, f'scale({ben} 1)')
    yem = go('M-99 36H99V47H69L62 51H-62L-69 47H-99Z', 'M-101 36H101V46H-101Z', m=TRAC, w=1.9)
    yem += L('M-66 46L-61 49H61L66 46', .92, GO_DO.sang)
    yem += go('M-108 32H108V42H-108Z', 'M-110 39H110V43H-110ZM68 31H109V42H65Z',
              'M-72 36L-42 37M-18 38Q-6 36 22 37M34 36H54', w=2)
    yem += L('M-105 34H105', 1.12, GO_DO.sang)
    for ben in (-1, 1):
        nep = P('M79 32H107V42H79L76 37Z', TRAC.goc, 1.25, TRAC.net)
        nep += hoi_van(82, 34.5, 2, .62, DONG.goc, 1.45) + dinh(103, 37, 1.9)
        yem += G(nep, f'scale({ben} 1)')
    khung = go('M-108 32L-76 -44H76L108 32Z', 'M64 -45H79L110 33H97Z', m=GO_DO, w=2.2)
    khung += L('M-104 30L-74 -42H74M-104 30H98', 1, GO_DO.sang)
    khung += L('M-108 32L-96 28M108 32L96 28M76 -44L68 -40M-76 -44L-68 -40', 1.2, GO_DO.net)
    tho = 'M-76 4Q-41 0 -7 3T41 4M-66 -26L-34 -27M14 -31Q30 -29 58 -30M12 17Q56 14 83 17M-88 21H-64M-56 21L-41 20'
    khung += go('M-96 28L-68 -40H68L96 28Z', 'M-97 26H97V30H-97Z', m=NGO_DONG,
                trong=L(tho, .7, '#C39760') + L('M-66 -39H66L93 26', .92, NGO_DONG.sang), w=1.45, net=TRAC.net)

    def toa_do(i, j):
        # Cạnh xa rộng 124, cạnh gần rộng 176. Cùng hàng có cùng tỉ lệ.
        k = 1 / (1 - j/8*(1-124/176))
        return (i-4)*15.5*k, -36 + 60*(j/8)*k*124/176, k

    luoi = ''
    for i in range(9):
        for a, b in (((i, 0), (i, 8)), ((0, i), (8, i))):
            x, y, _ = toa_do(*a)
            u, v, _ = toa_do(*b)
            luoi += L(f'M{x} {y}L{u} {v}', 1.12 if i in (0, 8) else .84, '#593723')
    for i, j in ((2, 2), (6, 2), (4, 4), (2, 6), (6, 6)):
        x, y, k = toa_do(i, j)
        luoi += E(x, y, 1.65*k, 1.02*k, '#593723')
    the_co = [(2, 2, 0), (3, 2, 1), (3, 3, 0), (4, 3, 1), (4, 4, 0), (5, 4, 1), (5, 5, 1), (4, 5, 0),
              (3, 5, 0), (6, 2, 0), (6, 3, 1), (2, 6, 1), (6, 6, 0), (1, 4, 1), (7, 5, 0)]
    quan = ''
    for i, j, trang in sorted(the_co, key=lambda q: q[1]):
        x, y, k = toa_do(i, j)
        da = E(1.8, 1.5, 7.6, 3.8, '#6F452C', them='opacity=".52"') + _quan(trang)
        quan += G(da, f'translate({x} {y}) scale({k*.85} {k*.71})')
    return bong(0, 66, 116, 9) + chan + yem + khung + luoi + quan + _hu_co(-112, False) + _hu_co(112, True)


do('ban-co', 'Bàn cờ', (-140, -56, 280, 136), ban_co(), .62)

