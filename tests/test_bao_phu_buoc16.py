"""Bước 16 tiêu chí 3 (16/12/2026): test các sửa cấu hình điều kiện sau thử độ bao phủ trên 3 sản phẩm ngoài 12 mẫu
(ket_qua/bao_phu/cum_3_san_pham.json). A1-A3, A5: chỗ P đọc sai nghĩa (A4 đã hoàn lại), B1-B9: cách diễn đạt mới của điều kiện đã có.
Chỉ gọi hieu_dieu_kien / _tim_khop trên cụm tự dựng; không đọc dữ liệu tập kiểm tra, không gọi LLM."""
import pytest

from kiemchung import trich_xuat as tx

CF = {n: tx.lay_cau_hinh(n) for n in ("dien_thoai", "tai_nghe", "dong_ho")}


def hieu(nhom, thuoc_tinh, cum, phia="tai_lieu"):
    """(điều kiện + điều kiện phụ, xung đột, ngữ cảnh) của một cụm LLM ghi."""
    r = tx.hieu_dieu_kien([{"i": 0, "loai": "che_do_hoat_dong", "cum": cum, "trich": cum}], thuoc_tinh, phia, CF[nhom])
    return {**r["dieu_kien"], **r["dieu_kien_phu"]}, r["xung_dot"], r["ngu_canh"]


def dung(nhom, thuoc_tinh, cum, ten, gia_tri, phia="tai_lieu"):
    dk, xung_dot, _ = hieu(nhom, thuoc_tinh, cum, phia)
    assert dk.get(ten) == gia_tri, (cum, dk)
    assert not xung_dot, (cum, xung_dot)


# --- A: chỗ P đọc sai nghĩa ---

def test_a1_tat_tiet_kiem_pin_la_thuong():
    dung("dong_ho", "thoi_luong_pin", "khi tắt Chế độ tiết kiệm pin", "che_do_nguon", "thuong")
    dung("dong_ho", "thoi_luong_pin", "Ở chế độ pin bình thường", "che_do_nguon", "thuong")
    dk, _, _ = hieu("dong_ho", "thoi_luong_pin", "Ở chế độ pin bình thường")
    assert "che_do_hien_thi" not in dk


def test_a1_am_bat_tiet_kiem_pin_van_nguon_thap():
    dung("dong_ho", "thoi_luong_pin", "khi bật chế độ tiết kiệm pin", "che_do_nguon", "nguon_thap")
    dung("dong_ho", "thoi_luong_pin", "Chế độ tiết kiệm pin khi tập thể dục", "che_do_nguon", "nguon_thap")


def test_a2_che_do_hien_thi_chi_cua_do_sang():
    dk, _, _ = hieu("dien_thoai", "dung_luong_pin", "Giá trị tiêu chuẩn")
    assert "che_do_hien_thi" not in dk
    dk, _, _ = hieu("dong_ho", "thoi_luong_pin", "Ở chế độ pin bình thường")
    assert "che_do_hien_thi" not in dk


@pytest.mark.parametrize("nhom, cum, gia_tri", [("dien_thoai", "(tiêu chuẩn)", "tieu_chuan"), ("dien_thoai", "(HDR)", "hdr"),
                                                ("dien_thoai", "(ngoài trời)", "ngoai_troi"),
                                                ("dien_thoai", "Dưới ánh sáng mạnh", "tu_tang_sang"),
                                                ("dong_ho", "bình thường", "thong_thuong")])
def test_a2_am_do_sang_van_doc_che_do_hien_thi(nhom, cum, gia_tri):
    dung(nhom, "do_sang", cum, "che_do_hien_thi", gia_tri)


def test_a3_tai_nghe_cong_hop_sac_la_kem_hop_sac():
    dung("tai_nghe", "thoi_luong_pin", "(tai nghe + hộp sạc)", "bo_phan", "kem_hop_sac")
    dung("tai_nghe", "thoi_luong_pin", "(với hộp sạc)", "bo_phan", "kem_hop_sac")


def test_a3_am_hop_sac_don_le_van_la_hop_sac():
    dung("tai_nghe", "thoi_luong_pin", "hộp sạc", "bo_phan", "hop_sac")
    dung("tai_nghe", "thoi_luong_pin", "kèm hộp sạc", "bo_phan", "kem_hop_sac")
    dung("tai_nghe", "thoi_luong_pin", "tai nghe", "bo_phan", "tai_nghe")
    dung("tai_nghe", "sac_nhanh", "với hộp sạc", "cach_sac_tai_nghe", "qua_hop")   # không đụng qua_hop của sac_nhanh


# A4 (khớp nằm trọn trong khớp dài hơn của điều kiện khác bị bỏ) đã hoàn lại: làm đổi test_qt4_thieu_so_phut_van_d1a_truoc_va_gia_tri_khac_la_d5
# (bo_phan=hop_sac trong "để trong hộp sạc" của tập phát triển biến mất). Không có test A4.


def test_a5_gps_lien_tuc_va_gpx():
    for cum in ("GPS hoạt động liên tục", "bật GPS liên tục"):
        dung("dong_ho", "thoi_luong_pin", cum, "hoat_dong", "gps_lien_tuc")
    for cum in ("GPX", "dẫn đường GPX"):
        dung("dong_ho", "thoi_luong_pin", cum, "hoat_dong", "dan_duong_gpx")


def test_a5_am_hoat_dong_cu_van_nhu_cu():
    dung("dong_ho", "thoi_luong_pin", "sử dụng bình thường", "hoat_dong", "su_dung_binh_thuong")
    dung("dong_ho", "thoi_luong_pin", "dùng liên tục", "hoat_dong", "chua_ro_hoat_dong", phia="tuyen_bo")


# --- B: cách diễn đạt mới ---

@pytest.mark.parametrize("nhom, thuoc_tinh, cum, ten, gia_tri", [
    ("tai_nghe", "thoi_luong_pin", "ANC On", "che_do_chong_on", "bat"),                         # B1
    ("tai_nghe", "thoi_luong_pin", "ANC Off", "che_do_chong_on", "tat"),
    ("dien_thoai", "do_sang", "HBM", "che_do_hien_thi", "tu_tang_sang"),                        # B2
    ("dien_thoai", "do_sang", "chế độ độ sáng cao", "che_do_hien_thi", "tu_tang_sang"),
    ("dien_thoai", "tan_so_quet", "Thích Ứng Thông Minh", "kieu_tan_so", "thich_ung"),          # B3
    ("dien_thoai", "zoom", "camera tele", "loai_zoom", "quang_hoc"),                            # B4
    ("dien_thoai", "zoom", "ống kính tele", "loai_zoom", "quang_hoc"),
    ("dien_thoai", "zoom", "zoom quang", "loai_zoom", "quang_hoc"),
    ("dien_thoai", "khang_nuoc", "nước ngọt", "loai_nuoc", "nuoc_ngot"),                        # B5
    ("dien_thoai", "thoi_luong_pin", "chơi game", "hoat_dong", "choi_game"),                    # B6
    ("dien_thoai", "thoi_luong_pin", "MOBA Game", "hoat_dong", "choi_game"),
    ("dien_thoai", "thoi_luong_pin", "game MOBA", "hoat_dong", "choi_game"),
    ("dien_thoai", "thoi_luong_pin", "Mobile Legends: Bang Bang", "hoat_dong", "choi_game"),
    ("dong_ho", "khang_nuoc", "ISO22810", "chuan_do_sau", "iso_22810"),                         # B7
    ("dong_ho", "khang_nuoc", "10ATM", "chuan_do_sau", "iso_22810"),
    ("dong_ho", "khang_nuoc", "10 ATM", "chuan_do_sau", "iso_22810"),
    ("dong_ho", "sac_nhanh", "bộ sạc không dây chuyên dụng", "cap_sac", "cap_di_kem"),          # B8
    ("dong_ho", "sac_nhanh", "đế sạc không dây", "cap_sac", "cap_di_kem"),
])
def test_b_cach_dien_dat_moi(nhom, thuoc_tinh, cum, ten, gia_tri):
    dung(nhom, thuoc_tinh, cum, ten, gia_tri)


@pytest.mark.parametrize("thuoc_tinh", ["tan_so_quet", "do_sang"])
def test_b6_am_choi_game_chi_cho_thoi_luong_pin(thuoc_tinh):
    # Với màn hình, "chế độ chơi game" là chế độ màn hình chưa có trong cấu hình: vẫn là điều kiện lạ.
    r = tx.hieu_dieu_kien([{"i": 0, "loai": "che_do_hoat_dong", "cum": "chế độ chơi game", "trich": "chế độ chơi game"}], thuoc_tinh,
                          "tai_lieu", CF["dien_thoai"])
    assert "hoat_dong" not in {**r["dieu_kien"], **r["dieu_kien_phu"]}
    assert [m["cum"] for m in r["dieu_kien_khac"]] == ["chế độ chơi game"]


@pytest.mark.parametrize("nhom", ["dien_thoai", "tai_nghe", "dong_ho"])
@pytest.mark.parametrize("cum", ["cài đặt mặc định", "nhiệt độ phòng"])
def test_b9_ngu_canh_khong_quyet_dinh(nhom, cum):
    dk, xung_dot, ngu_canh = hieu(nhom, "thoi_luong_pin", cum)
    assert ngu_canh == [cum] and not dk and not xung_dot
