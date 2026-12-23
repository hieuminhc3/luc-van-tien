"""Văn phòng tứ bảo, thư từ và sách."""
from chat_lieu import *


def but_long():
    """Cán trúc, đốc buộc dây treo, cổ bút sơn then."""
    quai = 'M-1 -104C-1 -110 -10 -122 -2 -124C7 -125 5 -115 1 -104'
    doc = day(quai, 2.1, LUA_DO.goc, .85) + L('M-5 -117Q-7 -123 -2 -124', .95, LUA_DO.sang)
    doc += son_mai('M-6 -94V-102Q-6 -107 0 -107T6 -102V-94Q0 -92 -6 -94Z',
                   'M0 -108Q3 -103 1 -93H7V-108Z', 'M-4 -102Q-4 -105 -1 -105L-2 -100H-4Z', TRAC, w=2)
    doc += day('M-2 -108H2', 2.5, SON.goc, .9)
    can = go('M-5 -95H5L6 49H-6Z', 'M.7 -96L1 51H7V-96Z',
             'M-1 -75L-1 -64M-2 -50L-1 -34M-1 8L-2 31', NGO_DONG,
             trong=L('M-3 -88V-69M-3 -58L-3.4 -20M-3.4 -5V16', 1.25, NGO_DONG.sang), w=2.2)
    can += L('M2.7 -51V-36M3 13V37', .8, '#865438')
    for y in (-61, -10):
        mat = khoi('M-5 -3Q0 -1 5 -3L6 0L5 2L2 1L-5 2L-6 0Z', NGO_DONG, 'M1 -4L0 3H7V-4Z', w=1.2, net=GO_DO.net)
        mat += L('M-4 0L1 -.5M2 1L3 5', .88, NGO_DONG.net)
        can += G(mat, f'translate(0 {y})')
    # Lông gom thành búp, vệt mực thấm ngược theo từng cụm lông.
    long = L('M-5 63Q-8 70 -6 76M-2 65L-2 71M1 61Q3 69 2 75M6 66L6 72', .78, '#A18363')
    long += P('M-12 72Q-9 73 -6 79L-6 73Q-4 79 -2 80L-2 76L0 79Q3 77 3 72L4 78L7 72V77L11 70V108H-10Z', '#302931', 0)
    long += P('M4 79L7 77L11 73L1 107Q5 90 4 79Z', '#19161F', 0)
    long += P('M-7 81Q-6 88 -1 94L-4 83ZM-2 84L0 90L0 85Z', '#645968', 0)
    ngon = khoi('M-7 59C-15 79 -3 94 1 106C2 96 16 80 7 59Z',
                Mau('#FFF5DD', '#F2E3C3', '#B49980', '#92725E'), 'M1 59Q7 80 0 96L9 105L14 59ZM-11 60L11 59V66L-10 63Z', long, 2.2)
    co = son_mai('M-7 44Q0 42 7 44L8 61Q0 64 -8 61Z', 'M1 43L2 65H10V43Z',
                 'M-5 47H-3V57L-5 56Z', Mau('#73616A', '#422B2B', '#261B22', TRAC.net), w=2)
    for y, k in ((-95, .86), (43, 1), (59, 1.1)):
        dai = kim_loai('M-7 -2Q0 0 7 -2V2Q0 4 -7 2Z', 'M1 -3V4H8V-3Z', 'M-5 -2V3H-2V-1Z', w=1.35)
        co += G(dai, f'translate(0 {y}) scale({k} 1)')
    co += L('M-7 48Q0 50 7 48M-7 54Q0 56 7 54', 1.2, SON.sang)
    return G(doc + can + ngon + co, 'rotate(32)')


def nghien_muc():
    """Nghiên đá chạm mây, thỏi mực ép nổi cành mai nhũ vàng."""
    da = Mau('#9C9DA4', '#535360', '#323241', '#22212E')
    chan = khoi('M-65 17H65V25C65 43 -65 43 -65 25Z', da, 'M2 12V42H66V12ZM-66 20H66V28C55 40 -55 40 -66 28Z', w=2.3)
    chan += L('M-58 30Q-49 34 -25 35', 1, '#787884')
    van = ''
    for x, y, goc, k in ((-48, 21.7, 14, .62), (-19, 26.9, 4, .74), (18, 27, -4, .74), (47, 22, -14, .62)):
        mau = '#85808A' if x < 0 else '#595867'
        van += G(van_may(0, 0, k, mau, 1.55), f'translate({x} {y}) rotate({goc}) scale(1 .59)')
    van += L('M-70 15C-70 37 70 37 70 15', 1.1, da.net)
    than = khoi('M-70 2H70V18C70 39 -70 39 -70 18Z', da, 'M2 0V36H72V0Z',
                L('M-65 11V20M-61 14V19', 1.7, da.sang) + van, 2.4)
    mieng = E(0, 2, 70, 20, '#71717D', 2.4) + E(0, 2, 65, 17, 'none', 1, da.bong)
    mieng += L('M-64 -3Q-53 -14 -9 -15.5M-50 13Q-38 17 -21 18M22 -15Q40 -14 46 -11', 1.5, '#B4AFAD')
    mieng += E(0, 2, 59, 14, da.net, 1.7)
    mieng += E(0, 4, 56, 11.5, da.goc)
    muc = P('M-50 6C-50 -2 -25 3 -8 -3C21 -12 55 -4 55 4C55 17 -49 19 -50 6Z', '#211D26', .95, '#151320')
    muc += P('M-11 2Q3 -5 31 -2Q11 -2 8 1L-3 1L-7 3Z', '#565363', 0)
    muc += L('M-3 0Q5 -3 18 -3M24 -3L29 -2.6M12 11Q27 11 37 8', 1.25, '#A09BA3')
    muc += L('M-49 8Q-39 14 -23 8M-35 5Q-28 4 -26 6', 1.1, '#666573')
    thoi = P('M-10 -35L-6 -38H10V7L6 10H-10Z', '#201D26', 2.1)
    thoi += P('M-10 -35L-6 -38H10L6 -35Z', '#68616A', 1.1, da.net)
    thoi += P('M-10 -35H6V10Q-2 12 -10 10Z', '#36303A', 1.4)
    mai = L('M-6 -2L0 -10L-2 -19L2 -25M-1 -13L-6 -19', 1.35, DONG.goc)
    mai += hoa_mai(-3, -19, 4.1, DONG.sang, DONG.bong, DONG.net) + hoa_mai(0, -10, 3.2, DONG.goc, DONG.net)
    thoi += cat_vien('M-7.5 -27.5H3.5V.5H-7.5Z', mai)
    thoi += L('M-8 -32H4V1H-8ZM-8 -28H4', .97, DONG.goc)
    thoi += P('M-10 6Q-6 3 -2 6L6 4V10Q-3 12 -10 10Z', '#211D26', 0)
    return bong(0, 40, 84, 8) + chan + than + mieng + muc + G(thoi, 'translate(-40 -4) rotate(-14)')


do('but-long', 'Bút lông', (-85, -120, 170, 226), but_long(), .3)
do('nghien-muc', 'Nghiên mực, thỏi mực', (-90, -60, 180, 118), nghien_muc(), .28)


def _truc(mau):
    """Cành trúc in chìm ở lề giấy."""
    canh = L('M0 0Q9 -9 15 -27L21 -42L30 -53M11 -18L27 -25L39 -27M18 -36L12 -45L10 -55', 1.05, mau)
    for x, y, g, k in ((11, -18, -38, .85), (10, -55, 16, 1), (12, -45, -46, .88), (12, -45, -25, 1.2),
                       (21, -42, 10, 1), (30, -53, 29, .8), (30, -53, 74, 1), (21, -42, 65, 1.25),
                       (27, -25, 55, .9), (27, -25, 128, 1.1), (39, -27, 90, .88), (39, -27, 115, 1)):
        la = P('M0 0Q-4 -6 3 -18Q0 -9 0 0Z', mau, 0)
        canh += G(la, f'translate({x} {y}) rotate({g}) scale({k})')
    return canh


def _thao(x, y, n):
    """Một nét chữ thảo liền, không phải chữ thật. n chọn dáng."""
    dang = ('M-5 1Q2 -3 6 -1Q0 4 -5 9Q2 6 6 8Q3 13 -3 15', 'M1 -1Q-4 5 -6 8Q3 2 6 5Q2 9 -4 11Q3 11 5 15',
            'M-4 0Q4 0 3 4Q-3 6 -5 10Q0 13 5 9M0 11V16', 'M-6 3Q0 1 6 2M1 -2Q0 6 -4 12Q2 8 6 13',
            'M4 -1Q-6 1 -3 5Q5 5 4 9Q-6 11 -4 14Q1 16 6 13', 'M-5 0Q-3 4 -5 8M0 0Q6 2 2 6Q-2 10 4 12Q6 14 2 16')
    return G(L(dang[n*7 % 6], 2.3 if n % 3 else 1.8, '#3A2C28'), f'translate({x} {y})')


def giay_viet():
    # Dựng cả hai trạng thái trên cùng hệ trục của tờ giấy.
    giay_do = 'M-86 -62H67L86 -42V59Q74 62 40 61L-87 61Z'
    ke = L('M-66 -53H64V52H-66ZM-66 -50H64M-66 49H64', .86, '#C78363')
    for x in (-40, -14, 12, 38):
        ke += L(f'M{x} -50V49', .85, '#DD9E7F')
    nen = P('M-86 -62H67L87 -42L88 61Q73 65 36 64L-86 64L-87 61Z', GIAY_NGA.bong, 2.2)
    nen += hop(giay_do, '#F8EACB', P('M-89 50Q-7 58 89 46V64H-89ZM62 -63L58 -32L88 -37Z', '#E6CDA2', 0)
               + G(_truc('#E6D4AE'), 'translate(-92 55) scale(1.08)') + ke, 1.4)
    nen += P('M67 -62Q66 -51 62 -38Q75 -43 86 -42Z', '#FFF5DC', 1.5, GIAY_NGA.net)
    nen += L('M67 -43Q73 -45 78 -45M-83 -59H44M-84 -57V-19', 1.15, '#FFFAE8')
    nen += L('M-58 57H-48M34 56L42 55M76 19L77 24M-44 -58H-39', .78, '#C8AB82')
    # Chặn giấy bằng ngọc, vát bốn góc, hai đầu có nẹp đồng.
    chan = P('M-5 -14L5 -14L9 -10V16L6 19H-2L-5 16Z', '#CCB38B', 0)
    chan += su_men('M-5 -13L-3 -15H3L5 -13V13L3 15H-3L-5 13Z', 'M1 -16V11L-6 13V16H6V-16Z',
                   'M-3 -9H-1L-2 6H-3Z', Mau('#C9E3BF', '#6B967D', '#395953', '#243E39'), w=1.8)
    chan += L('M-5 -10H5M-5 10H5', 2, DONG.net) + L('M-4 -10H4M-4 10H4', 1.15, DONG.sang)
    nen += G(chan, 'translate(-76 -42)')
    chu_viet = ''.join(_thao(x, y, i*5+j) for i, x in enumerate((51, 25, -1)) for j, y in enumerate((-41, -23, -5, 13, 31)) if (i, j) not in ((2, 3), (2, 4)))
    goc = 'matrix(1 -.05 .105 1 1 0)'
    return {'trang': G(nen, goc), 'viet-do': G(nen + chu_viet, goc)}


def _diem_chi(x, y, goc):
    dau = P('M-6 2C-7 -3 -4 -9 0 -9C6 -9 8 -1 6 4C5 11 -5 11 -6 2Z', '#C9533C', 0)
    for i in range(3):
        dau += G(L('M-5 1C-6 -8 5 -10 5 0Q5 6 1 7M-4 4Q-4 6 -2 6', .72, '#F6B58A'), f'scale({1-i*.23})')
    return G(dau, f'translate({x} {y}) rotate({goc})')


def to_the():
    """Giấy đào viền song mai, triện và hai dấu điểm chỉ."""
    nen = P('M-59 -87H59L62 -84V86H-59L-61 83Z', '#BB886D', 2.3)
    nen += P('M-59 -87H59V83H-61Z', '#F6DEC4', 1.5)
    nen += P('M-59 -87H59V83H-61ZM-51 -78V74H50V-78Z', '#E6AE91', 0)
    nen += P('M-52 -79H51V75H-53Z', '#F9E4C9', 1, '#A96641')
    nen += L('M-56 -83H55V79H-57ZM-49 -76H48V72H-50Z', 1.05, '#FBE1A3')
    nen += L('M-46 -54V54M45 -54V54M-28 -73H27M-28 69H27', .88, '#C68452')
    for huong in (-1, 1):
        canh = L('M-55 -55Q-49 -67 -40 -68L-30 -72L-26 -79M-45 -67L-41 -77', 1.45, '#975036')
        canh += P('M-47 -65Q-39 -66 -36 -60Q-43 -58 -47 -65ZM-32 -71Q-30 -66 -23 -68Q-25 -73 -32 -71Z', '#8B8654', 0)
        canh += hoa_mai(-43, -69, 9, '#C95543', '#8E392B', '#F5CF82') + hoa_mai(-31, -73, 5.3, '#F8C18E', '#A65135')
        canh += E(-51, -59, 2.6, 2.5, '#AC4231', .9, '#88382F')
        nen += G(canh, f'scale({huong} 1)') + G(canh, f'translate(-1 -4) scale({huong} -1)')
    nen += cot_chu(['山盟海誓', '永結同心', '百年偕老'], 29, -40, 29, 20, cach=1.14)
    trien = P('M-11 -11H11V11H-11Z', '#B23B2B', 0) + L('M-9 -9H9V9H-9Z', 1, '#FCE3BE')
    trien += chu(0, 5.5, '盟', 15, '#FCE3BE')
    nen += G(trien, 'translate(-25 45) rotate(-4) scale(.9)') + _diem_chi(-6, 49, -12) + _diem_chi(11, 50, 10)
    return G(nen, 'rotate(-3)')


def la_thu():
    """Phong thư gấp ba, dải niêm son quấn qua hai mép."""
    vo = P('M-78 -34H76L79 -31V37H-76L-78 34Z', '#BA946A', 2.35)
    vo += P('M-78 -34H76V34H-78Z', '#E3C99D', 1.6)
    vo += G(_truc('#C79E69'), 'translate(71 32) scale(-.61 .53)')
    vo += P('M-78 34L-7 -8H7L76 34Z', '#F3DEB6', 1.25, GIAY_NGA.net)
    vo += L('M-68 31L-21 4M67 31L21 4M-69 31H67', 1.15, '#C29967')
    vo += P('M-77 -30L0 20L76 -27V-33H-77Z', '#BF946A', 0)
    vo += P('M-78 -34H76L4 11Q0 14 -5 11Z', '#FAECCD', 1.85)
    vo += L('M-66 -30L-2 8L64 -30ZM-57 -28H55', 1, '#C58959')
    vo += van_may(-31, -22, .52, '#DBB17B', 1.55) + van_may(31, -22, .52, '#DBB17B', 1.55)
    vo += P('M-11 -34H20V37H-11Z', '#AC7B52', 0)
    niem = vai('M-15 -45H15V49H-15Z', 'M10 -46H16V50H-16V38H10Z', m=LUA_DO, w=2)
    niem += L('M-12 -41H12V45H-12ZM-11 -31H11M-11 35H11', 1.1, DONG.sang)
    niem += L('M-9 -38H-4L0 -34L4 -38H9M-9 42H-4L0 38L4 42H9', 1, '#E9A762')
    niem += chu_doc(0, -5, '書信', 20, GIAY_NGA.sang, cach=1.27)
    return G(vo + niem, 'rotate(-8)')


do('giay-viet', 'Giấy viết', (-104, -78, 212, 156), giay_viet(), .4)
do('to-the', 'Tờ thề', (-74, -100, 150, 200), to_the(), .36)
do('la-thu', 'Lá thư', (-96, -66, 192, 132), la_thu(), .3)


def _sach_dong_chi(m, mau_may, gay_trai=False):
    """Sách đóng chỉ bốn lỗ. gay_trai: gáy bên trái, kiểu sách quốc ngữ."""
    sau = P('M-66 83H60V-92L74 -80V96H-54Z', m.bong, 2.5)
    ruot = giay(-65, -91, 126, 174, 11, 11, 4, w=1.5)
    ruot += L('M-43 88H-29M-14 90H11M21 92H45', .7, GIAY_NGA.sang)
    # Vải dệt hoa chìm. Hàng so le, lặn dưới sống gấp và nhãn giấy.
    gam = ''
    for i in range(7 if gay_trai else 8):
        for x in range(-68+(i%2)*21, 61, 42):
            gam += van_may(x, -81+i*21, .9, mau_may, 1.2)
    gam += P('M39 -94L42 86H65V-94Z', m.bong, 0)
    gam += L('M-63 80V-89H59M37 -89L40 80', 1.1, m.sang)
    gam += L('M39 -91L42 81M-64 81H61', 1.35, m.net)
    lat = 'translate(-4 0) scale(-1 1)'
    if gay_trai:
        gam = G(gam, lat)
    bia = vai('M-66 -92H62V84H-66Z', 'M-67 81L62 81V85H-67Z', m=m, trong=gam)
    goc = ''
    for y, huong in ((-92, 1), (84, -1)):
        boc = P('M42 0H62V15H56Q54 7 42 7Z', '#89513A', 1.2, GO_DO.net)
        boc += L('M43 2H60V13', 1.15, DONG.goc)
        goc += G(boc, f'translate(0 {y}) scale(1 {huong})')
        if gay_trai:
            continue
        goc += P(f'M62 {y}l11 11v{15*huong}l-11 -11Z', GO_DO.bong, 1.25, GO_DO.net)
    # Chỉ ôm cả cạnh gáy và hai đầu. Bóng dưới sợi chỉ làm rõ lỗ đục.
    mui = 'M48 -92Q47 -85 48 -76Q47 -53 48 -28Q49 -4 48 20Q47 46 48 68L48 84'
    mui += 'Q42 88 37 95' if gay_trai else 'Q54 88 59 95'
    for y in (-76, -28, 20, 68):
        goc += E(48, y, 3.2, 3.2, m.sang) + E(48, y, 2.65, 2.65, dam(m.net, .6))
        mui += f'M48 {y}Q55 {y-1} 62 {y}'
        if not gay_trai:
            mui += f'Q68 {y+4} 73 {y+11}'
    chi = L(mui, 2.85, m.net) + L(mui, 2.1, GAI.goc) + L(mui, 1.02, GIAY_NGA.sang)
    for y in (-76, -28, 20, 68):
        if not gay_trai:
            chi += L(f'M63 {y+.8}Q68 {y+4} 73 {y+11}', 1.38, '#D4AA69')
        chi += L(f'M48 {y}q1.6 1.4 4 0', 1.15, GIAY_NGA.sang)
    gay = G(goc + chi, lat) if gay_trai else goc + chi
    return bong(6, 96, 80, 7) + sau + ruot + bia + gay


def _hoa_sen():
    """Ba lớp cánh, nhị vàng và đài xanh. Gốc ở chân bông."""
    sen = ''
    for goc, dai, rong in ((-45, 32, 14), (45, 32, 14), (-23, 34, 16), (23, 34, 16), (0, 38, 17)):
        canh = khoi('M0 0C-17 -10 -5 -27 0 -34C4 -25 17 -12 0 0Z',
                    Mau('#FFEDCD', '#F8CFB6', '#D77E73', '#853D35'), 'M0 -34Q5 -14 -5 -5L0 1H12V-35Z',
                    L('M-5 -14Q-6 -20 -1 -29', 1.45, '#FFF0D6'), 1.15, '#813E37')
        sen += G(canh, f'rotate({goc}) scale({rong/16} {dai/34:.3f})')
    sen += E(0, -11, 7, 4.7, '#D88739', 1, '#823A2D')
    for x in range(-6, 7, 3):
        sen += E(x, -15 + .08*x*x, 1.25, 1.45, '#FFDB76', .65, '#A25723')
    for huong in (-1, 1):
        ngoai = P('M0 0Q-16 -4 -28 -13C-16 -14 -5 -19 0 0Z', '#E59483', 1.2, '#84382D')
        ngoai += P('M0 0C-3 -14 -12 -10 -17 -20C-17 -8 -12 0 0 0Z', '#F9C0A5', 1, '#84382D')
        ngoai += P('M0 0Q-10 -7 -22 -4Q-11 5 0 0Z', '#B95750', 1.15, '#84382D')
        ngoai += L('M-5 -2L-15 -4M-5 -5L-11 -11', .95, '#F6B599')
        sen += G(ngoai, f'scale({huong} 1)')
    sen += canh_sen(0, 1, 13, 15, Mau('#FFE2BE', '#F7AB91', '#C46656', '#87372E'))
    sen += P('M-10 0Q-4 1 0 0L10 0Q0 8 -10 0Z', '#70845A', 1, '#474630')
    return sen


def _la_sen():
    la = P('M-26 2C-23 -10 -10 -5 -7 -9C7 -14 28 -5 26 2L4 1L23 5C10 11 -3 6 -11 8Q-23 8 -26 2Z',
           '#758858', 1.12, '#374C3B')
    la += P('M-24 0Q-12 7 1 1L20 5Q-15 11 -24 0Z', '#49654E', 0)
    la += L('M-19 -2L0 0L13 -5M-5 -7L0 0L-12 5M0 0L5 5', .85, '#C2BB78')
    la += E(-12, -3.5, 2, 1.2, '#F9E6BE') + E(-8, -3, .8, .6, '#F9E6BE')
    return la


def _bia_sach():
    bia = _sach_dong_chi(LUA_DO, '#B14B35', True)
    nhan = P('M-34 -79H52V-11H-34Z', SON.net, 0) + P('M-36 -81H50V-13H-36Z', '#FAE7BE', 1.35, TRAC.net)
    nhan += L('M-33 -78H47V-16H-33ZM-30 -72H-27V-75H41V-72H44V-22H41V-19H-27V-22H-30Z', .95, '#B0623B')
    # nhãn để trống: chữ tên sách thêm khi dựng cảnh, hoặc viết ở đây bằng chu(7, -40, 'Tên', 22, '#702021', VIET)
    tranh = E(7, 26, 33, 33, '#EBC88B', 1.3, '#632920') + E(7, 26, 30.5, 30.5, '#F9E7BE', 1, '#A76839')
    tranh += L('M-5 50H17M3 53H11', 1, '#B89A63')
    tranh += G(_la_sen(), 'translate(7 41) scale(.89 .8)') + G(_hoa_sen(), 'translate(7 36) scale(.92)')
    return bia + nhan + tranh


def _tranh_ho_sen():
    """Minh hoạ trên trang trái, sen trước núi xa và trăng."""
    khung = 'M-46 0A46 51 0 1 1 46 0A46 51 0 1 1 -46 0Z'
    canh = E(19, -30, 9, 9, '#DB8359') + van_may(-16, -39, .66, '#D6A766', 1.25)
    canh += P('M-49 -19L-33 -25L-4 -10Q2 -14 13 -17Q22 -21 30 -17L50 -27V9H-50Z', '#BDBB91', 0)
    canh += P('M-49 -16Q-32 -10 -19 -14Q-6 -8 4 -7L26 -14L34 -13L48 -20V3H-49Z', '#849989', 0)
    canh += P('M-48 -5H48V54H-48Z', '#B0C3AA', 0)
    canh += L('M-40 3H-19M18 -2H28M9 1H18M29 10H43M20 37H-9M-23 32H-16M-12 42H7M-41 20H-30', 1.15, '#F4E2B6')
    canh += L('M-9 4Q-8 14 -14 28M16 28Q28 15 24 2M-27 26Q-29 20 -32 11', 1.95, '#43543C')
    canh += G(_la_sen(), 'translate(-34 10) rotate(17) scale(.62)') + G(_la_sen(), 'translate(22 25) rotate(-10) scale(.95)')
    canh += G(_la_sen(), 'translate(-16 29) scale(-.81 .68)')
    canh += G(_hoa_sen(), 'translate(-9 5) rotate(-9) scale(1.03)')
    canh += G(canh_sen(0, 0, 13, 22, Mau('#FFE2BE', '#F7AB91', '#C46656', '#87372E')), 'translate(24 4) rotate(13)')
    canh += P('M24 4Q18 1 20 -6L24 1L31 -5Q30 2 24 4Z', '#698057', .8, '#405039')
    vien = E(0, 0, 48.5, 53.5, 'none', 1.2, '#B7824D')
    return G(vien + khoi(khung, GIAY_NGA, trong=canh, w=.95, net='#915D38'), 'translate(-68 -6.6) scale(.92 .89)')


def sach():
    """Sách mở, các lớp trang cong về sống và lộ bìa son."""
    bia = P('M-134 -58L0 -46L134 -58V74L0 84L-134 74Z', LUA_DO.bong, 2.4)
    bia += L('M-132 -54V72L-4 81M132 -54V72L4 81', 1.35, SON.sang)
    mo = bong(0, 78, 130, 8) + bia
    for huong in (-1, 1):
        canh = P('M0 -53L129 -59V71C86 62 42 68 0 81Z', '#C6A278', 1.45)
        for y in (68, 70):
            canh += L(f'M3 {y+9}C39 {y-6} 91 {y-10} 128 {y}', .9, '#815935')
        mat = 'M0 -54C40 -74 90 -76 126 -64V66C90 54 40 56 0 76Z'
        toi_d = 'M0 -55L15 -60Q9 4 18 69L0 79Z' if huong == -1 else 'M0 -55L7 -59Q3 4 9 74L0 78Z'
        le = L('M11 -52C40 -65 79 -70 119 -59V56C79 46 40 50 11 62Z', .98, '#C69B65')
        le += L('M12 -49C40 -62 79 -67 118 -56M118 53C79 43 40 47 12 59', .63, '#C69B65')
        trang = khoi(mat, Mau('#FFF9E2', '#F9EACA', '#DAC198', '#986E50'), toi_d, le, 1.85)
        mo += G(canh + trang, f'scale({huong} 1)')
    mo += L('M0 -54V76', 1.4, '#68412F') + _tranh_ho_sen() + G(L(''.join(f'M{0 if i%2 else 10} {-37+i*15}h{92-(i*37)%23}' for i in range(6)), 1.6, '#8A6A50'), 'translate(16.5 0) skewY(-3) scale(.82 1)')
    return {'dong': _bia_sach(), 'mo': mo}


do('sach', 'Sách', (-146, -104, 292, 214), sach(), .42)


def _bia_kinh(phai):
    """Bìa bọc gấm nghệ, hai đầu có nẹp lụa nâu."""
    mau = '#B47132' if phai else '#CB903F'
    vien = P('M0 0H32V96H0Z', mau, 2.2)
    vien += L('M2 2H30V94H2ZM4 5H28V91H4Z', 1, '#F4C675')
    for y, huong in ((0, 1), (96, -1)):
        nep = P('M0 0H32V9H26Q16 15 6 9H0Z', TRAC.goc, 1.05, TRAC.net)
        nep += L('M1 6.8H7Q16 12.8 25 6.8H31', 1, DONG.sang)
        nep += hoi_van(4.5, 1.2, 3, .54, DONG.goc, 1.25)
        vien += G(nep, f'translate(0 {y}) scale(1 {huong})')
    if phai:
        vien += P('M7 22H27V77H7Z', '#7E4226', 0) + P('M6 20H26V75H6Z', GIAY_NGA.sang, 1.25, TRAC.net)
        vien += L('M8 22H24V73H8Z', .69, '#A15731')
        vien += chu_doc(16, 41, '佛經', 14.5, '#44291D', cach=1.49)
    else:
        for y, huong in ((20, 1), (76, -1)):
            vien += G(van_may(0, 0, .55, '#F4CC81', 1.6), f'translate(16 {y}) scale({huong} {huong})')
        vien += E(16, 48, 12, 18, '#82372A', 1, DONG.sang) + E(16, 48, 10.5, 16.5, 'none', .68, DONG.goc)
        vien += G(_hoa_sen(), 'translate(16 55) scale(.36 .42)')
        vien += L('M12 59H20M14 61H18', .95, '#E5BB66')
    return vien


def kinh():
    """Sáu tờ xếp chữ chi. Chữ theo từng nếp, đọc từ phải qua trái."""
    noi_dung = ('觀自在菩薩行深般若波羅蜜多時照見五蘊皆空度一切苦厄舍利子'
                '色不異空空不異色色即是空空即是色受想行識亦復如是舍利子是諸法空相')
    sach = bong(0, 61, 116, 8)
    for i in range(6):
        dau = (5-i)*10
        cot = [noi_dung[dau:dau+5], noi_dung[dau+5:dau+10]]
        sang_ = i % 2 == 0
        nen = '#F8EACC' if sang_ else '#CEB896'
        gach = '#AC7047' if sang_ else '#975D40'
        trang = P('M0 0H30V96H0Z', nen, 1.55)
        trang += P('M.5 0H2V95H.5ZM0 91H30V95H0Z', '#E2C99F' if sang_ else '#AE926D', 0)
        trang += L('M0 9H30M0 87H30M15 9V87', .65, gach)
        trang += L('M0 6H30M0 90H30', 1.12, gach)
        trang += L('M2 1.65H29M1.5 2V94', .85, '#FFF2D1' if sang_ else '#EDD4A8')
        trang += cot_chu(cot, 22, 23, 14, 11.6, '#35251D', cach=1.24)
        trang += L('M0 0H30M0 96H30', 2.25)
        trang += L('M0 1V95', 1.06, '#66412C')
        x = -90+i*30
        sach += G(trang, f'matrix(1 {.4 if sang_ else -.4} 0 1 {x} {-52 if sang_ else -40})')
    sach += P('M122 -40L125 -42V54L122 56Z', TRAC.bong, 1.7)
    sach += P('M-122 -40L-119 -44L-90 -55L-90 -52Z', DONG.goc, 1.6)
    sach += P('M90 -52V-55L125 -42L122 -40Z', DONG.goc, 1.6)
    sach += G(_bia_kinh(False), 'matrix(1 -.375 0 1 -122 -40)')
    sach += G(_bia_kinh(True), 'matrix(1 .375 0 1 90 -52)')
    return sach


do('kinh', 'Kinh', (-134, -84, 268, 164), kinh(), .36)
