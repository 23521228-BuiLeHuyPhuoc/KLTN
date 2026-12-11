# Định dạng bản nháp và đáp án gán tay bảy trường (Bước 28, việc 28.3)

Mỗi dòng JSONL là một tuyên bố:

```json
{
  "id": "tb-00068",
  "tuyen_bo": PHIEU,
  "bang_chung": PHIEU kèm "ma_doan" và "dong", hoặc null khi đầu vào không có bằng chứng,
  "ghi_chu": "chỗ chưa chắc, viết cho người dò đọc; rỗng nếu không có"
}
```

PHIEU (bảy trường của T5.1, theo đúng cách biểu diễn của P):

```json
{
  "san_pham": "dh-apple-watchse3",          // mã mẫu; tuyên bố nói về sản phẩm khác thì "khac:<tên trong chữ>"
  "thuoc_tinh": "sac_nhanh",                // mã thuộc tính của cấu hình
  "gia_tri": 45,                            // số (đã chuẩn hóa: "3.000" = 3000, "4.5" của Samsung = 4.5, "13,19" = 13.19);
                                            // mã IP là {"bui": 6, "nuoc": 8} ("IPX4" là {"bui": null, "nuoc": 4}); null nếu không có
  "don_vi": "phut",                         // khóa đơn vị: gio, phut, nit, W, mAh, Hz, x, m, phan_tram; mã IP thì null
  "dieu_kien": {"moc_phan_tram": {"so": 80, "don_vi": "phan_tram"}},
                                            // mọi điều kiện NÊU RÕ, theo khóa và giá trị của tu_vung (kể cả khóa loại bo_phan, phien_ban);
                                            // khóa dạng số ghi {"so", "don_vi"}; khóa không nêu thì không ghi
  "dieu_kien_khac": [],                     // cụm điều kiện thật mà tu_vung không có khóa hay giá trị nào ứng; chép đúng chữ
  "kieu_gia_tri": "khong_neu",              // khang_dinh | toi_da | dien_hinh | dinh_muc | thich_ung | khong_neu
  "cum_kieu": null                          // chữ kiểu đúng như văn bản ("lên đến", "luôn", "(typ)"), null khi khong_neu
}
```

Phiếu bằng chứng có thêm:

```json
  "ma_doan": "dh-apple-watchse3#009",
  "dong": "Sạc nhanh lên đến 80% trong khoảng 45 phút"   // chép đúng dòng chứa giá trị trong văn bản đoạn
```

Bảy trường của T5.1 ứng với phiếu: (1) `san_pham`; (2) phiên bản = khóa loại `phien_ban` trong `dieu_kien`; (3) bộ phận = khóa loại
`bo_phan` trong `dieu_kien`; (4) `thuoc_tinh`; (5) `gia_tri`; (6) `don_vi`; (7) các khóa còn lại của `dieu_kien`, `dieu_kien_khac`,
`kieu_gia_tri`.

Đáp án sau khi người dò duyệt có thêm: `"da_do": true`, `"o_sua": ["tuyen_bo.dieu_kien.hoat_dong", ...]` (đường dẫn các ô người dò
đổi so với bản nháp), `"giay"` (số giây trên câu đó).
