"""Bước 38: phân tích lỗi của P trên tập kiểm tra theo nguồn gốc (T6.9, bảng 12).

Ba việc, đều chỉ đọc tệp đã có (không gọi LLM, không sửa nhãn chuẩn hay cấu hình):
1. Lập danh sách lỗi của P trên tuyên bố thường (nhãn P khác nhãn chuẩn) và chọn lại mẫu 60 lỗi (seed 20261217) để đối chiếu với
   ket_qua/kiem_tra/phan_tich_loi/mau_60_loi.json.
2. Gom mọi lỗi theo dấu vết của P (dòng D, nguyên nhân D1a, mục bị neo nguồn bỏ), kiểm truy hồi (đoạn của nhãn chuẩn có trong top-k
   không), đếm ghi chú nham_vai của nhãn chuẩn và số tuyên bố mà trích xuất lấy số phút sạc làm giá trị. Ghi tong_hop_loi.csv.
3. Đọc phân loại tay của mẫu (phan_loai_60.csv: nguồn gốc, phía, loại lỗi, nguyên nhân lỗi điều kiện, nhóm) và ghi bảng đếm
   ket_qua/kiem_tra/bang/phan_tich_loi.csv cho bảng 12.

Chạy: python scripts/phan_tich_loi.py (mặc định đúng các tệp của tập kiểm tra, cấu hình k5_am_tiet)."""
import argparse
import collections
import csv
import json
from pathlib import Path
import random
import sys

GOC = Path(__file__).resolve().parent.parent
KT = GOC / "ket_qua" / "kiem_tra"
M = "gpt-oss_120b_k5_am_tiet"
SEED, SO_MAU = 20261217, 60

NGUON_GOC = ("tach_tuyen_bo", "truy_hoi", "trich_xuat", "quyet_dinh", "nhan_chuan")
LOAI_LOI = ("sai_san_pham", "sai_phien_ban", "sai_dieu_kien", "thieu_bang_chung")
NGUYEN_NHAN_DK = ("cau_hinh_chua_bao_phu", "truy_hoi_thieu_chu_thich", "trich_xuat_bo_sot_sai", "quyet_dinh_sai")
COT_TAY = ("stt", "id", "nguon_goc", "phia", "loai_loi", "nguyen_nhan_dk", "nhom", "nguon_phu", "nghi_nhan_chuan", "mo_ta")


def doc_jsonl(duong):
    with open(duong, encoding="utf-8") as f:
        return [json.loads(d) for d in f if d.strip()]


def theo_id(ds):
    return {r["id"]: r for r in ds}


def danh_sach_loi(p, chuan):
    """Mã tuyên bố (đã sắp) mà nhãn P khác nhãn chuẩn; chỉ xét tuyên bố có ở cả hai."""
    return sorted(i for i in p if i in chuan and p[i]["nhan"] != chuan[i]["nhan"])


def chon_mau(loi, so=SO_MAU, seed=SEED):
    """Mẫu ngẫu nhiên đơn giản, đã sắp; ít lỗi hơn so thì lấy hết (kế hoạch Bước 38: tối đa 60)."""
    if len(loi) <= so:
        return sorted(loi)
    return sorted(random.Random(seed).sample(sorted(loi), so))


def nhom_tu_dong(rp, rx=None):
    """Nhóm lỗi đọc từ bản ghi của P (vet, ghi_chu) và bản ghi trích xuất (bi_loai của tuyên bố).

    D1a tách bốn nhóm: trich_xuat_that_bai:<lý do neo nguồn>, dieu_kien_la_tai_lieu (cụm lạ ở mục tài liệu), cum_tuyen_bo_chua_hieu,
    khong_co_mac_dinh. Các dòng khác lấy tên dòng (D1b, D4, D3, ...)."""
    dong = rp.get("dong_d")
    if dong != "D1a":
        return dong or "khong_ro"
    nn = (rp.get("vet") or {}).get("nguyen_nhan") or {}
    if nn.get("loai") == "trich_xuat_that_bai":
        ly_do = ""
        for b in (rx or {}).get("bi_loai") or []:
            if b.get("phia") == "tuyen_bo" and b.get("truong") == "gia_tri":
                ly_do = b.get("ly_do") or ""
                break
        return "trich_xuat_that_bai" + (":" + ly_do if ly_do else "")
    if nn.get("loai") == "mac_dinh":
        return "khong_co_mac_dinh"
    if nn.get("dieu_kien_la"):
        return "dieu_kien_la_tai_lieu"
    return "cum_tuyen_bo_chua_hieu"


def truy_hoi_thieu_het(rc, rx):
    """True khi nhãn chuẩn có đoạn bằng chứng mà không đoạn nào nằm trong top-k của truy hồi; None khi không xét được."""
    can = set(rc.get("bang_chung") or [])
    if not can or rx is None:
        return None
    return not (can & set(rx.get("doan") or []))


def nham_vai_trich_xuat(rx, don_vi_tt):
    """Trích xuất lấy số phút sạc làm giá trị: thuộc tính đo bằng giờ (sạc nhanh của tai nghe: giờ nghe sau N phút) mà giá trị
    tuyên bố trích ra có đơn vị phút."""
    t = (rx or {}).get("tuyen_bo") or {}
    return don_vi_tt == "gio" and t.get("don_vi") == "phut"


def doc_phan_loai_tay(duong, mau):
    """Đọc phan_loai_60.csv, kiểm cột và giá trị, kiểm đủ đúng mẫu. Trả danh sách dict theo thứ tự tệp."""
    with open(duong, encoding="utf-8", newline="") as f:
        ds = list(csv.DictReader(f))
    if not ds or tuple(ds[0].keys()) != COT_TAY:
        raise ValueError(f"cột của {duong} phải là {COT_TAY}")
    loi = []
    for d in ds:
        if d["nguon_goc"] not in NGUON_GOC:
            loi.append(f"{d['id']}: nguon_goc {d['nguon_goc']!r}")
        if d["nguon_phu"] and d["nguon_phu"] not in NGUON_GOC:
            loi.append(f"{d['id']}: nguon_phu {d['nguon_phu']!r}")
        if d["loai_loi"] not in LOAI_LOI:
            loi.append(f"{d['id']}: loai_loi {d['loai_loi']!r}")
        if d["loai_loi"] == "sai_dieu_kien" and d["nguyen_nhan_dk"] not in NGUYEN_NHAN_DK:
            loi.append(f"{d['id']}: lỗi điều kiện cần nguyen_nhan_dk")
        if d["loai_loi"] != "sai_dieu_kien" and d["nguyen_nhan_dk"]:
            loi.append(f"{d['id']}: nguyen_nhan_dk chỉ ghi cho lỗi điều kiện")
    if sorted(d["id"] for d in ds) != sorted(mau):
        loi.append("tập mã khác mẫu")
    if loi:
        raise ValueError("; ".join(loi))
    return ds


def bang_dem(phan_loai):
    """Dòng bảng 12: (chieu, gia_tri, so, ti_le) theo nguồn gốc, nguyên nhân lỗi điều kiện, loại lỗi, nhóm, phía."""
    n = len(phan_loai)
    dong = []
    for chieu, thu_tu in (("nguon_goc", NGUON_GOC), ("loai_loi", LOAI_LOI), ("nguyen_nhan_dk", NGUYEN_NHAN_DK), ("nhom", None),
                          ("phia", None), ("nguon_goc_va_nguyen_nhan", None)):
        if chieu == "nguon_goc_va_nguyen_nhan":
            dem = collections.Counter(f"{d['nguon_goc']}/{d['nguyen_nhan_dk'] or d['loai_loi']}" for d in phan_loai)
        else:
            dem = collections.Counter(d[chieu] for d in phan_loai if d[chieu])
        khoa = list(thu_tu) if thu_tu else [k for k, _ in dem.most_common()]
        for k in khoa:
            dong.append({"chieu": chieu, "gia_tri": k, "so": dem.get(k, 0), "ti_le": round(dem.get(k, 0) / n, 4) if n else 0.0})
    dong.append({"chieu": "nghi_nhan_chuan", "gia_tri": "co", "so": sum(d["nghi_nhan_chuan"] == "co" for d in phan_loai),
                 "ti_le": round(sum(d["nghi_nhan_chuan"] == "co" for d in phan_loai) / n, 4) if n else 0.0})
    return dong


def ghi_csv(duong, dong, cot):
    duong.parent.mkdir(parents=True, exist_ok=True)
    with open(duong, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, lineterminator="\n")
        w.writeheader()
        w.writerows(dong)


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--nhan", type=Path, default=GOC / "data/nhan/chinh_kiem_tra.jsonl")
    ap.add_argument("--nhan-cap", type=Path, default=GOC / "data/nhan/cap_toi_thieu_nhan.jsonl")
    ap.add_argument("--tuyen-bo", type=Path, default=GOC / "data/tuyen_bo/chinh.jsonl")
    ap.add_argument("--p", type=Path, default=KT / f"p/P_chinh_{M}.jsonl")
    ap.add_argument("--p-cap", type=Path, default=KT / f"p/P_cap_toi_thieu_{M}.jsonl")
    ap.add_argument("--trich-xuat", type=Path, default=KT / f"trich_xuat/chinh_{M}.jsonl")
    ap.add_argument("--mau", type=Path, default=KT / "phan_tich_loi/mau_60_loi.json")
    ap.add_argument("--phan-loai", type=Path, default=KT / "phan_tich_loi/phan_loai_60.csv")
    ap.add_argument("--ra-tong-hop", type=Path, default=KT / "phan_tich_loi/tong_hop_loi.csv")
    ap.add_argument("--ra-bang", type=Path, default=KT / "bang/phan_tich_loi.csv")
    a = ap.parse_args(argv)

    chuan, p, x = theo_id(doc_jsonl(a.nhan)), theo_id(doc_jsonl(a.p)), theo_id(doc_jsonl(a.trich_xuat))
    tb = theo_id(doc_jsonl(a.tuyen_bo))
    loi = danh_sach_loi(p, chuan)
    mau = chon_mau(loi)
    with open(a.mau, encoding="utf-8") as f:
        mau_cu = json.load(f)
    khop_mau = mau_cu["ma_tuyen_bo"] == mau and mau_cu["tong_loi"] == len(loi)
    print(f"lỗi của P trên {len(chuan)} tuyên bố thường: {len(loi)}; mẫu {len(mau)} (seed {SEED}) "
          f"{'khớp' if khop_mau else 'KHÔNG khớp'} {a.mau.name}")
    if not khop_mau:
        sys.exit("mẫu chọn lại khác tệp đã lưu")

    sys.path.insert(0, str(GOC / "src"))
    from kiemchung import trich_xuat as tx   # chỉ đọc đơn vị của thuộc tính
    don_vi = {}
    for nhom in ("dien_thoai", "dong_ho", "tai_nghe"):
        for tt, v in tx.lay_cau_hinh(nhom)["thuoc_tinh"].items():
            don_vi[(nhom, tt)] = v.get("don_vi")
    nhom_mau = {r["ma_mau"]: r["ma_mau"].split("-")[0] for r in tb.values()}
    TEN_NHOM = {"dt": "dien_thoai", "dh": "dong_ho", "tn": "tai_nghe"}

    dong = []
    for i in loi:
        rc, rp, rx = chuan[i], p[i], x.get(i)
        ma_mau = tb[i]["ma_mau"]
        dv = don_vi.get((TEN_NHOM.get(nhom_mau.get(ma_mau)), tb[i]["thuoc_tinh"]))
        th = truy_hoi_thieu_het(rc, rx)
        dong.append({"id": i, "ma_mau": ma_mau, "thuoc_tinh": tb[i]["thuoc_tinh"], "nhan_chuan": rc["nhan"], "dong_chuan": rc["dong_d"],
                     "nhan_p": rp["nhan"], "dong_p": rp["dong_d"], "nhom_tu_dong": nhom_tu_dong(rp, rx),
                     "truy_hoi_thieu_het": "" if th is None else int(th), "nham_vai_trich_xuat": int(nham_vai_trich_xuat(rx, dv)),
                     "trong_mau": int(i in mau)})
    ghi_csv(a.ra_tong_hop, dong, list(dong[0]))

    print("\nchuyển nhãn (chuẩn -> P), toàn bộ / mẫu:")
    ca = collections.Counter((d["nhan_chuan"], d["nhan_p"]) for d in dong)
    cm = collections.Counter((d["nhan_chuan"], d["nhan_p"]) for d in dong if d["trong_mau"])
    for k, v in ca.most_common():
        print(f"  {k[0]} -> {k[1]}: {v} / {cm.get(k, 0)}")
    print("\nnhóm theo dấu vết của P, toàn bộ / mẫu:")
    ca = collections.Counter(d["nhom_tu_dong"] for d in dong)
    cm = collections.Counter(d["nhom_tu_dong"] for d in dong if d["trong_mau"])
    for k, v in ca.most_common():
        print(f"  {k}: {v} / {cm.get(k, 0)}")
    th = [d for d in dong if d["truy_hoi_thieu_het"] == 1]
    print(f"\ntruy hồi không lấy được đoạn nào của nhãn chuẩn: {len(th)}/{len(dong)} lỗi "
          f"({', '.join(d['id'] for d in th) or 'không có'})")
    nv = [d["id"] for d in dong if d["nham_vai_trich_xuat"]]
    print(f"trích xuất lấy số phút sạc làm giá trị (trong các lỗi): {len(nv)} ({', '.join(nv) or 'không có'})")
    nham_vai_chuan = [r["id"] for r in chuan.values() if "nham_vai=" in (r.get("ghi_chu") or "")]
    print(f"nhãn chuẩn ghi nham_vai (tuyên bố thường): {len(nham_vai_chuan)}")

    if a.p_cap.exists() and a.nhan_cap.exists():
        pc = theo_id(doc_jsonl(a.p_cap))
        cc = {i: r for i, r in theo_id(doc_jsonl(a.nhan_cap)).items() if i in pc}
        loi_cap = danh_sach_loi(pc, cc)
        nv_cap = [i for i in cc if "nham_vai=" in (cc[i].get("ghi_chu") or "")]
        print(f"\ncặp tối thiểu: {len(loi_cap)}/{len(cc)} lỗi; nham_vai trong nhãn chuẩn: {len(nv_cap)}")
        for k, v in collections.Counter((cc[i]["nhan"], pc[i]["nhan"], nhom_tu_dong(pc[i])) for i in loi_cap).most_common():
            print(f"  {k[0]} -> {k[1]} ({k[2]}): {v}")

    if a.phan_loai.exists():
        pl = doc_phan_loai_tay(a.phan_loai, mau)
        bang = bang_dem(pl)
        ghi_csv(a.ra_bang, bang, ["chieu", "gia_tri", "so", "ti_le"])
        print(f"\nphân loại tay {len(pl)} lỗi -> {a.ra_bang.relative_to(GOC).as_posix()}")
        for d in bang:
            if d["so"]:
                print(f"  {d['chieu']}={d['gia_tri']}: {d['so']} ({d['ti_le'] * 100:.1f}%)")


if __name__ == "__main__":
    main()
