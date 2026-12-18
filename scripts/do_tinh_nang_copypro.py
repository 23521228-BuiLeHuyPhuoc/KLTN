"""Bước 41 (T7.5): chạy tính năng "Kiểm chứng thông số" của CopyPro trên khoảng 10 quảng cáo tập kiểm tra, đo thời gian.

Mỗi bài: đăng nhập backend CopyPro (tài khoản thử, đọc từ --tai-khoan, không in), tạo bài bằng POST /api/contents với
nguyên văn quảng cáo, rồi đo thời gian POST /api/contents/:id/verify-specs (từ lúc gửi đến lúc có kết quả, phía máy
khách; không gồm bước giao diện tự lưu phiên bản và vẽ bảng). Sau đó gọi thẳng dịch vụ kiểm chứng POST /kiem-chung với
văn bản đã làm sạch như backend (htmlToLowerText: gộp khoảng trắng, đổi chữ thường) và so từng tuyên bố: chữ tuyên bố,
thuộc tính, nhãn, mã đoạn nguồn, câu trích, lý do. Không đọc nhãn chuẩn.

Chọn bài: mỗi mẫu tập kiểm tra một bài, thêm bài ngẫu nhiên cho đủ --so-bai, seed cố định.

Ghi trong --ra: bai_<ma_qc>.json (kết quả backend và gọi thẳng), thoi_gian.csv, tom_tat.md.
"""
import argparse
import csv
import json
from pathlib import Path
import random
import re
import statistics
import sys
import time

import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
MAU_KIEM_TRA = ["dt-oppo-findx8", "dt-samsung-galaxys25ultra", "dt-xiaomi-redminote14proplus5g", "tn-apple-airpodspro3",
                "tn-apple-airpods4", "tn-xiaomi-redmibuds6pro", "dh-samsung-galaxywatch8", "dh-xiaomi-watchs4"]


def lam_sach_nhu_backend(chu):
    """Bản Python của htmlToLowerText (specVerificationService.js) cho văn bản không có thẻ HTML."""
    chu = re.sub(r"[ \t\u00a0]+", " ", chu)
    chu = re.sub(r" *\n *", "\n", chu)
    chu = re.sub(r"\n{3,}", "\n\n", chu)
    return chu.strip().lower()


def chon_bai(thu_muc, so_bai, seed):
    bai = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(thu_muc).glob("qc-*.json"))]
    bai = [b for b in sorted(bai, key=lambda b: b["ma_qc"]) if b["ma_mau"] in MAU_KIEM_TRA]
    rng = random.Random(seed)
    chon = [rng.choice([b for b in bai if b["ma_mau"] == m]) for m in MAU_KIEM_TRA]
    con = [b for b in bai if b not in chon]
    chon += rng.sample(con, max(0, so_bai - len(chon)))
    return chon


def ba_truong(kq_backend, kq_thang):
    """So kết quả backend (đã chuẩn hóa tên trường) với kết quả gọi thẳng; trả số tuyên bố khớp hoàn toàn."""
    a = [(r["claim"], r["attribute"], r["label"], [s["id"] for s in r["sources"]], r["quote"], r["reason"])
         for r in kq_backend]
    b = [(r["tuyen_bo"], r["thuoc_tinh"], r["nhan"], [s["ma_doan"] for s in r["doan_nguon"]], r["trich"], r["ly_do"])
         for r in kq_thang]
    return sum(x == y for x, y in zip(a, b)), len(a) == len(b) and a == b


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tai-khoan", type=Path, required=True, help="JSON {email, password} của tài khoản thử")
    ap.add_argument("--copypro", default="http://localhost:4000/api")
    ap.add_argument("--dich-vu", default="http://127.0.0.1:8000")
    ap.add_argument("--quang-cao", type=Path, default=ROOT / "data" / "quang_cao")
    ap.add_argument("--so-bai", type=int, default=10)
    ap.add_argument("--seed", type=int, default=41)
    ap.add_argument("--ra", type=Path, default=ROOT / "ket_qua" / "copypro_buoc41")
    a = ap.parse_args(argv)

    tk = json.loads(a.tai_khoan.read_text(encoding="utf-8"))
    phien = requests.Session()
    r = phien.post(f"{a.copypro}/auth/user/login", json={"email": tk["email"], "password": tk["password"]}, timeout=30)
    r.raise_for_status()
    # cookie đăng nhập có thể mang cờ Secure (tùy .env của backend); requests không gửi cookie Secure qua http
    phien.headers["Cookie"] = "; ".join(f"{c.name}={c.value}" for c in r.cookies)
    a.ra.mkdir(parents=True, exist_ok=True)

    dong = []
    for b in chon_bai(a.quang_cao, a.so_bai, a.seed):
        tao = phien.post(f"{a.copypro}/contents", json={
            "title": f"Bước 41 {b['ma_qc']}"[:160], "prompt": f"Bước 41 KLTN: chép nguyên văn {b['ma_qc']}",
            "outputText": b["noi_dung"], "type": "Mô tả sản phẩm", "language": "vi"}, timeout=30)
        tao.raise_for_status()
        ma_bai = tao.json()["data"]["item"]["id"]
        bat_dau = time.perf_counter()
        kc = phien.post(f"{a.copypro}/contents/{ma_bai}/verify-specs", json={"productId": b["ma_mau"]}, timeout=200)
        giay = time.perf_counter() - bat_dau
        d = {"ma_qc": b["ma_qc"], "ma_mau": b["ma_mau"], "che_do": b.get("che_do"), "loai_bai": b.get("loai_bai"),
             "http": kc.status_code, "giay": round(giay, 1)}
        if kc.ok:
            kq_backend = kc.json()["data"]["specVerification"]["results"]
            thang = requests.post(f"{a.dich_vu}/kiem-chung", json={"van_ban": lam_sach_nhu_backend(b["noi_dung"]),
                                                                   "ma_mau": b["ma_mau"]}, timeout=300)
            thang.raise_for_status()
            kq_thang = thang.json()["ket_qua"]
            so_khop, khop = ba_truong(kq_backend, kq_thang)
            d.update(so_tuyen_bo=len(kq_backend), so_tuyen_bo_goi_thang=len(kq_thang), so_khop=so_khop, khop=khop,
                     nhan=" ".join(sorted(r["label"] for r in kq_backend)))
            (a.ra / f"bai_{b['ma_qc']}.json").write_text(json.dumps(
                {"ma_qc": b["ma_qc"], "ma_mau": b["ma_mau"], "giay": d["giay"], "backend": kq_backend,
                 "goi_thang": kq_thang}, ensure_ascii=False, indent=1), encoding="utf-8")
        dong.append(d)
        print(f"{d['ma_qc']}: HTTP {d['http']}, {d['giay']} giây, {d.get('so_tuyen_bo')} tuyên bố, khớp {d.get('khop')}",
              flush=True)

    cot = ["ma_qc", "ma_mau", "che_do", "loai_bai", "http", "giay", "so_tuyen_bo", "so_tuyen_bo_goi_thang", "so_khop",
           "khop", "nhan"]
    with open(a.ra / "thoi_gian.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cot, lineterminator="\n")
        w.writeheader()
        w.writerows(dong)
    ok = [d for d in dong if d["http"] == 200]
    giay = [d["giay"] for d in ok]
    tom = [f"# Bước 41: chạy tính năng trên CopyPro ({len(dong)} bài tập kiểm tra, seed {a.seed})", "",
           f"- Thành công: {len(ok)}/{len(dong)} bài; kết quả trùng gọi thẳng dịch vụ: "
           f"{sum(bool(d.get('khop')) for d in ok)}/{len(ok)} bài.",
           f"- Thời gian mỗi bài (giây): trung vị {statistics.median(giay):.1f}, p90 {np.percentile(giay, 90):.1f} "
           f"(nội suy tuyến tính), nhỏ nhất {min(giay):.1f}, lớn nhất {max(giay):.1f}." if giay else "- Không có bài thành công.",
           f"- Số tuyên bố mỗi bài: {', '.join(str(d.get('so_tuyen_bo')) for d in ok)}.", ""]
    (a.ra / "tom_tat.md").write_text("\n".join(tom), encoding="utf-8")
    print("\n".join(tom))
    return 0


if __name__ == "__main__":
    sys.exit(main())
