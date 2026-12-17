"""Bước 30: chạy B3 (SemViQA tc, ba nhãn) trên tập phát triển = thu.jsonl + phần phát triển của chinh.jsonl, CPU.

Chỉ ghi đầu ra hệ thống, không đọc nhãn chuẩn. Tập kiểm tra bị chặn bằng tap.loc_va_bao (không có cờ cho phép). Chạy tiếp được:
bỏ qua id đã có trong tệp đầu ra. Ghi ket_qua/doi_chung/b3_<mô hình>_<cách>_phat_trien.jsonl. Chạy trong .venv-b3:
    HF_HOME=E:/hf_cache .venv-b3/Scripts/python.exe -X utf8 scripts/chay_b3.py [--mo-hinh ...] [--cach ...]
"""
import argparse
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import tap  # noqa: E402
from kiemchung.doi_chung import b3  # noqa: E402

TEP_TUYEN_BO = (ROOT / "data/tuyen_bo/thu.jsonl", ROOT / "data/tuyen_bo/chinh.jsonl")
SO_TUYEN_BO_PHAT_TRIEN = 109
TEN_TAP = "phat_trien"


def doc_jsonl(tep):
    """Đọc tệp JSONL UTF-8, bỏ dòng trắng; thiếu tệp thì trả danh sách rỗng."""
    tep = Path(tep)
    if not tep.exists():
        return []
    return [json.loads(d) for d in tep.read_text(encoding="utf-8-sig").splitlines() if d.strip()]


def tap_phat_trien(tep_tuyen_bo=TEP_TUYEN_BO, mau_kiem_tra=None, file=None):
    """Tuyên bố của tập phát triển: gộp các tệp rồi lọc tập kiểm tra qua tap.loc_va_bao (bắt buộc)."""
    gop = [d for tep in tep_tuyen_bo for d in doc_jsonl(tep)]
    return tap.loc_va_bao(gop, False, mau_kiem_tra, file)


def tap_kiem_tra(tep_tuyen_bo, mau_kiem_tra=None):
    """Bước 36: tuyên bố của tập kiểm tra trong một tệp (chinh.jsonl hay cap_toi_thieu.jsonl), chỉ giữ ma_mau thuộc chia_tap.json."""
    mau = mau_kiem_tra if mau_kiem_tra is not None else tap.doc_mau_kiem_tra()
    return [d for d in doc_jsonl(tep_tuyen_bo) if d["ma_mau"] in mau]


def ten_tep_ra(thu_muc, ten_mo_hinh, cach, ten_tap=TEN_TAP):
    """Đường dẫn b3_<mô hình>_<cách>_<tập>.jsonl; mô hình bỏ tiền tố tổ chức."""
    return Path(thu_muc) / f"b3_{ten_mo_hinh.split('/')[-1]}_{cach}_{ten_tap}.jsonl"


def chay_tap(mo_hinh, ten_mo_hinh, ds, cach, tep_ra, k=5, in_ra=print):
    """Chạy các tuyên bố chưa có trong tep_ra, nối vào tệp từng dòng một; trả số bản ghi mới."""
    tep_ra.parent.mkdir(parents=True, exist_ok=True)
    da_co = {d["id"] for d in doc_jsonl(tep_ra)}
    moi = 0
    with open(tep_ra, "a", encoding="utf-8", newline="\n") as f:
        for d in ds:
            if d["id"] in da_co:
                continue
            kq = b3.chay_mot(mo_hinh, ten_mo_hinh, d["tuyen_bo"], d["ma_mau"], cach, k=k)
            kq["id"] = d["id"]
            f.write(json.dumps(kq, ensure_ascii=False, sort_keys=True) + "\n")
            f.flush()
            moi += 1
            if moi % 20 == 0:
                in_ra(f"  {ten_mo_hinh} {cach}: {moi} bản ghi mới")
    return moi


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mo-hinh", nargs="+", default=list(b3.MO_HINH), help="tên đầy đủ trên Hugging Face")
    ap.add_argument("--cach", nargs="+", default=list(b3.CACH_DUA), choices=b3.CACH_DUA)
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--thu-muc-ra", type=Path, default=ROOT / "ket_qua/doi_chung")
    ap.add_argument("--tap-kiem-tra", type=Path, metavar="TEP_TUYEN_BO",
                    help="Bước 36: chạy phần tập kiểm tra của tệp này thay cho tập phát triển (cần thêm cờ cho phép)")
    tap.them_co_cho_phep(ap)
    args = ap.parse_args(argv)
    if args.tap_kiem_tra:
        if not args.cho_phep_tap_kiem_tra:
            ap.error(f"--tap-kiem-tra cần {tap.CO_CHO_PHEP} (T3.5 quy tắc 4)")
        ds = tap_kiem_tra(args.tap_kiem_tra)
        ten_tap = f"kiem_tra_{args.tap_kiem_tra.stem}"
        print(f"Tập kiểm tra ({args.tap_kiem_tra.name}): {len(ds)} tuyên bố.")
        if not ds:
            print("Dừng: không có tuyên bố nào của tập kiểm tra.", file=sys.stderr)
            return 1
    else:
        ds = tap_phat_trien()
        ten_tap = TEN_TAP
        so_thu = sum(1 for d in doc_jsonl(TEP_TUYEN_BO[0]))
        print(f"Tập phát triển: {len(ds)} tuyên bố (thu.jsonl {so_thu}, chinh.jsonl phần phát triển {len(ds) - so_thu}).")
        if len(ds) != SO_TUYEN_BO_PHAT_TRIEN:
            print(f"Dừng: cần {SO_TUYEN_BO_PHAT_TRIEN} tuyên bố, có {len(ds)}.", file=sys.stderr)
            return 1
    for ten in args.mo_hinh:
        t0 = time.time()
        mo_hinh = b3.MoHinhB3(ten)
        print(f"{ten}: nạp xong sau {time.time() - t0:.0f} giây")
        for cach in args.cach:
            t1 = time.time()
            moi = chay_tap(mo_hinh, ten, ds, cach, ten_tep_ra(args.thu_muc_ra, ten, cach, ten_tap), args.k)
            print(f"{ten} {cach}: {moi} bản ghi mới, {time.time() - t1:.0f} giây", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
