import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]


def nap(ten, duong):
    spec = importlib.util.spec_from_file_location(ten, ROOT / duong)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tr = nap("tao_trang_do_trich_xuat", "scripts/tao_trang_do_trich_xuat.py")
NODE = shutil.which("node")

VAN_BAN = "Sạc nhanh\nSạc lên đến 80% trong khoảng 45 phút\nGhi chú <b>x</b>"
DAU_VAO = {
    "tuyen_bo": [
        {"id": "tb-1", "ma_mau": "dh-a", "nhom": "dong_ho", "tuyen_bo": "Đồng hồ A sạc 80% trong 45 phút",
         "thuoc_tinh_tach_tay": "sac_nhanh",
         "bang_chung": {"ma_doan": "dh-a#009", "cau_trich_cua_nhan": "Sạc lên đến 80% trong khoảng 45 phút", "van_ban_doan": VAN_BAN}},
        {"id": "tb-2", "ma_mau": "dh-a", "nhom": "dong_ho", "tuyen_bo": "Đồng hồ A chống nước IP68", "thuoc_tinh_tach_tay": "khang_nuoc",
         "bang_chung": None},
        {"id": "tb-3", "ma_mau": "dh-a", "nhom": "dong_ho", "tuyen_bo": "Đồng hồ A pin 18 giờ", "thuoc_tinh_tach_tay": "thoi_luong_pin",
         "bang_chung": {"ma_doan": "dh-a#008", "cau_trich_cua_nhan": "18 giờ", "van_ban_doan": "Pin 18 giờ"}},
    ],
    "tu_vung": {
        "dong_ho/sac_nhanh": {"don_vi": "phut_hoac_gio", "dieu_kien": {
            "moc_phan_tram": {"loai": "dieu_kien_do", "gia_tri": {"gia_tri_so": ["Sạc lên đến 80%"]},
                              "dang_so": {"don_vi": "phan_tram", "thoa_khi": "tuyen_bo_nho_hon_hoac_bang"}},
            "hoat_dong": {"loai": "che_do_hoat_dong", "gia_tri": {"binh_thuong": ["bình thường"]}, "dang_so": None}}},
        "dong_ho/khang_nuoc": {"don_vi": "ma_ip", "dieu_kien": {}},
        "dong_ho/thoi_luong_pin": {"don_vi": "gio", "dieu_kien": {
            "phien_ban": {"loai": "phien_ban", "gia_tri": {"gps": ["(GPS)"]}, "dang_so": None}}},
    },
    "kieu_gia_tri": {"khang_dinh": ["luôn"], "toi_da": ["lên đến"], "dien_hinh": ["typ"], "dinh_muc": ["rated"],
                     "thich_ung": ["thích ứng"], "khong_neu": "không ghi cụm kiểu nào"},
}


def phieu(**kw):
    p = {"san_pham": "dh-a", "thuoc_tinh": "sac_nhanh", "gia_tri": 45, "don_vi": "phut",
         "dieu_kien": {"moc_phan_tram": {"so": 80, "don_vi": "phan_tram"}}, "dieu_kien_khac": [],
         "kieu_gia_tri": "toi_da", "cum_kieu": "lên đến"}
    p.update(kw)
    return p


NHAP = [
    {"id": "tb-1", "tuyen_bo": phieu(), "bang_chung": phieu(ma_doan="dh-a#009", dong="Sạc lên đến 80% trong khoảng 45 phút"),
     "ghi_chu": "chưa chắc mốc"},
    {"id": "tb-2", "tuyen_bo": phieu(thuoc_tinh="khang_nuoc", gia_tri={"bui": 6, "nuoc": 8}, don_vi=None, dieu_kien={},
                                    kieu_gia_tri="khong_neu", cum_kieu=None),
     "bang_chung": phieu(ma_doan="dh-a#999", dong="không nên có"), "ghi_chu": ""},
]


@pytest.fixture(scope="module")
def trang(tmp_path_factory):
    d = tmp_path_factory.mktemp("trang_do")
    (d / "vao.json").write_text(json.dumps(DAU_VAO, ensure_ascii=False), encoding="utf-8")
    (d / "nhap.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in NHAP) + "\n", encoding="utf-8")
    ra = d / "trang.html"
    tr.main(["--vao", str(d / "vao.json"), "--nhap", str(d / "nhap.jsonl"), "--ra", str(ra)])
    html = ra.read_text(encoding="utf-8")
    m = re.search(r'<script id="du-lieu" type="application/json">(.*?)</script>', html, flags=re.S)
    return html, json.loads(m.group(1)), d


def test_trang_co_du_id_va_khoa_luu(trang):
    html, _, _ = trang
    for i in ("du-lieu", "ds", "tien-do", "tien-do-chu", "phieu", "bai", "ghi-chu-ai", "btn-xong", "btn-xuat", "btn-truoc",
              "btn-sau", "btn-tam-dung", "dong-ho", "loi"):
        assert f'id="{i}"' in html, i
    assert "do_trich_xuat_v1" in html
    assert "sup" in html and "dau-ct" in html
    assert "KHÔNG</b> ghi cách hiểu mặc định" in html
    assert "Đã dò xong" in html


def test_du_lieu_nhung_doc_lai_duoc(trang):
    html, du_lieu, _ = trang
    assert du_lieu["trang"]["khoa"] == "do_trich_xuat_v1"
    assert [t["id"] for t in du_lieu["tuyen_bo"]] == ["tb-1", "tb-2", "tb-3"]
    assert du_lieu["tu_vung"].keys() == DAU_VAO["tu_vung"].keys()
    assert list(du_lieu["kieu_gia_tri"]) == ["khang_dinh", "toi_da", "dien_hinh", "dinh_muc", "thich_ung", "khong_neu"]
    assert {"gio", "phut", "phan_tram", "W", "mAh"} <= set(du_lieu["don_vi"]) and "ma_ip" not in du_lieu["don_vi"]
    assert du_lieu["tuyen_bo"][0]["nhap"]["ghi_chu"] == "chưa chắc mốc"
    assert "</b>" not in html.split('type="application/json">')[1].split("</script>")[0]   # '<' trong dữ liệu đã thoát


def test_phieu_khong_co_bang_chung(trang):
    _, du_lieu, _ = trang
    tb2 = du_lieu["tuyen_bo"][1]
    assert tb2["bang_chung"] is None and tb2["nhap"]["bang_chung"] is None   # bản nháp lỡ có phiếu tài liệu thì bị bỏ
    assert tb2["nhap"]["tuyen_bo"]["gia_tri"] == {"bui": 6, "nuoc": 8}
    tb1 = du_lieu["tuyen_bo"][0]
    assert tb1["nhap"]["bang_chung"]["ma_doan"] == "dh-a#009"   # mã đoạn theo đầu vào
    assert tb1["nhap"]["bang_chung"]["dong"].startswith("Sạc lên đến")


def test_thieu_nhap_dung_phieu_trong_va_canh_bao():
    du_lieu, canh_bao = tr.nap_du_lieu(DAU_VAO, NHAP)
    tb3 = du_lieu["tuyen_bo"][2]["nhap"]
    assert tb3["tuyen_bo"]["san_pham"] == "dh-a" and tb3["tuyen_bo"]["gia_tri"] is None
    assert tb3["tuyen_bo"]["kieu_gia_tri"] == "khong_neu"
    assert tb3["bang_chung"]["ma_doan"] == "dh-a#008" and tb3["bang_chung"]["dong"] == ""
    assert any("tb-3" in c for c in canh_bao)
    assert any("tb-2" in c and "bỏ phiếu" in c for c in canh_bao)


def test_ma_la_trong_nhap_la_loi():
    with pytest.raises(ValueError, match="tb-9"):
        tr.nap_du_lieu(DAU_VAO, [*NHAP, {"id": "tb-9", "tuyen_bo": phieu(), "bang_chung": None, "ghi_chu": ""}])
    with pytest.raises(ValueError, match="trùng"):
        tr.nap_du_lieu(DAU_VAO, [NHAP[0], NHAP[0]])


def test_dieu_kien_khac_dang_dict_doi_thanh_chuoi():
    p = tr.chuan_phieu({"dieu_kien_khac": [{"loai": "x", "cum": "mọi điều kiện", "trich": "t"}, "dùng ngoài trời"]}, "dh-a")
    assert p["dieu_kien_khac"] == ["mọi điều kiện", "dùng ngoài trời"]


def chay_node(trang, tmp_path, ma_js):
    html, _, _ = trang
    khoi = html.split("/* >>> LOGIC")[1].split("/* <<< LOGIC */")[0]
    khoi = khoi.split("*/", 1)[1]
    tep = tmp_path / "logic.js"
    tep.write_text(khoi + "\n" + ma_js, encoding="utf-8")
    kq = subprocess.run([NODE, str(tep)], capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert kq.returncode == 0, kq.stderr
    return json.loads(kq.stdout)


@pytest.mark.skipif(NODE is None, reason="cần node")
def test_gia_tri_ip_doi_dung(trang, tmp_path):
    kq = chay_node(trang, tmp_path, """
const ca = ['IP68', 'ip68', 'IPX4', 'IP6X', ' IP 54 ', '13,19', '3000', '', 'IP6', '3.000.5', 'abc'];
console.log(JSON.stringify({ ca: ca.map(doiGiaTri), hien: [{bui: 6, nuoc: 8}, {bui: null, nuoc: 4}, {bui: 6, nuoc: null}, 45, null].map(hienGiaTri) }));
""")
    ra = kq["ca"]
    assert ra[0] == {"ok": True, "gia_tri": {"bui": 6, "nuoc": 8}} == ra[1]
    assert ra[2]["gia_tri"] == {"bui": None, "nuoc": 4}
    assert ra[3]["gia_tri"] == {"bui": 6, "nuoc": None}
    assert ra[4]["gia_tri"] == {"bui": 5, "nuoc": 4}
    assert ra[5]["gia_tri"] == 13.19 and ra[6]["gia_tri"] == 3000 and ra[7] == {"ok": True, "gia_tri": None}
    assert not ra[8]["ok"] and not ra[9]["ok"] and not ra[10]["ok"]
    assert kq["hien"] == ["IP68", "IPX4", "IP6X", "45", ""]


@pytest.mark.skipif(NODE is None, reason="cần node")
def test_khu_hoi_phieu_va_o_sua(trang, tmp_path):
    kq = chay_node(trang, tmp_path, """
const p = %s;
const w = wTuPhieu(p);
const lai = phieuTuW(w);
w.dk.hoat_dong = 'binh_thuong';                 // thêm một điều kiện
w.dk.moc_phan_tram.so = '50';                   // đổi số
w.gia_tri_chu = 'IP68'; w.dieu_kien_khac.push(' mọi lúc '); w.cum_kieu = '';
const moi = phieuTuW(w);
w.dk.hoat_dong = '';                            // "(không nêu)" thì bỏ khóa
console.log(JSON.stringify({ lai, moi, sua: duongSua('tuyen_bo', p, moi), bo: phieuTuW(w).dieu_kien, loi: loiPhieu({ ...w, gia_tri_chu: 'x', dk: { a: { so: '1a', don_vi: 'W' } } }, 'T') }));
""" % json.dumps(phieu(), ensure_ascii=False))
    assert kq["lai"] == phieu()
    assert kq["moi"]["gia_tri"] == {"bui": 6, "nuoc": 8} and kq["moi"]["dieu_kien_khac"] == ["mọi lúc"]
    assert kq["sua"] == ["tuyen_bo.gia_tri", "tuyen_bo.dieu_kien.moc_phan_tram", "tuyen_bo.dieu_kien.hoat_dong",
                         "tuyen_bo.dieu_kien_khac", "tuyen_bo.cum_kieu"]
    assert kq["bo"] == {"moc_phan_tram": {"so": 50, "don_vi": "phan_tram"}}
    assert len(kq["loi"]) == 2


@pytest.mark.skipif(NODE is None, reason="cần node")
def test_tim_dong_va_chia_doan(trang, tmp_path):
    kq = chay_node(trang, tmp_path, """
const nd = %s, dong = 'Sạc lên đến 80%% trong khoảng 45 phút';
const vung = timDong(nd, dong);
const mang = chiaDoan(nd, [[3, '12'], [nd.length, '*']], vung);
console.log(JSON.stringify({ vung, mang, ghep: mang.filter((m) => m.chu !== undefined).map((m) => m.chu).join(''), khong: timDong(nd, 'không có'), rong: timDong(nd, '  ') }));
""" % json.dumps(VAN_BAN, ensure_ascii=False))
    assert VAN_BAN[kq["vung"][0]:kq["vung"][1]] == "Sạc lên đến 80% trong khoảng 45 phút"
    assert kq["ghep"] == VAN_BAN and kq["khong"] is None and kq["rong"] is None
    assert [m["mark"] for m in kq["mang"] if "chu" in m].count(True) == 1
    assert kq["mang"][1] == {"dau": "12"} and kq["mang"][-1] == {"dau": "*"}


def test_nhap_cu_chi_nhung_cau_da_doi():
    moi = [dict(NHAP[0], bang_chung=phieu(ma_doan="dh-a#009", dong="Sạc lên đến 80% trong khoảng 45 phút", kieu_gia_tri="khong_neu",
                                           cum_kieu=None)), NHAP[1]]
    du_lieu, _ = tr.nap_du_lieu(DAU_VAO, moi, {d["id"]: d for d in NHAP})
    tb = {t["id"]: t for t in du_lieu["tuyen_bo"]}
    assert tb["tb-1"]["nhap_cu"]["bang_chung"]["kieu_gia_tri"] == "toi_da"
    assert "nhap_cu" not in tb["tb-2"] and "nhap_cu" not in tb["tb-3"]
    assert "nhap_cu" not in tr.nap_du_lieu(DAU_VAO, NHAP)[0]["tuyen_bo"][0]


@pytest.mark.skipif(NODE is None, reason="cần node")
def test_cap_nhat_o_chua_sua(trang, tmp_path):
    kq = chay_node(trang, tmp_path, """
const cu = wTuPhieu(%s), moi = wTuPhieu(%s);
const w = wTuPhieu(%s);
w.gia_tri_chu = '50';                          // người dò đã sửa ô này
const n = capNhatOChuaSua(w, cu, moi);
console.log(JSON.stringify({ n, w }));
""" % (json.dumps(phieu(kieu_gia_tri="khong_neu", cum_kieu=None), ensure_ascii=False),
       json.dumps(phieu(gia_tri=40, dieu_kien={"hoat_dong": "binh_thuong"}), ensure_ascii=False),
       json.dumps(phieu(kieu_gia_tri="khong_neu", cum_kieu=None), ensure_ascii=False)))
    w = kq["w"]
    assert w["kieu_gia_tri"] == "toi_da" and w["cum_kieu"] == "lên đến"   # chưa sửa: lấy bản mới
    assert w["gia_tri_chu"] == "50"                                        # đã sửa: giữ
    assert w["dk"] == {"hoat_dong": "binh_thuong"}                         # khóa cũ bỏ, khóa mới thêm
    assert kq["n"] == 4


@pytest.mark.skipif(NODE is None, reason="cần node")
def test_tim_dong_ghep_qua_xuong_dong(trang, tmp_path):
    kq = chay_node(trang, tmp_path, """
const nd = 'Sạc nhanh HyperCharge 67W\\n50 phút sạc đầy 100% (x)\\nKhác';
console.log(JSON.stringify([timDong(nd, 'Sạc nhanh HyperCharge 67W 50 phút sạc đầy 100% (x)'),
                            timDong(nd, 'Sạc nhanh HyperCharge 67W\\n50 phút'), timDong(nd, 'không có')]));
""")
    assert kq[0] == [0, 50] and kq[1] == [0, 33] and kq[2] is None
