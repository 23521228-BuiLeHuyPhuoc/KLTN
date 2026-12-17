"""Ghi ket_qua/kiem_tra/manifest.json cho Bước 36, đợt 1 và đợt 2 (chạy từ gốc repo)."""
import collections
import glob
import hashlib
import json
import subprocess
from pathlib import Path

KT = Path("ket_qua/kiem_tra")
GIA_VAO, GIA_RA = 0.15, 0.60  # USD mỗi triệu token, cùng mức đã dùng để ước ở nhật ký các bước trước


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout.strip()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def doc(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def thong_ke_goi(rows):
    c = collections.Counter(r["status"] for r in rows)
    vao = sum((r.get("usage") or {}).get("input_tokens") or 0 for r in rows)
    ra = sum((r.get("usage") or {}).get("output_tokens") or 0 for r in rows)
    ts = sorted(r["timestamp"] for r in rows)
    return {"so_dong": len(rows), "theo_trang_thai": dict(c), "token_vao": vao, "token_ra": ra,
            "uoc_usd": round(vao / 1e6 * GIA_VAO + ra / 1e6 * GIA_RA, 3), "tu": ts[0], "den": ts[-1]}


tag_commit = git("rev-parse", "khoa-cau-hinh^{commit}")
khoa_khong_doi = subprocess.run(["git", "diff", "--quiet", "khoa-cau-hinh", "HEAD", "--", "src", "data/cau_hinh",
                                 "data/huong_dan_gan_nhan.md", "data/chia_tap.json", "data/tuyen_bo", "data/cap_toi_thieu.jsonl",
                                 "data/nhan/chinh_kiem_tra.jsonl", "data/nhan/cap_toi_thieu_nhan.jsonl"]).returncode == 0
khoa = json.loads(git("show", "HEAD:ket_qua/khoa_cau_hinh.json"))
mau = json.load(open("data/chia_tap.json", encoding="utf-8-sig"))["kiem_tra"]["mau"]

he = {}
for f in sorted(glob.glob(str(KT / "*" / "*.jsonl")) + glob.glob(str(KT / "dau_cuoi" / "p" / "*.jsonl"))):
    p = Path(f)
    if p.parent.name in ("trich_xuat", "trich_xuat_p_nn", "tach_tu_dong", "dau_cuoi") or p.name == "llm_calls.jsonl":
        continue
    r = doc(p)
    he[p.as_posix()] = {"so_ban_ghi": len(r), "nhan": dict(collections.Counter(x["nhan"] for x in r)), "sha256": sha(p)}
trich = {}
for f in sorted(glob.glob(str(KT / "trich_xuat*" / "*.jsonl")) + glob.glob(str(KT / "dau_cuoi" / "trich_xuat" / "*.jsonl"))):
    p = Path(f)
    if p.name == "llm_calls.jsonl":
        continue
    r = doc(p)
    trich[p.as_posix()] = {"so_ban_ghi": len(r), "so_loi": sum(1 for x in r if x.get("loi")), "sha256": sha(p),
                           "loi": {x["id"]: x["loi"] for x in r if x.get("loi")}}
tach = {}
for f in sorted(glob.glob(str(KT / "tach_tu_dong" / "*.jsonl"))) + [str(KT / "dau_cuoi" / "tuyen_bo_tu_dong.jsonl")]:
    p = Path(f)
    r = doc(p)
    tach[p.as_posix()] = {"so_ban_ghi": len(r), "sha256": sha(p)}
    if p.name.endswith("_bai.jsonl"):
        tach[p.as_posix()]["so_bai_loi"] = sum(1 for x in r if x.get("loi") is not None)

# Lát dòng của ket_qua/llm_calls.jsonl (đã kiểm theo giờ bắt đầu từng phần trong lenh_chay/chay_dot2.log).
goi_chung = doc("ket_qua/llm_calls.jsonl")
goi_p = thong_ke_goi(doc(KT / "trich_xuat/llm_calls.jsonl"))
goi_b0 = thong_ke_goi(goi_chung[1565:1870])
goi_b2 = {"chinh": thong_ke_goi(goi_chung[1870:2086]), "cap_toi_thieu": thong_ke_goi(goi_chung[2086:2175])}
goi_b1 = {"chinh": thong_ke_goi(goi_chung[2175:2390]), "cap_toi_thieu": thong_ke_goi(goi_chung[2390:2479])}
goi_tach = {"lan_1_dung_vi_mang": thong_ke_goi(goi_chung[2479:2523]), "lan_2_chay_tiep": thong_ke_goi(goi_chung[2523:])}
goi_dc = thong_ke_goi(doc(KT / "dau_cuoi/trich_xuat/llm_calls.jsonl"))
tong_dot2 = round(sum(x["uoc_usd"] for x in [*goi_b2.values(), *goi_b1.values(), *goi_tach.values(), goi_dc]), 3)

manifest = {
    "buoc": 36,
    "dot": "Đã xong cả hai đợt: đợt 1 (P, B0, B3, P-ĐK, P-NN), đợt 2 (B1, B2, lượt đầu–cuối)",
    "tag_khoa": "khoa-cau-hinh",
    "commit_tag_khoa": tag_commit,
    "commit_khi_chay": {"dot_1": "1b56366fef77da17faa7b137db580a7fc391b2b0",
                        "dot_2": "42be38e (merge PR #75; src, cấu hình, câu lệnh không đổi từ tag)"},
    "ma_bam_tep_khoa": {"ket_qua/khoa_cau_hinh.json (blob đã commit)": hashlib.sha256(
        subprocess.run(["git", "cat-file", "blob", "HEAD:ket_qua/khoa_cau_hinh.json"], capture_output=True, check=True).stdout).hexdigest()},
    "tep_khoa_khong_doi_tu_tag_den_head": khoa_khong_doi,
    "nhan_tap_kiem_tra_sha256_trong_tep_khoa": khoa["niem_phong"]["data/nhan/chinh_kiem_tra.jsonl"]["sha256"],
    "mo_hinh_llm": khoa["llm"]["mo_hinh"],
    "tham_so_goi": khoa["hang_so"]["tham_so_goi_ollama"],
    "truy_hoi": {"k": 5, "cach_tach": "am_tiet", "phuong_phap": khoa["hang_so"]["truy_hoi"]["phuong_phap"]},
    "b3": khoa["hang_so"]["b3"],
    "mau_kiem_tra": mau,
    "so_tuyen_bo": {"data/tuyen_bo/chinh.jsonl (phần kiểm tra)": 216, "data/cap_toi_thieu.jsonl (phần kiểm tra)": 89,
                    "dau_cuoi/tuyen_bo_tu_dong.jsonl (tách tự động)": tach[(KT / "dau_cuoi/tuyen_bo_tu_dong.jsonl").as_posix()]["so_ban_ghi"]},
    "thoi_diem": {
        "trich_xuat_p_bat_dau": "2026-12-17T08:59:19+07:00",
        "b0_bat_dau": "2026-12-17T10:02:10+07:00",
        "b0_xong": "2026-12-17T10:24:21+07:00",
        "p_pdk_pnn_b3_offline": "2026-12-17 (sau khi trích xuất xong, không gọi LLM)",
        "dot_2_b2_bat_dau": "2026-12-17T10:48:46+07:00",
        "dot_2_b1_bat_dau": "2026-12-17T11:18:15+07:00",
        "dot_2_tach_tu_dong_lan_1": "2026-12-17T11:46:07+07:00 (dừng vì lỗi mạng lúc 11:51)",
        "dot_2_tach_tu_dong_lan_2": "2026-12-17T12:11:27+07:00",
        "dot_2_dau_cuoi_trich_xuat_bat_dau": "2026-12-17T12:14:17+07:00",
        "dot_2_xong": "2026-12-17T12:49:39+07:00",
    },
    "goi_llm": {
        "P (trích xuất, P-ĐK và P-NN dùng lại)": goi_p,
        "B0": goi_b0,
        "B2": goi_b2,
        "B1": goi_b1,
        "tach_tu_dong": goi_tach,
        "dau_cuoi (P trích xuất trên tuyên bố tách tự động)": goi_dc,
        "uoc_usd_dot_2": tong_dot2,
        "gia_dung_de_uoc": f"{GIA_VAO} USD/1M token vào, {GIA_RA} USD/1M token ra",
        "ghi_chu": "Đợt 1: cache_hit là tuyên bố trùng câu lệnh trong cùng lượt (trùng chữ và cùng đoạn) và 6 lượt của lần chạy bị dừng; "
                   "api_error là lần gọi đầu rỗng, đã gọi lại với trần gấp đôi. "
                   "Đợt 2: cache_hit của B1, B2 là câu lệnh trùng trong cùng lượt; 40 cache_hit đầu của lần 2 tách tự động là "
                   "40 bài đã tách xong ở lần 1; api_error của lần 1 tách tự động là lỗi mạng (network_or_timeout). "
                   "Lát dòng ket_qua/llm_calls.jsonl: B0 [1565:1870], B2 [1870:2175], B1 [2175:2479] (thiếu tb-00300 vì trích xuất LOI), "
                   "tách tự động [2479:].",
    },
    "dau_ra_he_thong": he,
    "trich_xuat": trich,
    "tach_tu_dong_va_dau_cuoi": tach,
    "su_co": [
        "Lần chạy đầu không gọi LLM: script chặn tập kiểm tra khi thiếu cờ --cho-phep-tap-kiem-tra; xóa đầu ra rỗng, chạy lại có cờ.",
        "Lần thứ hai bị dừng sau 6 lượt gọi vì script chạy P-NN bằng chay_trich_xuat ở thư mục riêng (sẽ gọi LLM lại). "
        "Đổi sang tính P-NN offline bằng scripts/xu_ly_lai.py --khong-neo-nguon từ tra_ve_tho đã lưu (0 lượt gọi).",
        "tb-00300: hai lần gọi trích xuất đều rỗng (empty_blocked_or_incomplete_response); giữ LOI theo mục 3.5.1, không gọi lại.",
        "scripts/xu_ly_lai.py: với P-NN, đổi cờ neo_nguon, kiem_day_du của bản ghi LOI sang False để chay_p.py nhận tệp "
        "(bản ghi vẫn ra LOI). Tệp này không thuộc phần khóa; không đổi src, cấu hình hay câu lệnh.",
        "scripts/chay_b3.py: thêm --tap-kiem-tra <tệp> (cần cờ cho phép) để chạy B3 trên phần kiểm tra; giữ mô hình, cách ghép, k đã khóa.",
        "Đợt 2, B1 trên tuyên bố thường: tb-00300 ra LOI vì trích xuất đợt 1 của câu này đã LOI; giữ nguyên.",
        "Đợt 2, tách tự động lần 1 (11:46 17/12) dừng sau 40 bài vì lỗi mạng (network_or_timeout: một lỗi đã gọi lại được, "
        "rồi bài thứ 41 hỏng cả 3 lần gọi), "
        "chưa ghi đầu ra. Lần 2 (12:11) chạy lại đúng lệnh và cấu hình: 40 bài lấy từ bộ nhớ đệm, các bài còn lại gọi mới "
        "(lenh_chay/chay_dot2_tiep.sh, log chay_dot2_tiep.log).",
    ],
}
(KT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({k: manifest[k] for k in ("tep_khoa_khong_doi_tu_tag_den_head", "goi_llm")}, ensure_ascii=False, indent=1))
for k, v in he.items():
    print(k, v["so_ban_ghi"], v["nhan"])
