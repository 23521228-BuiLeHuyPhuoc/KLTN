"""Bước 37: bảng 1 của T6.9 (thống kê dữ liệu) cho Chương 4. Chỉ đếm, không gọi LLM, không đổi dữ liệu.

Đếm theo tập (phat_trien, kiem_tra trong data/chia_tap.json): số mẫu theo nhóm; số bài quảng cáo (data/quang_cao/*.json)
theo nhóm, LLM sinh, chế độ sinh; số tuyên bố thường (bộ thử và tập chính) theo nhóm, nhãn chuẩn, LLM sinh, chế độ sinh;
số biến thể cặp tối thiểu theo loại và nhãn chuẩn. Ghi một CSV dài: tap, bang, chieu, gia_tri, so.

    .venv/Scripts/python.exe -X utf8 scripts/thong_ke_du_lieu.py --ra ket_qua/kiem_tra/bang/thong_ke_du_lieu.csv
"""
import argparse
import collections
import csv
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEP_TUYEN_BO = ["data/tuyen_bo/thu.jsonl", "data/tuyen_bo/chinh.jsonl"]
TEP_NHAN = ["data/nhan/thu_luot2.jsonl", "data/nhan/chinh.jsonl", "data/nhan/chinh_kiem_tra.jsonl"]
TEP_CAP, TEP_NHAN_CAP = "data/cap_toi_thieu.jsonl", "data/nhan/cap_toi_thieu_nhan.jsonl"


def doc(p):
    return [json.loads(l) for l in open(ROOT / p, encoding="utf-8") if l.strip()]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ra", type=Path, required=True)
    a = ap.parse_args(argv)

    chia = json.load(open(ROOT / "data/chia_tap.json", encoding="utf-8-sig"))
    tap_cua = {m: t for t in ("phat_trien", "kiem_tra") for m in chia[t]["mau"]}
    with open(ROOT / "data/mau_san_pham.csv", encoding="utf-8-sig", newline="") as f:
        nhom_cua = {r["ma_mau"]: r["nhom"] for r in csv.DictReader(f)}
    nhan = {}
    for p in TEP_NHAN + [TEP_NHAN_CAP]:
        for r in doc(p):
            if r["id"] in nhan:
                raise SystemExit(f"mã nhãn trùng: {r['id']}")
            nhan[r["id"]] = r["nhan"]

    dem = collections.Counter()

    def them(tap, bang, chieu, gia_tri):
        for t in (tap, "ca_hai"):
            dem[(t, bang, chieu, str(gia_tri))] += 1

    for m, t in tap_cua.items():
        them(t, "mau", "nhom", nhom_cua[m])
    for f in sorted(glob.glob(str(ROOT / "data/quang_cao/*.json"))):
        b = json.load(open(f, encoding="utf-8"))
        if b["ma_mau"] not in tap_cua:
            continue
        t = tap_cua[b["ma_mau"]]
        them(t, "bai", "tat_ca", "tat_ca")
        them(t, "bai", "nhom", nhom_cua[b["ma_mau"]])
        them(t, "bai", "llm_sinh", b.get("mo_hinh_nha_cung_cap") or b.get("mo_hinh"))
        them(t, "bai", "che_do", b.get("che_do"))
    for p in TEP_TUYEN_BO:
        for r in doc(p):
            if r["ma_mau"] not in tap_cua:
                continue
            t = tap_cua[r["ma_mau"]]
            them(t, "tuyen_bo", "tat_ca", "tat_ca")
            them(t, "tuyen_bo", "nhom", nhom_cua[r["ma_mau"]])
            them(t, "tuyen_bo", "nhan", nhan.get(r["id"], "chua_co_nhan"))
            them(t, "tuyen_bo", "llm_sinh", r.get("llm_sinh"))
            them(t, "tuyen_bo", "che_do", r.get("che_do"))
            them(t, "tuyen_bo", "tep", Path(p).name)
    for r in doc(TEP_CAP):
        if r.get("ma_mau") not in tap_cua:
            continue
        t = tap_cua[r["ma_mau"]]
        them(t, "bien_the", "tat_ca", "tat_ca")
        them(t, "bien_the", "loai", r.get("loai"))
        them(t, "bien_the", "nhan", nhan.get(r["id"], "chua_co_nhan"))

    a.ra.parent.mkdir(parents=True, exist_ok=True)
    with open(a.ra, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["tap", "bang", "chieu", "gia_tri", "so"])
        for k in sorted(dem):
            w.writerow([*k, dem[k]])
    for k in sorted(dem):
        if k[0] != "ca_hai" and k[2] in ("tat_ca", "nhom", "nhan", "loai"):
            print(*k, dem[k])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
