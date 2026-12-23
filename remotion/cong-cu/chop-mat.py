"""Sinh bản nhắm mắt cho nhân vật (để chớp mắt khi dựng), dùng lại bộ vẽ trong nhan-vat/cong-cu.
Chỉ ghi vào remotion/public/nv. Kèm nhan-vat.json: kiểu thân, độ rộng bóng, màu da."""
import sys, json, re
from pathlib import Path
sys.dont_write_bytecode = True
GOC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(GOC/'nhan-vat/cong-cu'))
import khung
from danh_sach import NV

ra, tin = Path(sys.argv[1]), Path(sys.argv[2])
goc_mat = khung.mat
def nham(i, x, k, kieu, c):
    if kieu not in ('bt', 'buon', 'gian', 'xao'): return goc_mat(i, x, k, kieu, c)
    m = .9 if k < 0 else 1
    s = khung.L(f'M{x-6.2*m} 65.6Q{x} 70.6 {x+6*m} 65.2', 2)
    if c.get('mi'):
        n = -1 if k > 0 else 1
        s += khung.L(f'M{x+n*6*m} 66l{n*2.8} 1.2', 1.2)
    return s

bo_bong = lambda s: re.sub(r'<ellipse[^>]*id="bong"[^>]*/>', '', s)
kq, lech = {}, []
for ma, (ten, c) in NV.items():
    if not (GOC/f'nhan-vat/{ma}/{ma}_bt.svg').exists(): print('chưa vẽ:', ma); continue
    bc = [b for b in ('bt', 'vui', 'buon', 'gian', 'gian-xao') if (GOC/f'nhan-vat/{ma}/{ma}_{b}.svg').exists()]
    khung.mat = goc_mat
    khop = khung.nhan_vat(c, 'bt') == (GOC/f'nhan-vat/{ma}/{ma}_bt.svg').read_text('utf-8')
    if not khop: lech.append(ma)
    chop = []
    if khop and not c.get('hon-ma'):
        khung.mat = nham
        for b in bc:
            if b == 'vui' and c.get('mat-vui', 'bt') != 'bt': continue
            (ra/f'{ma}_{b}_nham.svg').write_text(bo_bong(khung.nhan_vat(c, b)), 'utf-8'); chop.append(b)
    kq[ma] = dict(ten=ten, than=c['than'], bong=round(khung.THAN[c['than']][2]*.66*(.8 if c.get('tre') else 1), 1), chop=chop)
tin.write_text(json.dumps(kq, ensure_ascii=False, indent=1), 'utf-8')
print('chớp mắt:', sum(len(k['chop']) for k in kq.values()), 'bản;', 'lệch với file SVG (không chớp): '+', '.join(lech) if lech else 'khớp hết với file SVG')
