"""Bước 28, việc 28.3: đo độ đúng trích xuất bảy trường (T5.1, T6.4) của P so với đáp án gán tay.

Đáp án: JSONL theo dinh_dang_trich_xuat_tay.md (id, tuyen_bo, bang_chung, da_do...), chỉ tính dòng da_do = true (--ca-nhap tính cả dòng
chưa dò, để chạy thử). Đầu ra của P lấy từ các tệp trích xuất đã lưu (mặc định thu và chinh GPT-OSS), chạy lại hậu xử lý, không gọi LLM:
- P: trich_xuat.xu_ly_lai(ban_ghi) (neo nguồn, kiểm tra đầy đủ);
- P-NN: xu_ly_lai(ban_ghi, neo_nguon=False, kiem_day_du=False) (đầu ra LLM gần như thô).

Ghép mục. Phía tuyên bố: ban_ghi["tuyen_bo"] với phiếu tuyen_bo của đáp án. Phía tài liệu: đoạn của đáp án không nằm trong các đoạn
truy hồi của bản ghi (ban_ghi["doan"]) thì là lỗi truy hồi, không phải lỗi trích xuất: không chấm phía tài liệu, chỉ đếm riêng "ngoài
truy hồi". Còn lại, trong ban_ghi["bang_chung"] chọn các mục cùng ma_doan với đáp án và giá trị bằng nhau (trong 1% như
chuan_hoa.bang_nhau; mã IP so dict), không đòi cùng thuoc_tinh để ô 4 vẫn đo được; nhiều mục thì lấy mục khớp nhiều trường nhất (hòa
thì mục đầu). Không có mục nào thì tính "bỏ sót": mọi trường phía tài liệu tính sai (kể cả ô trống ở cả hai bên, đếm cả vào tỉ lệ "ô có
nội dung"); nếu mục có trong bang_chung_bi_loai (neo nguồn loại: cùng ma_doan, chữ giá trị đọc ra bằng giá trị đáp án) thì đếm riêng thêm.
Vì ghép theo giá trị, ô 5 phía tài liệu đúng ở mọi mục ghép được; giá trị đọc sai hiện ra ở số bỏ sót.

Trường (T5.1), mỗi phía, mỗi phiên bản:
1 san_pham: san_pham_ma so với san_pham của đáp án. "khac:..." khớp khi khac_san_pham hoặc san_pham_ma khác mẫu của bản ghi. Phía tài liệu
  None là mẫu của bản ghi. Phía tuyên bố san_pham_ma None vừa là "tuyên bố không nêu sản phẩm" vừa là "khớp khong_nham_voi" (như ghi chú
  của quyet_dinh.san_pham_khac), nên phía tuyên bố dùng chính quyet_dinh.san_pham_khac (luật chữ, như P và P-NN cùng dùng) để biết khác mẫu hay không.
2 phiên bản, 3 bộ phận: dieu_kien giới hạn ở các khóa có loại phien_ban / bo_phan theo dieu_kien_bat_buoc của thuộc tính (đáp án và đầu ra).
4 thuoc_tinh. 5 gia_tri (trong 1%; mã IP so dict). 6 don_vi.
7 điều kiện: 7a các khóa còn lại của dieu_kien (khóa dạng số so số trong 1% và cùng đơn vị; khóa nằm trong xung_dot của đầu ra tính sai cho khóa
  đó), 7b có hay không có dieu_kien_khac, 7c kieu_gia_tri (None tính là khong_neu); ô gộp 7 đúng khi cả ba đúng. Thêm precision và recall theo
  cặp (khóa, giá trị) cho 7a (khóa xung_dot không là cặp của đầu ra và không là cặp đúng).
Cả phiếu đúng: mọi trường (1-6, 7a, 7b, 7c) đều đúng. Mỗi trường báo hai tỉ lệ: trên mọi ô, và chỉ trên ô có nội dung (đáp án hoặc đầu ra khác rỗng).

Chạy: .venv/Scripts/python.exe -X utf8 scripts/do_dung_trich_xuat.py --dap-an <dap_an.jsonl> [--trich-xuat <tệp> ...] --ra <thư mục> [--ca-nhap]
      [--buoc "<bước ghi ở tiêu đề>"] [--tinh-ngoai-truy-hoi]
--tinh-ngoai-truy-hoi: mục tài liệu nằm ngoài truy hồi vẫn chấm, tính như bỏ sót (cách tính thứ hai, Bước 38). Đáp án có khóa o_sua thì báo
cáo ghi số ô người dò sửa so với bản nháp.
Ghi <thư mục>/do_dung_trich_xuat.md (bảng, số bỏ sót, danh sách ô sai theo id) và do_dung_trich_xuat.csv (id, phia, he, truong, dung_sai,
dap_an, dau_ra, co_noi_dung; he là P hoặc P-NN).
"""
import argparse
import csv
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import quyet_dinh as qd  # noqa: E402
from kiemchung import trich_xuat as tx  # noqa: E402
from kiemchung.chuan_hoa import bang_nhau  # noqa: E402

TX = ROOT / "ket_qua/trich_xuat"
TEP_MAC_DINH = (TX / "thu_openai_gpt-oss-120b_k5_am_tiet.jsonl", TX / "chinh_openai_gpt-oss-120b_k5_am_tiet.jsonl")
BUOC_MAC_DINH = "Bước 28, việc 28.3"
HE = (("P", {}), ("P-NN", {"neo_nguon": False, "kiem_day_du": False}))
PHIA = ("tuyen_bo", "tai_lieu")
TEN_PHIA = {"tuyen_bo": "Tuyên bố", "tai_lieu": "Tài liệu"}
# Trường gốc (có đáp án và đầu ra) rồi trường suy ra
TRUONG_GOC = ("san_pham", "phien_ban", "bo_phan", "thuoc_tinh", "gia_tri", "don_vi", "dieu_kien", "dieu_kien_khac", "kieu_gia_tri")
TRUONG_SUY_RA = ("dieu_kien_gop", "ca_phieu")
TRUONG = (*TRUONG_GOC, *TRUONG_SUY_RA)
TEN_TRUONG = {"san_pham": "1 Sản phẩm", "phien_ban": "2 Phiên bản", "bo_phan": "3 Bộ phận", "thuoc_tinh": "4 Thông số", "gia_tri": "5 Giá trị",
              "don_vi": "6 Đơn vị", "dieu_kien": "7a Điều kiện", "dieu_kien_khac": "7b Có điều kiện khác", "kieu_gia_tri": "7c Kiểu giá trị",
              "dieu_kien_gop": "7 Điều kiện (7a+7b+7c)", "ca_phieu": "Cả phiếu đúng"}
KHAC = "khac"


def doc_jsonl(duong):
    with open(duong, encoding="utf-8-sig") as f:
        return [json.loads(d) for d in f if d.strip()]


# --- So sánh từng ô ---

def rong(x):
    return x is None or x == "" or x == {} or x == []


def gia_tri_bang(ra, dap):
    """Giá trị đầu ra bằng đáp án: cả hai None; mã IP so dict; số trong 1% (so với đáp án)."""
    if ra is None or dap is None:
        return ra is None and dap is None
    if isinstance(ra, dict) or isinstance(dap, dict):
        return isinstance(ra, dict) and isinstance(dap, dict) and {k: ra.get(k) for k in ("bui", "nuoc")} == {k: dap.get(k) for k in ("bui", "nuoc")}
    if isinstance(ra, bool) or isinstance(dap, bool) or not all(isinstance(v, (int, float)) for v in (ra, dap)):
        return ra == dap
    return bang_nhau(float(ra), float(dap))


def dieu_kien_bang(ra, dap):
    """Một giá trị điều kiện: chữ so thẳng; dạng số {"so", "don_vi"} cùng đơn vị và số trong 1%."""
    if isinstance(ra, dict) and isinstance(dap, dict):
        return ra.get("don_vi") == dap.get("don_vi") and gia_tri_bang(ra.get("so"), dap.get("so"))
    return not isinstance(ra, dict) and not isinstance(dap, dict) and ra == dap


def loai_cac_khoa(ma_mau, thuoc_tinh):
    """{khóa điều kiện: loại} theo dieu_kien_bat_buoc của thuộc tính; rỗng nếu thuộc tính không có trong cấu hình nhóm."""
    if not thuoc_tinh:
        return {}
    tt = tx.lay_cau_hinh(tx.nhom_cua_mau(ma_mau))["thuoc_tinh"].get(thuoc_tinh) or {}
    return dict(tt.get("dieu_kien_bat_buoc") or {})


def nhom_khoa(khoa, loai):
    """0 phiên bản, 1 bộ phận, 2 còn lại (khóa lạ mang tên phien_ban/bo_phan cũng tính vào nhóm đó)."""
    nhom = loai.get(khoa, khoa)
    return 0 if nhom == "phien_ban" else 1 if nhom == "bo_phan" else 2


def chia_dieu_kien(dk, loai):
    """(phiên bản, bộ phận, còn lại): dict điều kiện chia theo loại của khóa."""
    ra = ({}, {}, {})
    for k, v in dk.items():
        ra[nhom_khoa(k, loai)][k] = v
    return ra


def so_dict(ra, dap):
    """(số cặp khớp, số cặp đầu ra, số cặp đáp án) cho một dict điều kiện, và dict khớp hết hay không."""
    khop = sum(1 for k, v in ra.items() if k in dap and dieu_kien_bang(v, dap[k]))
    return khop, len(ra), len(dap)


def chuan_dap_an(p):
    """Phiếu đáp án đủ khóa: san_pham, thuoc_tinh, gia_tri, don_vi, dieu_kien, dieu_kien_khac (list chữ), kieu_gia_tri."""
    p = p or {}
    return {"san_pham": p.get("san_pham"), "thuoc_tinh": p.get("thuoc_tinh"), "gia_tri": p.get("gia_tri"), "don_vi": p.get("don_vi"),
            "dieu_kien": dict(p.get("dieu_kien") or {}), "dieu_kien_khac": list(p.get("dieu_kien_khac") or []),
            "kieu_gia_tri": p.get("kieu_gia_tri") or "khong_neu"}


def phieu_tu_muc(muc, phia, ban_ghi, cau_hinh):
    """Phiếu chuẩn của đầu ra P cho một mục (muc None: tuyên bố lỗi, mọi ô rỗng): cùng khóa với chuan_dap_an, thêm "xung_dot" và
    "san_pham_hien" (chữ hiện ở báo cáo). san_pham là ma_mau hoặc KHAC (hay None khi không có mục)."""
    ma_mau = ban_ghi["ma_mau"]
    if muc is None:
        return {**chuan_dap_an(None), "san_pham": None, "kieu_gia_tri": "khong_neu", "xung_dot": {}, "san_pham_hien": None}
    ma = muc.get("san_pham_ma")
    if phia == "tuyen_bo":
        khac = (ma is not None and ma != ma_mau) or qd.san_pham_khac(ban_ghi, cau_hinh)
    else:
        khac = bool(muc.get("khac_san_pham")) or (ma is not None and ma != ma_mau)
    return {"san_pham": KHAC if khac else ma_mau, "san_pham_hien": f"{KHAC} (san_pham_ma={ma})" if khac else ma_mau,
            "thuoc_tinh": muc.get("thuoc_tinh"), "gia_tri": muc.get("gia_tri"), "don_vi": muc.get("don_vi"),
            "dieu_kien": dict(muc.get("dieu_kien") or {}),
            "dieu_kien_khac": [x["cum"] if isinstance(x, dict) else str(x) for x in muc.get("dieu_kien_khac") or []],
            "kieu_gia_tri": muc.get("kieu_gia_tri") or "khong_neu", "xung_dot": dict(muc.get("xung_dot") or {})}


def so_sanh_phieu(dap, ra, ma_mau):
    """So một phiếu đáp án (chuan_dap_an) với phiếu đầu ra (phieu_tu_muc). Trả {trường: (đúng, có nội dung, đáp án, đầu ra)} cho các
    trường gốc, kèm "dieu_kien_pr": (khớp, số cặp đầu ra, số cặp đáp án) của 7a; chưa có dieu_kien_gop và ca_phieu."""
    loai = {**loai_cac_khoa(ma_mau, ra["thuoc_tinh"]), **loai_cac_khoa(ma_mau, dap["thuoc_tinh"])}
    pb_d, bp_d, cl_d = chia_dieu_kien(dap["dieu_kien"], loai)
    pb_r, bp_r, cl_r = chia_dieu_kien(ra["dieu_kien"], loai)
    xd_pb, xd_bp, xd_cl = ({k for k in ra["xung_dot"] if nhom_khoa(k, loai) == n} for n in range(3))

    def theo_dict(d_dap, d_ra, d_xung):
        khop, n_ra, n_dap = so_dict({k: v for k, v in d_ra.items() if k not in d_xung}, d_dap)
        dung = not d_xung and set(d_ra) == set(d_dap) and khop == n_dap
        hien_ra = {**d_ra, **{f"xung_dot:{k}": ra["xung_dot"][k] for k in sorted(d_xung)}}
        return dung, bool(d_dap or d_ra or d_xung), d_dap, hien_ra, (khop, n_ra, n_dap)

    kq = {}
    sp_dap = None if dap["san_pham"] is None else ma_mau if dap["san_pham"] == ma_mau else KHAC   # mọi "khac:..." hay mã khác đều là KHAC
    kq["san_pham"] = (sp_dap == ra["san_pham"], sp_dap is not None or ra["san_pham"] is not None, dap["san_pham"], ra["san_pham_hien"])
    for ten, d_dap, d_ra, d_xung in (("phien_ban", pb_d, pb_r, xd_pb), ("bo_phan", bp_d, bp_r, xd_bp)):
        dung, nd, a, b, _ = theo_dict(d_dap, d_ra, d_xung)
        kq[ten] = (dung, nd, a, b)
    kq["thuoc_tinh"] = (dap["thuoc_tinh"] == ra["thuoc_tinh"], not (rong(dap["thuoc_tinh"]) and rong(ra["thuoc_tinh"])), dap["thuoc_tinh"], ra["thuoc_tinh"])
    kq["gia_tri"] = (gia_tri_bang(ra["gia_tri"], dap["gia_tri"]), dap["gia_tri"] is not None or ra["gia_tri"] is not None, dap["gia_tri"], ra["gia_tri"])
    kq["don_vi"] = (dap["don_vi"] == ra["don_vi"], not (rong(dap["don_vi"]) and rong(ra["don_vi"])), dap["don_vi"], ra["don_vi"])
    dung, nd, a, b, pr = theo_dict(cl_d, cl_r, xd_cl)
    kq["dieu_kien"] = (dung, nd, a, b)
    kq["dieu_kien_pr"] = pr
    kq["dieu_kien_khac"] = (bool(dap["dieu_kien_khac"]) == bool(ra["dieu_kien_khac"]), bool(dap["dieu_kien_khac"] or ra["dieu_kien_khac"]),
                            dap["dieu_kien_khac"], ra["dieu_kien_khac"])
    kq["kieu_gia_tri"] = (dap["kieu_gia_tri"] == ra["kieu_gia_tri"], dap["kieu_gia_tri"] != "khong_neu" or ra["kieu_gia_tri"] != "khong_neu",
                          dap["kieu_gia_tri"], ra["kieu_gia_tri"])
    return kq


def them_suy_ra(kq):
    """Thêm ô gộp 7 và ô cả phiếu vào kq (dạng so_sanh_phieu hoặc bỏ sót)."""
    ba = [kq[t] for t in ("dieu_kien", "dieu_kien_khac", "kieu_gia_tri")]
    kq["dieu_kien_gop"] = (all(x[0] for x in ba), any(x[1] for x in ba), None, None)
    kq["ca_phieu"] = (all(kq[t][0] for t in TRUONG_GOC), True, None, None)
    return kq


def ket_qua_bo_sot(dap, ma_mau):
    """Mục tài liệu bỏ sót: mọi trường sai, đều tính là ô có nội dung (đầu ra ghi "(bỏ sót)")."""
    pb, bp, cl = chia_dieu_kien(dap["dieu_kien"], loai_cac_khoa(ma_mau, dap["thuoc_tinh"]))
    gia = {"san_pham": dap["san_pham"], "phien_ban": pb, "bo_phan": bp, "thuoc_tinh": dap["thuoc_tinh"], "gia_tri": dap["gia_tri"],
           "don_vi": dap["don_vi"], "dieu_kien": cl, "dieu_kien_khac": dap["dieu_kien_khac"], "kieu_gia_tri": dap["kieu_gia_tri"]}
    kq = {t: (False, True, gia[t], "(bỏ sót)") for t in TRUONG_GOC}
    kq["dieu_kien_pr"] = (0, 0, len(cl))
    return them_suy_ra(kq)


# --- Ghép mục và chấm một câu ---

def so_tu_chu(chu):
    """Các giá trị có thể đọc từ chữ của một giá trị LLM đã bị neo nguồn loại: mã IP (dict) và số ("3.000" thành 3 và 3000)."""
    ra = []
    for m in re.finditer(r"IP\s*([0-9X])\s*([0-9X])", chu or "", re.I):
        ra.append({k: None if c.upper() == "X" else int(c) for k, c in zip(("bui", "nuoc"), m.groups())})
    for t in re.findall(r"\d+(?:[.,]\d+)*", chu or ""):
        if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", t):
            ra.append(float(re.sub(r"[.,]", "", t)))
        if len(re.findall(r"[.,]", t)) <= 1:
            ra.append(float(t.replace(",", ".")))
    return ra


def bi_neo_nguon_loai(ban_ghi, dap):
    """Mục đáp án có trong bang_chung_bi_loai: cùng ma_doan và chữ giá trị đọc ra bằng giá trị đáp án."""
    for b in ban_ghi.get("bang_chung_bi_loai") or []:
        if b.get("ma_doan") != dap["ma_doan"]:
            continue
        tho = b.get("gia_tri")
        chu = tho.get("chu") if isinstance(tho, dict) else tho if isinstance(tho, str) else None
        if any(gia_tri_bang(v, dap["gia_tri"]) for v in so_tu_chu(chu)):
            return True
    return False


def cham_cau(dap, ban_ghi, tinh_ngoai_truy_hoi=False):
    """Chấm một câu. dap: dòng đáp án; ban_ghi: bản ghi đã hậu xử lý (một phiên bản). Trả {"tuyen_bo": kq, "tai_lieu": kq hoặc None,
    "bo_sot": bool, "bi_neo_loai": bool}; kq là {trường: (đúng, có nội dung, đáp án, đầu ra)} có cả dieu_kien_pr.
    tinh_ngoai_truy_hoi: đoạn của đáp án nằm ngoài truy hồi thì vẫn chấm phía tài liệu, tính như bỏ sót (mọi trường sai)."""
    ma_mau = ban_ghi["ma_mau"]
    cau_hinh = tx.lay_cau_hinh(tx.nhom_cua_mau(ma_mau))
    ra_tb = phieu_tu_muc(ban_ghi.get("tuyen_bo"), "tuyen_bo", ban_ghi, cau_hinh)
    kq = {"tuyen_bo": them_suy_ra(so_sanh_phieu(chuan_dap_an(dap["tuyen_bo"]), ra_tb, ma_mau)), "tai_lieu": None, "bo_sot": False,
          "bi_neo_loai": False, "ngoai_truy_hoi": False}
    bc = dap.get("bang_chung")
    if not bc:
        return kq
    dap_bc = {**chuan_dap_an(bc), "ma_doan": bc.get("ma_doan")}
    doan = ban_ghi.get("doan")
    if doan is not None and dap_bc["ma_doan"] not in doan:   # lỗi truy hồi: trích xuất không thấy đoạn này
        kq["ngoai_truy_hoi"] = True
        if tinh_ngoai_truy_hoi:
            kq["tai_lieu"], kq["bo_sot"] = ket_qua_bo_sot(dap_bc, ma_mau), True
        return kq
    tot = None
    for m in ban_ghi.get("bang_chung") or []:
        if m["ma_doan"] != dap_bc["ma_doan"] or not gia_tri_bang(m["gia_tri"], dap_bc["gia_tri"]):
            continue
        so = them_suy_ra(so_sanh_phieu(dap_bc, phieu_tu_muc(m, "tai_lieu", ban_ghi, cau_hinh), ma_mau))
        diem = sum(1 for t in TRUONG_GOC if so[t][0])
        if tot is None or diem > tot[0]:
            tot = (diem, so)
    if tot is None:
        kq["tai_lieu"], kq["bo_sot"], kq["bi_neo_loai"] = ket_qua_bo_sot(dap_bc, ma_mau), True, bi_neo_nguon_loai(ban_ghi, dap_bc)
    else:
        kq["tai_lieu"] = tot[1]
    return kq


# --- Chạy trên tập và tổng hợp ---

def hien(x):
    return "" if x is None else json.dumps(x, ensure_ascii=False, sort_keys=True)


def cac_o(ket_qua_cau, id_, he):
    """Danh sách ô {id, phia, he, truong, dung, co_noi_dung, dap_an, dau_ra} của một câu ở một phiên bản."""
    ra = []
    for phia in PHIA:
        kq = ket_qua_cau[phia]
        if kq is None:
            continue
        for t in TRUONG:
            dung, nd, a, b = kq[t]
            ra.append({"id": id_, "phia": phia, "he": he, "truong": t, "dung": dung, "co_noi_dung": nd, "dap_an": a, "dau_ra": b})
    return ra


def tong_hop(cac):
    """cac: {(he): [(id, kết quả câu)]}. Trả (đếm, pr, bo_sot): đếm[(he, phia, trường)] = [đúng, tổng, đúng_có_nd, tổng_có_nd];
    pr[(he, phia)] = [khớp, đầu ra, đáp án] của 7a; bo_sot[he] = [số mục tài liệu được chấm, bỏ sót, bỏ sót do neo nguồn loại,
    mục ngoài truy hồi (không chấm)]."""
    dem, pr, bo_sot = {}, {}, {}
    for he, ds in cac.items():
        bo_sot[he] = [0, 0, 0, 0]
        for _, kq in ds:
            for phia in PHIA:
                k = kq[phia]
                if k is None:
                    continue
                for t in TRUONG:
                    dung, nd, _, _ = k[t]
                    c = dem.setdefault((he, phia, t), [0, 0, 0, 0])
                    c[0] += dung; c[1] += 1; c[2] += dung and nd; c[3] += nd
                p = pr.setdefault((he, phia), [0, 0, 0])
                for i, v in enumerate(k["dieu_kien_pr"]):
                    p[i] += v
            if kq["tai_lieu"] is not None:
                bo_sot[he][0] += 1
                bo_sot[he][1] += kq["bo_sot"]
                bo_sot[he][2] += kq["bi_neo_loai"]
            bo_sot[he][3] += kq.get("ngoai_truy_hoi", False)
    return dem, pr, bo_sot


def phan_tram(d, t):
    return f"{d}/{t} ({100 * d / t:.1f}%)".replace(".", ",") if t else f"{d}/{t} (-)"


def bang_md(dem, so_nd):
    dong = ["| Trường | " + " | ".join(f"{TEN_PHIA[p]} {h}" for p in PHIA for h, _ in HE) + " |", "|---|" + "---|" * 4]
    for t in TRUONG:
        o = []
        for p in PHIA:
            for h, _ in HE:
                c = dem.get((h, p, t), [0, 0, 0, 0])
                o.append(phan_tram(c[2], c[3]) if so_nd else phan_tram(c[0], c[1]))
        dong.append(f"| {TEN_TRUONG[t]} | " + " | ".join(o) + " |")
    return dong


def bao_cao_md(dap_an_duong, tep_trich_xuat, so_cau, thieu, cac, ca_nhap, buoc=BUOC_MAC_DINH, tinh_ngoai_truy_hoi=False, o_sua=None):
    """o_sua: (số ô người dò sửa, số câu có ô sửa) so với bản nháp, hoặc None khi đáp án không ghi o_sua."""
    dem, pr, bo_sot = tong_hop(cac)
    md = [f"# Độ đúng trích xuất bảy trường ({buoc})", ""]
    md += [f"- Đáp án: `{dap_an_duong}`, {so_cau} câu" + (" (tính cả dòng chưa dò: --ca-nhap)" if ca_nhap else " (chỉ dòng da_do = true)") + ".",
           "- Trích xuất: " + ", ".join(f"`{t}`" for t in tep_trich_xuat) + ".",
           "- P = xu_ly_lai đầy đủ (neo nguồn, kiểm tra đầy đủ); P-NN = xu_ly_lai(neo_nguon=False, kiem_day_du=False)."]
    if o_sua is not None:
        md.append(f"- Người dò sửa {o_sua[0]} ô ở {o_sua[1]}/{so_cau} câu so với bản nháp AI (đáp án dựa trên bản nháp: giới hạn thiên lệch neo).")
    if thieu:
        md.append(f"- Không có bản ghi trích xuất cho {len(thieu)} câu của đáp án (bỏ qua): " + ", ".join(thieu) + ".")
    cach_ngoai = ("vẫn chấm, tính như bỏ sót (mọi trường sai; cách tính --tinh-ngoai-truy-hoi)" if tinh_ngoai_truy_hoi else
                  "không chấm (lỗi truy hồi, đếm riêng ở mục bỏ sót)")
    md += ["", "Mỗi ô bảng: đúng/tổng (tỉ lệ). Phía tài liệu: câu không có bằng chứng không có phiếu tài liệu; đoạn của đáp án nằm ngoài các "
           f"đoạn truy hồi thì {cach_ngoai}; mục bỏ sót tính sai mọi trường. Mục ghép theo đoạn và giá "
           "trị, nên ô 5 phía tài liệu chỉ sai ở mục bỏ sót.", "",
           "## Bảng 1. Trên mọi ô", ""] + bang_md(dem, False)
    md += ["", "## Bảng 2. Chỉ ô có nội dung (đáp án hoặc đầu ra khác rỗng)", ""] + bang_md(dem, True)
    md += ["", "## Điều kiện 7a theo cặp (khóa, giá trị)", "", "| Phía | Phiên bản | Precision | Recall |", "|---|---|---|---|"]
    for p in PHIA:
        for h, _ in HE:
            k, r, d = pr.get((h, p), [0, 0, 0])
            md.append(f"| {TEN_PHIA[p]} | {h} | {phan_tram(k, r)} | {phan_tram(k, d)} |")
    md += ["", "## Mục tài liệu bỏ sót", "",
           "| Phiên bản | Mục được chấm | Bỏ sót | Trong đó neo nguồn loại | Ngoài truy hồi "
           + ("(đã tính vào bỏ sót)" if tinh_ngoai_truy_hoi else "(không chấm)") + " |", "|---|---|---|---|---|"]
    for h, _ in HE:
        n, b, nl, nt = bo_sot[h]
        md.append(f"| {h} | {n} | {phan_tram(b, n)} | {nl} | {nt} |")
    ngoai = [id_ for id_, kq in cac[HE[0][0]] if kq.get("ngoai_truy_hoi")]
    if ngoai:
        md += ["", "Ngoài truy hồi: " + ", ".join(ngoai) + "."]
    md += ["", "## Danh sách ô sai", "", "Dạng: `mã · phía · trường: đáp án | đầu ra`. Ô gộp 7 và cả phiếu không liệt kê (suy ra từ các ô trên).", ""]
    for h, _ in HE:
        md += [f"### {h}", ""]
        sai = 0
        for id_, kq in cac[h]:
            for o in cac_o(kq, id_, h):
                if not o["dung"] and o["truong"] in TRUONG_GOC:
                    sai += 1
                    md.append(f"- {id_} · {TEN_PHIA[o['phia']].lower()} · {TEN_TRUONG[o['truong']]}: {hien(o['dap_an'])} | {hien(o['dau_ra'])}")
        md += [f"(tổng {sai} ô sai)", ""]
    return "\n".join(md) + "\n"


def ghi_csv(duong, cac):
    with open(duong, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "phia", "he", "truong", "dung_sai", "dap_an", "dau_ra", "co_noi_dung"])
        for h, ds in cac.items():
            for id_, kq in ds:
                for o in cac_o(kq, id_, h):
                    w.writerow([o["id"], o["phia"], o["he"], o["truong"], "dung" if o["dung"] else "sai", hien(o["dap_an"]),
                                hien(o["dau_ra"]), int(o["co_noi_dung"])])


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Đo độ đúng trích xuất bảy trường của P so với đáp án gán tay (offline).")
    ap.add_argument("--dap-an", type=Path, required=True, help="đáp án JSONL (định dạng dinh_dang_trich_xuat_tay.md)")
    ap.add_argument("--trich-xuat", type=Path, nargs="+", default=list(TEP_MAC_DINH), help="tệp kết quả trích xuất JSONL (mặc định thu và chinh GPT-OSS)")
    ap.add_argument("--ra", type=Path, required=True, help="thư mục ghi do_dung_trich_xuat.md và .csv")
    ap.add_argument("--ca-nhap", action="store_true", help="tính cả dòng da_do = false (chạy thử)")
    ap.add_argument("--buoc", default=BUOC_MAC_DINH, help="bước ghi trong ngoặc ở tiêu đề báo cáo")
    ap.add_argument("--tinh-ngoai-truy-hoi", action="store_true",
                    help="mục tài liệu nằm ngoài truy hồi vẫn chấm, tính như bỏ sót (mặc định: không chấm, đếm riêng)")
    args = ap.parse_args(argv)
    dap_an = [d for d in doc_jsonl(args.dap_an) if args.ca_nhap or d.get("da_do") is True]
    goc = {}
    for tep in args.trich_xuat:
        for b in doc_jsonl(tep):
            goc.setdefault(b["id"], b)
    thieu = [d["id"] for d in dap_an if d["id"] not in goc]
    dap_an = [d for d in dap_an if d["id"] in goc]
    if not dap_an:
        sys.exit("không có câu nào để chấm (đáp án chưa có dòng da_do = true? thử --ca-nhap)")
    cac = {h: [] for h, _ in HE}
    for d in dap_an:
        for h, tuy in HE:
            ban_ghi = tx.xu_ly_lai(goc[d["id"]], **tuy)
            cac[h].append((d["id"], cham_cau(d, ban_ghi, args.tinh_ngoai_truy_hoi)))
    o_sua = None
    if any("o_sua" in d for d in dap_an):
        o_sua = (sum(len(d.get("o_sua") or []) for d in dap_an), sum(1 for d in dap_an if d.get("o_sua")))
    args.ra.mkdir(parents=True, exist_ok=True)
    (args.ra / "do_dung_trich_xuat.md").write_text(
        bao_cao_md(args.dap_an, args.trich_xuat, len(dap_an), thieu, cac, args.ca_nhap, args.buoc, args.tinh_ngoai_truy_hoi, o_sua),
        encoding="utf-8", newline="\n")
    ghi_csv(args.ra / "do_dung_trich_xuat.csv", cac)
    dem, _, bo_sot = tong_hop(cac)
    print(f"đã chấm {len(dap_an)} câu ({len(thieu)} câu thiếu bản ghi trích xuất), ghi {args.ra}")
    for h, _ in HE:
        print(h, "cả phiếu đúng:", ", ".join(f"{TEN_PHIA[p]} {phan_tram(*dem[(h, p, 'ca_phieu')][:2])}" for p in PHIA if (h, p, "ca_phieu") in dem),
              f"| tài liệu bỏ sót {bo_sot[h][1]}/{bo_sot[h][0]}, ngoài truy hồi {bo_sot[h][3]}")


if __name__ == "__main__":
    main()
