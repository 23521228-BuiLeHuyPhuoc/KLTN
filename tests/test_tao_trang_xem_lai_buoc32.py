import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("tao_trang_xem_lai_buoc32", ROOT / "scripts/tao_trang_xem_lai_buoc32.py")
tt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tt)


def ghi(duong, dong):
    duong.parent.mkdir(parents=True, exist_ok=True)
    duong.write_text("\n".join(json.dumps(d, ensure_ascii=False) for d in dong) + "\n", encoding="utf-8")


def nhan(ma, n, bang_chung=(), dong_d="D3", **them):
    return {"id": ma, "nhan": n, "dong_d": dong_d, "loai": None, "bang_chung": list(bang_chung),
            "trich": "trích\ndòng hai", "ly_do": f"lý do {ma}", "ghi_chu": "", **them}


def tuyen_bo(ma, ma_mau, **them):
    return {"id": ma, "ma_qc": "qc", "ma_mau": ma_mau, "cau_goc": f"câu gốc {ma}", "tuyen_bo": f"tuyên bố {ma}",
            "thuoc_tinh": "pin", "llm_sinh": "x", "che_do": "a", "loai_bai": "b", "url_nguon": "https://nguon.example/x",
            "ghi_chu": "", **them}


def doan(ma_mau, so, muc="m", noi_dung=None):
    return {"id": f"{ma_mau}#{so:03d}", "ma_mau": ma_mau, "trang": "url", "muc": muc,
            "noi_dung": noi_dung or f"nội dung {so}\ndòng hai"}


@pytest.fixture
def du_lieu(tmp_path):
    """tb-1 (phát triển, khác), tb-2 (phát triển, giống), tb-3 (kiểm tra, khác), tb-4 (kiểm tra, giống)."""
    d = tmp_path
    ghi(d / "chinh.jsonl", [nhan("tb-1", "DUNG", ["mau-a#001"]), nhan("tb-2", "SAI", ["mau-a#002"])])
    ghi(d / "kiem_tra.jsonl", [nhan("tb-3", "LECH", ["mau-b#002", "mau-b#009"], "D4"), nhan("tb-4", "DUNG")])
    ghi(d / "gan_lai.jsonl", [
        nhan("tb-3", "CHUA_DU", ["mau-b#002", "mau-b#003"], "D5"),
        nhan("tb-1", "SAI", ["mau-a#001", "mau-a#003"]),
        nhan("tb-2", "SAI", ["mau-a#002"]),
        nhan("tb-4", "DUNG"),
    ])
    ghi(d / "tuyen_bo.jsonl", [tuyen_bo("tb-1", "mau-a"), tuyen_bo("tb-2", "mau-a"), tuyen_bo("tb-3", "mau-b"),
                               tuyen_bo("tb-4", "mau-b")])
    ghi(d / "nguon" / "mau-a" / "doan.jsonl", [doan("mau-a", i) for i in (1, 2, 3)])
    ghi(d / "nguon" / "mau-b" / "doan.jsonl", [doan("mau-b", i) for i in (1, 2, 3)])
    (d / "hd.md").write_text("# Hướng dẫn\n\n## 1. Mục một\nchữ\n", encoding="utf-8")
    return d


def chay(d, *them, ra=None):
    ra = ra or d / "ra.html"
    if "--goi-y" not in them:  # không bao giờ rơi về tệp gợi ý thật trong data/nhan
        them = ("--goi-y", str(d / "khong_co_goi_y.json"), *them)
    tt.main(["--gan-lai", str(d / "gan_lai.jsonl"), "--nhan-goc", str(d / "chinh.jsonl"), str(d / "kiem_tra.jsonl"),
             "--tuyen-bo", str(d / "tuyen_bo.jsonl"), "--nguon", str(d / "nguon"), "--huong-dan", str(d / "hd.md"),
             "--ra", str(ra), *them])
    return ra


def tach_json(html):
    m = re.search(r'<script type="application/json" id="du-lieu">(.*?)</script>', html, re.S)
    return json.loads(m.group(1))


def test_chi_chon_ma_khac_nhan_va_ghi_dung_tap(du_lieu):
    ra = chay(du_lieu)
    dl = tach_json(ra.read_text(encoding="utf-8"))
    assert [t["id"] for t in dl["the"]] == ["tb-1", "tb-3"]
    assert [t["tap"] for t in dl["the"]] == ["phát triển", "kiểm tra"]
    t1, t3 = dl["the"]
    assert (t1["goc"]["nhan"], t1["gan_lai"]["nhan"]) == ("DUNG", "SAI")
    assert (t3["goc"]["nhan"], t3["gan_lai"]["nhan"]) == ("LECH", "CHUA_DU")
    assert t3["goc"]["dong_d"] == "D4" and t3["gan_lai"]["dong_d"] == "D5"
    assert t3["goc"]["trich"] == "trích\ndòng hai"  # giữ xuống dòng
    assert t3["tuyen_bo"] == "tuyên bố tb-3" and t3["cau_goc"] == "câu gốc tb-3" and t3["ma_mau"] == "mau-b"


def test_hop_ma_doan_giu_thu_tu_va_canh_bao_ma_thieu(du_lieu):
    dl = tach_json(chay(du_lieu).read_text(encoding="utf-8"))
    t3 = dl["the"][1]
    assert [(d["id"], d["goc_dan"], d["gan_lai_dan"]) for d in t3["doan_trich"]] == [
        ("mau-b#002", True, True), ("mau-b#003", False, True)]
    assert t3["thieu"] == ["mau-b#009"]
    assert t3["doan_trich"][0]["noi_dung"] == "nội dung 2\ndòng hai"
    t1 = dl["the"][0]
    assert [(d["id"], d["goc_dan"], d["gan_lai_dan"]) for d in t1["doan_trich"]] == [
        ("mau-a#001", True, True), ("mau-a#003", False, True)]
    assert t1["thieu"] == []


def test_doan_moi_mau_nhung_mot_lan(du_lieu):
    ghi(du_lieu / "gan_lai.jsonl", [nhan("tb-1", "SAI"), nhan("tb-2", "DUNG"), nhan("tb-3", "SAI")])
    dl = tach_json(chay(du_lieu).read_text(encoding="utf-8"))
    assert [t["id"] for t in dl["the"]] == ["tb-1", "tb-2", "tb-3"]
    assert sorted(dl["doan_mau"]) == ["mau-a", "mau-b"]
    assert [d["id"] for d in dl["doan_mau"]["mau-a"]] == ["mau-a#001", "mau-a#002", "mau-a#003"]
    assert "huong_dan" in dl and dl["huong_dan"].startswith("# Hướng dẫn")


def test_ma_khong_co_nhan_goc_thi_loi(du_lieu):
    ghi(du_lieu / "gan_lai.jsonl", [nhan("tb-9", "SAI")])
    with pytest.raises(SystemExit) as e:
        chay(du_lieu)
    assert "tb-9" in str(e.value)
    assert not (du_lieu / "ra.html").exists()


def test_khong_ghi_de_khi_thieu_co(du_lieu):
    ra = du_lieu / "ra.html"
    ra.write_text("cũ", encoding="utf-8")
    with pytest.raises(SystemExit) as e:
        chay(du_lieu)
    assert e.value.code != 0
    assert ra.read_text(encoding="utf-8") == "cũ"
    chay(du_lieu, "--ghi-de")
    assert "Bước 32" in ra.read_text(encoding="utf-8")


def test_chu_script_trong_du_lieu_duoc_escape(du_lieu):
    xau = "</script><script>alert(1)</script> & <b>"
    ghi(du_lieu / "tuyen_bo.jsonl", [tuyen_bo("tb-1", "mau-a", tuyen_bo=xau), tuyen_bo("tb-2", "mau-a"),
                                     tuyen_bo("tb-3", "mau-b", cau_goc=xau), tuyen_bo("tb-4", "mau-b")])
    ghi(du_lieu / "chinh.jsonl", [nhan("tb-1", "DUNG", ["mau-a#001"], ly_do=xau), nhan("tb-2", "SAI")])
    html = chay(du_lieu).read_text(encoding="utf-8")
    assert "alert(1)" in html  # có mặt nhưng chỉ trong dữ liệu JSON đã escape
    assert "<script>alert" not in html and "</script><script>" not in html
    assert html.count("</script>") == 2  # script dữ liệu và script chương trình
    dl = tach_json(html)
    assert dl["the"][0]["tuyen_bo"] == xau and dl["the"][1]["cau_goc"] == xau and dl["the"][0]["goc"]["ly_do"] == xau


def test_trang_khong_tai_gi_tu_mang(du_lieu):
    html = chay(du_lieu).read_text(encoding="utf-8")
    ngoai_json = re.sub(r'(<script type="application/json" id="du-lieu">).*?(</script>)', r"\1\2", html, flags=re.S)
    assert "http://" not in ngoai_json and "https://" not in ngoai_json
    assert "<link" not in ngoai_json and " src=" not in ngoai_json
    assert '<meta charset="utf-8">' in html
    # url_nguon của tuyên bố chỉ xuất hiện như chữ trong dữ liệu
    assert tach_json(html)["the"][0]["url_nguon"] == "https://nguon.example/x"
    assert "xem_lai_buoc32_v2" in html and "quyet_dinh_buoc32.jsonl" in html


def goi_y(**them):
    return {"quyet_dinh": "theo_gan_lai", "nhan": "SAI", "dong_d": "D4", "loai": None,
            "ly_do": "dòng một\ndòng hai", "muc": "6.3; V21", **them}


def ghi_goi_y(d, noi_dung):
    duong = d / "goi_y.json"
    duong.write_text(json.dumps(noi_dung, ensure_ascii=False), encoding="utf-8")
    return duong


def test_doc_goi_y_hop_le_va_nhung_vao_json(du_lieu):
    duong = ghi_goi_y(du_lieu, {"tb-1": goi_y(), "tb-3": goi_y(quyet_dinh="chua_chac", nhan="CHUA_DU", dong_d="D5")})
    dl = tach_json(chay(du_lieu, "--goi-y", str(duong)).read_text(encoding="utf-8"))
    t1, t3 = dl["the"]
    assert t1["goi_y"] == {"quyet_dinh": "theo_gan_lai", "nhan": "SAI", "dong_d": "D4", "loai": None,
                           "ly_do": "dòng một\ndòng hai", "muc": "6.3; V21"}
    assert t3["goi_y"]["quyet_dinh"] == "chua_chac" and t3["goi_y"]["dong_d"] == "D5"


def test_cau_khong_co_goi_y_thi_goi_y_la_null(du_lieu):
    duong = ghi_goi_y(du_lieu, {"tb-1": goi_y()})
    dl = tach_json(chay(du_lieu, "--goi-y", str(duong)).read_text(encoding="utf-8"))
    assert dl["the"][0]["goi_y"] is not None and dl["the"][1]["goi_y"] is None


@pytest.mark.parametrize("noi_dung", [
    {"tb-2": {"quyet_dinh": "giu_goc", "nhan": "SAI", "ly_do": "x", "muc": "1"}},  # giống nhãn, không thuộc câu khác nhãn
    {"tb-99": {"quyet_dinh": "giu_goc", "nhan": "SAI", "ly_do": "x", "muc": "1"}},  # mã lạ
    {"tb-1": {"quyet_dinh": "lung_tung", "nhan": "SAI", "ly_do": "x", "muc": "1"}},
    {"tb-1": {"quyet_dinh": "giu_goc", "nhan": "KHAC", "ly_do": "x", "muc": "1"}},
    {"tb-1": {"quyet_dinh": "giu_goc", "nhan": "SAI", "ly_do": 5, "muc": "1"}},
    ["tb-1"],
])
def test_goi_y_sai_thi_loi_va_khong_ghi_trang(du_lieu, noi_dung):
    duong = ghi_goi_y(du_lieu, noi_dung)
    with pytest.raises(SystemExit) as e:
        chay(du_lieu, "--goi-y", str(duong))
    assert e.value.code != 0
    assert not (du_lieu / "ra.html").exists()


def test_khong_co_tep_goi_y_van_sinh_trang(du_lieu, capsys):
    chay(du_lieu, "--goi-y", str(du_lieu / "khong_co.json"))
    ra = capsys.readouterr().out
    assert "không thấy tệp gợi ý" in ra
    dl = tach_json((du_lieu / "ra.html").read_text(encoding="utf-8"))
    assert [t["goi_y"] for t in dl["the"]] == [None, None]


def test_ly_do_goi_y_chua_script_van_an_toan(du_lieu):
    xau = "</script><script>alert(2)</script> & <i>"
    duong = ghi_goi_y(du_lieu, {"tb-1": goi_y(ly_do=xau, muc=xau)})
    html = chay(du_lieu, "--goi-y", str(duong)).read_text(encoding="utf-8")
    assert "<script>alert" not in html and "</script><script>" not in html
    assert html.count("</script>") == 2
    assert tach_json(html)["the"][0]["goi_y"]["ly_do"] == xau


def test_trang_khong_dung_innerhtml_va_cu_phap_js_hop_le(du_lieu, tmp_path):
    html = chay(du_lieu).read_text(encoding="utf-8")
    assert "innerHTML" not in html and "outerHTML" not in html and "insertAdjacentHTML" not in html
    assert "da_xac_nhan" in html and "goi_y_claude" in html and "theo_goi_y" in html
    node = shutil.which("node")
    if not node:
        pytest.skip("không có node")
    m = re.findall(r"<script>(.*?)</script>", html, re.S)
    assert len(m) == 1
    js = tmp_path / "trang.js"
    js.write_text(m[0], encoding="utf-8")
    kq = subprocess.run([node, "--check", str(js)], capture_output=True, text=True)
    assert kq.returncode == 0, kq.stderr
