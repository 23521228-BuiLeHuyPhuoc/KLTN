"""Bước 37: scripts/do_nhay_mac_dinh.py chỉ đổi đúng một khóa hieu_thong_thuong trong bộ nhớ, không chạm tệp cấu hình."""
import importlib.util
from pathlib import Path

from kiemchung import cau_hinh, trich_xuat as tx

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("do_nhay_mac_dinh", ROOT / "scripts/do_nhay_mac_dinh.py")
dn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dn)


def test_bien_the_doi_dung_mot_khoa():
    try:
        for ten, (nhom, tt, khoa, cu, moi) in dn.BIEN_THE.items():
            goc = cau_hinh.doc_cau_hinh(nhom)
            dn.dat_cau_hinh(ten)
            doi = tx.lay_cau_hinh(nhom)
            assert goc["thuoc_tinh"][tt]["hieu_thong_thuong"][khoa] == cu
            assert doi["thuoc_tinh"][tt]["hieu_thong_thuong"][khoa] == moi
            doi["thuoc_tinh"][tt]["hieu_thong_thuong"][khoa] = cu
            assert doi == goc
            assert cau_hinh.doc_cau_hinh(nhom) == goc
    finally:
        tx._CAU_HINH.clear()


def test_goc_xoa_bo_nho_dem():
    try:
        dn.dat_cau_hinh("ky_thuat_so")
        assert "dien_thoai" in tx._CAU_HINH
        dn.dat_cau_hinh("goc")
        assert tx._CAU_HINH == {}
        assert tx.lay_cau_hinh("dien_thoai")["thuoc_tinh"]["zoom"]["hieu_thong_thuong"]["loai_zoom"] == "quang_hoc"
    finally:
        tx._CAU_HINH.clear()
