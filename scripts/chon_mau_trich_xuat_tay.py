"""Bước 28, việc 28.3: chọn 50 tuyên bố tập phát triển để gán tay giá trị đúng của bảy trường (T5.1) và đo độ đúng trích xuất (T6.4).

Chọn ngẫu nhiên, phân tầng theo mẫu sản phẩm, phân bổ theo tỉ lệ số tuyên bố của mẫu (phần dư lớn nhất), seed cố định.
Chỉ đọc tuyên bố (data/tuyen_bo/thu.jsonl và phần tập phát triển của data/tuyen_bo/chinh.jsonl), không đọc nhãn và không đọc
kết quả trích xuất. Ghi data/nhan/mau_trich_xuat_tay.json.

Dùng: python scripts/chon_mau_trich_xuat_tay.py [--so 50] [--seed 20261206]
"""
import argparse
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Tuyên bố thêm sau khi đã chọn mẫu (06/12/2026): để ngoài quần thể, chạy lại vẫn ra đúng mẫu cũ.
THEM_SAU = {"tb-00326"}
GHI_CHU = ("Mẫu chọn ngày 06/12, trước khi tách tb-00071 (07/12). Sau khi tách: tb-00071 còn vế 18 giờ và vẫn trong mẫu; "
           "tb-00326 (vế 32 giờ) không thuộc mẫu, không chọn lại để giữ nguyên mẫu đã công bố với người dò.")


def doc_jsonl(duong):
    with open(duong, encoding="utf-8") as f:
        return [json.loads(dong) for dong in f if dong.strip()]


def mau_phat_trien(tap="phattrien"):
    with open(ROOT / "data/mau_san_pham.csv", encoding="utf-8") as f:
        return {r["ma_mau"] for r in csv.DictReader(f) if r.get("tap") == tap}


def phan_bo(dem, tong):
    """Phân bổ tong theo tỉ lệ dem (dict mẫu -> số tuyên bố), làm tròn bằng phần dư lớn nhất; hòa thì theo mã mẫu."""
    n = sum(dem.values())
    goc = {m: tong * c / n for m, c in dem.items()}
    ra = {m: int(v) for m, v in goc.items()}
    du = sorted(dem, key=lambda m: (-(goc[m] - ra[m]), m))
    for m in du[:tong - sum(ra.values())]:
        ra[m] += 1
    return ra


def chon(so=50, seed=20261206, tap="phat_trien"):
    """tap="kiem_tra" (Bước 38): quần thể là tuyên bố của 8 mẫu kiểm tra trong chinh.jsonl."""
    dev = mau_phat_trien("kiemtra" if tap == "kiem_tra" else "phattrien")
    ds = [t for t in doc_jsonl(ROOT / "data/tuyen_bo/thu.jsonl") + doc_jsonl(ROOT / "data/tuyen_bo/chinh.jsonl") if t["ma_mau"] in dev
          and t["id"] not in THEM_SAU]
    theo_mau = {}
    for t in ds:
        theo_mau.setdefault(t["ma_mau"], []).append(t["id"])
    so_moi_mau = phan_bo({m: len(v) for m, v in theo_mau.items()}, so)
    rng = random.Random(seed)
    chon_ra = []
    for m in sorted(theo_mau):
        chon_ra += sorted(rng.sample(sorted(theo_mau[m]), so_moi_mau[m]))
    if tap == "kiem_tra":
        return {"buoc": 38, "tap": "kiem_tra", "seed": seed, "so": so, "phan_tang": "ma_mau", "so_moi_mau": so_moi_mau,
                "tong_tap_kiem_tra": len(ds), "ma_tuyen_bo": chon_ra}
    return {"buoc": 28, "viec": "28.3", "seed": seed, "so": so, "phan_tang": "ma_mau", "so_moi_mau": so_moi_mau,
            "tong_tap_phat_trien": len(ds), "ma_tuyen_bo": chon_ra, "ghi_chu": GHI_CHU}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--so", type=int, default=50)
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--tap", choices=["phat_trien", "kiem_tra"], default="phat_trien",
                    help="kiem_tra (Bước 38): chọn trong tập kiểm tra, ghi data/nhan/mau_trich_xuat_tay_kiem_tra.json")
    a = ap.parse_args()
    kq = chon(a.so, a.seed, a.tap)
    ra = ROOT / ("data/nhan/mau_trich_xuat_tay_kiem_tra.json" if a.tap == "kiem_tra" else "data/nhan/mau_trich_xuat_tay.json")
    ra.write_text(json.dumps(kq, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"đã chọn {len(kq['ma_tuyen_bo'])}/{kq.get('tong_tap_phat_trien') or kq.get('tong_tap_kiem_tra')} tuyên bố: {kq['so_moi_mau']} -> {ra}")


if __name__ == "__main__":
    main()
