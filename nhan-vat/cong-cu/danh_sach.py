"""Nhân vật của phim: mã thư mục -> (tên hiển thị, thiết kế).
Mẫu trang phục để chép: kho_trang_phuc.py. Danh sách kiểu áo, mũ, tóc: trang_phuc.py, toc_mu.py."""
from khung import *
from toc_mu import *
from trang_phuc import *
from trang_phuc import _tua

NU, NU2, NAM, SAM, GIA, PHAN = '#E8C2AB', '#EFC3AC', '#E5BEAF', '#CFAF99', '#D8A89F', '#F2E5DC'
DEN, NAU, DAM, BAC = '#463B44', '#5A3E3B', '#3E373C', '#88787B'
NV = {}
def them(ma_nv, ten, **k): NV[ma_nv] = (ten, k)
khuyen_tai = lambda m: L('M9.5 74V77.5', 1.2)+E(9.5, 80, 2.4, 2.8, m, 1)

nam = dict(than='tru', da=NAM)
nu = dict(than='chu-a', mi=True, gan=(58, 47))

# ===== Hai nhân vật mẫu: thay bằng nhân vật của phim =====
tram_ngoc = hoa(24, 14, 6.5, '#F6E3E8')+hoa(36, 5, 5, '#F2B8C4')
them('nu-mau', 'Nữ mẫu', **nu, da=NU, ao='#B49CCB', vien='#F1E8F6', trong='#F6D9D6', vay='#E9A6A0', ngoc='#A9D6BE', toc=song_hoan(DEN, tram_ngoc), **{'kieu-ao': 'doi-kham', 'vien-hoa': '#8E6FB0', 'vay-vien': '#F6E3C0', 'hoa-tai': khuyen_tai('#A9D6BE')})
them('nam-mau', 'Nam mẫu', **nam, ao='#6FBFC2', vien='#24506A', may=1.5, van=('may', '#B5E2E0'), toc=quan_ngoc(DAM), **{'kieu-ao': 'lan-sam', 'day': '#F3E3B8'})

# ===== Nhân vật của phim =====
them('van-tien', 'Lục Vân Tiên', **nam, ao='#6FBFC2', vien='#24506A', may=1.8, toc=bui_tram(DAM, '#24506A'), **{'kieu-ao': 'giao-linh', 'canh-truc': '#A5DAD8'})

# Từ đây theo bang-trang-phuc.md (duyệt 23-12-2026). tu(): lấy một mẫu trong kho rồi đổi những gì cần đổi.
from kho_trang_phuc import NV as KHO, quan, sen, ngoc_mu, bat_quai
from trang_phuc_lvt import *
def tu(mau, ma_nv, ten, bo=(), **k):
    c = {**(KHO[mau] if mau in KHO else NV[mau])[1], **k}
    for x in bo: c.pop(x, None)
    NV[ma_nv] = (ten, c)
K = lambda **k: {a.replace('_', '-'): v for a, v in k.items()}
RAU = '#8C8286'; TRANG = '#E9E5E0'

# ----- 1. Vân Tiên -----
tu('van-tien', 'van-tien-tang', 'Vân Tiên để tang', ao='#EFE8D6', vien='#DDD2B8', toc=toc_tang(DAM), bo=['canh-truc'], **{'day-rom': '#C9AE72'})
tu('van-tien', 'van-tien-mu', 'Vân Tiên mù', ao='#D8D0BE', vien='#BFB398', toc=toc_tang(DAM, '#DCD4C2', roi=True), bo=['canh-truc'], **{'day-rom': '#A8946A', 'mat-nham': True, 'trong-than': va_ao('#C2B089', ((38, 162, 12), (90, 166, 11), (86, 122, 9)))+gau_toi('#E6DFCE')})
them('van-tien-trang-nguyen', 'Vân Tiên trạng nguyên', **quan('#B5322F', '#2B3E63', da=NAM, may=1.8, toc=mu_trang_nguyen()))
them('van-tien-giap', 'Vân Tiên ra trận', **nam, ao='#AEB8C2', vien='#B5322F', may=1.8, toc=bui_cao(DAM, '#B5322F'), **{'kieu-ao': 'ao-giap', 'sau-lung': ao_choang('#B5322F')})
them('van-tien-cuoi', 'Vân Tiên áo cưới', **nam, ao='#C23A34', may=1.8, vien='#E2B95C', toc=mu_trang_nguyen(), **{'kieu-ao': 'doan-linh', 'dai': '#7C2C30', 'trong-than': '<g opacity=".85">'+hoa_van('hoa', '#E2B95C', '#B5322F')+'</g>'+lua_cheo()})
tu('van-tien', 'van-tien-nho', 'Vân Tiên lúc nhỏ', toc=trai_dao(DAM), may=1.4, tre=True, **{'ma-dam': 1.5})

# ----- 2. Nguyệt Nga, Kim Liên -----
tu('tieu-thu', 'nguyet-nga', 'Kiều Nguyệt Nga', toc=song_hoan(DEN, tram_hoa(-6, 21, -24)))
tu('phu-nhan', 'nguyet-nga-cong', 'Nguyệt Nga đi cống', ao='#2F6FA0', toc=bui_cao_nu(DEN), chan='#E9A6A0', **{'ha-bi': ('#F3E4C2', '#C8963A')})
tu('cu-si', 'nguyet-nga-vai', 'Nguyệt Nga áo vải', toc=(bui_gay(DEN, '#B49CCB'), re_ngoi(DEN)[1]), bo=['tren-than'])
tu('phu-nhan', 'nguyet-nga-cuoi', 'Nguyệt Nga áo cưới')
lien = dict(da='#E2B79C', nep=tan_nhang, **{'ma-dam': 1.5})
tu('hau-gai', 'kim-lien', 'Kim Liên', **lien)
tu('nguyet-nga-cong', 'kim-lien-cong', 'Kim Liên thế chủ', **lien)

# ----- 3. Bạn, người theo hầu -----
tre = dict(tre=True, da='#E8BFA6', may=1.4, **{'ma-dam': 1.6})
them('tieu-dong', 'Tiểu đồng', than='tru', **tre, ao='#C39A6B', that='#6FBFC2', toc=hai_bui(DAM), **{'kieu-ao': 'ao-canh', 'quan-mau': '#6B5646'})
them('tieu-dong-rach', 'Tiểu đồng giữ mồ', than='tru', **tre, ao='#A98F70', that='#8FA9A6', toc=hai_bui(DAM, '#8FA9A6', roi=True), **{'kieu-ao': 'ao-canh', 'quan-mau': '#6A5C50', 'trong-than': va_ao('#C9B48A', ((28, 128, 12), (86, 168, 12), (36, 172, 11)))+gau_toi('#55483E', 188)})
hm = dict(than='to', da='#A07A62', may=3, ma=None, gan=(36, 50), rau=rau_ham(DAM, '#A07A62'), **{'mo-hoi': (101, 50)})
them('hon-minh', 'Hớn Minh', **hm, ao='#2F4A52', that='#B5392E', toc=bui_cao(DAM, '#B5392E'), **{'kieu-ao': 'ao-canh', 'quan-mau': '#262C30'})
them('hon-minh-giap', 'Hớn Minh phó tướng', **hm, ao='#A0713C', vien='#24343E', toc=bui_cao(DAM, '#B5392E'), **{'kieu-ao': 'ao-giap', 'sau-lung': ao_choang('#2C4250')})
tu('nho-sinh', 'tu-truc', 'Vương Tử Trực', ao='#B9C97A')
tu('tan-quan-2', 'tu-truc-quan', 'Tử Trực tân khoa')

# ----- 4. Kẻ hại người -----
tu('cong-tu-gian', 'trinh-ham', 'Trịnh Hâm')
tu('cong-tu-quat', 'bui-kiem', 'Bùi Kiệm', toc=mu_dong_pha('#8E6660', hoa(97, 14, 7.5, '#FBF3EC')))
tu('phu-ong', 'vo-cong', 'Võ công', **{'gian-xao': True})
tu('phu-nhan-sac-sao', 'quynh-trang', 'Quỳnh Trang')
tu('thieu-nu', 'the-loan', 'Võ Thể Loan')
tu('lai-buon', 'trieu-ngang', 'Triệu Ngang, thầy thuốc', rau=ria(DAM, .5)+rau_de(DAM, 18), **{'mieng-y': 4})
them('thay-phap', 'Thầy pháp', than='tru', da='#DDB49C', ao='#D9A83A', vien='#8E2F2A', may=1.9, rau=ria(DAM, .7)+rau_de(DAM, 22), toc=mu_sen_nam(DAM, '#8E2F2A'), **{'kieu-ao': 'ao-trang', 'hoa-ao': bat_quai, 'gian-xao': True, 'may-gat': True, 'mi-sup': True, 'mieng-y': 4})
tu('quan-lon', 'thai-su', 'Thái sư', **quan('#35303A', '#A33A34', than='to', da='#DDB3A2', may=2, nep=nep_nhan('#DDB3A2', ma=False), rau=ria('#6E666C', 1.4)+rau_de('#6E666C', 34)), vien=VG, dai='#7C2C30', the=VG, **{'mau-may': '#5A5258', 'may-gat': True})
tu('cong-tu-gian', 'con-quan-huyen', 'Con quan huyện', ao='#8C3A48', trong='#E6D0C4', van=('hoa', '#D8B65A', '#5E2430'), toc=mu_vuong('#4E2030', 12, ngoc_mu(74, 20)))
tu('gia-no-1', 'phong-lai', 'Phong Lai')
tu('gia-no-2', 'lau-la', 'Lâu la')

# ----- 5. Cha mẹ, thầy -----
tu('ong-chu-nha', 'luc-ong', 'Lục ông', ao='#8C8A84', vien='#C4BEB0', van=('tho', '#9B9992', '#B8B4A8'), toc=mu_vuong('#4A4642', 12), rau=rau_ba_chom('#857C7E', 22))
tu('ba-chu-nha', 'luc-ba', 'Lục bà', bo=['hoa-tai'], toc=doa_ma('#6A5F64', mi_lac('#7A5A44', '#C9B48A', '#D9CBB0')), ngoc='#C9B48A')
tu('quan-xu-an', 'kieu-cong', 'Kiều công', bo=['may-gat'], may=1.9)
them('kieu-cong-ngheo', 'Kiều công bị cách chức', than='tru', da='#DDB5A4', ao='#8D9AB4', vien='#64708C', may=1.9, nep=nep_nhan('#DDB5A4', ma=False), rau=ria(TRANG, 1.4)+rau_de(TRANG, 20), toc=khan_bao_bui('#C9C3BF', '#64708C'), **{'kieu-ao': 'giao-linh', 'mieng-y': 4.5, 'mau-may': '#8C8480', 'day': '#D9D3C6'})
tu('phu-ong', 'bui-ong', 'Bùi ông', bo=['may-gat'], ao='#5E8F4E', vien='#3E5A34', van=('tho', '#79A868', '#C6DDA8'), toc=mu_luc_hop('#5A4430', VG, '#D9D4CF'), rau=ria(TRANG, 1.8)+rau_de(TRANG, 18), **{'mau-may': '#A59E9A', 'mat-vui': 'hip', 'cuoi-to': True})
them('thay-hoc', 'Thầy của Vân Tiên', than='tru', da=GIA, ao='#A58660', vien='#5E4630', may=1.8, nep=nep_nhan(GIA, ma=False), rau=rau_dai(TRANG, 30)+ria(TRANG, 1), toc=bui_tram('#C4BDB8', '#5E4630', '#9A6A3E', dai=False), **{'kieu-ao': 'giao-linh', 'mieng-y': 4.5, 'mau-may': '#A59E9A', 'gan': (32, 47)})

# ----- 6. Người nghèo tốt bụng -----
tu('thuong-nhan', 'ong-quan', 'Ông quán', da='#D9A892', ao='#C9D6E4', giap='#4A6A94', nep=nep_nhan('#D9A892', tran=False, ma=False), rau=ria('#6E666A', 1), toc=mu_luc_hop('#3A4658', '#8A9AB0', '#7A7276'), **{'van': None, 'mieng-y': 3.5, 'mau-may': '#5E565A', 'giap-vien': '#D9CBB0', 'trong-than': tap_de, 'tren-than': khan_vai, 'mat-vui': 'hip'})
tu('ngu-phu-1', 'ong-chai', 'Ông chài', rau=rau_quai_non('#B9B2AE', '#C2957A', 2), toc=non_la('#CDAF76', '#A39C99'), nep=nep_nhan('#C2957A', tran=False, ma=False), **{'mau-may': '#8C8480', 'mat-vui': 'hip'})
tu('ba-gia-gian', 'ba-chai', 'Bà chài', bo=['gian-xao', 'may-gat', 'rau', 'cuoi-to', 'hoa-tai'], ao='#C9A27E', vay='#6A5648', giap='#A67C5A', may=1.4, toc=doa_ma('#A8A09F', mi_lac('#5F7A80', '#B8C6C6', '#D9CBB0')), **{'giap-vien': '#7A5A42', 'vay-vien': '#A08A6A', 'ma-dam': 1.3})
tu('ngu-phu-2', 'con-chai', 'Con ông chài', ao='#B89A5E', da='#C99B7E')
tu('lai-do', 'ong-tieu', 'Ông tiều', rau=rau_dai('#A9A29E', 20)+ria('#A9A29E', 1), toc=khan_dau_riu('#5F7A4E', '#8E8784'), **{'mau-may': '#7A7270', 'gan': (30, 47), 'mo-hoi': (99, 44)})
tu('ni-co', 'ba-lao', 'Bà lão dệt vải', bo=['ca-sa'], ao='#7A5A44', vien='#A07C5E', **{'dich-dau': (7, 8), 'mat-vui': 'hip', 'cuoi-to': True})
tu('ba-moi', 'ba-hang', 'Bà bán quán', bo=['rau', 'van', 'moi', 'cuoi-to'], ao='#4E4A5A', co='#A08A6A', vay='#6A5A50', toc=bao_dau('#3A3640', BAC), **{'vay-vien': '#A08A6A', 'ma-dam': 1})

# ----- 7. Triều đình, quân giặc -----
tu('quan-lon', 'vua-so', 'Vua Sở', bo=['gian-xao', 'mi-sup', 'mat-vui'], vien='#A33A34', dai='#7C2C30', the=VG, **{**quan('#E0B040', '#A33A34', than='to', da='#E3B9A8', may=1.8, nep='', rau=rau_ba_chom(DAM, 20), toc=mu_mien()), 'bo-tu': rong_tron})
tu('tan-quan-1', 'quan-trieu', 'Quan trong triều', **quan('#6A7A4A', '#2F4166', da='#DDB5A4', may=1.6, rau=ria(DAM, .4)), **{'mieng-y': 3.5})
tu('linh-khan-do', 'linh', 'Lính')
tu('ca-nhi', 'the-nu', 'Thể nữ', ao='#EBD9A8', trong='#F6EFE0', vay='#C98A78', **{'vien-hoa': '#C98A78'})
tu('linh-mu-sat', 'giac-o-qua', 'Quân Ô Qua', da='#C99F86', ao='#6E5A4C', long='#A8927A', may=2.6, rau=ria(DAM, .8), toc=mu_long(tua='#B5392E'), **{'kieu-ao': 'ao-long', 'may-gat': True})
them('cot-dot', 'Cốt Đột', than='to', da='#B98468', ao='#3A3230', long='#6A5448', that='#B5482F', may=3, ma=None, rau=rau_hum('#B5482F', '#B98468'), toc=bui_cao('#8E3A28', '#2C2628'), gan=(36, 50), **{'kieu-ao': 'ao-long', 'may-gat': True, 'mieng-y': 3.4, 'mau-may': '#8E3A28', 'mo-hoi': (101, 50)})

# ----- 8. Vai thoáng qua -----
tu('nho-sinh', 'hoc-tro', 'Học trò', ao='#A8A8A4', vien='#5A5A5E', toc=nho_can('#5A5A5E'))
tu('nho-sinh', 'si-tu', 'Sĩ tử 1', ao='#8E9DAA', vien='#46525E', toc=nho_can('#46525E'))
tu('nho-sinh', 'si-tu-2', 'Sĩ tử 2', ao='#B79C78', vien='#5E4A36', da='#DDB39E', toc=mu_vuong('#5E4A36', 14))
tu('ngu-phu-2', 'dan-lang', 'Dân làng')
tu('hau-gai', 'dan-lang-nu', 'Đàn bà trong làng', bo=['va'], da='#DDB39A', ao='#8A6A50', that='#C9B48A', toc=khan_vuong('#A8946A', NAU))
tu('sai-nha', 'nguoi-dua-thu', 'Người đưa thư', bo=['gian-xao', 'may-gat', 'rau', 'mieng-y'], ao='#6A5E56', vien='#4A403A', toc=khan_dau_riu('#8A7A60'), may=1.8, **{'that-lung': '#C9B48A', 'trong-than': day_deo_tui()})
tu('lai-buon', 'tho-may', 'Thợ may', bo=['gian-xao', 'may-gat', 'mi-sup', 'rau'], ao='#5E6C70', giap='#7A8A8C', toc=mu_luc_hop('#4A5458', '#C9A85A'), nep=nep_nhan('#E2BBA8', tran=False, ma=False), **{'giap-vien': '#4A5458', 'trong-than': thuoc_day()})
tu('ong-chu-nha', 'thay-boi', 'Thầy bói', ao='#6A6A72', vien='#3E3E46', trong='#D9C9A0', van=('cham', '#8A8A94'), toc=mu_vuong('#33333A', 20), rau=ria('#6E6468', .8)+rau_de('#6E6468', 30), day='#8E4632')
tu('ngu-phu-2', 'nguoi-thuyen', 'Người trên thuyền', bo=['va'], ao='#7F96A0', that='#54483C', toc=khan_dau_riu('#7A6A54'), **{'quan-mau': '#4A4440'})
tu('sai-nha', 'gia-nhan', 'Gia nhân nhà họ Võ', bo=['gian-xao', 'may-gat'], toc=('', mu_tao_le()[1]), **{'that-lung': '#8E4632'})
tu('thieu-nu', 'co-gai', 'Cô gái nhà lành', ao='#F7EBC4', giap='#F0DDA0', vay='#A9C79A', toc=toc_may(NAU, hoa(24, 11, 8, '#FBF3EC')), **{'vay-vien': '#F7EBC4', 'giap-vien': '#FFFDF4'})
tu('hau-gai', 'tho-det', 'Thợ dệt 1', bo=['va'], ao='#8FA08C', that='#5E6A5A', toc=khan_vuong('#D9CBB0', DEN))
tu('hau-gai', 'tho-det-2', 'Thợ dệt 2', bo=['va'], ao='#C08A7A', that='#7A4E44', da=NU2, toc=khan_vuong('#8FA08C', NAU))
tu('hau-gai', 'tho-det-3', 'Thợ dệt 3', bo=['va'], ao='#9A7A5C', that='#5A4636', da='#DDB39A', toc=khan_vuong('#C08A7A', DEN))
tu('vo-tuong', 'du-than', 'Du thần', **{'hon-ma': True})
them('quan-am', 'Phật Quan Âm', **nu, da='#F3D6C4', ao='#F7F4EC', vien='#E9E0CC', toc=khan_quan_am(), nep=E(70, 50, 2, 2.4, '#C8402F', .8), moi='#C9685A', **{'kieu-ao': 'ao-trang', 'kin-tai': True, 'hao-quang': '#F6DE9A', 'tren-than': chuoi_hat('#E2C98A')})
them('ong-tien', 'Ông tiên', than='tru', da='#EBC4B2', ao='#F4F2EC', vien='#B8D4DC', may=1.8, nep=nep_nhan('#EBC4B2', tran=False, ma=False), rau=rau_dai('#FFFFFF', 44)+ria('#FFFFFF', 1.2), toc=bui_tram('#F1EEEA', '#8FBCC8', VG), **{'kieu-ao': 'giao-linh', 'mieng-y': 4.5, 'mau-may': '#A8A29E', 'hao-quang': '#CFE9F2', 'mat-vui': 'hip', 'day': '#E2C98A'})
tu('vua-so', 'vua-ac', 'Ông vua xưa', **{'bong-den-het': True, 'bieu-cam': ['bt', 'gian-xao']})
bong = {'bong-den-het': True, 'bieu-cam': ['bt', 'buon']}
tu('ong-chu-nha', 'nguoi-hien', 'Người hiền: Khổng Tử', toc=mu_vuong('#17121A', 26), rau=rau_dai('#17121A', 34), **bong)
tu('nho-sinh', 'nguoi-hien-2', 'Người hiền: Nhan Uyên', **bong)
tu('ong-chu-nha', 'nguoi-hien-3', 'Người hiền: Gia Cát Lượng', toc=mu_dong_pha('#17121A'), rau=rau_ba_chom('#17121A', 26), **bong)

# ----- 9. Người Việt thế kỷ 19 -----
tu('nho-si-viet', 'do-chieu-tre', 'Nguyễn Đình Chiểu trẻ', bo=['rau', 'mieng-y', 'nep', 'bong-den'], da=NAM, ao='#3E4A66', co='#323C54', van=('tho', '#4E5C7C', '#7E8CAC'), toc=khan_xep('#262A38'))
tu('nho-si-viet', 'do-chieu', 'Cụ Đồ Chiểu', bo=['bong-den'], **{'mat-nham': True})
tu('nho-si-viet', 'hoc-tro-viet', 'Học trò Việt', bo=['rau', 'mieng-y', 'nep', 'van', 'bong-den'], da=NAM, ao='#8A6448', co='#74523A', may=1.4, toc=khan_xep('#5E4430'), **{'ma-dam': 1.3})
viet = dict(**nu, **{'kieu-ao': 'ngu-than'})
them('ba-dien', 'Bà Lê Thị Điền', **viet, da=NU, ao='#5A4A66', co='#4C3E58', toc=bui_viet(DEN))
them('nguyet-anh', 'Sương Nguyệt Anh', **viet, da=NU2, ao='#E3A9A6', co='#D2918E', toc=bui_viet(NAU), tre=True, **{'ma-dam': 1.6})
tu('nho-si-viet', 'nha-giau', 'Ông nhà giàu họ Võ', bo=['bong-den'], da='#DBA898', ao='#8E4632', co='#743624', van=('tho', '#A65E44', '#D79A6E'), rau=ria(RAU, 1.4)+rau_de(RAU, 18), toc=khan_xep('#2E2A2C', RAU), nep=nep_nhan('#DBA898', ma=False), may=2.2, **{'may-gat': True, 'mau-may': '#6A6064'})
them('nguoi-noi-tho', 'Người nói thơ', than='tru', da='#CFA58B', ao='#3C3A44', may=1.8, toc=khan_ran_dau(), rau=ria(DAM, .3), **{'kieu-ao': 'ao-ba-ba', 'mieng-y': 3.5, 'cuoi-to': True})
them('dan-viet', 'Bà con nghe thơ 1', than='tru', da='#C99F86', ao='#8A7460', may=1.8, toc=non_la('#D6BE8A', DAM), gan=(32, 52), **{'kieu-ao': 'ao-ba-ba', 'trong-than': khan_ran_co, 'mo-hoi': (99, 52)})
them('dan-viet-2', 'Bà con nghe thơ 2', **nu, da='#DDB39A', ao='#7E8088', toc=bui_viet(DEN), **{'kieu-ao': 'ao-ba-ba', 'trong-than': khan_ran_co})
