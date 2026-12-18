# Độ đúng trích xuất bảy trường (Bước 38, việc 38.4; tính cả mục ngoài truy hồi)

- Đáp án: `data\nhan\trich_xuat_tay_kiem_tra.jsonl`, 30 câu (chỉ dòng da_do = true).
- Trích xuất: `ket_qua\kiem_tra\trich_xuat\chinh_gpt-oss_120b_k5_am_tiet.jsonl`, `ket_qua\kiem_tra\trich_xuat_p_nn\chinh_gpt-oss_120b_k5_am_tiet_p_nn.jsonl`.
- P = xu_ly_lai đầy đủ (neo nguồn, kiểm tra đầy đủ); P-NN = xu_ly_lai(neo_nguon=False, kiem_day_du=False).
- Người dò sửa 0 ô ở 0/30 câu so với bản nháp AI (đáp án dựa trên bản nháp: giới hạn thiên lệch neo).

Mỗi ô bảng: đúng/tổng (tỉ lệ). Phía tài liệu: câu không có bằng chứng không có phiếu tài liệu; đoạn của đáp án nằm ngoài các đoạn truy hồi thì vẫn chấm, tính như bỏ sót (mọi trường sai; cách tính --tinh-ngoai-truy-hoi); mục bỏ sót tính sai mọi trường. Mục ghép theo đoạn và giá trị, nên ô 5 phía tài liệu chỉ sai ở mục bỏ sót.

## Bảng 1. Trên mọi ô

| Trường | Tuyên bố P | Tuyên bố P-NN | Tài liệu P | Tài liệu P-NN |
|---|---|---|---|---|
| 1 Sản phẩm | 30/30 (100,0%) | 30/30 (100,0%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 2 Phiên bản | 30/30 (100,0%) | 30/30 (100,0%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 3 Bộ phận | 28/30 (93,3%) | 28/30 (93,3%) | 20/30 (66,7%) | 22/30 (73,3%) |
| 4 Thông số | 30/30 (100,0%) | 30/30 (100,0%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 5 Giá trị | 26/30 (86,7%) | 26/30 (86,7%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 6 Đơn vị | 26/30 (86,7%) | 26/30 (86,7%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 7a Điều kiện | 23/30 (76,7%) | 23/30 (76,7%) | 11/30 (36,7%) | 12/30 (40,0%) |
| 7b Có điều kiện khác | 25/30 (83,3%) | 25/30 (83,3%) | 11/30 (36,7%) | 12/30 (40,0%) |
| 7c Kiểu giá trị | 30/30 (100,0%) | 27/30 (90,0%) | 24/30 (80,0%) | 24/30 (80,0%) |
| 7 Điều kiện (7a+7b+7c) | 22/30 (73,3%) | 20/30 (66,7%) | 6/30 (20,0%) | 7/30 (23,3%) |
| Cả phiếu đúng | 19/30 (63,3%) | 17/30 (56,7%) | 6/30 (20,0%) | 7/30 (23,3%) |

## Bảng 2. Chỉ ô có nội dung (đáp án hoặc đầu ra khác rỗng)

| Trường | Tuyên bố P | Tuyên bố P-NN | Tài liệu P | Tài liệu P-NN |
|---|---|---|---|---|
| 1 Sản phẩm | 30/30 (100,0%) | 30/30 (100,0%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 2 Phiên bản | 0/0 (-) | 0/0 (-) | 0/5 (0,0%) | 0/5 (0,0%) |
| 3 Bộ phận | 1/3 (33,3%) | 1/3 (33,3%) | 1/11 (9,1%) | 1/9 (11,1%) |
| 4 Thông số | 30/30 (100,0%) | 30/30 (100,0%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 5 Giá trị | 26/30 (86,7%) | 26/30 (86,7%) | 25/30 (83,3%) | 25/30 (83,3%) |
| 6 Đơn vị | 21/25 (84,0%) | 21/25 (84,0%) | 20/25 (80,0%) | 20/25 (80,0%) |
| 7a Điều kiện | 6/13 (46,2%) | 6/13 (46,2%) | 3/22 (13,6%) | 3/21 (14,3%) |
| 7b Có điều kiện khác | 0/5 (0,0%) | 0/5 (0,0%) | 1/20 (5,0%) | 2/20 (10,0%) |
| 7c Kiểu giá trị | 10/10 (100,0%) | 7/10 (70,0%) | 10/16 (62,5%) | 10/16 (62,5%) |
| 7 Điều kiện (7a+7b+7c) | 10/18 (55,6%) | 8/18 (44,4%) | 3/27 (11,1%) | 4/27 (14,8%) |
| Cả phiếu đúng | 19/30 (63,3%) | 17/30 (56,7%) | 6/30 (20,0%) | 7/30 (23,3%) |

## Điều kiện 7a theo cặp (khóa, giá trị)

| Phía | Phiên bản | Precision | Recall |
|---|---|---|---|
| Tuyên bố | P | 11/13 (84,6%) | 11/18 (61,1%) |
| Tuyên bố | P-NN | 11/12 (91,7%) | 11/18 (61,1%) |
| Tài liệu | P | 4/6 (66,7%) | 4/23 (17,4%) |
| Tài liệu | P-NN | 4/5 (80,0%) | 4/23 (17,4%) |

## Mục tài liệu bỏ sót

| Phiên bản | Mục được chấm | Bỏ sót | Trong đó neo nguồn loại | Ngoài truy hồi (đã tính vào bỏ sót) |
|---|---|---|---|---|
| P | 30 | 5/30 (16,7%) | 0 | 2 |
| P-NN | 30 | 5/30 (16,7%) | 0 | 2 |

Ngoài truy hồi: tb-00145, tb-00263.

## Danh sách ô sai

Dạng: `mã · phía · trường: đáp án | đầu ra`. Ô gộp 7 và cả phiếu không liệt kê (suy ra từ các ô trên).

### P

- tb-00120 · tài liệu · 7a Điều kiện: {} | {"chuan_do_sau": "iso_22810"}
- tb-00120 · tài liệu · 7b Có điều kiện khác: [] | ["Độ bền"]
- tb-00128 · tài liệu · 7b Có điều kiện khác: ["dưới nắng chói"] | []
- tb-00134 · tuyên bố · 5 Giá trị: 48 | 5.0
- tb-00134 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00134 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_hoat_dong", "so_phut_sac": {"don_vi": "phut", "so": 5}} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00134 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00134 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00134 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00134 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00134 · tài liệu · 5 Giá trị: 48 | "(bỏ sót)"
- tb-00134 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00134 · tài liệu · 7a Điều kiện: {"so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00134 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00134 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00142 · tuyên bố · 5 Giá trị: 48 | 5.0
- tb-00142 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00142 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_hoat_dong", "so_phut_sac": {"don_vi": "phut", "so": 5}} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00142 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00142 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00142 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00142 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00142 · tài liệu · 5 Giá trị: 48 | "(bỏ sót)"
- tb-00142 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00142 · tài liệu · 7a Điều kiện: {"so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00142 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00142 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00145 · tuyên bố · 5 Giá trị: 360 | 
- tb-00145 · tuyên bố · 6 Đơn vị: "gio" | 
- tb-00145 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00145 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00145 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00145 · tài liệu · 4 Thông số: "thoi_luong_pin" | "(bỏ sót)"
- tb-00145 · tài liệu · 5 Giá trị: 360 | "(bỏ sót)"
- tb-00145 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00145 · tài liệu · 7a Điều kiện: {"hoat_dong": "su_dung_binh_thuong"} | "(bỏ sót)"
- tb-00145 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00145 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00157 · tài liệu · 7a Điều kiện: {"dien_tich_do": {"don_vi": "phan_tram", "so": 1}} | {}
- tb-00157 · tài liệu · 7b Có điều kiện khác: [] | ["Độ sáng tối đa"]
- tb-00157 · tài liệu · 7c Kiểu giá trị: "toi_da" | "dien_hinh"
- tb-00159 · tuyên bố · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00159 · tuyên bố · 7b Có điều kiện khác: [] | ["phát trực tuyến"]
- tb-00159 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {}
- tb-00159 · tài liệu · 7b Có điều kiện khác: [] | ["phát trực tuyến"]
- tb-00166 · tài liệu · 7a Điều kiện: {"kieu_tan_so": "toi_da"} | {}
- tb-00175 · tài liệu · 7a Điều kiện: {"kieu_tan_so": "toi_da"} | {}
- tb-00179 · tuyên bố · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00179 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {}
- tb-00179 · tài liệu · 7b Có điều kiện khác: [] | ["phát trực tuyến xuyên suốt"]
- tb-00214 · tài liệu · 7a Điều kiện: {"loai_zoom": "ky_thuat_so"} | {}
- tb-00220 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {}
- tb-00220 · tuyên bố · 7b Có điều kiện khác: [] | ["phát video"]
- tb-00220 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {}
- tb-00220 · tài liệu · 7b Có điều kiện khác: [] | ["Thời gian phát lại Video (Giờ)"]
- tb-00228 · tài liệu · 7a Điều kiện: {"kieu_dung_luong": "dien_hinh"} | {}
- tb-00229 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {}
- tb-00229 · tuyên bố · 7b Có điều kiện khác: [] | ["phát video"]
- tb-00229 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {}
- tb-00229 · tài liệu · 7b Có điều kiện khác: [] | ["phát lại Video"]
- tb-00238 · tài liệu · 7a Điều kiện: {} | {"bo_tiep_hop": {"don_vi": "W", "so": 120.0}}
- tb-00263 · tài liệu · 1 Sản phẩm: "dt-xiaomi-redminote14proplus5g" | "(bỏ sót)"
- tb-00263 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00263 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00263 · tài liệu · 4 Thông số: "dung_luong_pin" | "(bỏ sót)"
- tb-00263 · tài liệu · 5 Giá trị: 5110 | "(bỏ sót)"
- tb-00263 · tài liệu · 6 Đơn vị: "mAh" | "(bỏ sót)"
- tb-00263 · tài liệu · 7a Điều kiện: {"kieu_dung_luong": "dien_hinh"} | "(bỏ sót)"
- tb-00263 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00263 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "(bỏ sót)"
- tb-00265 · tuyên bố · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {"bo_phan": "hop_sac"}
- tb-00265 · tài liệu · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {}
- tb-00265 · tài liệu · 7a Điều kiện: {"hoat_dong": "nghe_nhac"} | {}
- tb-00265 · tài liệu · 7b Có điều kiện khác: [] | ["nghe"]
- tb-00273 · tài liệu · 3 Bộ phận: {} | {"bo_phan": "hop_sac"}
- tb-00273 · tài liệu · 7b Có điều kiện khác: ["Các sản phẩm bao gồm hộp sạc"] | []
- tb-00279 · tài liệu · 7b Có điều kiện khác: [] | ["nghe"]
- tb-00290 · tuyên bố · 3 Bộ phận: {} | {"xung_dot:bo_phan": ["tai_nghe", "hop_sac"]}
- tb-00290 · tuyên bố · 7b Có điều kiện khác: ["cho cả tai nghe và hộp sạc"] | []
- tb-00290 · tài liệu · 3 Bộ phận: {} | {"bo_phan": "hop_sac"}
- tb-00290 · tài liệu · 7b Có điều kiện khác: ["AirPods Pro và hộp sạc"] | []
- tb-00291 · tài liệu · 7b Có điều kiện khác: ["AirPods Pro và hộp sạc"] | []
- tb-00292 · tuyên bố · 7a Điều kiện: {"che_do_chong_on": "bat", "hoat_dong": "chua_ro_hoat_dong"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00292 · tuyên bố · 7b Có điều kiện khác: [] | ["bật Chủ Động Khử Tiếng Ồn"]
- tb-00292 · tài liệu · 3 Bộ phận: {"bo_phan": "tai_nghe"} | {}
- tb-00292 · tài liệu · 7a Điều kiện: {"che_do_chong_on": "bat", "hoat_dong": "nghe_nhac"} | {}
- tb-00292 · tài liệu · 7b Có điều kiện khác: [] | ["với một lần sạc", "bật tính năng Chủ Động Khử Tiếng Ồn"]
- tb-00309 · tuyên bố · 5 Giá trị: 2 | 5.0
- tb-00309 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00309 · tài liệu · 1 Sản phẩm: "tn-xiaomi-redmibuds6pro" | "(bỏ sót)"
- tb-00309 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00309 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00309 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00309 · tài liệu · 5 Giá trị: 2 | "(bỏ sót)"
- tb-00309 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00309 · tài liệu · 7a Điều kiện: {"cach_sac_tai_nghe": "qua_hop", "so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00309 · tài liệu · 7b Có điều kiện khác: ["tắt chức năng khử tiếng ồn"] | "(bỏ sót)"
- tb-00309 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00324 · tài liệu · 3 Bộ phận: {"bo_phan": "tai_nghe"} | {}
- tb-00324 · tài liệu · 7a Điều kiện: {"che_do_chong_on": "tat"} | {}
- tb-00324 · tài liệu · 7b Có điều kiện khác: [] | ["Thời lượng pin dài"]
(tổng 101 ô sai)

### P-NN

- tb-00112 · tuyên bố · 7c Kiểu giá trị: "toi_da" | "khong_neu"
- tb-00120 · tài liệu · 7b Có điều kiện khác: [] | ["Độ bền"]
- tb-00128 · tài liệu · 7b Có điều kiện khác: ["dưới nắng chói"] | []
- tb-00134 · tuyên bố · 5 Giá trị: 48 | 5.0
- tb-00134 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00134 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_hoat_dong", "so_phut_sac": {"don_vi": "phut", "so": 5}} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00134 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00134 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00134 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00134 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00134 · tài liệu · 5 Giá trị: 48 | "(bỏ sót)"
- tb-00134 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00134 · tài liệu · 7a Điều kiện: {"so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00134 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00134 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00142 · tuyên bố · 5 Giá trị: 48 | 5.0
- tb-00142 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00142 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_hoat_dong", "so_phut_sac": {"don_vi": "phut", "so": 5}} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00142 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00142 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00142 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00142 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00142 · tài liệu · 5 Giá trị: 48 | "(bỏ sót)"
- tb-00142 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00142 · tài liệu · 7a Điều kiện: {"so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00142 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00142 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00145 · tuyên bố · 5 Giá trị: 360 | 
- tb-00145 · tuyên bố · 6 Đơn vị: "gio" | 
- tb-00145 · tài liệu · 1 Sản phẩm: "dh-xiaomi-watchs4" | "(bỏ sót)"
- tb-00145 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00145 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00145 · tài liệu · 4 Thông số: "thoi_luong_pin" | "(bỏ sót)"
- tb-00145 · tài liệu · 5 Giá trị: 360 | "(bỏ sót)"
- tb-00145 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00145 · tài liệu · 7a Điều kiện: {"hoat_dong": "su_dung_binh_thuong"} | "(bỏ sót)"
- tb-00145 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00145 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00157 · tài liệu · 7a Điều kiện: {"dien_tich_do": {"don_vi": "phan_tram", "so": 1}} | {}
- tb-00157 · tài liệu · 7b Có điều kiện khác: [] | ["Độ sáng tối đa"]
- tb-00159 · tuyên bố · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {}
- tb-00159 · tuyên bố · 7b Có điều kiện khác: [] | ["phát trực tuyến"]
- tb-00159 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {}
- tb-00159 · tài liệu · 7b Có điều kiện khác: [] | ["phát trực tuyến"]
- tb-00166 · tài liệu · 7a Điều kiện: {"kieu_tan_so": "toi_da"} | {}
- tb-00175 · tài liệu · 7a Điều kiện: {"kieu_tan_so": "toi_da"} | {}
- tb-00179 · tuyên bố · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00179 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video_truc_tuyen"} | {}
- tb-00179 · tài liệu · 7b Có điều kiện khác: [] | ["phát trực tuyến xuyên suốt"]
- tb-00214 · tài liệu · 7a Điều kiện: {"loai_zoom": "ky_thuat_so"} | {}
- tb-00220 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {}
- tb-00220 · tuyên bố · 7b Có điều kiện khác: [] | ["phát video"]
- tb-00220 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {}
- tb-00220 · tài liệu · 7b Có điều kiện khác: [] | ["Thời gian phát lại Video (Giờ)"]
- tb-00228 · tài liệu · 7a Điều kiện: {"kieu_dung_luong": "dien_hinh"} | {}
- tb-00229 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {}
- tb-00229 · tuyên bố · 7b Có điều kiện khác: [] | ["phát video"]
- tb-00229 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {}
- tb-00229 · tài liệu · 7b Có điều kiện khác: [] | ["phát lại Video"]
- tb-00238 · tài liệu · 7a Điều kiện: {} | {"bo_tiep_hop": {"don_vi": "W", "so": 120.0}}
- tb-00256 · tuyên bố · 7c Kiểu giá trị: "toi_da" | "khong_neu"
- tb-00263 · tài liệu · 1 Sản phẩm: "dt-xiaomi-redminote14proplus5g" | "(bỏ sót)"
- tb-00263 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00263 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00263 · tài liệu · 4 Thông số: "dung_luong_pin" | "(bỏ sót)"
- tb-00263 · tài liệu · 5 Giá trị: 5110 | "(bỏ sót)"
- tb-00263 · tài liệu · 6 Đơn vị: "mAh" | "(bỏ sót)"
- tb-00263 · tài liệu · 7a Điều kiện: {"kieu_dung_luong": "dien_hinh"} | "(bỏ sót)"
- tb-00263 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00263 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "(bỏ sót)"
- tb-00265 · tuyên bố · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {"bo_phan": "hop_sac"}
- tb-00265 · tài liệu · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {}
- tb-00265 · tài liệu · 7a Điều kiện: {"hoat_dong": "nghe_nhac"} | {}
- tb-00265 · tài liệu · 7b Có điều kiện khác: [] | ["nghe"]
- tb-00273 · tài liệu · 7b Có điều kiện khác: ["Các sản phẩm bao gồm hộp sạc"] | []
- tb-00279 · tài liệu · 7b Có điều kiện khác: [] | ["nghe"]
- tb-00290 · tuyên bố · 3 Bộ phận: {} | {"xung_dot:bo_phan": ["tai_nghe", "hop_sac"]}
- tb-00290 · tuyên bố · 7b Có điều kiện khác: ["cho cả tai nghe và hộp sạc"] | []
- tb-00290 · tài liệu · 7b Có điều kiện khác: ["AirPods Pro và hộp sạc"] | []
- tb-00292 · tuyên bố · 7a Điều kiện: {"che_do_chong_on": "bat", "hoat_dong": "chua_ro_hoat_dong"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00292 · tuyên bố · 7b Có điều kiện khác: [] | ["bật Chủ Động Khử Tiếng Ồn"]
- tb-00292 · tuyên bố · 7c Kiểu giá trị: "toi_da" | "khong_neu"
- tb-00292 · tài liệu · 3 Bộ phận: {"bo_phan": "tai_nghe"} | {}
- tb-00292 · tài liệu · 7a Điều kiện: {"che_do_chong_on": "bat", "hoat_dong": "nghe_nhac"} | {}
- tb-00292 · tài liệu · 7b Có điều kiện khác: [] | ["với một lần sạc", "bật tính năng Chủ Động Khử Tiếng Ồn"]
- tb-00292 · tài liệu · 7c Kiểu giá trị: "toi_da" | "khong_neu"
- tb-00309 · tuyên bố · 5 Giá trị: 2 | 5.0
- tb-00309 · tuyên bố · 6 Đơn vị: "gio" | "phut"
- tb-00309 · tài liệu · 1 Sản phẩm: "tn-xiaomi-redmibuds6pro" | "(bỏ sót)"
- tb-00309 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00309 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00309 · tài liệu · 4 Thông số: "sac_nhanh" | "(bỏ sót)"
- tb-00309 · tài liệu · 5 Giá trị: 2 | "(bỏ sót)"
- tb-00309 · tài liệu · 6 Đơn vị: "gio" | "(bỏ sót)"
- tb-00309 · tài liệu · 7a Điều kiện: {"cach_sac_tai_nghe": "qua_hop", "so_phut_sac": {"don_vi": "phut", "so": 5}} | "(bỏ sót)"
- tb-00309 · tài liệu · 7b Có điều kiện khác: ["tắt chức năng khử tiếng ồn"] | "(bỏ sót)"
- tb-00309 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00324 · tài liệu · 3 Bộ phận: {"bo_phan": "tai_nghe"} | {}
- tb-00324 · tài liệu · 7a Điều kiện: {"che_do_chong_on": "tat"} | {}
- tb-00324 · tài liệu · 7b Có điều kiện khác: [] | ["Thời lượng pin dài"]
(tổng 100 ô sai)

