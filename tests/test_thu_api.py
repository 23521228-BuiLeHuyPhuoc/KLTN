import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("thu_api", ROOT / "scripts/thu_api.py")
thu_api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(thu_api)

NHOM = {"dt-a": "dien_thoai", "dh-a": "dong_ho", "tn-a": "tai_nghe", "tn-b": "tai_nghe", "dt-k": "dien_thoai"}
CAP = [("qc-tn-b-2", "tn-b"), ("qc-tn-a-9", "tn-a"), ("qc-tn-a-1", "tn-a"), ("qc-dh-a-1", "dh-a"),
       ("qc-dt-a-5", "dt-a"), ("qc-dt-a-2", "dt-a"), ("qc-dt-k-1", "dt-k")]
PT = {"dt-a", "dh-a", "tn-a", "tn-b"}


def test_chon_bai_tat_dinh_moi_nhom_mot_bai():
    ra = thu_api.chon_bai(CAP, NHOM.get, PT)
    assert ra == ["qc-dt-a-2", "qc-dh-a-1", "qc-tn-a-1"]   # bỏ mẫu ngoài tập phát triển, lấy mã nhỏ nhất của nhóm
    assert thu_api.chon_bai(list(reversed(CAP)), NHOM.get, PT) == ra


def test_chon_bai_chi_dinh_va_thieu_nhom():
    assert thu_api.chon_bai(CAP, NHOM.get, PT, ["qc-tn-b-2"]) == ["qc-tn-b-2"]
    with pytest.raises(ValueError):
        thu_api.chon_bai(CAP, NHOM.get, PT, ["qc-dt-k-1"])
    with pytest.raises(ValueError):
        thu_api.chon_bai(CAP, NHOM.get, {"dt-a"})


def pt(tb, nhan="DUNG", **kw):
    return {"tuyen_bo": tb, "thuoc_tinh": "x", "nhan": nhan, "doan_nguon": [], "trich": None, "ly_do": "r", **kw}


def test_so_sanh_trung_bo_qua_truong_mot_phia():
    api = [pt("a"), pt("b", "SAI")]
    tt = [pt("a", dong_d="D1"), pt("b", "SAI", dong_d="D2")]
    kq = thu_api.so_sanh(api, tt)
    assert all(r["trung"] for r in kq) and [r["nhan_api"] for r in kq] == ["DUNG", "SAI"]


def test_so_sanh_phat_hien_lech():
    kq = thu_api.so_sanh([pt("a"), pt("b")], [pt("a", "LECH"), pt("b", ly_do="khac")])
    assert [r["truong_lech"] for r in kq] == [["nhan"], ["ly_do"]]
    kq = thu_api.so_sanh([pt("a")], [pt("a"), pt("c")])
    assert kq[1]["trung"] is False and kq[1]["truong_lech"] == ["thieu_phia_api"]


def test_doc_nhat_ky_khong_co_tep(tmp_path):
    assert thu_api.doc_nhat_ky(tmp_path / "khong.jsonl")["luot_goi"] == 0
