"""Xuất toàn bộ nhân vật ra SVG + PNG nền trong suốt.
   python ve.py                 vẽ hết
   python ve.py nu-mau nam-mau  chỉ vẽ vài nhân vật (chạy tiếp `python ve.py bang` để cập nhật bảng tổng)
Cần Google Chrome (chạy ẩn để chuyển SVG sang PNG) và Pillow."""
import os, sys, re, subprocess, tempfile
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from khung import *
from danh_sach import NV
import ban_tay
GOC = Path(__file__).resolve().parent.parent
MAC = sys.platform == 'darwin'
def tim_chrome():
    """Biến CHROME nếu có đặt, không thì Chrome hoặc Edge đã cài trên máy."""
    goc = [os.environ.get(k) for k in ('ProgramFiles', 'ProgramFiles(x86)', 'LOCALAPPDATA')]
    ds = [os.environ.get('CHROME')] + [str(Path(d)/f) for d in goc if d for f in ('Google/Chrome/Application/chrome.exe', 'Microsoft/Edge/Application/msedge.exe')]
    ds += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser']
    return next((f for f in ds if f and Path(f).exists()), None) or sys.exit('Không tìm thấy Google Chrome. Cài Chrome, hoặc đặt biến CHROME trỏ tới trình duyệt.')
for f in (sys.stdout, sys.stderr): f.reconfigure(encoding='utf-8')
CHROME = tim_chrome()
BC = ['bt', 'vui', 'buon', 'gian', 'ngac-nhien', 'so', 'khoc']
TEN_BC = dict(zip(BC+['gian-xao', 'bong'], ['bình thường', 'vui', 'buồn', 'giận', 'ngạc nhiên', 'sợ hãi', 'khóc', 'gian xảo', 'bóng đen']))

def chup(ds, w, h):
    """ds: danh sách SVG cùng cỡ w×h -> danh sách ảnh RGBA."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        o = ''
        for i, s in enumerate(ds):     # id riêng cho từng hình
            s = re.sub(r'id="([^"]+)"', rf'id="\1-{i}"', s); s = re.sub(r'url\(#([^)]+)\)', rf'url(#\1-{i})', s)
            o += f'<div style="position:absolute;left:{i%4*w}px;top:{i//4*h}px;width:{w}px;height:{h}px">{s}</div>'
        W, Hh = 4*w, (len(ds)+3)//4*h
        p, q = Path(t)/'a.html', Path(t)/'a.png'
        p.write_text(f'<!doctype html><meta charset=utf-8><body style="margin:0;background:transparent">{o}', 'utf-8')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-first-run', '--disable-extensions', '--disable-background-networking', '--disable-component-update', '--disable-sync', '--hide-scrollbars', '--force-device-scale-factor=1', '--default-background-color=00000000',
                        f'--user-data-dir={t}/p', f'--window-size={W},{Hh+200}', f'--screenshot={q}', p.as_uri()], check=True, capture_output=True, timeout=120)
        im = Image.open(q).convert('RGBA'); assert im.size == (W, Hh+200), im.size
        return [im.crop((i%4*w, i//4*h, i%4*w+w, i//4*h+h)) for i in range(len(ds))]

def phong(c, dam=False):
    if MAC: return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if dam else '')+'.ttf', c)
    return ImageFont.truetype(os.environ.get('SystemRoot', '')+'/Fonts/'+('segoeuib.ttf' if dam else 'segoeui.ttf'), c)
def bang(o, cot, w, h, tieu_de, ra):
    """o: [(ảnh, nhãn)]"""
    hang = (len(o)+cot-1)//cot
    im = Image.new('RGB', (cot*w+40, hang*(h+46)+110), '#F6EFE2'); d = ImageDraw.Draw(im)
    d.text((24, 22), tieu_de, '#5A1E17', phong(40, True))
    for i, (a, n) in enumerate(o):
        x, y = 20+i%cot*w, 100+i//cot*(h+46)
        d.rounded_rectangle((x+5, y, x+w-5, y+h+38), 12, '#FFFDF8', '#D2C2A0', 2)
        k = min((w-16)/a.width, (h-6)/a.height); b = a.resize((round(a.width*k), round(a.height*k)), Image.LANCZOS)
        im.paste(b, (x+(w-b.width)//2, y+4), b)
        c = 20
        while d.textlength(n, phong(c, True)) > w-20: c -= 1
        d.text((x+w/2, y+h+16), n, '#3A1A12', phong(c, True), anchor='mm')
    im.save(ra)

def cac_bc(c): return c.get('bieu-cam') or BC+(['gian-xao'] if c.get('gian-xao') else [])
def ve_mot(ma):
    ten, c = NV[ma]; bc = cac_bc(c)
    ds = [nhan_vat(c, b) for b in bc]
    if c.get('bong-den'): bc = bc+['bong']; ds.append(nhan_vat(c, 'bt', True))
    d = GOC/ma; d.mkdir(exist_ok=True)
    anh = chup(ds, VB[2]*6, VB[3]*6)
    for b, s, a in zip(bc, ds, anh):
        (d/f'{ma}_{b}.svg').write_text(s, 'utf-8'); a.save(d/f'{ma}_{b}.png', compress_level=4)
    bang([(a, TEN_BC[b]) for a, b in zip(anh, bc)], 4, 330, 408, ten, d/f'_{ma}_bang.png')
    print(ma, len(bc), flush=True)

def main(chon):
    if chon != ['bang']:
        with ProcessPoolExecutor(4) as ex: list(ex.map(ve_mot, chon or NV))
        if chon: return
    if not chon:
        d = GOC/'ban-tay'; d.mkdir(exist_ok=True)
        k = [(x, y) for y in ban_tay.DA for x in ban_tay.DANG]; ds = [ban_tay.tay(*i) for i in k]
        anh = chup(ds, 384, 384)
        for (x, y), s, a in zip(k, ds, anh):
            (d/f'ban-tay_{x}_{y}.svg').write_text(s, 'utf-8'); a.save(d/f'ban-tay_{x}_{y}.png')
        bang([(a, f'{ban_tay.DANG[x][0]} · da {y}') for (x, y), a in zip(k, anh)], 6, 240, 220, 'Bàn tay lơ lửng', d/'_ban-tay_bang.png')
    bang([(Image.open(GOC/m/f'{m}_bt.png'), NV[m][0]) for m in NV if (GOC/m/f'{m}_bt.png').exists()], 7, 330, 408, 'Toàn bộ nhân vật', GOC/'_bang-tong-hop.png')
if __name__ == '__main__': main(sys.argv[1:])
