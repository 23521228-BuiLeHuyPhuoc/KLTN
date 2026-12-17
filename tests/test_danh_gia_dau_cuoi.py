"""Test scripts/danh_gia_dau_cuoi.py trên dữ liệu tự tạo (không mở tệp nhãn thật)."""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import danh_gia_dau_cuoi as dc  # noqa: E402


def _ghi(duong, ds):
    duong.write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in ds), encoding="utf-8")
    return duong


def _gt(so, dv="gio"):
    return {"gia_tri": so, "don_vi": dv}


def _doc_csv(duong):
    return list(csv.DictReader(open(duong, encoding="utf-8")))


def test_ghep_cham_va_dem(tmp_path):
    tay = [
        {"id": "tb-1", "ma_qc": "qc-a", "thuoc_tinh": "thoi_luong_pin", "gia_tri": _gt(30.0), "tuyen_bo": "x"},
        {"id": "tb-2", "ma_qc": "qc-a", "thuoc_tinh": "sac_nhanh", "gia_tri": _gt(50.0, "phan_tram"), "tuyen_bo": "x"},
        {"id": "tb-3", "ma_qc": "qc-b", "thuoc_tinh": "thoi_luong_pin", "gia_tri": _gt(20.0), "tuyen_bo": "x"},
        {"id": "tb-4", "ma_qc": "qc-b", "thuoc_tinh": "do_sang", "gia_tri": _gt(2000.0, "nit"), "tuyen_bo": "x"},
    ]
    td = [
        {"id": "td-00001", "ma_qc": "qc-a", "thuoc_tinh_du_kien": "thoi_luong_pin", "gia_tri": _gt(30.0), "tuyen_bo": "x"},
        {"id": "td-00002", "ma_qc": "qc-a", "thuoc_tinh_du_kien": "sac_nhanh", "gia_tri": _gt(50.0, "phan_tram"), "tuyen_bo": "x"},
        {"id": "td-00003", "ma_qc": "qc-b", "thuoc_tinh_du_kien": "thoi_luong_pin", "gia_tri": _gt(20.0), "tuyen_bo": "x"},
        # cùng bài nhưng khác giá trị: không ghép, tb-4 thành câu sót
        {"id": "td-00004", "ma_qc": "qc-b", "thuoc_tinh_du_kien": "do_sang", "gia_tri": _gt(3000.0, "nit"), "tuyen_bo": "x"},
    ]
    nhan = [{"id": "tb-1", "nhan": "DUNG"}, {"id": "tb-2", "nhan": "LECH"}, {"id": "tb-3", "nhan": "SAI"},
            {"id": "tb-4", "nhan": "LECH"}]
    p_td = [{"id": "td-00001", "nhan": "DUNG"}, {"id": "td-00002", "nhan": "DUNG"}, {"id": "td-00003", "nhan": "SAI"},
            {"id": "td-00004", "nhan": "CHUA_DU"}]
    p_tay = [{"id": "tb-1", "nhan": "DUNG"}, {"id": "tb-2", "nhan": "LECH"}, {"id": "tb-3", "nhan": "SAI"},
             {"id": "tb-4", "nhan": "LECH"}]
    ra = tmp_path / "ra"
    rc = dc.main(["--tu-dong", str(_ghi(tmp_path / "td.jsonl", td)), "--tach-tay", str(_ghi(tmp_path / "tay.jsonl", tay)),
                  "--nhan", str(_ghi(tmp_path / "nhan.jsonl", nhan)), "--p-dau-cuoi", str(_ghi(tmp_path / "ptd.jsonl", p_td)),
                  "--p-tach-tay", str(_ghi(tmp_path / "ptay.jsonl", p_tay)), "--ra", str(ra), "--n-bootstrap", "50"])
    assert rc == 0
    dong = {d["ban"]: d for d in _doc_csv(ra / "dau_cuoi.csv")}
    a = dong["P_dau_cuoi_cap_ghep"]
    assert (a["n"], a["far_tu"], a["far_mau"], a["recall_dung_tu"], a["recall_dung_mau"]) == ("3", "1", "2", "1", "1")
    b = dong["P_tach_tay_cung_cau"]
    assert (b["far_tu"], b["far_mau"]) == ("0", "2")
    c = dong["P_dau_cuoi_tinh_ca_cau_sot"]  # tb-4 (LECH) bị sót nên tính là không cảnh báo
    assert (c["n"], c["far_tu"], c["far_mau"]) == ("4", "2", "3")
    dem = {(d["muc"], d["gia_tri"]): d["so"] for d in _doc_csv(ra / "dau_cuoi_dem.csv")}
    assert dem[("so_cap_ghep", "")] == "3"
    assert dem[("so_cap_cung_nhan_P", "")] == "2"
    assert dem[("khong_ghep_theo_nhan_P", "CHUA_DU")] == "1"
    assert dem[("cau_sot_theo_nhan_chuan", "LECH")] == "1"
    nl = {d["nhan_chuan"]: d for d in _doc_csv(ra / "nham_lan_dau_cuoi.csv")}
    assert nl["LECH"]["DUNG"] == "1" and nl["DUNG"]["DUNG"] == "1"


def test_bao_loi_khi_ma_khong_khop(tmp_path):
    import pytest
    td = [{"id": "td-00001", "ma_qc": "qc-a", "thuoc_tinh_du_kien": "t", "gia_tri": _gt(1.0), "tuyen_bo": "x"}]
    tay = [{"id": "tb-1", "ma_qc": "qc-a", "thuoc_tinh": "t", "gia_tri": _gt(1.0), "tuyen_bo": "x"}]
    with pytest.raises(SystemExit):
        dc.main(["--tu-dong", str(_ghi(tmp_path / "td.jsonl", td)), "--tach-tay", str(_ghi(tmp_path / "tay.jsonl", tay)),
                 "--nhan", str(_ghi(tmp_path / "nhan.jsonl", [{"id": "tb-1", "nhan": "DUNG"}])),
                 "--p-dau-cuoi", str(_ghi(tmp_path / "ptd.jsonl", [{"id": "td-99999", "nhan": "DUNG"}])),
                 "--p-tach-tay", str(_ghi(tmp_path / "ptay.jsonl", [{"id": "tb-1", "nhan": "DUNG"}])), "--ra", str(tmp_path / "ra")])
