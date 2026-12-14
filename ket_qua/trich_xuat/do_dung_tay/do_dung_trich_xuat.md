# Độ đúng trích xuất bảy trường (Bước 28, việc 28.3)

- Đáp án: `data\nhan\trich_xuat_tay.jsonl`, 50 câu (chỉ dòng da_do = true).
- Trích xuất: `E:\baitap\KLTN\KLTN\ket_qua\trich_xuat\thu_openai_gpt-oss-120b_k5_am_tiet.jsonl`, `E:\baitap\KLTN\KLTN\ket_qua\trich_xuat\chinh_openai_gpt-oss-120b_k5_am_tiet.jsonl`.
- P = xu_ly_lai đầy đủ (neo nguồn, kiểm tra đầy đủ); P-NN = xu_ly_lai(neo_nguon=False, kiem_day_du=False).

Mỗi ô bảng: đúng/tổng (tỉ lệ). Phía tài liệu: câu không có bằng chứng không có phiếu tài liệu; đoạn của đáp án nằm ngoài các đoạn truy hồi thì không chấm (lỗi truy hồi, đếm riêng ở mục bỏ sót); mục bỏ sót tính sai mọi trường. Mục ghép theo đoạn và giá trị, nên ô 5 phía tài liệu chỉ sai ở mục bỏ sót.

## Bảng 1. Trên mọi ô

| Trường | Tuyên bố P | Tuyên bố P-NN | Tài liệu P | Tài liệu P-NN |
|---|---|---|---|---|
| 1 Sản phẩm | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 2 Phiên bản | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 3 Bộ phận | 49/50 (98,0%) | 48/50 (96,0%) | 40/44 (90,9%) | 41/44 (93,2%) |
| 4 Thông số | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 5 Giá trị | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 6 Đơn vị | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 7a Điều kiện | 42/50 (84,0%) | 41/50 (82,0%) | 36/44 (81,8%) | 36/44 (81,8%) |
| 7b Có điều kiện khác | 46/50 (92,0%) | 46/50 (92,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 7c Kiểu giá trị | 50/50 (100,0%) | 49/50 (98,0%) | 42/44 (95,5%) | 36/44 (81,8%) |
| 7 Điều kiện (7a+7b+7c) | 42/50 (84,0%) | 41/50 (82,0%) | 35/44 (79,5%) | 32/44 (72,7%) |
| Cả phiếu đúng | 41/50 (82,0%) | 39/50 (78,0%) | 32/44 (72,7%) | 30/44 (68,2%) |

## Bảng 2. Chỉ ô có nội dung (đáp án hoặc đầu ra khác rỗng)

| Trường | Tuyên bố P | Tuyên bố P-NN | Tài liệu P | Tài liệu P-NN |
|---|---|---|---|---|
| 1 Sản phẩm | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 2 Phiên bản | 0/0 (-) | 0/0 (-) | 0/1 (0,0%) | 0/1 (0,0%) |
| 3 Bộ phận | 3/4 (75,0%) | 2/4 (50,0%) | 4/8 (50,0%) | 2/5 (40,0%) |
| 4 Thông số | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 5 Giá trị | 50/50 (100,0%) | 50/50 (100,0%) | 43/44 (97,7%) | 43/44 (97,7%) |
| 6 Đơn vị | 41/41 (100,0%) | 41/41 (100,0%) | 38/39 (97,4%) | 38/39 (97,4%) |
| 7a Điều kiện | 15/23 (65,2%) | 14/23 (60,9%) | 31/39 (79,5%) | 29/37 (78,4%) |
| 7b Có điều kiện khác | 1/5 (20,0%) | 1/5 (20,0%) | 0/1 (0,0%) | 0/1 (0,0%) |
| 7c Kiểu giá trị | 15/15 (100,0%) | 15/16 (93,8%) | 26/28 (92,9%) | 22/30 (73,3%) |
| 7 Điều kiện (7a+7b+7c) | 19/27 (70,4%) | 18/27 (66,7%) | 32/41 (78,0%) | 27/39 (69,2%) |
| Cả phiếu đúng | 41/50 (82,0%) | 39/50 (78,0%) | 32/44 (72,7%) | 30/44 (68,2%) |

## Điều kiện 7a theo cặp (khóa, giá trị)

| Phía | Phiên bản | Precision | Recall |
|---|---|---|---|
| Tuyên bố | P | 20/26 (76,9%) | 20/24 (83,3%) |
| Tuyên bố | P-NN | 19/25 (76,0%) | 19/24 (79,2%) |
| Tài liệu | P | 51/54 (94,4%) | 51/56 (91,1%) |
| Tài liệu | P-NN | 47/48 (97,9%) | 47/56 (83,9%) |

## Mục tài liệu bỏ sót

| Phiên bản | Mục được chấm | Bỏ sót | Trong đó neo nguồn loại | Ngoài truy hồi (không chấm) |
|---|---|---|---|---|
| P | 44 | 1/44 (2,3%) | 0 | 5 |
| P-NN | 44 | 1/44 (2,3%) | 0 | 5 |

Ngoài truy hồi: tb-00093, tb-00101, tb-00043, tb-00052, tb-00061.

## Danh sách ô sai

Dạng: `mã · phía · trường: đáp án | đầu ra`. Ô gộp 7 và cả phiếu không liệt kê (suy ra từ các ô trên).

### P

- tb-00068 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 20}, "cap_sac": "cap_di_kem", "moc_phan_tram": {"don_vi": "phan_tram", "so": 80}} | {"bo_tiep_hop": {"don_vi": "W", "so": 20.0}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 80.0}}
- tb-00071 · tuyên bố · 7a Điều kiện: {"hoat_dong": "su_dung_binh_thuong"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00072 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 20}, "cap_sac": "cap_di_kem", "moc_phan_tram": {"don_vi": "phan_tram", "so": 80}} | {"bo_tiep_hop": {"don_vi": "W", "so": 20.0}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 80.0}}
- tb-00002 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {"xung_dot:hoat_dong": ["chua_ro_loai_video", "chua_ro_hoat_dong"]}
- tb-00011 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {"hoat_dong": "chua_ro_loai_video"}
- tb-00015 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00015 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng gay gắt"] | []
- tb-00030 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00030 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng mạnh"] | []
- tb-00035 · tuyên bố · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 40}, "cach_sac": "cap", "moc_phan_tram": {"don_vi": "phan_tram", "so": 50}} | {"bo_tiep_hop": {"don_vi": "W", "so": 40.0}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 50.0}}
- tb-00085 · tài liệu · 7a Điều kiện: {} | {"kieu_tan_so": "toi_da"}
- tb-00087 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00087 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng gắt"] | []
- tb-00102 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "tu_tang_sang"}
- tb-00102 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh sáng mạnh"] | []
- tb-00103 · tài liệu · 7a Điều kiện: {} | {"kieu_tan_so": "toi_da"}
- tb-00106 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 67}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 100}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 100.0}}
- tb-00108 · tuyên bố · 7a Điều kiện: {"hoat_dong": "su_dung_lien_tuc"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00109 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 67}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 100}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 100.0}}
- tb-00044 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00047 · tài liệu · 3 Bộ phận: {} | {"bo_phan": "kem_hop_sac"}
- tb-00048 · tuyên bố · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {"bo_phan": "hop_sac"}
- tb-00051 · tài liệu · 3 Bộ phận: {} | {"bo_phan": "kem_hop_sac"}
- tb-00054 · tài liệu · 1 Sản phẩm: "tn-samsung-buds3pro" | "(bỏ sót)"
- tb-00054 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 4 Thông số: "khang_nuoc" | "(bỏ sót)"
- tb-00054 · tài liệu · 5 Giá trị: {"bui": 5, "nuoc": 7} | "(bỏ sót)"
- tb-00054 · tài liệu · 6 Đơn vị:  | "(bỏ sót)"
- tb-00054 · tài liệu · 7a Điều kiện: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00054 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00062 · tài liệu · 3 Bộ phận: {} | {"bo_phan": "tai_nghe"}
(tổng 33 ô sai)

### P-NN

- tb-00068 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 20}, "cap_sac": "cap_di_kem", "moc_phan_tram": {"don_vi": "phan_tram", "so": 80}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 80.0}}
- tb-00068 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "toi_da"
- tb-00071 · tuyên bố · 7a Điều kiện: {"hoat_dong": "su_dung_binh_thuong"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00072 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 20}, "cap_sac": "cap_di_kem", "moc_phan_tram": {"don_vi": "phan_tram", "so": 80}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 80.0}}
- tb-00072 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "toi_da"
- tb-00002 · tuyên bố · 7a Điều kiện: {"hoat_dong": "chua_ro_loai_video"} | {"xung_dot:hoat_dong": ["chua_ro_loai_video", "chua_ro_hoat_dong"]}
- tb-00011 · tài liệu · 7a Điều kiện: {"hoat_dong": "xem_video"} | {"hoat_dong": "chua_ro_loai_video"}
- tb-00015 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00015 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng gay gắt"] | []
- tb-00030 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00030 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng mạnh"] | []
- tb-00033 · tuyên bố · 7a Điều kiện: {"loai_zoom": "quang_hoc"} | {}
- tb-00035 · tuyên bố · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 40}, "cach_sac": "cap", "moc_phan_tram": {"don_vi": "phan_tram", "so": 50}} | {"bo_tiep_hop": {"don_vi": "W", "so": 40.0}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 50.0}}
- tb-00035 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 40}, "cach_sac": "cap", "moc_phan_tram": {"don_vi": "phan_tram", "so": 50}} | {"bo_tiep_hop": {"don_vi": "W", "so": 40.0}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 50.0}}
- tb-00083 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00086 · tài liệu · 7a Điều kiện: {"kieu_dung_luong": "dien_hinh"} | {}
- tb-00086 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00087 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "ngoai_troi"}
- tb-00087 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh nắng gắt"] | []
- tb-00089 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00097 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00102 · tuyên bố · 7a Điều kiện: {} | {"che_do_hien_thi": "tu_tang_sang"}
- tb-00102 · tuyên bố · 7b Có điều kiện khác: ["dưới ánh sáng mạnh"] | []
- tb-00102 · tuyên bố · 7c Kiểu giá trị: "khong_neu" | "toi_da"
- tb-00106 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 67}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 100}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 100.0}}
- tb-00108 · tuyên bố · 7a Điều kiện: {"hoat_dong": "su_dung_lien_tuc"} | {"hoat_dong": "chua_ro_hoat_dong"}
- tb-00109 · tài liệu · 7a Điều kiện: {"bo_tiep_hop": {"don_vi": "W", "so": 67}, "moc_phan_tram": {"don_vi": "phan_tram", "so": 100}} | {"moc_phan_tram": {"don_vi": "phan_tram", "so": 100.0}}
- tb-00041 · tài liệu · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {}
- tb-00044 · tuyên bố · 3 Bộ phận: {"bo_phan": "tai_nghe"} | {}
- tb-00044 · tài liệu · 7c Kiểu giá trị: "dien_hinh" | "khong_neu"
- tb-00048 · tuyên bố · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {"bo_phan": "hop_sac"}
- tb-00054 · tài liệu · 1 Sản phẩm: "tn-samsung-buds3pro" | "(bỏ sót)"
- tb-00054 · tài liệu · 2 Phiên bản: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 3 Bộ phận: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 4 Thông số: "khang_nuoc" | "(bỏ sót)"
- tb-00054 · tài liệu · 5 Giá trị: {"bui": 5, "nuoc": 7} | "(bỏ sót)"
- tb-00054 · tài liệu · 6 Đơn vị:  | "(bỏ sót)"
- tb-00054 · tài liệu · 7a Điều kiện: {} | "(bỏ sót)"
- tb-00054 · tài liệu · 7b Có điều kiện khác: [] | "(bỏ sót)"
- tb-00054 · tài liệu · 7c Kiểu giá trị: "khong_neu" | "(bỏ sót)"
- tb-00056 · tài liệu · 3 Bộ phận: {"bo_phan": "kem_hop_sac"} | {}
(tổng 41 ô sai)

