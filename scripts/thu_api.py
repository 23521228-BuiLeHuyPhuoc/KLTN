"""Thử dịch vụ kiểm chứng (Bước 34) với 3 bài quảng cáo của tập phát triển, mỗi nhóm một bài.

Khởi động uvicorn thật, POST /kiem-chung từng bài, rồi chạy trực tiếp tach_bai và p.kiem_chung cho cùng bài với cùng thư mục bộ nhớ đệm
và so từng tuyên bố. Chạy thật gọi LLM thật (mô hình đã khóa); --gia dùng LLM giả (scripts/thu_api_gia.py), chỉ để thử nối dây."""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kiemchung import api, p as pp, tach_tuyen_bo as tach, truy_hoi as th
from kiemchung.llm import LLMClient, LLMError
from chay_tach_tu_dong import doc_bai, THU_MUC_QUANG_CAO

MO_HINH = "gpt-oss:120b"   # GPT-OSS-120B qua Ollama, mô hình đã khóa ở Bước 33
K = 5
CACH_TACH = "am_tiet"
NHOM = ("dien_thoai", "dong_ho", "tai_nghe")
TRUONG_SO_SANH = ("tuyen_bo", "thuoc_tinh", "nhan", "dong_d", "doan_nguon", "trich", "ly_do")   # dong_d chỉ so khi API trả về
HAN_SAN_SANG_S = 180
HAN_POST_S = 1800


def chon_bai(cac_cap, nhom_cua, mau_phat_trien, chi_dinh=None):
    """Mã bài của mỗi nhóm một bài, tất định: bài đầu tiên theo mã trong các mẫu tập phát triển. cac_cap: [(ma_qc, ma_mau)].
    chi_dinh (danh sách mã bài) thì dùng đúng các mã đó nếu thuộc tập phát triển."""
    theo_ma = {qc: mau for qc, mau in cac_cap if mau in mau_phat_trien}
    if chi_dinh:
        sai = [qc for qc in chi_dinh if qc not in theo_ma]
        if sai:
            raise ValueError(f"bài không thuộc tập phát triển: {sai}")
        return list(chi_dinh)
    ra = []
    for nhom in NHOM:
        ung_vien = sorted(qc for qc, mau in theo_ma.items() if nhom_cua(mau) == nhom)
        if not ung_vien:
            raise ValueError(f"tập phát triển không có bài của nhóm {nhom}")
        ra.append(ung_vien[0])
    return ra


def so_sanh(ket_qua_api, ket_qua_truc_tiep):
    """So từng tuyên bố theo thứ tự. Trả [{stt, tuyen_bo, nhan_api, nhan_truc_tiep, trung, truong_lech}]; số tuyên bố khác nhau thì
    phần thừa tính là lệch. Trường chỉ có một phía (ví dụ dong_d) không đem so."""
    dong = []
    for i in range(max(len(ket_qua_api), len(ket_qua_truc_tiep))):
        a = ket_qua_api[i] if i < len(ket_qua_api) else None
        t = ket_qua_truc_tiep[i] if i < len(ket_qua_truc_tiep) else None
        if a is None or t is None:
            dong.append({"stt": i + 1, "tuyen_bo": (a or t)["tuyen_bo"], "nhan_api": a and a["nhan"], "nhan_truc_tiep": t and t["nhan"],
                         "trung": False, "truong_lech": ["thieu_phia_" + ("api" if a is None else "truc_tiep")]})
            continue
        lech = [k for k in TRUONG_SO_SANH if k in a and k in t and a[k] != t[k]]
        dong.append({"stt": i + 1, "tuyen_bo": a["tuyen_bo"], "nhan_api": a["nhan"], "nhan_truc_tiep": t["nhan"],
                     "trung": not lech, "truong_lech": lech})
    return dong


def doc_nhat_ky(duong):
    """Thống kê nhật ký LLM: số dòng theo trạng thái, số lượt gọi mạng, token. Chỉ đọc status và usage, không đụng request."""
    thong_ke = {"theo_trang_thai": {}, "luot_goi": 0, "input_tokens": 0, "output_tokens": 0, "total_tokens": 0}
    if not Path(duong).is_file():
        return thong_ke
    for dong in Path(duong).read_text(encoding="utf-8").splitlines():
        if not dong.strip():
            continue
        ev = json.loads(dong)
        tt = ev.get("status")
        thong_ke["theo_trang_thai"][tt] = thong_ke["theo_trang_thai"].get(tt, 0) + 1
        usage = ev.get("usage")
        if isinstance(usage, dict):
            thong_ke["luot_goi"] += 1
            for k in ("input_tokens", "output_tokens", "total_tokens"):
                thong_ke[k] += usage.get(k) or 0
    return thong_ke


def cong_trong():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def goi_json(url, du_lieu=None, han=30):
    yeu_cau = urllib.request.Request(url, data=None if du_lieu is None else json.dumps(du_lieu).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(yeu_cau, timeout=han) as r:
        return json.loads(r.read().decode("utf-8"))


def ma_commit():
    kq = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, timeout=10)
    return kq.stdout.strip() or "khong-ro"


def moi_truong_dich_vu(ra, commit):
    env = dict(os.environ)
    env.update({"PYTHONUTF8": "1", "PYTHONPATH": os.pathsep.join((str(ROOT / "src"), str(ROOT / "scripts"))),
                "KIEMCHUNG_MO_HINH": MO_HINH, "KIEMCHUNG_K": str(K), "KIEMCHUNG_CACH_TACH": CACH_TACH, "KIEMCHUNG_COMMIT": commit,
                "KIEMCHUNG_CACHE_DIR": str(ra / "llm_cache"), "KIEMCHUNG_NHAT_KY": str(ra / "llm_calls.jsonl")})
    return env


def chay_qua_api(cac_bai, ra, gia, commit):
    """Bật uvicorn, chờ sẵn sàng, POST từng bài; luôn tắt uvicorn. Trả (số mẫu, {ma_qc: phản hồi})."""
    cong = cong_trong()
    lenh = [sys.executable, "-m", "uvicorn", "--host", "127.0.0.1", "--port", str(cong), "--log-level", "warning"]
    lenh += ["thu_api_gia:tao", "--factory"] if gia else ["kiemchung.api:app"]
    tien_trinh = subprocess.Popen(lenh, env=moi_truong_dich_vu(ra, commit), cwd=ROOT)
    goc = f"http://127.0.0.1:{cong}"
    try:
        han = time.monotonic() + HAN_SAN_SANG_S
        so_mau = None
        while so_mau is None:
            if tien_trinh.poll() is not None:
                raise RuntimeError(f"uvicorn thoát sớm, mã {tien_trinh.returncode}")
            try:
                so_mau = len(goi_json(f"{goc}/mau-san-pham"))
            except (urllib.error.URLError, ConnectionError, OSError):
                if time.monotonic() > han:
                    raise RuntimeError("uvicorn không sẵn sàng đúng hạn") from None
                time.sleep(0.5)
        ket_qua = {}
        for b in cac_bai:
            ket_qua[b["ma_qc"]] = goi_json(f"{goc}/kiem-chung", {"van_ban": b["noi_dung"], "ma_mau": b["ma_mau"]}, HAN_POST_S)
            (ra / f"api_{b['ma_qc']}.json").write_text(json.dumps(ket_qua[b["ma_qc"]], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return so_mau, ket_qua
    finally:
        tien_trinh.terminate()
        try:
            tien_trinh.wait(timeout=15)
        except subprocess.TimeoutExpired:
            tien_trinh.kill()


def tao_client_truc_tiep(ra, gia):
    """Cùng thư mục bộ nhớ đệm với dịch vụ (đầu ra LLM giống hệt); nhật ký riêng để số lượt gọi của API không lẫn."""
    nhat_ky = ra / "llm_calls_truc_tiep.jsonl"
    if gia:
        from thu_api_gia import tao_client
        return tao_client(ra / "llm_cache", nhat_ky)
    try:
        from dotenv import load_dotenv
    except ImportError:
        pass
    else:
        load_dotenv(ROOT / ".env", override=False, interpolate=False)
    return LLMClient(ra / "llm_cache", nhat_ky, timeout_s=api.TIMEOUT_MAC_DINH, max_retries=api.SO_LAN_THU_LAI)


def chay_truc_tiep(b, client):
    """Gọi y hệt api.py: tach_bai rồi p.kiem_chung cho từng tuyên bố, cùng mô hình, k, cách tách."""
    bai = {"ma_qc": f"api-{api._sha(b['noi_dung'])[:12]}", "ma_mau": b["ma_mau"], "noi_dung": b["noi_dung"]}
    kq_tach = tach.tach_bai(client, MO_HINH, bai)
    if kq_tach["loi"]:
        raise LLMError(kq_tach["loi"])
    van_doan = dict(th.doc_doan(b["ma_mau"])) if kq_tach["tuyen_bo"] else {}
    ra = []
    for tb in kq_tach["tuyen_bo"]:
        kq = pp.kiem_chung(tb["tuyen_bo"], b["ma_mau"], client, MO_HINH, K, CACH_TACH)
        if kq["nhan"] == "LOI":
            raise LLMError("dau_ra_trich_xuat_khong_dung_duoc")
        ra.append({"tuyen_bo": tb["tuyen_bo"], "thuoc_tinh": tb["thuoc_tinh_du_kien"], "nhan": kq["nhan"], "dong_d": kq["dong_d"],
                   "doan_nguon": [{"ma_doan": ma, "noi_dung": van_doan.get(ma)} for ma in kq["bang_chung"]],
                   "trich": kq["trich"], "ly_do": kq["ly_do"]})
    return ra


def _o(chu):
    return str(chu).replace("|", "\\|").replace("\n", " ")


def viet_bao_cao(ra, gia, commit, cac_bai, nhom_cua, so_mau, so_sanh_theo_bai, nhat_ky, pb):
    dong = ["# Thử API Bước 34" + (" (LLM giả, không là kết quả thực nghiệm)" if gia else ""), "",
            f"- Thời điểm: {time.strftime('%Y-%m-%d %H:%M:%S')}", f"- Commit: {commit}",
            f"- Mô hình: {MO_HINH} (k={K}, cách tách {CACH_TACH})", f"- Số mẫu GET /mau-san-pham: {so_mau}",
            f"- Phiên bản hệ thống (API): {pb}", "", "## Ba bài", "", "| Mã bài | Nhóm | Mã mẫu | Số tuyên bố tách được |", "| --- | --- | --- | --- |"]
    tong = trung = 0
    for b in cac_bai:
        dong.append(f"| {b['ma_qc']} | {nhom_cua(b['ma_mau'])} | {b['ma_mau']} | {len(so_sanh_theo_bai[b['ma_qc']])} |")
    for b in cac_bai:
        dong += ["", f"## {b['ma_qc']}", "", "| # | Tuyên bố | Nhãn API | Nhãn trực tiếp | Trùng | Trường lệch |", "| --- | --- | --- | --- | --- | --- |"]
        for r in so_sanh_theo_bai[b["ma_qc"]]:
            tong += 1
            trung += r["trung"]
            dong.append(f"| {r['stt']} | {_o(r['tuyen_bo'])} | {r['nhan_api']} | {r['nhan_truc_tiep']} | {'có' if r['trung'] else 'không'} | "
                        f"{', '.join(r['truong_lech']) or '-'} |")
    dong += ["", "## Lượt gọi LLM (nhật ký của dịch vụ API)", "",
             f"- Số lượt gọi có usage: {nhat_ky['luot_goi']}; theo trạng thái: {json.dumps(nhat_ky['theo_trang_thai'], sort_keys=True)}",
             f"- Token: vào {nhat_ky['input_tokens']}, ra {nhat_ky['output_tokens']}, tổng {nhat_ky['total_tokens']}",
             "", "Trường so sánh: " + ", ".join(TRUONG_SO_SANH) + " (bỏ thời gian; dong_d chỉ so khi API trả về, hiện API không trả quy tắc D).",
             "", f"**Kết luận: trùng {trung}/{tong}**"]
    (ra / "thu_api.md").write_text("\n".join(dong) + "\n", encoding="utf-8")
    return trung, tong


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bai", help="mã bài, cách nhau bằng dấu phẩy (mặc định: bài đầu tiên theo mã của mỗi nhóm)")
    ap.add_argument("--gia", action="store_true", help="LLM giả, chỉ thử nối dây")
    ap.add_argument("--ra", type=Path, help="thư mục ra (mặc định ket_qua/thu_api, hoặc ket_qua/thu_api_gia khi --gia)")
    args = ap.parse_args(argv)
    ra = (args.ra or ROOT / ("ket_qua/thu_api_gia" if args.gia else "ket_qua/thu_api")).resolve()
    ra.mkdir(parents=True, exist_ok=True)

    chia = json.loads((ROOT / "data/chia_tap.json").read_text(encoding="utf-8"))
    mau_pt = set(chia["phat_trien"]["mau"])
    tay = [json.loads(d) for d in (ROOT / "ket_qua/tach_tu_dong/phat_trien.jsonl").read_text(encoding="utf-8").splitlines() if d.strip()]
    cac_cap = sorted({(d["ma_qc"], d["ma_mau"]) for d in tay})
    try:
        ma_chon = chon_bai(cac_cap, tach.nhom_cua_mau, mau_pt, [m.strip() for m in args.bai.split(",")] if args.bai else None)
    except ValueError as e:
        ap.error(str(e))
    theo_ma = {b["ma_qc"]: b for b in doc_bai(THU_MUC_QUANG_CAO, {m for q, m in cac_cap if q in ma_chon})}
    cac_bai = [theo_ma[m] for m in ma_chon]
    commit = ma_commit()

    so_mau, kq_api = chay_qua_api(cac_bai, ra, args.gia, commit)
    client = tao_client_truc_tiep(ra, args.gia)
    so_sanh_theo_bai = {}
    for b in cac_bai:
        tt = chay_truc_tiep(b, client)
        (ra / f"truc_tiep_{b['ma_qc']}.json").write_text(json.dumps(tt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        so_sanh_theo_bai[b["ma_qc"]] = so_sanh(kq_api[b["ma_qc"]]["ket_qua"], tt)
    pb = next(iter(kq_api.values()))["phien_ban_he_thong"]
    trung, tong = viet_bao_cao(ra, args.gia, commit, cac_bai, tach.nhom_cua_mau, so_mau, so_sanh_theo_bai,
                               doc_nhat_ky(ra / "llm_calls.jsonl"), pb)
    print(f"trùng {trung}/{tong}")
    return 0 if trung == tong else 1


if __name__ == "__main__":
    sys.exit(main())
