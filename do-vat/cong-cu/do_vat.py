"""Kho đồ vật dùng chung cho mọi phim. Hình vẽ nằm ở các file dv_*.py, chất liệu dùng chung ở chat_lieu.py."""
from chung import DS
import dv_mau, dv_giay_sach, dv_tra_ruou_lua, dv_ky_vat, dv_tien_le_vat, dv_nha_thuyen, dv_tran_mac, dv_lvt, dv_lvt_nha, dv_lvt_tran, dv_lvt_them

# thứ tự trên bảng tổng hợp và trong ti-le.json
THU_TU = '''
but-long nghien-muc giay-viet to-the la-thu sach sach-co kinh
binh-ruou chen-ruou chen-tra am-tra den-dau nen-do duoc nen-huong
thoa khan quat dao-nho dao-vang mon-toc dan-ty-ba dan-cam-sat ban-co
bac-nen dong-tien an-trieu-dinh an-trieu-dinh-dau gam-voc-vang-bac le-vat do-tho-vang-bac can-hai-dia
day-troi day-troi-quan-nguoi goi rem-tre chau-hoa bai-vi mo luoi-danh-ca thuyen thuyen-buom thuyen-chai kieu
mui-ten mui-ten-tren-nguoi binh-khi giap trong chieng khuc-go-buc-tuong
'''.split()
for ma in THU_TU: DS[ma] = DS.pop(ma)
# món riêng của phim xếp sau kho chung, theo thứ tự đăng ký trong dv_lvt*.py
RIENG = [ma for ma in list(DS) if DS[ma]['loai'] == 'do-vat' and ma not in THU_TU]
for ma in RIENG: DS[ma] = DS.pop(ma)
