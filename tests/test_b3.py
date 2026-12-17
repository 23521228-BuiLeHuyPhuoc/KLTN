"""Kiểm B3 bằng mô hình giả: không tải mô hình thật, không gọi mạng, không cần torch."""
import importlib.util
import json
from pathlib import Path
import socket

import pytest

from kiemchung import tap, truy_hoi as th
from kiemchung.doi_chung import b3

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def chan_mang(monkeypatch):
    def chan(*args, **kwargs):
        raise AssertionError("không được gọi mạng")
    monkeypatch.setattr(socket.socket, "connect", chan)


def nap_script(ten):
    spec = importlib.util.spec_from_file_location(ten, ROOT / "scripts" / f"{ten}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


chay_b3 = nap_script("chay_b3")
do_b3 = nap_script("do_doi_chung_phat_trien")


class MoHinhGia:
    """du_doan(tuyen_bo, ngu_canh): tra theo bảng {ngữ cảnh: véc-tơ (NEI, SUPPORTED, REFUTED)}; ghi lại các lần gọi."""

    def __init__(self, bang, cat=0):
        self.bang, self.cat, self.goi = bang, cat, []

    def du_doan(self, tuyen_bo, ngu_canh):
        self.goi.append((tuyen_bo, ngu_canh))
        return self.bang[ngu_canh], self.cat


@pytest.fixture
def nguon(tmp_path):
    thu_muc = tmp_path / "nguon" / "dt-a"
    thu_muc.mkdir(parents=True)
    van = ["pin 5000 mAh", "màn hình 6,1 inch", "sạc nhanh 45 W", "camera 50 MP", "khối lượng 170 g", "bộ nhớ 256 GB"]
    dong = [{"id": f"dt-a#{i:03d}", "ma_mau": "dt-a", "noi_dung": v, "chu_thich": []} for i, v in enumerate(van, 1)]
    (thu_muc / "doan.jsonl").write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in dong), encoding="utf-8")
    th.xoa_dem()
    yield tmp_path / "nguon"
    th.xoa_dem()


def test_anh_xa_nhan_va_thu_tu():
    assert b3.THU_TU_NHAN == ("NEI", "SUPPORTED", "REFUTED")
    assert b3.ANH_XA_NHAN == {"SUPPORTED": "DUNG", "REFUTED": "SAI", "NEI": "CHUA_DU"}
    assert b3.xac_suat_ba_nhan([0.1, 0.7, 0.2]) == {"CHUA_DU": 0.1, "DUNG": 0.7, "SAI": 0.2}
    assert b3.nhan_cao_nhat(b3.xac_suat_ba_nhan([0.1, 0.7, 0.2])) == "DUNG"
    assert b3.nhan_cao_nhat(b3.xac_suat_ba_nhan([0.1, 0.2, 0.7])) == "SAI"
    assert b3.nhan_cao_nhat(b3.xac_suat_ba_nhan([0.8, 0.1, 0.1])) == "CHUA_DU"
    with pytest.raises(ValueError):
        b3.xac_suat_ba_nhan([0.5, 0.5])


def test_khong_bao_gio_ra_lech():
    for vec in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1 / 3] * 3):
        assert b3.nhan_cao_nhat(b3.xac_suat_ba_nhan(vec)) in ("DUNG", "SAI", "CHUA_DU")


def xs(nei, sup, ref):
    return b3.xac_suat_ba_nhan([nei, sup, ref])


def test_gop_tung_doan_lay_doan_chac_nhat():
    ds = [xs(0.9, 0.05, 0.05), xs(0.1, 0.6, 0.3), xs(0.05, 0.1, 0.85), xs(0.2, 0.7, 0.1)]
    assert b3.gop_tung_doan(ds) == (2, "SAI")  # 0.85 lớn nhất trong max(P(DUNG), P(SAI)) của các đoạn không phải NEI
    ds = [xs(0.1, 0.6, 0.3), xs(0.2, 0.7, 0.1)]
    assert b3.gop_tung_doan(ds) == (1, "DUNG")


def test_gop_tung_doan_bo_qua_doan_nei_dau_xac_suat_cao():
    # Đoạn NEI không tranh với đoạn DUNG/SAI dù P(NEI) lớn hơn; đoạn "DUNG" yếu vẫn thắng nếu nhãn cao nhất của nó là DUNG.
    ds = [xs(0.99, 0.005, 0.005), xs(0.4, 0.45, 0.15)]
    assert b3.gop_tung_doan(ds) == (1, "DUNG")
    # Đoạn có P(SAI) cao nhưng nhãn cao nhất là NEI không được lấy.
    ds = [xs(0.5, 0.0, 0.5 - 1e-9), xs(0.3, 0.4, 0.3)]
    assert b3.gop_tung_doan(ds) == (1, "DUNG")


def test_gop_tung_doan_moi_doan_nei():
    ds = [xs(0.6, 0.2, 0.2), xs(0.9, 0.05, 0.05), xs(0.7, 0.1, 0.2)]
    assert b3.gop_tung_doan(ds) == (1, "CHUA_DU")
    with pytest.raises(ValueError):
        b3.gop_tung_doan([])


def test_gop_tung_doan_hoa_lay_doan_hang_tren():
    ds = [xs(0.2, 0.8, 0.0), xs(0.2, 0.8, 0.0)]
    assert b3.gop_tung_doan(ds)[0] == 0


def test_so_token_bi_cat():
    assert b3.so_token_bi_cat(100, 256) == 0
    assert b3.so_token_bi_cat(256, 256) == 0
    assert b3.so_token_bi_cat(300, 256) == 44


def test_ghep_giu_thu_tu_hang():
    doan = [("a#1", "một"), ("a#2", "hai"), ("a#3", "ba")]
    assert b3.ghep_doan(doan) == "một\nhai\nba"
    with pytest.raises(ValueError):
        b3.ghep_doan([])


def test_chay_mot_dung_top_k_cua_b2_va_cach_ghep(nguon):
    tb = "pin 5000 mAh và sạc nhanh 45 W"
    doan = th.lay_doan("dt-a", tb, 5, "am_tiet", nguon)
    assert len(doan) == 5
    mo = MoHinhGia({b3.ghep_doan(doan): [0.1, 0.8, 0.1]}, cat=7)
    kq = b3.chay_mot(mo, "SemViQA/x", tb, "dt-a", "ghep", 5, "am_tiet", nguon)
    assert kq["nhan"] == "DUNG" and kq["cach"] == "ghep" and kq["mo_hinh"] == "SemViQA/x"
    assert kq["ma_doan"] == [ma for ma, _ in doan] == kq["ma_doan_dung"]
    assert kq["so_token_cat"] == 7 and len(mo.goi) == 1
    assert set(kq["xac_suat"]) == {"DUNG", "SAI", "CHUA_DU"}
    assert kq["nhan"] != "LECH"


def test_chay_mot_tung_doan_cham_tung_doan(nguon):
    tb = "pin 5000 mAh"
    doan = th.lay_doan("dt-a", tb, 5, "am_tiet", nguon)
    bang = {chu: [0.9, 0.05, 0.05] for _, chu in doan}
    bang[doan[3][1]] = [0.1, 0.1, 0.8]
    bang[doan[1][1]] = [0.2, 0.7, 0.1]
    mo = MoHinhGia(bang, cat=2)
    kq = b3.chay_mot(mo, "m", tb, "dt-a", "tung_doan", 5, "am_tiet", nguon)
    assert len(mo.goi) == 5 and [g[1] for g in mo.goi] == [chu for _, chu in doan]
    assert kq["nhan"] == "SAI" and kq["ma_doan_dung"] == [doan[3][0]]
    assert kq["ma_doan"] == [ma for ma, _ in doan]
    assert kq["so_token_cat"] == 10 and kq["so_token_cat_tung_doan"] == [2] * 5
    assert len(kq["xac_suat_tung_doan"]) == 5


def test_chay_mot_tung_doan_tat_ca_nei(nguon):
    doan = th.lay_doan("dt-a", "camera", 5, "am_tiet", nguon)
    mo = MoHinhGia({chu: [0.8, 0.1, 0.1] for _, chu in doan})
    assert b3.chay_mot(mo, "m", "camera", "dt-a", "tung_doan", 5, "am_tiet", nguon)["nhan"] == "CHUA_DU"


def test_cach_khong_hop_le(nguon):
    with pytest.raises(ValueError):
        b3.danh_gia_mot(MoHinhGia({}), "x", [("a#1", "y")], "khac")


def test_chot_chan_tap_kiem_tra(tmp_path):
    tep = tmp_path / "tb.jsonl"
    dong = [{"id": "tb-1", "ma_mau": "dt-a", "tuyen_bo": "x"}, {"id": "tb-2", "ma_mau": "dt-kt", "tuyen_bo": "y"}]
    tep.write_text("".join(json.dumps(d) + "\n" for d in dong), encoding="utf-8")
    import io
    nhat_ky = io.StringIO()
    ds = chay_b3.tap_phat_trien((tep,), {"dt-kt"}, nhat_ky)
    assert [d["id"] for d in ds] == ["tb-1"]
    assert "Bỏ 1 tuyên bố của tập kiểm tra" in nhat_ky.getvalue()


def test_tap_phat_trien_that_co_109_va_khong_co_tap_kiem_tra():
    ds = chay_b3.tap_phat_trien()
    kt = tap.doc_mau_kiem_tra()
    assert len(ds) == chay_b3.SO_TUYEN_BO_PHAT_TRIEN == 109
    assert not any(d["ma_mau"] in kt for d in ds)
    assert len({d["id"] for d in ds}) == 109


def test_chay_tap_chay_tiep_bo_qua_id_da_co(nguon, tmp_path):
    ds = [{"id": f"tb-{i}", "ma_mau": "dt-a", "tuyen_bo": "pin 5000 mAh"} for i in range(3)]
    doan = th.lay_doan("dt-a", "pin 5000 mAh", 5, "am_tiet", nguon)
    mo = MoHinhGia({b3.ghep_doan(doan): [0.1, 0.8, 0.1]})
    # chay_mot đọc thư mục nguồn mặc định, nên thay bằng bản dùng nguồn tạm.
    chay_goc = chay_b3.b3.chay_mot
    chay_b3.b3.chay_mot = lambda m, t, tb, mm, c, k=5: chay_goc(m, t, tb, mm, c, k, thu_muc_nguon=nguon)
    try:
        tep = tmp_path / "ra" / "b3_x_ghep_phat_trien.jsonl"
        assert chay_b3.chay_tap(mo, "x", ds[:2], "ghep", tep, in_ra=lambda *_: None) == 2
        assert chay_b3.chay_tap(mo, "x", ds, "ghep", tep, in_ra=lambda *_: None) == 1
        assert chay_b3.chay_tap(mo, "x", ds, "ghep", tep, in_ra=lambda *_: None) == 0
    finally:
        chay_b3.b3.chay_mot = chay_goc
    ban_ghi = [json.loads(d) for d in tep.read_text(encoding="utf-8").splitlines()]
    assert [r["id"] for r in ban_ghi] == ["tb-0", "tb-1", "tb-2"]
    assert all(r["nhan"] == "DUNG" and r["id"] and r["ma_mau"] == "dt-a" for r in ban_ghi)


def test_ten_tep_ra(tmp_path):
    assert chay_b3.ten_tep_ra(tmp_path, "SemViQA/tc-xlmr-viwikifc", "tung_doan").name == "b3_tc-xlmr-viwikifc_tung_doan_phat_trien.jsonl"
    assert chay_b3.ten_tep_ra(tmp_path, "SemViQA/tc-infoxlm-viwikifc", "ghep", "kiem_tra_chinh").name == \
        "b3_tc-infoxlm-viwikifc_ghep_kiem_tra_chinh.jsonl"


def test_tap_kiem_tra_chi_giu_mau_kiem_tra(tmp_path):
    tep = tmp_path / "tb.jsonl"
    dong = [{"id": "tb-1", "ma_mau": "dt-a", "tuyen_bo": "x"}, {"id": "tb-2", "ma_mau": "dt-kt", "tuyen_bo": "y"}]
    tep.write_text("".join(json.dumps(d) + "\n" for d in dong), encoding="utf-8")
    assert [d["id"] for d in chay_b3.tap_kiem_tra(tep, {"dt-kt"})] == ["tb-2"]


def test_tap_kiem_tra_that_khop_so_tuyen_bo():
    goc = Path(chay_b3.__file__).resolve().parents[1]
    assert len(chay_b3.tap_kiem_tra(goc / "data/tuyen_bo/chinh.jsonl")) == 216
    assert len(chay_b3.tap_kiem_tra(goc / "data/cap_toi_thieu.jsonl")) == 89


def test_tap_kiem_tra_thieu_co_cho_phep_thi_dung(tmp_path):
    with pytest.raises(SystemExit):
        chay_b3.main(["--tap-kiem-tra", str(tmp_path / "tb.jsonl"), "--thu-muc-ra", str(tmp_path)])


def test_chon_theo_luat_macro_f1_roi_far():
    bang = {"a": {"macro_f1": 0.5, "far": (3, 10)}, "b": {"macro_f1": 0.5, "far": (2, 10)}, "c": {"macro_f1": 0.4, "far": (0, 10)}}
    assert do_b3.chon_tot_nhat(bang) == "b"
    bang["c"]["macro_f1"] = 0.6
    assert do_b3.chon_tot_nhat(bang) == "c"


def test_chi_so_cham_dung_cach_cua_p():
    chuan = {"1": "DUNG", "2": "SAI", "3": "LECH", "4": "CHUA_DU"}
    kq = do_b3.chi_so({"1": "DUNG", "2": "DUNG", "3": "SAI", "4": "CHUA_DU"}, chuan)
    assert kq["far"] == (1, 3) and kq["recall_dung"] == (1, 1) and kq["f1_lech"] == 0.0 and kq["recall_lech"] == (0, 1)
    assert kq["dem"] == {"DUNG": 2, "SAI": 1, "CHUA_DU": 1}
