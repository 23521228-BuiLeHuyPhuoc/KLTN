"""Bước 37, phân tích độ nhạy: chạy lại bộ quyết định của P, P-DK, P-NN trên tệp trích xuất của tập kiểm tra với một mặc định thay thế.

Hai mặc định thay thế là hai chỗ khảo sát Bước 10 nghiêng về nhưng không được áp (ket_qua/khao_sat_cach_hieu.md mục 8):
    nguon_thap   đồng hồ, thời lượng pin: che_do_nguon = nguon_thap (thay cho thuong)
    ky_thuat_so  điện thoại, zoom: loai_zoom = ky_thuat_so (thay cho quang_hoc)
Không gọi LLM, không đọc nhãn chuẩn, không sửa tệp cấu hình đã khóa: chỉ đổi bản cấu hình trong bộ nhớ (trich_xuat._CAU_HINH).
Bản "goc" chạy với cấu hình nguyên vẹn và phải ra giống từng byte tệp kết quả của Bước 36, để chắc cách chạy lại không làm lệch gì.

    .venv/Scripts/python.exe -X utf8 scripts/do_nhay_mac_dinh.py --ra ket_qua/kiem_tra/do_nhay_mac_dinh
"""
import argparse
import copy
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import p as pp, trich_xuat as tx  # noqa: E402

KT = ROOT / "ket_qua/kiem_tra"
M = "gpt-oss_120b_k5_am_tiet"
# (thư mục kết quả của Bước 36, tên tệp kết quả, tệp trích xuất, bỏ đối chiếu)
CAC_LUOT = [
    (KT / "p", f"P_chinh_{M}.jsonl", KT / f"trich_xuat/chinh_{M}.jsonl", False),
    (KT / "p", f"P_cap_toi_thieu_{M}.jsonl", KT / f"trich_xuat/cap_toi_thieu_{M}.jsonl", False),
    (KT / "p_dk", f"P-DK_chinh_{M}.jsonl", KT / f"trich_xuat/chinh_{M}.jsonl", True),
    (KT / "p_dk", f"P-DK_cap_toi_thieu_{M}.jsonl", KT / f"trich_xuat/cap_toi_thieu_{M}.jsonl", True),
    (KT / "p_nn", f"P-NN_chinh_{M}_p_nn.jsonl", KT / f"trich_xuat_p_nn/chinh_{M}_p_nn.jsonl", False),
    (KT / "p_nn", f"P-NN_cap_toi_thieu_{M}_p_nn.jsonl", KT / f"trich_xuat_p_nn/cap_toi_thieu_{M}_p_nn.jsonl", False),
]
BIEN_THE = {
    "nguon_thap": ("dong_ho", "thoi_luong_pin", "che_do_nguon", "thuong", "nguon_thap"),
    "ky_thuat_so": ("dien_thoai", "zoom", "loai_zoom", "quang_hoc", "ky_thuat_so"),
}


def doc_jsonl(p):
    with open(p, encoding="utf-8-sig") as f:
        return [json.loads(d) for d in f if d.strip()]


def dat_cau_hinh(bien_the):
    """Nạp lại cấu hình gốc vào bộ nhớ, rồi đổi đúng một khóa hieu_thong_thuong nếu có biến thể."""
    tx._CAU_HINH.clear()
    if bien_the == "goc":
        return
    nhom, tt, khoa, cu, moi = BIEN_THE[bien_the]
    ch = copy.deepcopy(tx.lay_cau_hinh(nhom))
    htt = ch["thuoc_tinh"][tt]["hieu_thong_thuong"]
    if htt.get(khoa) != cu:
        raise SystemExit(f"{nhom}.{tt}.hieu_thong_thuong.{khoa} là {htt.get(khoa)!r}, không phải {cu!r}")
    if moi not in ch["cach_dien_dat"][khoa]:
        raise SystemExit(f"{moi!r} không có trong cach_dien_dat.{khoa} của {nhom}")
    htt[khoa] = moi
    tx._CAU_HINH[nhom] = ch


def chay(bien_the):
    dat_cau_hinh(bien_the)
    ra = {}
    for thu_muc, ten, tep_tx, bo_dc in CAC_LUOT:
        kq = [pp.kiem_chung_ban_ghi(b, bo_dc) for b in doc_jsonl(tep_tx)]
        ra[ten] = (thu_muc, "".join(json.dumps(k, ensure_ascii=False, sort_keys=True) + "\n" for k in kq))
    return ra


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ra", type=Path, required=True)
    a = ap.parse_args(argv)

    for ten, (thu_muc, noi_dung) in chay("goc").items():
        if (thu_muc / ten).read_text(encoding="utf-8") != noi_dung:
            raise SystemExit(f"chạy lại với cấu hình gốc không ra giống {thu_muc / ten}")
    print("goc: 6 tệp giống từng byte kết quả Bước 36")

    for bt in BIEN_THE:
        for ten, (thu_muc, noi_dung) in chay(bt).items():
            dich = a.ra / bt / ten
            dich.parent.mkdir(parents=True, exist_ok=True)
            dich.write_text(noi_dung, encoding="utf-8", newline="\n")
            cu = {r["id"]: r["nhan"] for r in doc_jsonl(thu_muc / ten)}
            moi = {r["id"]: r["nhan"] for r in map(json.loads, noi_dung.splitlines())}
            doi = sorted(i for i in cu if cu[i] != moi[i])
            print(f"{bt} {ten}: {len(doi)} nhãn đổi", *(f"{i} {cu[i]}->{moi[i]}" for i in doi))
    tx._CAU_HINH.clear()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
