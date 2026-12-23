"""Gọi Codex vẽ các bối cảnh trong storyboard, mỗi bối cảnh một phiên. Bối cảnh đã đủ ảnh thì bỏ qua.

   python boi-canh/cong-cu/goi_codex.py --thu         chỉ in danh sách và lời giao việc, không gọi Codex
   python boi-canh/cong-cu/goi_codex.py               vẽ hết
   python boi-canh/cong-cu/goi_codex.py san-dinh      chỉ vẽ vài bối cảnh

Đọc bảng "Bối cảnh cần vẽ" trong kich-ban/storyboard.md. Nhật ký nằm ở boi-canh/_codex-log/.
Trước khi chạy: đã có một bối cảnh mẫu được duyệt, và sửa MAU cho đúng mã của nó.
"""
import re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MAU = "san-vuon-mau/san-vuon-mau_ngay.png"   # bối cảnh mẫu đã duyệt, tính từ boi-canh/
MODEL = "gpt-6.3-astra"
SONG_SONG = 4
BO_QUA = {"do-hoa"}                              # trang đồ hoạ dựng trong Remotion, không vẽ

LOI_GIAO = """Vẽ một ảnh nền cho video kể chuyện. Làm việc trong {goc}.

Bối cảnh cần vẽ (trích bảng "Bối cảnh cần vẽ" trong kich-ban/storyboard.md):
- Mã: {ma}
- Mô tả: {mo_ta}
- Biến thể: {bien_the}
- Dùng ở các cảnh: {canh}

Việc cần làm:
1. Đọc kỹ quy-tac/quy-tac-ve-boi-canh.md và tuân thủ: nét, màu, ánh sáng (mục 4), bố cục, chỗ đặt nhân vật (mục 6), checklist (mục 7).
2. Đọc boi-canh/{mau_ve} và xem ảnh boi-canh/{mau}: đó là bối cảnh mẫu đã duyệt. Vẽ cùng cách (mã Python với boi-canh/cong-cu/net.py và anh_sang.py), cùng độ chi tiết, tông màu và nét.
3. Đọc từng cảnh liệt kê ở trên trong kich-ban/storyboard.md (mục "### <mã cảnh>") để biết nền phải chứa gì, ai đứng ở đâu, biến thể nào dùng lúc nào. Chừa sàn trống cho nhân vật.
4. Có thể xem ảnh trong tham-khao/ (nếu có) để lấy không khí, nhưng không sao chép bố cục hay chi tiết của ảnh nào.
5. Tạo thư mục boi-canh/{ma}/ với ve.py và các ảnh PNG 1920x1080 đúng tên sau: {tep}
   Chạy bằng: python -B ve.py. Mọi biến thể dùng chung một bản vẽ, chỉ khác ánh sáng, trừ khi biến thể đòi thêm chi tiết.
6. Mở xem từng ảnh xuất ra, soát theo checklist mục 7, sửa đến khi đạt.

Ràng buộc:
- Chỉ ghi vào boi-canh/{ma}/. Không sửa boi-canh/cong-cu/ hay thư mục khác, vì nhiều phiên đang chạy song song. Cần hàm mới thì viết trong ve.py của mình.
- Nền không có nhân vật, không có chữ.
- Khi xong, trả lời ngắn: các file đã tạo và điểm nào còn chưa đạt.
"""


def doc_bang(goc):
    sb = (goc / "kich-ban/storyboard.md").read_text(encoding="utf-8")
    phan = sb.split("## Bối cảnh cần vẽ", 1)[1].split("\n## ", 1)[0]
    ds = []
    for dong in phan.splitlines():
        m = re.match(r"\| `([a-z0-9-]+)` \| (.+?) \| (.+?) \| (\d+) \| (.+?) \|", dong)
        if m and m[1] not in BO_QUA:
            ds.append(dict(ma=m[1], mo_ta=m[2], bien_the=m[3].strip(), canh=m[5]))
    return ds


def ten_tep(b):
    if b["bien_the"] in ("—", "-"):
        return [f"{b['ma']}.png"]
    return [f"{b['ma']}_{v.strip()}.png" for v in b["bien_the"].split(",")]


def loi_giao(goc, b):
    return LOI_GIAO.format(goc=goc.as_posix(), mau=MAU, mau_ve=MAU.split("/")[0] + "/ve.py", tep=", ".join(ten_tep(b)), **b)


def thieu(goc, b):
    return [t for t in ten_tep(b) if not (goc / "boi-canh" / b["ma"] / t).exists()]


def ve(goc, codex, b):
    log = goc / "boi-canh/_codex-log"
    log.mkdir(parents=True, exist_ok=True)
    lenh = [codex, "exec", "-m", MODEL, "-s", "workspace-write", "--skip-git-repo-check",
            "-C", str(goc), "-o", str(log / f"{b['ma']}.ket-qua.md"), "-"]
    with open(log / f"{b['ma']}.log", "w", encoding="utf-8") as f:
        r = subprocess.run(lenh, input=loi_giao(goc, b), text=True, encoding="utf-8", stdout=f, stderr=subprocess.STDOUT)
    con = thieu(goc, b)
    return b["ma"], f"mã thoát {r.returncode}, " + (f"THIẾU {', '.join(con)}" if con else "đủ ảnh")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    thu = "--thu" in sys.argv
    doi = [a for a in sys.argv[1:] if a != "--thu"]
    goc, chon = Path(__file__).resolve().parents[2], doi
    ds = doc_bang(goc)
    la = set(chon) - {b["ma"] for b in ds}
    if la:
        sys.exit(f"Không có trong storyboard: {', '.join(sorted(la))}")
    can = [b for b in ds if (not chon or b["ma"] in chon) and thieu(goc, b)]
    print(f"{len(ds)} bối cảnh trong storyboard, cần vẽ {len(can)}: {', '.join(b['ma'] for b in can)}", flush=True)
    if thu:
        if can:
            print("\n" + loi_giao(goc, can[0]))
        return
    if not (goc / "boi-canh" / MAU).exists():
        sys.exit(f"Chưa có bối cảnh mẫu boi-canh/{MAU}. Sửa MAU ở đầu file.")
    codex = shutil.which("codex.cmd") or shutil.which("codex")
    if not codex:
        sys.exit("Không tìm thấy Codex CLI (cài bằng: npm install -g @openai/codex)")
    with ThreadPoolExecutor(SONG_SONG) as ex:
        for ma, kq in ex.map(lambda b: ve(goc, codex, b), can):
            print(f"[xong] {ma}: {kq}", flush=True)


if __name__ == "__main__":
    main()
