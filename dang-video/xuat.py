"""Xuất mọi thumbnail-*.html trong nguon/ ra thumbnail-*.jpg cỡ 1920x1080. Chạy: python dang-video/xuat.py
Cần đã cài thư viện trong remotion/ (npm ci), vì phông chữ lấy ở đó."""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

O = Path(__file__).resolve().parent
sys.path.insert(0, str(O.parent / "nhan-vat/cong-cu"))
from ve import CHROME

if not (O.parent / "remotion/node_modules/@fontsource").exists():
    sys.exit("Chưa cài thư viện: chạy `npm ci` trong thư mục remotion/ trước.")
for h in sorted((O / "nguon").glob("thumbnail-*.html")):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        a = Path(t) / "a.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={t}/c", "--allow-file-access-from-files",
                        "--window-size=1920,1080", "--virtual-time-budget=4000", f"--screenshot={a}", h.as_uri()], check=True, capture_output=True, timeout=120)
        ra = O / f"{h.stem}.jpg"
        with Image.open(a) as im:
            im.convert("RGB").save(ra, quality=90)
    print(ra.name, f"{ra.stat().st_size // 1024} KB")
