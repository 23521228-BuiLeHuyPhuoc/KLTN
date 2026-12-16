"""Bước 33: sinh ket_qua/khoa_cau_hinh.md và khoa_cau_hinh.json (khóa cấu hình, niêm phong nhãn).

Chỉ đọc: không gọi mạng, không gọi LLM. Mã băm của tệp mã, cấu hình và dữ liệu tính trên nội dung đã commit
(git cat-file blob HEAD:<đường dẫn>), kèm mã blob git, vì core.autocrlf làm byte trên đĩa đổi theo lần checkout.
Tệp có thay đổi chưa commit (hoặc chưa theo dõi) thì dừng với lỗi. Mục niêm phong (nhãn tập kiểm tra) chỉ băm byte,
không phân tích nội dung.

Chạy đầy đủ (phiên chính):  .venv/Scripts/python.exe scripts/khoa_cau_hinh.py
Chạy thử không chạm tệp nhãn: .venv/Scripts/python.exe scripts/khoa_cau_hinh.py --bo-niem-phong --ra <thư mục tạm>
Cần PYTHONUTF8=1 và PYTHONPATH=src.
"""
import argparse
from datetime import datetime
import hashlib
import inspect
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

MO_HINH_LLM = "gpt-oss:120b"
TEP_LLM_CALLS = "ket_qua/llm_calls.jsonl"
# Chỉ các trường này của bản ghi llm_calls được đọc ra; request, text và mọi thứ giống khóa/tiêu đề không bao giờ đi qua.
TRUONG_LLM = ("provider", "actual_model", "parameters", "mode", "timeout_s", "max_retries", "timestamp")

# Tệp mã dựng câu lệnh của từng hệ (và tệp khác mà câu lệnh lấy chữ từ đó).
TEP_CAU_LENH = {
    "P": ["src/kiemchung/trich_xuat.py", "data/cau_hinh/chung.yaml", "data/cau_hinh/dien_thoai.yaml",
          "data/cau_hinh/tai_nghe.yaml", "data/cau_hinh/dong_ho.yaml"],
    "B0": ["src/kiemchung/doi_chung/b0.py"],
    "B1": ["src/kiemchung/doi_chung/b1.py", "src/kiemchung/doi_chung/chung.py", "src/kiemchung/doi_chung/huong_dan.py",
           "data/huong_dan_gan_nhan.md"],
    "B2": ["src/kiemchung/doi_chung/b2.py", "src/kiemchung/doi_chung/chung.py", "src/kiemchung/doi_chung/huong_dan.py",
           "data/huong_dan_gan_nhan.md"],
    "tach_tu_dong": ["src/kiemchung/tach_tuyen_bo.py", "src/kiemchung/trich_xuat.py", "data/cau_hinh/chung.yaml",
                     "data/cau_hinh/dien_thoai.yaml", "data/cau_hinh/tai_nghe.yaml", "data/cau_hinh/dong_ho.yaml"],
}
TEP_CAU_HINH = ["data/cau_hinh/chung.yaml", "data/cau_hinh/dien_thoai.yaml", "data/cau_hinh/dong_ho.yaml",
                "data/cau_hinh/tai_nghe.yaml", "data/huong_dan_gan_nhan.md", "data/chia_tap.json",
                "data/mau_san_pham.csv"]
TEP_NIEM_PHONG = ["data/tuyen_bo/thu.jsonl", "data/tuyen_bo/chinh.jsonl", "data/cap_toi_thieu.jsonl",
                  "data/nhan/thu_luot2.jsonl", "data/nhan/chinh.jsonl", "data/nhan/chinh_kiem_tra.jsonl",
                  "data/nhan/cap_toi_thieu_nhan.jsonl"]

# Đầu vào giả cố định để tính dấu vân tay câu lệnh (không dùng dữ liệu thật, không đọc tệp nhãn).
GIA_NHOM = "dien_thoai"
GIA_TUYEN_BO = "Pin 5000 mAh, sạc nhanh 45W."
GIA_DOAN = [("mau-gia#001", "Dung lượng pin: 5000 mAh"), ("mau-gia#002", "Sạc nhanh: 45W")]
GIA_MUC = {"ma_doan": None, "thuoc_tinh": "dung_luong_pin", "gia_tri": 5000, "don_vi": "mAh", "dieu_kien": {},
           "kieu_gia_tri": "khong_neu", "cum_kieu": "", "goi_muc_cao": False, "dieu_kien_khac": [], "ngu_canh": [],
           "xung_dot": [], "san_pham_ma": None, "trich": "Pin 5000 mAh", "nhan_dong": None, "dieu_kien_phu": []}
GIA_BAN_GHI_B1 = {"ma_mau": "mau-gia", "chu_tuyen_bo": GIA_TUYEN_BO, "hang": "Hãng giả", "tuyen_bo": GIA_MUC,
                  "bang_chung": [{**GIA_MUC, "ma_doan": "mau-gia#001"}]}
GIA_BAI = {"ma_qc": "qc-gia", "ma_mau": "mau-gia", "noi_dung": "Máy có pin 5000 mAh. Sạc nhanh 45W."}
GIA_HUONG_DAN = "(hướng dẫn giả)"
GIA_VI_DU = "(ví dụ giả)"

KS_LUOI = (1, 3, 5, 8)
CACH_TACH_LUOI = ("am_tiet", "tu")


class LoiChuaCommit(RuntimeError):
    """Tệp có thay đổi chưa commit hoặc chưa theo dõi, không thể băm nội dung đã commit."""


def sha256_bytes(du_lieu):
    return hashlib.sha256(du_lieu).hexdigest()


def sha256_chu(chu):
    return sha256_bytes(chu.encode("utf-8"))


def _git(args, goc, nhi_phan=False):
    kq = subprocess.run(["git", *args], cwd=goc, capture_output=True)
    if kq.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} lỗi: {kq.stderr.decode('utf-8', 'replace').strip()}")
    return kq.stdout if nhi_phan else kq.stdout.decode("utf-8").strip()


def commit_head(goc=ROOT):
    return _git(["rev-parse", "HEAD"], goc)


def kiem_da_commit(cac_tep, goc=ROOT):
    """Báo LoiChuaCommit nếu tệp nào trong danh sách có thay đổi chưa commit hoặc chưa theo dõi."""
    ra = _git(["status", "--porcelain", "--untracked-files=all", "--", *cac_tep], goc)
    if ra:
        raise LoiChuaCommit("tệp chưa commit hoặc có thay đổi chưa commit:\n" + ra)


def ma_bam_da_commit(duong, goc=ROOT):
    """{sha256 của nội dung đã commit ở HEAD, blob git} của một tệp."""
    return {"sha256": sha256_bytes(_git(["cat-file", "blob", f"HEAD:{duong}"], goc, nhi_phan=True)),
            "blob_git": _git(["rev-parse", f"HEAD:{duong}"], goc)}


def bam_cac_tep(cac_tep, goc=ROOT):
    """{đường dẫn: {sha256, blob_git}} sau khi kiểm mọi tệp đã commit sạch."""
    cac_tep = list(dict.fromkeys(cac_tep))
    kiem_da_commit(cac_tep, goc)
    return {t: ma_bam_da_commit(t, goc) for t in cac_tep}


def doc_llm_gan_nhat(tep, mo_hinh=MO_HINH_LLM):
    """Bản ghi gần nhất có model == mo_hinh, chỉ giữ TRUONG_LLM (không bao giờ có request hay nội dung gọi)."""
    gan_nhat = None
    with open(tep, encoding="utf-8") as f:
        for dong in f:
            if not dong.strip():
                continue
            d = json.loads(dong)
            if d.get("model") == mo_hinh and (gan_nhat is None or str(d.get("timestamp", "")) >= str(gan_nhat.get("timestamp", ""))):
                gan_nhat = d
    if gan_nhat is None:
        raise ValueError(f"{tep}: không có bản ghi của mô hình {mo_hinh}")
    return {k: gan_nhat[k] for k in TRUONG_LLM if k in gan_nhat}


def dau_van_tay_cau_lenh():
    """{hệ: SHA-256 của câu lệnh dựng bằng ghep_cau_lenh của hệ đó với đầu vào giả cố định}."""
    from kiemchung import trich_xuat, tach_tuyen_bo
    from kiemchung.doi_chung import b0, b1, b2
    cau_hinh = trich_xuat.lay_cau_hinh(GIA_NHOM)
    cau = {
        "P": trich_xuat.ghep_cau_lenh(GIA_NHOM, cau_hinh, GIA_TUYEN_BO, GIA_DOAN),
        "B0": b0.ghep_cau_lenh(GIA_TUYEN_BO, GIA_DOAN),
        "B1": b1.ghep_cau_lenh(GIA_BAN_GHI_B1, GIA_HUONG_DAN),
        "B2": b2.ghep_cau_lenh(GIA_TUYEN_BO, GIA_DOAN, GIA_HUONG_DAN, GIA_VI_DU),
        "tach_tu_dong": tach_tuyen_bo.ghep_cau_lenh(GIA_BAI, GIA_NHOM, cau_hinh),
    }
    return {he: sha256_chu(c) for he, c in cau.items()}


def doc_jsonl(duong):
    with open(duong, encoding="utf-8-sig") as f:
        return [json.loads(d) for d in f if d.strip()]


def tinh_recall_luoi(tuyen_bo, bang_chung, ks=KS_LUOI, cach_tach=CACH_TACH_LUOI, thu_muc_nguon=None):
    """{cách tách: {k: (trúng, mẫu số)}} theo T6.4. tuyen_bo: dòng có id, ma_mau, tuyen_bo; bang_chung: {id: [mã đoạn]}."""
    from kiemchung import truy_hoi as th
    kw = {} if thu_muc_nguon is None else {"thu_muc_nguon": thu_muc_nguon}
    ra = {}
    for cach in cach_tach:
        xep = {tb["id"]: [ma for ma, _ in th.truy_hoi(tb["ma_mau"], tb["tuyen_bo"], None, cach, **kw)] for tb in tuyen_bo}
        ra[cach] = th.tinh_recall(xep, bang_chung, ks=ks)
    return ra


def tap_phat_trien_recall(goc=ROOT):
    """(bộ thử, 43 tuyên bố phát triển của chinh, bằng chứng chuẩn của cả hai) theo data/chia_tap.json."""
    chia = json.loads((goc / "data/chia_tap.json").read_text(encoding="utf-8-sig"))
    mau_pt = set(chia["phat_trien"]["mau"])
    thu = doc_jsonl(goc / "data/tuyen_bo/thu.jsonl")
    chinh = [d for d in doc_jsonl(goc / "data/tuyen_bo/chinh.jsonl") if d["ma_mau"] in mau_pt]
    bc = {}
    for tep in ("data/nhan/thu_luot2.jsonl", "data/nhan/chinh.jsonl"):
        for nh in doc_jsonl(goc / tep):
            bc[nh["id"]] = nh["bang_chung"]
    for tb in thu + chinh:
        if tb["id"] not in bc:
            raise ValueError(f"tuyên bố {tb['id']} chưa có bằng chứng chuẩn")
    return thu, chinh, bc


def recall_phat_trien(goc=ROOT):
    thu, chinh, bc = tap_phat_trien_recall(goc)
    ra = {}
    for ten, ds in (("bo_thu", thu), ("chinh_phat_trien", chinh), ("gop_phat_trien", thu + chinh)):
        r = tinh_recall_luoi(ds, {tb["id"]: bc[tb["id"]] for tb in ds})
        ra[ten] = {cach: {str(k): list(v) for k, v in kq.items()} for cach, kq in r.items()}
    return ra


def doc_hang_so():
    from kiemchung import chuan_hoa, trich_xuat
    from kiemchung.doi_chung import b0, b2, b3, chung
    from kiemchung import tach_tuyen_bo
    mac_dinh = lambda f, ten: inspect.signature(f).parameters[ten].default
    return {
        "nhiet_do": b0.NHIET_DO,
        "max_token_ra_mac_dinh": chung.MAX_TOKEN_RA,
        "max_token_ra_p": trich_xuat.MAX_TOKEN_RA,
        "max_token_ra_tach": mac_dinh(tach_tuyen_bo.tach_bai, "max_token_ra"),
        "tham_so_goi_ollama": b0.tham_so_goi("ollama", b0.NHIET_DO, chung.MAX_TOKEN_RA),
        "truy_hoi": {"phuong_phap": "BM25Okapi (rank-bm25, tham số mặc định)",
                     "k_p": mac_dinh(trich_xuat.trich_xuat, "k"), "cach_tach_p": mac_dinh(trich_xuat.trich_xuat, "cach_tach"),
                     "k_b0": mac_dinh(b0.kiem_chung_b0, "k"), "cach_tach_b0": mac_dinh(b0.kiem_chung_b0, "cach_tach"),
                     "k_b2": mac_dinh(b2.chay_mot, "k"), "cach_tach_b2": mac_dinh(b2.chay_mot, "cach_tach")},
        "nguong_sai_so": chuan_hoa.NGUONG_BANG_MAC_DINH,
        "b3": {"mo_hinh": b3.MO_HINH[2], "cach_dua": b3.CACH_DUA[0], "k": 5, "do_dai_toi_da": b3.DO_DAI_TOI_DA},
    }


def tao_khoa(bo_niem_phong=False, goc=ROOT):
    khoa = {
        "thoi_diem_sinh": datetime.now().astimezone().isoformat(timespec="seconds"),
        "commit_head": commit_head(goc),
        "ghi_chu_tag": "tag `khoa-cau-hinh` gắn vào commit chứa tệp này",
        "llm": {"he_dung": ["P", "B0", "B1", "B2", "tach_tu_dong"], "mo_hinh": MO_HINH_LLM,
                "nha_cung_cap_that": "Ollama Cloud", "nguoi_chot": "người thực hiện, 15/12",
                "ban_ghi_gan_nhat": doc_llm_gan_nhat(goc / TEP_LLM_CALLS)},
        "hang_so": doc_hang_so(),
    }
    khoa["cau_lenh"] = {
        "ma_bam_tep": {he: bam_cac_tep(t, goc) for he, t in TEP_CAU_LENH.items()},
        "dau_van_tay": dau_van_tay_cau_lenh(),
        "dau_vao_gia": {"nhom": GIA_NHOM, "tuyen_bo": GIA_TUYEN_BO, "doan": GIA_DOAN, "huong_dan_b1_b2": GIA_HUONG_DAN},
    }
    khoa["recall_phat_trien"] = recall_phat_trien(goc)
    khoa["phien_ban_cau_hinh"] = bam_cac_tep(TEP_CAU_HINH, goc)
    if bo_niem_phong:
        khoa["niem_phong"] = None
    else:
        khoa["niem_phong"] = bam_cac_tep(TEP_NIEM_PHONG, goc)
    return khoa


def _ty_le(trung, mau_so):
    return f"{100 * trung / mau_so:.1f}% ({trung}/{mau_so})".replace(".", ",") if mau_so else f"{trung}/{mau_so}"


def _bang_ma_bam(du_lieu):
    dong = ["| Tệp | SHA-256 (nội dung đã commit) | Blob git |", "|---|---|---|"]
    dong += [f"| `{t}` | `{v['sha256']}` | `{v['blob_git']}` |" for t, v in du_lieu.items()]
    return dong


def sang_markdown(khoa):
    hs, llm, tc = khoa["hang_so"], khoa["llm"], khoa["cau_lenh"]
    d = ["# Khóa cấu hình (Bước 33)", "",
         f"- Thời điểm sinh: {khoa['thoi_diem_sinh']}",
         f"- Commit HEAD lúc sinh: `{khoa['commit_head']}`",
         f"- Ghi chú: {khoa['ghi_chu_tag']}.", "",
         "## 1. Mô hình ngôn ngữ", "",
         f"P (trích xuất), B0, B1, B2 và tách tuyên bố tự động đều dùng `{llm['mo_hinh']}` qua {llm['nha_cung_cap_that']} "
         f"(người thực hiện chốt 15/12).", ""]
    bg = llm["ban_ghi_gan_nhat"]
    d += [f"- Nhà cung cấp trong nhật ký: `{bg.get('provider')}`; mô hình thực: `{bg.get('actual_model')}`",
          f"- Tham số của lần gọi gần nhất ({bg.get('timestamp')}): `{json.dumps(bg.get('parameters'), ensure_ascii=False, sort_keys=True)}`",
          f"- Chế độ: `{bg.get('mode')}`, timeout {bg.get('timeout_s')} giây, thử lại tối đa {bg.get('max_retries')}",
          f"- Nhiệt độ: {hs['nhiet_do']}; trần token ra mặc định (B1, B2, B0): {hs['max_token_ra_mac_dinh']}; "
          f"P: {hs['max_token_ra_p']}; tách tự động: {hs['max_token_ra_tach']} (đầu ra bị cắt thì gọi lại một lần với trần gấp đôi)",
          f"- Tham số gọi qua Ollama: `{json.dumps(hs['tham_so_goi_ollama'], sort_keys=True)}`", "",
          "## 2. Câu lệnh", "",
          "Dấu vân tay là SHA-256 của câu lệnh dựng bằng `ghep_cau_lenh` của hệ với đầu vào giả cố định trong "
          "`scripts/khoa_cau_hinh.py` (cùng mã, cùng cấu hình thì cùng mã băm).", "",
          "| Hệ | Dấu vân tay câu lệnh |", "|---|---|"]
    d += [f"| {he} | `{m}` |" for he, m in tc["dau_van_tay"].items()]
    for he, tep in tc["ma_bam_tep"].items():
        d += ["", f"### Tệp dựng câu lệnh của {he}", ""] + _bang_ma_bam(tep)
    tr = hs["truy_hoi"]
    d += ["", "## 3. Truy hồi", "",
          f"- {tr['phuong_phap']}.",
          f"- Đang dùng trong mã: P k={tr['k_p']}, cách tách `{tr['cach_tach_p']}`; B0 k={tr['k_b0']}, `{tr['cach_tach_b0']}`; "
          f"B2 k={tr['k_b2']}, `{tr['cach_tach_b2']}`.",
          "- Kế hoạch: cách tách (âm tiết hay từ) và k được chọn trên tập phát triển ở Bước 33.", "",
          "Recall@k trên tập phát triển (bằng chứng chuẩn: `thu_luot2.jsonl` cho bộ thử, `chinh.jsonl` cho phần phát triển của chính):", ""]
    ten_tap = {"bo_thu": "Bộ thử", "chinh_phat_trien": "Phần phát triển của chinh", "gop_phat_trien": "Gộp tập phát triển"}
    ks = [str(k) for k in KS_LUOI]
    d += ["| Tập | Cách tách | " + " | ".join(f"k={k}" for k in ks) + " |", "|---|---|" + "---|" * len(ks)]
    for tap, theo_cach in khoa["recall_phat_trien"].items():
        for cach, theo_k in theo_cach.items():
            d.append(f"| {ten_tap[tap]} | {'âm tiết' if cach == 'am_tiet' else 'từ (pyvi)'} | "
                     + " | ".join(_ty_le(*theo_k[k]) for k in ks) + " |")
    d += ["", "Lý do chọn (chốt 17/12/2026): giữ k = 5, tách âm tiết. Ở k = 5, âm tiết đạt 106/107, tách từ đạt 107/107: "
          "chênh một tuyên bố (0,9 điểm %), hai cách bằng nhau ở k = 3 và k = 8. Đổi sang tách từ phải chạy lại trích xuất "
          "của P và B0, B2 trên tập phát triển (gọi LLM) và đo lại mọi số, trong khi lợi ích nằm trong một tuyên bố. Tách âm "
          "tiết không cần bộ tách từ pyvi. k = 3 thấp hơn (104/107); k = 8 làm câu lệnh dài hơn mà chỉ thêm một tuyên bố.", ""]
    d += ["## 4. Ngưỡng và đối chứng B3", "",
          f"- Ngưỡng sai số khi so giá trị số: {hs['nguong_sai_so'] * 100:g}% (`chuan_hoa.NGUONG_BANG_MAC_DINH`).",
          f"- B3: `{hs['b3']['mo_hinh']}`, cách đưa `{hs['b3']['cach_dua']}` (ghép {hs['b3']['k']} đoạn), "
          f"độ dài tối đa {hs['b3']['do_dai_toi_da']} token.", "",
          "## 5. Phiên bản cấu hình", ""] + _bang_ma_bam(khoa["phien_ban_cau_hinh"]) + ["", "## 6. Niêm phong dữ liệu và nhãn", ""]
    if khoa["niem_phong"] is None:
        d.append("Bản chạy thử bằng `--bo-niem-phong`: mục này chưa tính.")
    else:
        d += ["Mã băm tính trên nội dung đã commit; chỉ băm byte, không phân tích nội dung.", ""] + _bang_ma_bam(khoa["niem_phong"])
    return "\n".join(d) + "\n"


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Sinh ket_qua/khoa_cau_hinh.md và .json (Bước 33).")
    ap.add_argument("--bo-niem-phong", action="store_true", help="bỏ mục niêm phong (không chạm tệp nhãn tập kiểm tra)")
    ap.add_argument("--ra", type=Path, default=ROOT / "ket_qua", help="thư mục ghi (mặc định ket_qua/)")
    args = ap.parse_args(argv)
    try:
        khoa = tao_khoa(args.bo_niem_phong)
    except LoiChuaCommit as e:
        print(f"Dừng: {e}", file=sys.stderr)
        return 1
    args.ra.mkdir(parents=True, exist_ok=True)
    (args.ra / "khoa_cau_hinh.json").write_text(json.dumps(khoa, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                                                encoding="utf-8")
    (args.ra / "khoa_cau_hinh.md").write_text(sang_markdown(khoa), encoding="utf-8")
    print(f"Đã ghi {args.ra / 'khoa_cau_hinh.md'} và khoa_cau_hinh.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
