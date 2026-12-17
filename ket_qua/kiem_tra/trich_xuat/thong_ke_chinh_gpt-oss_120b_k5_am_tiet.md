# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/tuyen_bo/chinh.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 216; số lỗi LLM hay lỗi đọc đầu ra: 1 (tb-00300: llm_khong_tra_ve_dung: empty_blocked_or_incomplete_response).
- Số mục tài liệu: 1184 (giữ 1034, bị loại 150).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 4 | 104 | 108 |
| don_vi_khong_khop | 11 | 43 | 54 |
| kieu_khong_gan_so | 4 | 108 | 112 |
| so_khong_khop | 7 | 77 | 84 |
| trich_khong_co_trong_nguon | 3 | 71 | 74 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_phan | 4 | 26 | 30 |
| bo_tiep_hop | 0 | 62 | 62 |
| cach_sac | 1 | 41 | 42 |
| cach_sac_tai_nghe | 4 | 15 | 19 |
| che_do_camera | 1 | 10 | 11 |
| che_do_hien_thi | 0 | 4 | 4 |
| chenh_lech_nhiet_do | 0 | 3 | 3 |
| chuan_do_sau | 7 | 78 | 85 |
| dai_luong | 0 | 2 | 2 |
| do_sau | 0 | 14 | 14 |
| gia_tri | 2 | 0 | 2 |
| hoat_dong | 11 | 32 | 43 |
| hoat_dong_bi_cam | 0 | 3 | 3 |
| hoat_dong_cho_phep | 0 | 5 | 5 |
| kieu_dung_luong | 0 | 3 | 3 |
| kieu_tan_so | 0 | 3 | 3 |
| loai_nuoc | 0 | 24 | 24 |
| loai_zoom | 14 | 47 | 61 |
| thoi_gian_ngam | 0 | 2 | 2 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 67.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 30/216.
- Số mục tài liệu giữ có dieu_kien_khac: 380/1034.

Cụm ở phía tuyên bố:

- bo_phan: Dynamic AMOLED 2X (x1)
- bo_phan: một lần sạc đầy (x1)
- che_do_hoat_dong: Always On Display (x1)
- che_do_hoat_dong: HBM (x1)
- che_do_hoat_dong: bật Chủ Động Khử Tiếng Ồn (x2)
- che_do_hoat_dong: bật chế độ Màn hình luôn bật (Always On Display) (x1)
- che_do_hoat_dong: chịu nước, bụi (x1)
- che_do_hoat_dong: có tính năng Thiết Bị Trợ Thính (x1)
- che_do_hoat_dong: lướt mạng xã hội (x1)
- che_do_hoat_dong: nghe (x1)
- che_do_hoat_dong: phát trực tuyến (x1)
- che_do_hoat_dong: phát video (x4)
- che_do_hoat_dong: quay phim Dolby Vision (x1)
- che_do_hoat_dong: sạc nhanh (x1)
- che_do_hoat_dong: thời lượng hoạt động (x1)
- che_do_hoat_dong: ở chế độ Always On Display (x1)
- dieu_kien_do: chỉ với một lần sạc (x1)
- dieu_kien_do: theo tiêu chuẩn IEC 60529 (x1)
- dieu_kien_do: âm 20 độ C (x1)
- dieu_kien_do: ở mọi khoảng cách (x1)
- phu_kien: MagSafe (USB‑C) (x1)
- phu_kien: USB-C (x1)
- phu_kien: có dây (x1)
- phu_kien: hỗ trợ Qi, USB‑C (x1)
- phu_kien: không dây (x1)
- phu_kien: sạc nhanh (x1)
- phu_kien: sạc nhanh thông minh (x1)

Cụm ở phía tài liệu:

- bo_phan: Chứng nhận cấp độ kháng bụi (x1)
- bo_phan: Chứng nhận cấp độ kháng nước (x4)
- bo_phan: Màn hình bảo vệ mắt (x2)
- bo_phan: Màn hình bảo vệ mắt 1.5K (x1)
- bo_phan: Màn hình chính (x5)
- bo_phan: PWM Điều chỉnh độ sáng (x1)
- bo_phan: Pin dung lượng lớn (x3)
- bo_phan: Thu phóng (x12)
- bo_phan: Thời lượng pin sau một lần sạc (x1)
- bo_phan: Tần suất làm mới (x3)
- bo_phan: Viên pin (x2)
- bo_phan: Viên pin OPPO Silicon-carbon (x2)
- bo_phan: Viên pin nguyên khối (x2)
- bo_phan: dung lượng pin 5000mAh (x1)
- bo_phan: một lần sạc (x1)
- bo_phan: pin 5110mAh (x1)
- bo_phan: tần số làm mới (x5)
- bo_phan: với một lần sạc (x10)
- bo_phan: xếp hạng (x1)
- bo_phan: zoom mượt mà (x2)
- bo_phan: Độ bền (x9)
- bo_phan: Độ sáng tối đa (x1)
- bo_phan: độ sáng cực đại cục bộ (x1)
- bo_phan: độ sáng siêu cao (x1)
- bo_phan: độ sáng tối đa kích thích (x1)
- che_do_hoat_dong: Always On Display (x2)
- che_do_hoat_dong: Bật AOD (x9)
- che_do_hoat_dong: Dung lượng pin của Samsung Galaxy S25 Ultra là bao nhiêu? (x1)
- che_do_hoat_dong: EU: PPS(11V/5A) (x2)
- che_do_hoat_dong: HBM (x2)
- che_do_hoat_dong: Màn hình bảo vệ mắt (x1)
- che_do_hoat_dong: Mạng xã hội (x3)
- che_do_hoat_dong: Nhìn xa hơn những gì bạn từng tưởng tượng (x2)
- che_do_hoat_dong: PD(9V/1.3A) (x2)
- che_do_hoat_dong: Phát lại Video (x3)
- che_do_hoat_dong: Pin Galaxy S25 Ultra sử dụng được bao lâu? (x2)
- che_do_hoat_dong: Quay phim liên tục ở chế độ Dolby Vision (x4)
- che_do_hoat_dong: SUPERVOOCTM (x3)
- che_do_hoat_dong: SUPERVOOCTM2.0 (x3)
- che_do_hoat_dong: Thời gian nghe (x27)
- che_do_hoat_dong: Thời gian phát lại Video (Giờ) (x1)
- che_do_hoat_dong: Thời lượng pin dài (x19)
- che_do_hoat_dong: Thời lượng pin sau một lần sạc (x9)
- che_do_hoat_dong: Tần suất làm mới (x1)
- che_do_hoat_dong: Tần số làm tươi màn hình (x1)
- che_do_hoat_dong: Tần số lấy mẫu cảm ứng (x1)
- che_do_hoat_dong: VOOC4.0 (x3)
- che_do_hoat_dong: bảo vệ khỏi bị trầy xước, bụi và nước (x1)
- che_do_hoat_dong: bật cảm biến nhịp tim (x2)
- che_do_hoat_dong: bật cảm biến nhịp tim trong khi tập luyện (x4)
- che_do_hoat_dong: bật tính năng Chủ Động Khử Tiếng Ồn (x12)
- che_do_hoat_dong: bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x10)
- che_do_hoat_dong: cho người dùng tính năng Thiết Bị Trợ Thính (x5)
- che_do_hoat_dong: chế độ Bluetooth codec AAC (x1)
- che_do_hoat_dong: chế độ HBM (x1)
- che_do_hoat_dong: codec AAC (x1)
- che_do_hoat_dong: hoạt động (x2)
- che_do_hoat_dong: hoạt động liên tục (x5)
- che_do_hoat_dong: khi bật cảm biến nhịp tim trong khi tập luyện (x4)
- che_do_hoat_dong: khi bật tính năng Chủ Động Khử Tiếng Ồn (x8)
- che_do_hoat_dong: khi bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x6)
- che_do_hoat_dong: khi âm lượng được đặt ở mức 50% và tính năng Chủ Động Khử Tiếng Ồn được bật (x2)
- che_do_hoat_dong: khả năng zoom mượt mà (x2)
- che_do_hoat_dong: liên tục (x2)
- che_do_hoat_dong: nghe (x24)
- che_do_hoat_dong: phát lại Video (x1)
- che_do_hoat_dong: phát trực tuyến (x3)
- che_do_hoat_dong: phát trực tuyến xuyên suốt (x2)
- che_do_hoat_dong: quay lại (x1)
- che_do_hoat_dong: sạc nhanh (x1)
- che_do_hoat_dong: sạc siêu nhanh (x8)
- che_do_hoat_dong: thiếu sáng (x6)
- che_do_hoat_dong: thời gian nghe (x1)
- che_do_hoat_dong: tính năng Chủ Động Khử Tiếng Ồn được bật (x6)
- che_do_hoat_dong: tăng thời gian nghe (x3)
- che_do_hoat_dong: tần số làm mới (x1)
- che_do_hoat_dong: tập luyện (x2)
- che_do_hoat_dong: tắt chức năng chống ồn (x6)
- che_do_hoat_dong: Điều kiện sạc nhanh (x1)
- che_do_hoat_dong: Điều kiện thử nghiệm thời lượng pin (x1)
- che_do_hoat_dong: Độ bền (x4)
- che_do_hoat_dong: Độ sáng cực đại (x1)
- che_do_hoat_dong: Độ sáng tối đa (x5)
- che_do_hoat_dong: điều chỉnh độ sáng thấp dần (x1)
- che_do_hoat_dong: đối tượng được nhìn thấy khi đi qua cầu (x11)
- che_do_hoat_dong: độ sáng cực đại cục bộ (x5)
- che_do_hoat_dong: độ sáng siêu cao (x3)
- che_do_hoat_dong: độ sáng thấp dần (x2)
- che_do_hoat_dong: độ sáng tối đa kích thích (x5)
- che_do_hoat_dong: ở chế độ Always On Display (x2)
- che_do_hoat_dong: ở chế độ HBM (x3)
- dieu_kien_do: -20℃ (x3)
- dieu_kien_do: 20% pin (x1)
- dieu_kien_do: 200-240V (x4)
- dieu_kien_do: 30 phút (x1)
- dieu_kien_do: 5 phút (x10)
- dieu_kien_do: 9V/1.3A (x1)
- dieu_kien_do: Khi điện áp đầu vào là 200-240V (x12)
- dieu_kien_do: Thời lượng pin sau một lần sạc (x2)
- dieu_kien_do: chế độ Bluetooth codec AAC (x4)
- dieu_kien_do: còn ít nhất 20% pin (x1)
- dieu_kien_do: dùng 2 ngày (x3)
- dieu_kien_do: không quá 5°C (x1)
- dieu_kien_do: mức pin sạc 100% (x2)
- dieu_kien_do: mức âm lượng 50% (x2)
- dieu_kien_do: pin sạc 100% (x4)
- dieu_kien_do: sạc 5 phút (x5)
- dieu_kien_do: theo tiêu chuẩn IEC 60529 (x1)
- dieu_kien_do: trong 10 phút (x9)
- dieu_kien_do: trong 30 phút (x9)
- dieu_kien_do: trong 5 phút (x2)
- dieu_kien_do: trong nước thường (x2)
- dieu_kien_do: từ 0.6x đến 120x (x2)
- dieu_kien_do: từ 10x đến 60x (x2)
- dieu_kien_do: từ 60x đến 120x (x2)
- dieu_kien_do: với một lần sạc (x4)
- dieu_kien_do: âm lượng 50% (x4)
- dieu_kien_do: âm lượng được đặt ở mức 50% (x4)
- dieu_kien_do: ít nhất 20% pin (x1)
- dieu_kien_do: độ sáng màn hình dưới 70nit (x3)
- dieu_kien_do: độ sâu (x2)
- dieu_kien_do: độ sâu 1,5 m (x12)
- dieu_kien_do: độ sâu 1,5 m trong nước thường trong 30 phút (x2)
- dieu_kien_do: độ sâu 50 m (x11)
- dieu_kien_do: độ sâu 50 m trong nước thường trong 10 phút (x2)
- phien_ban: Redmi Note 14 Pro 5G (x2)
- phien_ban: Redmi Note 14 Pro+ 5G (x2)
- phu_kien: EU: PPS(11V/5A) (x3)
- phu_kien: PD(9V/1.3A) (x3)
- phu_kien: SUPERVOOCTM (x4)
- phu_kien: SUPERVOOCTM2.0 (x4)
- phu_kien: Sạc nhanh HyperCharge 120W (x4)
- phu_kien: VOOC4.0 (x3)
- phu_kien: cho người dùng tính năng Thiết Bị Trợ Thính (x3)
- phu_kien: một lần sạc (x1)
- phu_kien: sạc 5 phút (x2)
- phu_kien: với một lần sạc (x21)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 39.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 99,5% (215/216).
