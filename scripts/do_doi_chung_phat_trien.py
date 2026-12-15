"""Bước 30: chấm B0, B1, B2 (ghép b?_thu_* với b?_chinh_*) và B3 (mọi tệp ket_qua/doi_chung/b3_*_phat_trien.jsonl) trên tập
phát triển, offline. Luật chọn cấu hình chỉ áp cho B3.

Nhãn chuẩn đọc như scripts/do_p_phat_trien.py (thu_luot2.jsonl cho bộ thử, chinh.jsonl cho tập chính), chỉ giữ các id có trong đầu ra.
Số đo cùng bộ với P, dùng nguyên các hàm của danh_gia: Recall Đúng, FAR, Recall Lệch, F1 Lệch, Macro-F1, đếm từng nhãn. Chỉ in số gộp,
không in nhãn theo mã tuyên bố. Luật chọn (cố định trước): Macro-F1 cao nhất, hòa thì FAR thấp hơn. Chạy:
    .venv/Scripts/python.exe -X utf8 scripts/do_doi_chung_phat_trien.py
"""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import danh_gia as dg  # noqa: E402

THU_MUC_RA = ROOT / "ket_qua/doi_chung"
TEP_NHAN = (ROOT / "data/nhan/thu_luot2.jsonl", ROOT / "data/nhan/chinh.jsonl")
SO_TUYEN_BO_PHAT_TRIEN = 109


def doc_jsonl(duong):
    with open(duong, encoding="utf-8-sig") as f:
        return [json.loads(d) for d in f if d.strip()]


def chi_so(du_doan, chuan):
    """Cùng bộ số đo với do_p_phat_trien.chi_so (không có phần dong_d vì B3 không có bộ quyết định)."""
    cap = dg.cap_nhan(chuan, du_doan)
    prf = dg.prf_tung_nhan(cap)
    dem = {}
    for nhan in du_doan.values():
        dem[nhan] = dem.get(nhan, 0) + 1
    return {"dem": dem, "recall_dung": dg.dem_recall_dung(cap), "far": dg.dem_far(cap), "f1_lech": prf["LECH"]["f1"],
            "recall_lech": (prf["LECH"]["tp"], prf["LECH"]["tp"] + prf["LECH"]["fn"]),
            "macro_f1": dg.macro_f1(cap), "n": len(cap)}


def chon_tot_nhat(bang):
    """Tên cấu hình có Macro-F1 cao nhất; hòa thì FAR (tỷ lệ) thấp hơn; vẫn hòa thì theo thứ tự tên."""
    def khoa(ten):
        r = bang[ten]
        so_far, mau_far = r["far"]
        return (-r["macro_f1"], so_far / mau_far if mau_far else 0.0, ten)
    return min(bang, key=khoa)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--thu-muc", type=Path, default=THU_MUC_RA)
    args = ap.parse_args(argv)
    chuan_ca = {}
    for tep in TEP_NHAN:
        chuan_ca.update({r["id"]: r["nhan"] for r in doc_jsonl(tep)})
    # B0, B1, B2: ghép tệp bộ thử với tệp tập chính cùng hệ và cùng mô hình thành 109 câu; chỉ in, không đưa vào luật chọn của B3.
    bang_llm = {}
    for tep_thu in sorted(args.thu_muc.glob("b[012]_thu_*.jsonl")):
        if tep_thu.stem.endswith("_gia"):
            continue
        tep_chinh = tep_thu.with_name(tep_thu.name.replace("_thu_", "_chinh_", 1))
        if not tep_chinh.exists():
            print(f"{tep_thu.name}: bỏ qua, chưa có {tep_chinh.name}.")
            continue
        ban_ghi = doc_jsonl(tep_thu) + doc_jsonl(tep_chinh)
        du_doan = {r["id"]: r["nhan"] for r in ban_ghi}
        if len(du_doan) != len(ban_ghi) or len(du_doan) != SO_TUYEN_BO_PHAT_TRIEN:
            print(f"{tep_thu.name}: bỏ qua, có {len(du_doan)} id khác nhau trên {len(ban_ghi)} dòng (cần {SO_TUYEN_BO_PHAT_TRIEN}).")
            continue
        thieu = sorted(set(du_doan) - set(chuan_ca))
        if thieu:
            print(f"{tep_thu.name}: {len(thieu)} id không có nhãn chuẩn.", file=sys.stderr)
            return 1
        bang_llm[tep_thu.stem.replace("_thu_", "_", 1) + "_phat_trien"] = chi_so(du_doan, {i: chuan_ca[i] for i in du_doan})
    bang = {}
    for tep in sorted(args.thu_muc.glob("b3_*_phat_trien.jsonl")):
        ban_ghi = doc_jsonl(tep)
        du_doan = {r["id"]: r["nhan"] for r in ban_ghi}
        if len(du_doan) != len(ban_ghi) or len(du_doan) != SO_TUYEN_BO_PHAT_TRIEN:
            print(f"{tep.name}: bỏ qua, có {len(du_doan)} id khác nhau trên {len(ban_ghi)} dòng (cần {SO_TUYEN_BO_PHAT_TRIEN}).")
            continue
        thieu = sorted(set(du_doan) - set(chuan_ca))
        if thieu:
            print(f"{tep.name}: {len(thieu)} id không có nhãn chuẩn.", file=sys.stderr)
            return 1
        bang[tep.stem] = chi_so(du_doan, {i: chuan_ca[i] for i in du_doan})
    for ten, r in list(bang_llm.items()) + list(bang.items()):
        d = r["dem"]
        print(f"{ten:<48}{r['n']:>4} | DUNG {d.get('DUNG', 0):>3} SAI {d.get('SAI', 0):>3} LECH {d.get('LECH', 0):>3} "
              f"CHUA_DU {d.get('CHUA_DU', 0):>3} LOI {d.get('LOI', 0):>2} | RecallDung {r['recall_dung'][0]}/{r['recall_dung'][1]} "
              f"FAR {r['far'][0]}/{r['far'][1]} | RecallLech {r['recall_lech'][0]}/{r['recall_lech'][1]} F1Lech {r['f1_lech']:.3f} "
              f"MacroF1 {r['macro_f1']:.4f}")
    if bang:
        print(f"Chọn theo luật (Macro-F1 cao nhất, hòa thì FAR thấp hơn): {chon_tot_nhat(bang)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
