"""Kiểm scripts/phan_tich_loi.py (Bước 38): chọn mẫu, nhóm theo dấu vết của P, kiểm truy hồi, đọc phân loại tay, bảng đếm."""
import csv
import importlib.util
from pathlib import Path

import pytest

_SPEC = importlib.util.spec_from_file_location("phan_tich_loi", Path(__file__).resolve().parent.parent / "scripts" / "phan_tich_loi.py")
pt = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(pt)


def test_danh_sach_loi_va_chon_mau():
    p = {"a": {"nhan": "DUNG"}, "b": {"nhan": "SAI"}, "c": {"nhan": "LECH"}, "d": {"nhan": "DUNG"}}
    chuan = {"a": {"nhan": "DUNG"}, "b": {"nhan": "DUNG"}, "c": {"nhan": "DUNG"}}   # d không có nhãn chuẩn thì bỏ
    loi = pt.danh_sach_loi(p, chuan)
    assert loi == ["b", "c"]
    assert pt.chon_mau(loi, so=60) == ["b", "c"]   # ít hơn 60 thì lấy hết
    nhieu = [f"tb-{i:05d}" for i in range(100)]
    m1, m2 = pt.chon_mau(nhieu, so=10, seed=7), pt.chon_mau(list(reversed(nhieu)), so=10, seed=7)
    assert m1 == m2 and len(m1) == 10 and m1 == sorted(m1)   # không phụ thuộc thứ tự đầu vào


@pytest.mark.parametrize("rp, rx, ky_vong", [
    ({"dong_d": "D4"}, None, "D4"),
    ({"dong_d": "D1a", "vet": {"nguyen_nhan": {"loai": "mac_dinh", "khoa": ["so_phut_sac"]}}}, None, "khong_co_mac_dinh"),
    ({"dong_d": "D1a", "vet": {"nguyen_nhan": {"loai": "chua_xac_dinh", "cum": "Độ bền", "dieu_kien_la": True}}}, None,
     "dieu_kien_la_tai_lieu"),
    ({"dong_d": "D1a", "vet": {"nguyen_nhan": {"loai": "chua_xac_dinh", "cum": "phát video"}}}, None, "cum_tuyen_bo_chua_hieu"),
    ({"dong_d": "D1a", "vet": {"nguyen_nhan": {"loai": "trich_xuat_that_bai"}}},
     {"bi_loai": [{"phia": "tai_lieu", "truong": "gia_tri", "ly_do": "so_khong_khop"},
                  {"phia": "tuyen_bo", "truong": "gia_tri", "ly_do": "don_vi_khong_khop"}]},
     "trich_xuat_that_bai:don_vi_khong_khop"),
    ({"dong_d": "D1a", "vet": {"nguyen_nhan": {"loai": "trich_xuat_that_bai"}}}, None, "trich_xuat_that_bai"),
])
def test_nhom_tu_dong(rp, rx, ky_vong):
    assert pt.nhom_tu_dong(rp, rx) == ky_vong


def test_truy_hoi_va_nham_vai():
    assert pt.truy_hoi_thieu_het({"bang_chung": ["x#1", "x#2"]}, {"doan": ["x#3", "x#2"]}) is False
    assert pt.truy_hoi_thieu_het({"bang_chung": ["x#1"]}, {"doan": ["x#3"]}) is True
    assert pt.truy_hoi_thieu_het({"bang_chung": []}, {"doan": ["x#3"]}) is None   # Chưa đủ không bằng chứng: không xét
    assert pt.nham_vai_trich_xuat({"tuyen_bo": {"don_vi": "phut"}}, "gio")
    assert not pt.nham_vai_trich_xuat({"tuyen_bo": {"don_vi": "gio"}}, "gio")
    assert not pt.nham_vai_trich_xuat({"tuyen_bo": {"don_vi": "phut"}}, "phut")


def _ghi(tmp_path, dong):
    duong = tmp_path / "pl.csv"
    with open(duong, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=pt.COT_TAY)
        w.writeheader()
        for k, d in enumerate(dong, 1):
            w.writerow({"stt": k, "phia": "tai_lieu", "nhom": "n", "nguon_phu": "", "nghi_nhan_chuan": "", "mo_ta": "", **d})
    return duong


def test_doc_phan_loai_tay_va_bang_dem(tmp_path):
    dong = [{"id": "a", "nguon_goc": "trich_xuat", "loai_loi": "sai_dieu_kien", "nguyen_nhan_dk": "trich_xuat_bo_sot_sai"},
            {"id": "b", "nguon_goc": "quyet_dinh", "loai_loi": "sai_dieu_kien", "nguyen_nhan_dk": "cau_hinh_chua_bao_phu",
             "nghi_nhan_chuan": "co"},
            {"id": "c", "nguon_goc": "trich_xuat", "loai_loi": "thieu_bang_chung", "nguyen_nhan_dk": ""}]
    pl = pt.doc_phan_loai_tay(_ghi(tmp_path, dong), ["c", "b", "a"])
    bang = {(d["chieu"], d["gia_tri"]): d for d in pt.bang_dem(pl)}
    assert bang[("nguon_goc", "trich_xuat")]["so"] == 2 and bang[("nguon_goc", "truy_hoi")]["so"] == 0
    assert bang[("nguon_goc", "trich_xuat")]["ti_le"] == round(2 / 3, 4)
    assert bang[("nguyen_nhan_dk", "cau_hinh_chua_bao_phu")]["so"] == 1
    assert bang[("nguon_goc_va_nguyen_nhan", "trich_xuat/thieu_bang_chung")]["so"] == 1
    assert bang[("nghi_nhan_chuan", "co")]["so"] == 1


@pytest.mark.parametrize("sua, thong_bao", [
    ({"nguon_goc": "cau_hinh"}, "nguon_goc"),
    ({"nguyen_nhan_dk": ""}, "cần nguyen_nhan_dk"),
    ({"loai_loi": "thieu_bang_chung"}, "chỉ ghi cho lỗi điều kiện"),
])
def test_doc_phan_loai_tay_bat_loi(tmp_path, sua, thong_bao):
    d = {"id": "a", "nguon_goc": "trich_xuat", "loai_loi": "sai_dieu_kien", "nguyen_nhan_dk": "trich_xuat_bo_sot_sai", **sua}
    with pytest.raises(ValueError, match=thong_bao):
        pt.doc_phan_loai_tay(_ghi(tmp_path, [d]), ["a"])
    with pytest.raises(ValueError, match="khác mẫu"):
        pt.doc_phan_loai_tay(_ghi(tmp_path, [{"id": "a", "nguon_goc": "trich_xuat", "loai_loi": "thieu_bang_chung",
                                               "nguyen_nhan_dk": ""}]), ["a", "b"])
