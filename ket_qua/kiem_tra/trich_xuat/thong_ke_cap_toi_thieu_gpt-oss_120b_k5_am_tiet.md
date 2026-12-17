# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/cap_toi_thieu.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 89; số lỗi LLM hay lỗi đọc đầu ra: 0.
- Số mục tài liệu: 444 (giữ 397, bị loại 47).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 1 | 21 | 22 |
| don_vi_khong_khop | 9 | 26 | 35 |
| kieu_khong_gan_so | 1 | 28 | 29 |
| so_khong_khop | 0 | 8 | 8 |
| trich_khong_co_trong_nguon | 2 | 42 | 44 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_phan | 3 | 17 | 20 |
| bo_tiep_hop | 0 | 30 | 30 |
| cach_sac | 0 | 20 | 20 |
| cach_sac_tai_nghe | 0 | 3 | 3 |
| che_do_camera | 0 | 4 | 4 |
| che_do_hien_thi | 0 | 3 | 3 |
| chuan_do_sau | 4 | 16 | 20 |
| do_sau | 0 | 2 | 2 |
| gia_tri | 2 | 0 | 2 |
| hoat_dong | 9 | 15 | 24 |
| hoat_dong_bi_cam | 0 | 1 | 1 |
| hoat_dong_cho_phep | 0 | 2 | 2 |
| loai_nuoc | 0 | 15 | 15 |
| loai_zoom | 3 | 13 | 16 |
| thoi_gian_ngam | 1 | 0 | 1 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 18.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 29/89.
- Số mục tài liệu giữ có dieu_kien_khac: 175/397.

Cụm ở phía tuyên bố:

- bo_phan: Dynamic AMOLED 2X (x1)
- che_do_hoat_dong: Always On Display (x1)
- che_do_hoat_dong: HBM (x2)
- che_do_hoat_dong: Thiết Bị Trợ Thính (x1)
- che_do_hoat_dong: bơi ở biển (x1)
- che_do_hoat_dong: bật chế độ Màn hình luôn bật (Always On Display) (x1)
- che_do_hoat_dong: bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x1)
- che_do_hoat_dong: khi bật cảm biến nhịp tim trong lúc tập luyện (x1)
- che_do_hoat_dong: lướt mạng xã hội (x2)
- che_do_hoat_dong: lặn (x1)
- che_do_hoat_dong: nghe (x4)
- che_do_hoat_dong: phát trực tuyến (x1)
- che_do_hoat_dong: phát video (x2)
- che_do_hoat_dong: quay phim Dolby Vision (x1)
- che_do_hoat_dong: tắm biển (x1)
- che_do_hoat_dong: với một lần sạc (x1)
- dieu_kien_do: chỉ với một lần sạc (x1)
- dieu_kien_do: khi ngâm ở độ sâu 3 m (x1)
- dieu_kien_do: một lần sạc đầy (x1)
- dieu_kien_do: ngâm trong 60 phút (x1)
- dieu_kien_do: với một lần sạc (x1)
- phu_kien: không dây (x1)
- phu_kien: sạc nhanh (x1)

Cụm ở phía tài liệu:

- bo_phan: Màn hình chính (x1)
- bo_phan: Phát lại Video (x1)
- bo_phan: Pin Galaxy S25 Ultra (x1)
- bo_phan: Thu phóng (x3)
- bo_phan: dung lượng pin 5000mAh (x1)
- bo_phan: một lần sạc (x4)
- bo_phan: pin 5000mAh (x1)
- bo_phan: pin 5110mAh (x2)
- bo_phan: với một lần sạc (x4)
- bo_phan: Độ bền (x1)
- che_do_hoat_dong: Always On Display (x2)
- che_do_hoat_dong: Always On Display (AOD) (x1)
- che_do_hoat_dong: Bật AOD (x5)
- che_do_hoat_dong: Cảnh quan thành phố (x1)
- che_do_hoat_dong: HBM (x7)
- che_do_hoat_dong: Mạng xã hội (x2)
- che_do_hoat_dong: PWM Điều chỉnh độ sáng (x1)
- che_do_hoat_dong: Phát lại Video (x2)
- che_do_hoat_dong: Quay phim (x2)
- che_do_hoat_dong: Quay phim liên tục ở chế độ Dolby Vision (x4)
- che_do_hoat_dong: Thời gian nghe (x26)
- che_do_hoat_dong: Thời gian phát lại Video (x1)
- che_do_hoat_dong: bật cảm biến nhịp tim (x4)
- che_do_hoat_dong: bật tính năng Chủ Động Khử Tiếng Ồn (x9)
- che_do_hoat_dong: bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x5)
- che_do_hoat_dong: cho người dùng tính năng Thiết Bị Trợ Thính (x6)
- che_do_hoat_dong: chế độ HBM (x2)
- che_do_hoat_dong: có khả năng bảo vệ (x1)
- che_do_hoat_dong: hoạt động liên tục (x4)
- che_do_hoat_dong: khi bật cảm biến nhịp tim (x1)
- che_do_hoat_dong: khi bật cảm biến nhịp tim trong khi tập luyện (x5)
- che_do_hoat_dong: khi bật tính năng Chủ Động Khử Tiếng Ồn (x10)
- che_do_hoat_dong: khi bật tính năng Chủ Động Khử Tiếng ồn (x2)
- che_do_hoat_dong: khi bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x8)
- che_do_hoat_dong: khi âm lượng được đặt ở mức 50% và tính năng Chủ Động Khử Tiếng Ồn được bật (x2)
- che_do_hoat_dong: liên tục (x3)
- che_do_hoat_dong: nghe (x29)
- che_do_hoat_dong: phát trực tuyến (x2)
- che_do_hoat_dong: phát trực tuyến xuyên suốt (x1)
- che_do_hoat_dong: siêu cao (x1)
- che_do_hoat_dong: sạc siêu nhanh (x4)
- che_do_hoat_dong: thời gian nghe (x2)
- che_do_hoat_dong: trong khi tập luyện (x2)
- che_do_hoat_dong: tính năng Chủ Động Khử Tiếng Ồn được bật (x4)
- che_do_hoat_dong: tăng thời gian nghe (x3)
- che_do_hoat_dong: tập luyện (x3)
- che_do_hoat_dong: với một lần sạc (x3)
- che_do_hoat_dong: Độ sáng tối đa (x2)
- che_do_hoat_dong: điều chỉnh độ sáng thấp dần PVM (x1)
- che_do_hoat_dong: độ sáng cực đại cục bộ (x1)
- che_do_hoat_dong: độ sáng siêu cao (x1)
- che_do_hoat_dong: độ sáng tối đa kích thích (x1)
- dieu_kien_do: -20℃ (x3)
- dieu_kien_do: 5 phút (x10)
- dieu_kien_do: Khi điện áp đầu vào là 200-240V (x2)
- dieu_kien_do: Mặc định (x1)
- dieu_kien_do: dùng 2 ngày (x1)
- dieu_kien_do: khi âm lượng được đặt ở mức 50% (x1)
- dieu_kien_do: khi điện áp đầu vào là 200-240V (x1)
- dieu_kien_do: khi độ sáng màn hình dưới 70nit (x1)
- dieu_kien_do: trong 10 phút (x1)
- dieu_kien_do: trong 30 phút (x1)
- dieu_kien_do: trong nước thường (x5)
- dieu_kien_do: tùy thuộc vào điện áp đầu vào khác nhau ở các khu vực khác nhau (x2)
- dieu_kien_do: với dung lượng pin 5000mAh (x1)
- dieu_kien_do: với một lần sạc (x7)
- dieu_kien_do: âm lượng được đặt ở mức 50% (x4)
- dieu_kien_do: độ sáng màn hình dưới 70nit (x1)
- dieu_kien_do: độ sâu 1,5 m (x2)
- dieu_kien_do: độ sâu 50 m (x1)
- phu_kien: EU: PPS(11V/5A) (x1)
- phu_kien: PD(9V/1.3A) (x1)
- phu_kien: SUPERVOOCTM (x1)
- phu_kien: SUPERVOOCTM2.0 (x3)
- phu_kien: Sạc dự phòng Xiaomi 33W Power Bank (x2)
- phu_kien: VOOC4.0 (x1)
- phu_kien: một lần sạc (x1)
- phu_kien: với một lần sạc (x10)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 12.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 96,6% (86/89).
