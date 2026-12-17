"""Bước 37: kết quả đầu–cuối (T6.4, bảng 9 của T6.9) trên quảng cáo tập kiểm tra. Không gọi LLM.

Quy tắc chấm (đề xuất 17/12, dùng lại quy tắc ghép đã chốt ở Bước 29 trước khi chạy tập kiểm tra): tuyên bố tách tự
động ghép một đối một với tuyên bố tách tay khi cùng bài, cùng thuộc tính, cùng giá trị sau chuẩn hóa
(tach_tuyen_bo.ghep, không xét điều kiện). Cặp ghép được lấy nhãn chuẩn của tuyên bố tách tay. Tuyên bố tự động không
ghép được không có nhãn chuẩn nên không vào chỉ số, chỉ đếm phân bố nhãn P. Tuyên bố tách tay bị sót được đếm theo
nhãn chuẩn; dòng "tinh_ca_cau_sot" coi mỗi câu sót là P không cảnh báo (nhãn dự đoán DUNG), tức cách nhìn của người
dùng CopyPro.

Ghi trong --ra:
    dau_cuoi.csv          chỉ số của P đầu–cuối trên cặp ghép, của P (tách tay) trên cùng các câu, và bản tính cả câu sót;
                          KTC bootstrap theo cụm ma_qc, 1000 vòng, seed 2026 như danh_gia_he.py
    dau_cuoi_dem.csv      số tuyên bố tự động, số cặp, số câu không ghép (theo nhãn P), số câu sót (theo nhãn chuẩn),
                          số cặp P đầu–cuối và P tách tay cùng nhãn
    nham_lan_dau_cuoi.csv bảng nhầm lẫn của P đầu–cuối trên cặp ghép
"""
import argparse
import collections
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import danh_gia as dg, tach_tuyen_bo as tach, thong_ke as tk  # noqa: E402


def doc(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def chi_so(cap):
    far_tu, far_mau = dg.dem_far(cap)
    rd_tu, rd_mau = dg.dem_recall_dung(cap)
    prf = dg.prf_tung_nhan(cap)
    return {"far": far_tu / far_mau if far_mau else None, "far_tu": far_tu, "far_mau": far_mau,
            "recall_dung": rd_tu / rd_mau if rd_mau else None, "recall_dung_tu": rd_tu, "recall_dung_mau": rd_mau,
            "macro_f1": dg.macro_f1(cap), "f1_lech": prf["LECH"]["f1"]}


def dong_chi_so(ten, hang, n, seed):
    """hang: danh sách {cum, chuan, du}; trả một dòng CSV có điểm và KTC của FAR, Recall Đúng, Macro-F1, F1 Lệch."""
    cap = [(h["chuan"], h["du"]) for h in hang]
    d = {"ban": ten, "n": len(hang), "n_cum": len({h["cum"] for h in hang}), **chi_so(cap)}
    for k in ("far", "recall_dung", "macro_f1", "f1_lech"):
        b = tk.bootstrap_cum(hang, lambda h: h["cum"], lambda ds, k=k: chi_so([(h["chuan"], h["du"]) for h in ds])[k],
                             n=n, seed=seed)
        d[f"{k}_duoi"], d[f"{k}_tren"] = b["duoi"], b["tren"]
    return d


def ghi_csv(duong, cot, dong):
    duong.parent.mkdir(parents=True, exist_ok=True)
    with open(duong, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cot)
        for d in dong:
            w.writerow(["" if d.get(c) is None else (round(d[c], 6) if isinstance(d[c], float) else d[c]) for c in cot])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tu-dong", type=Path, required=True, help="tuyên bố tách tự động có mã td-… (dau_cuoi/tuyen_bo_tu_dong.jsonl)")
    ap.add_argument("--tach-tay", type=Path, required=True, help="tuyên bố tách tay của cùng các bài, đúng thứ tự tệp gốc")
    ap.add_argument("--nhan", type=Path, required=True, help="nhãn chuẩn của tuyên bố tách tay")
    ap.add_argument("--p-dau-cuoi", type=Path, required=True, help="đầu ra P trên tuyên bố tự động")
    ap.add_argument("--p-tach-tay", type=Path, required=True, help="đầu ra P trên tuyên bố tách tay")
    ap.add_argument("--ra", type=Path, required=True)
    ap.add_argument("--n-bootstrap", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args(argv)

    td, tay = doc(a.tu_dong), doc(a.tach_tay)
    chuan = {r["id"]: r["nhan"] for r in doc(a.nhan)}
    p_td = {r["id"]: r["nhan"] for r in doc(a.p_dau_cuoi)}
    p_tay = {r["id"]: r["nhan"] for r in doc(a.p_tach_tay)}
    if {d["id"] for d in td} != set(p_td) or not {d["id"] for d in tay} <= set(chuan) or not {d["id"] for d in tay} <= set(p_tay):
        ap.error("mã tuyên bố, nhãn chuẩn và đầu ra P không khớp nhau")

    cap = tach.ghep(td, tay)
    ghep_td = {i for i, _ in cap}
    ghep_tay = {j for _, j in cap}
    hang_td = [{"cum": tay[j]["ma_qc"], "chuan": chuan[tay[j]["id"]], "du": p_td[td[i]["id"]]} for i, j in cap]
    hang_tay = [{"cum": tay[j]["ma_qc"], "chuan": chuan[tay[j]["id"]], "du": p_tay[tay[j]["id"]]} for _, j in cap]
    sot = [tay[j] for j in range(len(tay)) if j not in ghep_tay]
    hang_ca_sot = hang_td + [{"cum": d["ma_qc"], "chuan": chuan[d["id"]], "du": "DUNG"} for d in sot]

    n, s = a.n_bootstrap, a.seed
    dong = [dong_chi_so("P_dau_cuoi_cap_ghep", hang_td, n, s),
            dong_chi_so("P_tach_tay_cung_cau", hang_tay, n, s),
            dong_chi_so("P_dau_cuoi_tinh_ca_cau_sot", hang_ca_sot, n, s)]
    cot = ["ban", "n", "n_cum", "far", "far_tu", "far_mau", "far_duoi", "far_tren", "recall_dung", "recall_dung_tu",
           "recall_dung_mau", "recall_dung_duoi", "recall_dung_tren", "macro_f1", "macro_f1_duoi", "macro_f1_tren",
           "f1_lech", "f1_lech_duoi", "f1_lech_tren"]
    ghi_csv(a.ra / "dau_cuoi.csv", cot, dong)

    dem = [{"muc": "so_tu_dong", "gia_tri": "", "so": len(td)},
           {"muc": "so_tach_tay", "gia_tri": "", "so": len(tay)},
           {"muc": "so_cap_ghep", "gia_tri": "", "so": len(cap)},
           {"muc": "so_cap_cung_nhan_P", "gia_tri": "", "so": sum(h["du"] == g["du"] for h, g in zip(hang_td, hang_tay))}]
    for k, v in sorted(collections.Counter(p_td[td[i]["id"]] for i in range(len(td)) if i not in ghep_td).items()):
        dem.append({"muc": "khong_ghep_theo_nhan_P", "gia_tri": k, "so": v})
    for k, v in sorted(collections.Counter(chuan[d["id"]] for d in sot).items()):
        dem.append({"muc": "cau_sot_theo_nhan_chuan", "gia_tri": k, "so": v})
    ghi_csv(a.ra / "dau_cuoi_dem.csv", ["muc", "gia_tri", "so"], dem)

    b = dg.bang_nham_lan_cap([(h["chuan"], h["du"]) for h in hang_td])
    ghi_csv(a.ra / "nham_lan_dau_cuoi.csv", ["nhan_chuan", *dg.NHAN_DU_DOAN, "tong"],
            [{"nhan_chuan": x, **b[x], "tong": sum(b[x].values())} for x in dg.NHAN_CHUAN])

    for d in dong:
        print(f"{d['ban']}: n {d['n']}; FAR {d['far_tu']}/{d['far_mau']}; Recall Đúng {d['recall_dung_tu']}/{d['recall_dung_mau']}; "
              f"Macro-F1 {round(d['macro_f1'], 4)}; F1 Lệch {round(d['f1_lech'], 4)}")
    for d in dem:
        print(d["muc"], d["gia_tri"], d["so"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
