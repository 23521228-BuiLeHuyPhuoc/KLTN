import csv
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def nap(ten, duong):
    spec = importlib.util.spec_from_file_location(ten, ROOT / duong)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


dd = nap("do_dung_trich_xuat", "scripts/do_dung_trich_xuat.py")
WATCH, PHONE, BUDS = "dh-apple-watchse3", "dt-apple-iphone17", "tn-samsung-buds3pro"
CAU = "Apple Watch SE 3 có pin 18 giờ"
DK_PIN = {"phien_ban": "gps", "hoat_dong": "su_dung_binh_thuong"}


def phieu(thuoc_tinh="thoi_luong_pin", gia_tri=18, don_vi="gio", dieu_kien=None, kieu="toi_da", khac=(), san_pham=WATCH, **kw):
    """Phiếu đáp án (đủ khóa)."""
    return {"san_pham": san_pham, "thuoc_tinh": thuoc_tinh, "gia_tri": gia_tri, "don_vi": don_vi,
            "dieu_kien": dict(DK_PIN if dieu_kien is None else dieu_kien), "dieu_kien_khac": list(khac), "kieu_gia_tri": kieu,
            "cum_kieu": None, **kw}


def muc(ma_doan=None, ma_mau=WATCH, **kw):
    """Mục đầu ra của P (sau hậu xử lý); mặc định giống phiếu() để khớp hết."""
    m = {"ma_doan": ma_doan, "san_pham_ma": ma_mau, "khac_san_pham": False, "thuoc_tinh": "thoi_luong_pin", "gia_tri": 18.0, "don_vi": "gio",
         "dieu_kien": dict(DK_PIN), "dieu_kien_khac": [], "kieu_gia_tri": "toi_da", "xung_dot": {}}
    m.update(kw)
    return m


def ban_ghi(tuyen_bo=None, bang_chung=(), bi_loai=(), ma_mau=WATCH, chu=CAU):
    return {"id": "tb-x", "ma_mau": ma_mau, "chu_tuyen_bo": chu, "tuyen_bo": tuyen_bo if tuyen_bo is not None else muc(),
            "bang_chung": list(bang_chung), "bang_chung_bi_loai": list(bi_loai)}


def dap_an(tuyen_bo=None, bang_chung=None):
    return {"id": "tb-x", "tuyen_bo": tuyen_bo or phieu(), "bang_chung": bang_chung, "da_do": True}


def bc(**kw):
    return phieu(ma_doan="dh-apple-watchse3#008", dong="Pin 18 giờ", **kw)


def dung(kq, *truong):
    return {t: kq[t][0] for t in truong}


# ---------- Khớp hết ----------

def test_khop_het_ca_hai_phia():
    kq = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bang_chung=[muc("dh-apple-watchse3#008")]))
    for phia in dd.PHIA:
        assert all(kq[phia][t][0] for t in dd.TRUONG), (phia, {t: kq[phia][t] for t in dd.TRUONG if not kq[phia][t][0]})
    tb = kq["tuyen_bo"]
    assert tb["phien_ban"][1] and tb["dieu_kien"][1] and tb["kieu_gia_tri"][1]   # có nội dung
    assert not tb["bo_phan"][1] and not tb["dieu_kien_khac"][1]                    # trống ở cả hai bên
    assert tb["dieu_kien_pr"] == (1, 1, 1) and not kq["bo_sot"]


def test_cau_khong_co_bang_chung_chi_co_phia_tuyen_bo():
    kq = dd.cham_cau(dap_an(), ban_ghi())
    assert kq["tai_lieu"] is None and not kq["bo_sot"]


# ---------- Sai giá trị ----------

def test_gia_tri_trong_mot_phan_tram_la_dung_ngoai_thi_sai():
    assert dd.cham_cau(dap_an(), ban_ghi(muc(gia_tri=18.1)))["tuyen_bo"]["gia_tri"][0]            # 0,55%
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(gia_tri=20.0, don_vi="phut", thuoc_tinh="sac_nhanh")))["tuyen_bo"]
    assert dung(kq, "gia_tri", "don_vi", "thuoc_tinh") == {"gia_tri": False, "don_vi": False, "thuoc_tinh": False}
    assert kq["gia_tri"][2:] == (18, 20.0) and not kq["ca_phieu"][0]
    # giá trị đáp án 0 và rỗng
    assert dd.gia_tri_bang(0, 0) and dd.gia_tri_bang(None, None) and not dd.gia_tri_bang(None, 0) and not dd.gia_tri_bang(1, None)


def test_chon_muc_theo_gia_tri_nen_gia_tri_sai_la_bo_sot():
    kq = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bang_chung=[muc("dh-apple-watchse3#008", gia_tri=20.0)]))
    assert kq["bo_sot"] and not any(kq["tai_lieu"][t][0] for t in dd.TRUONG)


# ---------- Sai điều kiện ----------

def test_sai_dieu_kien_chi_anh_huong_o_dieu_kien_va_phien_ban_rieng():
    sai = muc(dieu_kien={"phien_ban": "gps", "hoat_dong": "tap_luyen"})
    kq = dd.cham_cau(dap_an(), ban_ghi(sai))["tuyen_bo"]
    assert dung(kq, "phien_ban", "dieu_kien", "dieu_kien_gop", "ca_phieu") == {"phien_ban": True, "dieu_kien": False, "dieu_kien_gop": False,
                                                                              "ca_phieu": False}
    assert kq["dieu_kien_pr"] == (0, 1, 1)
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(dieu_kien={"phien_ban": "gps_cellular", "hoat_dong": "su_dung_binh_thuong"})))["tuyen_bo"]
    assert dung(kq, "phien_ban", "dieu_kien") == {"phien_ban": False, "dieu_kien": True}
    # thiếu khóa, thừa khóa
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(dieu_kien={"phien_ban": "gps"})))["tuyen_bo"]
    assert not kq["dieu_kien"][0] and kq["dieu_kien_pr"] == (0, 0, 1)
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(dieu_kien={**DK_PIN, "che_do_nguon": "thuong"})))["tuyen_bo"]
    assert not kq["dieu_kien"][0] and kq["dieu_kien_pr"] == (1, 2, 1)


def test_dieu_kien_dang_so_trong_mot_phan_tram_va_cung_don_vi():
    dap = dap_an(phieu("sac_nhanh", 45, "phut", {"moc_phan_tram": {"so": 80, "don_vi": "phan_tram"}}))
    tot = muc(thuoc_tinh="sac_nhanh", gia_tri=45.0, don_vi="phut", dieu_kien={"moc_phan_tram": {"so": 80.5, "don_vi": "phan_tram"}})
    assert dd.cham_cau(dap, ban_ghi(tot))["tuyen_bo"]["dieu_kien"][0]
    lech = {**tot, "dieu_kien": {"moc_phan_tram": {"so": 80, "don_vi": "gio"}}}
    assert not dd.cham_cau(dap, ban_ghi(lech))["tuyen_bo"]["dieu_kien"][0]
    xa = {**tot, "dieu_kien": {"moc_phan_tram": {"so": 90, "don_vi": "phan_tram"}}}
    assert not dd.cham_cau(dap, ban_ghi(xa))["tuyen_bo"]["dieu_kien"][0]


def test_dieu_kien_khac_chi_xet_co_hay_khong():
    dap = dap_an(phieu(khac=["mọi điều kiện ánh sáng"]))
    co = muc(dieu_kien_khac=[{"loai": "dieu_kien_do", "cum": "chữ khác hẳn", "trich": "t"}])
    assert dd.cham_cau(dap, ban_ghi(co))["tuyen_bo"]["dieu_kien_khac"][0]
    kq = dd.cham_cau(dap, ban_ghi(muc()))["tuyen_bo"]
    assert not kq["dieu_kien_khac"][0] and kq["dieu_kien_khac"][1] and not kq["dieu_kien_gop"][0]


def test_kieu_gia_tri_none_tinh_la_khong_neu():
    kq = dd.cham_cau(dap_an(phieu(kieu="khong_neu")), ban_ghi(muc(kieu_gia_tri=None)))["tuyen_bo"]
    assert kq["kieu_gia_tri"][0] and not kq["kieu_gia_tri"][1]
    kq = dd.cham_cau(dap_an(phieu(kieu="dien_hinh")), ban_ghi(muc(kieu_gia_tri="toi_da")))["tuyen_bo"]
    assert not kq["kieu_gia_tri"][0] and kq["kieu_gia_tri"][1]


# ---------- Bỏ sót ----------

def test_bo_sot_moi_truong_sai_va_dem_rieng_neo_nguon_loai():
    kq = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi())
    tl = kq["tai_lieu"]
    assert kq["bo_sot"] and not kq["bi_neo_loai"]
    assert not any(tl[t][0] for t in dd.TRUONG) and all(tl[t][1] for t in dd.TRUONG)   # kể cả ô trống ở cả hai bên
    assert tl["gia_tri"][2:] == (18, "(bỏ sót)") and tl["dieu_kien_pr"] == (0, 0, 1)
    loai = {"chi_so": 0, "ma_doan": "dh-apple-watchse3#008", "ly_do": ["trich_khong_co_trong_nguon"], "gia_tri": {"chu": "18", "don_vi": "giờ", "trich": "x"}}
    assert dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bi_loai=[loai]))["bi_neo_loai"]
    assert not dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bi_loai=[{**loai, "ma_doan": "dh-apple-watchse3#001"}]))["bi_neo_loai"]
    assert not dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bi_loai=[{**loai, "gia_tri": {"chu": "99"}}]))["bi_neo_loai"]
    assert dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bi_loai=[{**loai, "gia_tri": {"chu": "1.800"}}]))["bi_neo_loai"] is False
    assert dd.so_tu_chu("3.000 nit") == [3000.0, 3.0] and dd.so_tu_chu("13,19") == [13.19]


def test_chon_muc_khop_nhieu_truong_nhat():
    dap = dap_an(bang_chung=bc(kieu="toi_da"))
    xau = muc("dh-apple-watchse3#008", kieu_gia_tri="dien_hinh", dieu_kien={})
    tot = muc("dh-apple-watchse3#008")
    kq = dd.cham_cau(dap, ban_ghi(bang_chung=[xau, tot, {**tot, "kieu_gia_tri": "khang_dinh"}]))
    assert not kq["bo_sot"] and kq["tai_lieu"]["ca_phieu"][0]
    khac_doan = muc("dh-apple-watchse3#009")
    assert dd.cham_cau(dap, ban_ghi(bang_chung=[khac_doan]))["bo_sot"]                # khác ma_doan thì không ghép


def test_sai_thong_so_van_ghep_theo_doan_va_gia_tri():
    """Mục cùng đoạn, cùng giá trị nhưng sai thuộc tính vẫn ghép: sai ở ô 4, không thành bỏ sót."""
    kq = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bang_chung=[muc("dh-apple-watchse3#008", thuoc_tinh="sac_nhanh")]))
    assert not kq["bo_sot"] and not kq["tai_lieu"]["thuoc_tinh"][0] and kq["tai_lieu"]["gia_tri"][0]


def test_doan_ngoai_truy_hoi_khong_cham_phia_tai_lieu(tmp_path):
    """Đoạn của đáp án không nằm trong ban_ghi["doan"] là lỗi truy hồi: không chấm phía tài liệu, đếm riêng."""
    ghi = ban_ghi(bang_chung=[muc("dh-apple-watchse3#009")]) | {"doan": ["dh-apple-watchse3#009", "dh-apple-watchse3#001"]}
    kq = dd.cham_cau(dap_an(bang_chung=bc()), ghi)
    assert kq["ngoai_truy_hoi"] and kq["tai_lieu"] is None and not kq["bo_sot"]
    assert kq["tuyen_bo"]["ca_phieu"][0]                                                   # phía tuyên bố vẫn chấm
    trong = dd.cham_cau(dap_an(bang_chung=bc()), ghi | {"doan": ["dh-apple-watchse3#008"]})
    assert not trong["ngoai_truy_hoi"] and trong["bo_sot"]                                 # có trong truy hồi mà không trích: bỏ sót
    cac = {"P": [("tb-1", kq), ("tb-2", trong)], "P-NN": [("tb-1", kq), ("tb-2", trong)]}
    dem, _, bo_sot = dd.tong_hop(cac)
    assert bo_sot["P"] == [1, 1, 0, 1] and dem[("P", "tai_lieu", "ca_phieu")][1] == 1
    md = dd.bao_cao_md(Path("d.jsonl"), [Path("a.jsonl")], 2, [], cac, False)
    assert "| P | 1 | 1/1 (100,0%) | 0 | 1 |" in md and "Ngoài truy hồi: tb-1." in md
    assert md.startswith("# Độ đúng trích xuất bảy trường (Bước 28, việc 28.3)") and "Người dò sửa" not in md
    # cách tính thứ hai: mục ngoài truy hồi vẫn chấm, tính như bỏ sót
    kq2 = dd.cham_cau(dap_an(bang_chung=bc()), ghi, tinh_ngoai_truy_hoi=True)
    assert kq2["ngoai_truy_hoi"] and kq2["bo_sot"] and not kq2["tai_lieu"]["ca_phieu"][0] and not kq2["tai_lieu"]["gia_tri"][0]
    assert kq2["tuyen_bo"]["ca_phieu"][0]
    cac2 = {"P": [("tb-1", kq2), ("tb-2", trong)], "P-NN": [("tb-1", kq2), ("tb-2", trong)]}
    dem2, _, bo_sot2 = dd.tong_hop(cac2)
    assert bo_sot2["P"] == [2, 2, 0, 1] and dem2[("P", "tai_lieu", "ca_phieu")][1] == 2
    md2 = dd.bao_cao_md(Path("d.jsonl"), [Path("a.jsonl")], 2, [], cac2, False, "Bước 38", True, (0, 0))
    assert md2.startswith("# Độ đúng trích xuất bảy trường (Bước 38)") and "tính như bỏ sót" in md2
    assert "| P | 2 | 2/2 (100,0%) | 0 | 1 |" in md2 and "Người dò sửa 0 ô ở 0/2 câu" in md2


# ---------- Mã IP ----------

def phieu_ip(gia_tri, ma_mau=PHONE):
    return phieu("khang_nuoc", gia_tri, None, {}, "khong_neu", san_pham=ma_mau)


def muc_ip(gia_tri, ma_doan=None, ma_mau=PHONE):
    return muc(ma_doan, ma_mau, thuoc_tinh="khang_nuoc", gia_tri=gia_tri, don_vi=None, dieu_kien={}, kieu_gia_tri="khong_neu")


def test_ma_ip_so_dict():
    ip68, ipx4 = {"bui": 6, "nuoc": 8}, {"bui": None, "nuoc": 4}
    ghi = lambda tb: ban_ghi(tb, ma_mau=PHONE, chu="iPhone 17 chống nước IP68")
    assert dd.cham_cau(dap_an(phieu_ip(ip68)), ghi(muc_ip(ip68)))["tuyen_bo"]["gia_tri"][0]
    assert dd.cham_cau(dap_an(phieu_ip(ipx4)), ghi(muc_ip(ipx4)))["tuyen_bo"]["gia_tri"][0]
    for sai in ({"bui": 6, "nuoc": 7}, {"bui": None, "nuoc": 8}, 68.0, None):
        assert not dd.cham_cau(dap_an(phieu_ip(ip68)), ghi(muc_ip(sai)))["tuyen_bo"]["gia_tri"][0]
    # phía tài liệu: mục chỉ ghép khi mã IP bằng nhau; IP sai thì bỏ sót, và nhận ra là bị neo nguồn loại khi chữ gốc đọc ra đúng
    dap = dap_an(phieu_ip(ip68), phieu_ip(ip68, PHONE) | {"ma_doan": "dt-apple-iphone17#016", "dong": "IP68"})
    kq = dd.cham_cau(dap, ghi(muc_ip(ip68)) | {"bang_chung": [muc_ip(ip68, "dt-apple-iphone17#016")]})
    assert not kq["bo_sot"] and kq["tai_lieu"]["gia_tri"][0]
    kq = dd.cham_cau(dap, ghi(muc_ip(ip68)) | {"bang_chung": [muc_ip({"bui": 6, "nuoc": 7}, "dt-apple-iphone17#016")]})
    assert kq["bo_sot"]
    loai = {"ma_doan": "dt-apple-iphone17#016", "gia_tri": {"chu": "IP68"}}
    kq = dd.cham_cau(dap, ghi(muc_ip(ip68)) | {"bang_chung_bi_loai": [loai]})
    assert kq["bo_sot"] and kq["bi_neo_loai"]


# ---------- xung_dot ----------

def test_khoa_trong_xung_dot_tinh_sai_cho_khoa_do():
    xd = {"hoat_dong": ["tap_luyen", "su_dung_binh_thuong"]}
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(dieu_kien={"phien_ban": "gps"}, xung_dot=xd)))["tuyen_bo"]
    assert not kq["dieu_kien"][0] and kq["phien_ban"][0] and kq["dieu_kien_pr"] == (0, 0, 1)
    assert "xung_dot:hoat_dong" in kq["dieu_kien"][3]
    # đáp án không có khóa đó mà đầu ra báo xung đột: vẫn sai
    dap = dap_an(phieu(dieu_kien={"phien_ban": "gps"}))
    assert not dd.cham_cau(dap, ban_ghi(muc(dieu_kien={"phien_ban": "gps"}, xung_dot=xd)))["tuyen_bo"]["dieu_kien"][0]
    # khóa phiên bản trong xung_dot làm sai ô 2 chứ không phải 7a
    kq = dd.cham_cau(dap_an(), ban_ghi(muc(dieu_kien={"hoat_dong": "su_dung_binh_thuong"}, xung_dot={"phien_ban": ["gps", "gps_cellular"]})))["tuyen_bo"]
    assert dung(kq, "phien_ban", "dieu_kien") == {"phien_ban": False, "dieu_kien": True}


# ---------- Sản phẩm, bộ phận, lỗi ----------

def test_san_pham_khac_va_none_phia_tai_lieu():
    dap = dap_an(phieu(san_pham="khac:Apple Watch Ultra"))
    kq = dd.cham_cau(dap, ban_ghi(muc(ma_mau="dh-apple-watchultra")))["tuyen_bo"]
    assert kq["san_pham"][0]
    assert not dd.cham_cau(dap, ban_ghi(muc()))["tuyen_bo"]["san_pham"][0]
    assert not dd.cham_cau(dap_an(), ban_ghi(muc(ma_mau="dh-apple-watchultra")))["tuyen_bo"]["san_pham"][0]
    # phía tài liệu: san_pham_ma None là mẫu của bản ghi; khac_san_pham True là sản phẩm khác
    d2 = dap_an(bang_chung=bc())
    assert dd.cham_cau(d2, ban_ghi(bang_chung=[muc("dh-apple-watchse3#008", ma_mau=None)]))["tai_lieu"]["san_pham"][0]
    kq = dd.cham_cau(d2, ban_ghi(bang_chung=[muc("dh-apple-watchse3#008", ma_mau=None, khac_san_pham=True)]))["tai_lieu"]
    assert not kq["san_pham"][0]


def test_bo_phan_theo_loai_cua_thuoc_tinh():
    ghi = lambda tb: ban_ghi(tb, ma_mau=BUDS, chu="Galaxy Buds3 Pro chống nước IP57")
    dap = dap_an(phieu_ip({"bui": 5, "nuoc": 7}, BUDS) | {"dieu_kien": {"bo_phan": "tai_nghe", "do_sau": {"so": 1.0, "don_vi": "m"}}})
    tot = muc_ip({"bui": 5, "nuoc": 7}, None, BUDS) | {"dieu_kien": {"bo_phan": "tai_nghe", "do_sau": {"so": 1.0, "don_vi": "m"}}}
    kq = dd.cham_cau(dap, ghi(tot))["tuyen_bo"]
    assert dung(kq, "bo_phan", "phien_ban", "dieu_kien") == {"bo_phan": True, "phien_ban": True, "dieu_kien": True}
    assert kq["bo_phan"][1] and not kq["phien_ban"][1]
    kq = dd.cham_cau(dap, ghi({**tot, "dieu_kien": {"bo_phan": "hop_sac", "do_sau": {"so": 1.0, "don_vi": "m"}}}))["tuyen_bo"]
    assert dung(kq, "bo_phan", "dieu_kien") == {"bo_phan": False, "dieu_kien": True}


def test_tuyen_bo_loi_moi_o_sai():
    b = ban_ghi()
    b["tuyen_bo"] = None
    kq = dd.cham_cau(dap_an(), b)["tuyen_bo"]
    assert not kq["ca_phieu"][0] and not kq["thuoc_tinh"][0] and not kq["gia_tri"][0]


# ---------- Tổng hợp, báo cáo, tệp ra ----------

def test_tong_hop_ty_le_va_bao_cao(tmp_path):
    tot = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(bang_chung=[muc("dh-apple-watchse3#008")]))
    xau = dd.cham_cau(dap_an(bang_chung=bc()), ban_ghi(muc(gia_tri=20.0)))
    cac = {"P": [("tb-1", tot), ("tb-2", xau)], "P-NN": [("tb-1", tot), ("tb-2", tot)]}
    dem, pr, bo_sot = dd.tong_hop(cac)
    assert dem[("P", "tuyen_bo", "gia_tri")] == [1, 2, 1, 2]
    assert dem[("P", "tuyen_bo", "phien_ban")] == [2, 2, 2, 2]
    assert dem[("P", "tai_lieu", "ca_phieu")] == [1, 2, 1, 2]
    assert bo_sot["P"] == [2, 1, 0, 0] and bo_sot["P-NN"] == [2, 0, 0, 0]
    assert pr[("P", "tuyen_bo")] == [2, 2, 2] and pr[("P", "tai_lieu")] == [1, 1, 2]
    assert dd.phan_tram(1, 3) == "1/3 (33,3%)" and dd.phan_tram(0, 0) == "0/0 (-)"
    md = dd.bao_cao_md(Path("dap_an.jsonl"), [Path("a.jsonl")], 2, ["tb-9"], cac, False)
    assert "## Bảng 1. Trên mọi ô" in md and "## Bảng 2." in md and "| 5 Giá trị | 1/2 (50,0%)" in md
    assert "- tb-2 · tuyên bố · 5 Giá trị: 18 | 20.0" in md and "tb-9" in md and "(tổng 0 ô sai)" in md.split("### P-NN")[1]
    dd.ghi_csv(tmp_path / "ra.csv", cac)
    with open(tmp_path / "ra.csv", encoding="utf-8-sig", newline="") as f:
        dong = list(csv.DictReader(f))
    assert len(dong) == 2 * 2 * 2 * len(dd.TRUONG) and {d["he"] for d in dong} == {"P", "P-NN"}
    sai = [d for d in dong if d["id"] == "tb-2" and d["phia"] == "tuyen_bo" and d["he"] == "P" and d["truong"] == "gia_tri"][0]
    assert (sai["dung_sai"], sai["dap_an"], sai["dau_ra"]) == ("sai", "18", "20.0")


def test_main_tren_tep_trich_xuat_that(tmp_path):
    tep = dd.TEP_MAC_DINH[0]
    if not tep.is_file():
        pytest.skip("không có tệp trích xuất")
    goc = dd.doc_jsonl(tep)[0]
    dap = [{"id": goc["id"], "tuyen_bo": phieu(san_pham=goc["ma_mau"]), "bang_chung": None, "da_do": False},
           {"id": "tb-khong-co", "tuyen_bo": phieu(), "bang_chung": None, "da_do": True}]
    (tmp_path / "dap_an.jsonl").write_text("\n".join(json.dumps(d, ensure_ascii=False) for d in dap), encoding="utf-8")
    with pytest.raises(SystemExit):   # chưa có dòng da_do = true có bản ghi: không có gì để chấm
        dd.main(["--dap-an", str(tmp_path / "dap_an.jsonl"), "--trich-xuat", str(tep), "--ra", str(tmp_path / "ra")])
    dd.main(["--dap-an", str(tmp_path / "dap_an.jsonl"), "--trich-xuat", str(tep), "--ra", str(tmp_path / "ra"), "--ca-nhap"])
    md = (tmp_path / "ra/do_dung_trich_xuat.md").read_text(encoding="utf-8")
    assert "| 5 Giá trị |" in md and "tb-khong-co" in md and (tmp_path / "ra/do_dung_trich_xuat.csv").is_file()
