# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: ket_qua/kiem_tra/dau_cuoi/tuyen_bo_tu_dong.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 205; số lỗi LLM hay lỗi đọc đầu ra: 0.
- Số mục tài liệu: 1111 (giữ 981, bị loại 130).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 1 | 103 | 104 |
| don_vi_khong_khop | 9 | 29 | 38 |
| kieu_khong_gan_so | 9 | 69 | 78 |
| sai_luoc_do | 0 | 1 | 1 |
| so_khong_khop | 6 | 76 | 82 |
| trich_khong_co_trong_nguon | 4 | 75 | 79 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_phan | 0 | 29 | 29 |
| bo_tiep_hop | 0 | 62 | 62 |
| cach_sac | 0 | 44 | 44 |
| cach_sac_tai_nghe | 0 | 18 | 18 |
| che_do_camera | 0 | 14 | 14 |
| che_do_hien_thi | 0 | 4 | 4 |
| chenh_lech_nhiet_do | 0 | 1 | 1 |
| chuan_do_sau | 4 | 71 | 75 |
| dai_luong | 0 | 4 | 4 |
| do_sau | 0 | 19 | 19 |
| gia_tri | 2 | 0 | 2 |
| hoat_dong | 4 | 36 | 40 |
| hoat_dong_bi_cam | 0 | 1 | 1 |
| kieu_dung_luong | 0 | 9 | 9 |
| kieu_tan_so | 0 | 1 | 1 |
| loai_nuoc | 0 | 18 | 18 |
| loai_zoom | 2 | 30 | 32 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 80.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 23/205.
- Số mục tài liệu giữ có dieu_kien_khac: 364/981.

Cụm ở phía tuyên bố:

- che_do_hoat_dong: Always On Display (x1)
- che_do_hoat_dong: bật Chủ Động Khử Tiếng Ồn (x1)
- che_do_hoat_dong: bật Chủ Động Khử Tiếng ồn (x1)
- che_do_hoat_dong: bật chế độ Màn hình luôn bật (x1)
- che_do_hoat_dong: dưới ánh sáng mặt trời gay gắt (x1)
- che_do_hoat_dong: dưới ánh sáng mặt trời mạnh nhất (x1)
- che_do_hoat_dong: lướt mạng xã hội (x1)
- che_do_hoat_dong: nghe (x4)
- che_do_hoat_dong: phát video (x2)
- che_do_hoat_dong: pin kéo dài (x1)
- che_do_hoat_dong: sạc nhanh (x1)
- che_do_hoat_dong: thời lượng hoạt động (x1)
- che_do_hoat_dong: ở chế độ Always On Display (x1)
- dieu_kien_do: chỉ với một lần sạc (x2)
- dieu_kien_do: dưới ánh nắng gay gắt (x2)
- dieu_kien_do: trong môi trường khắc nghiệt âm 20 độ C (x1)
- phu_kien: một lần sạc đầy (x1)

Cụm ở phía tài liệu:

- bo_phan: Màn hình bảo vệ mắt 1.5K (x1)
- bo_phan: Màn hình chính (x4)
- bo_phan: Pin dung lượng lớn (x3)
- bo_phan: Thời lượng pin sau một lần sạc (x1)
- bo_phan: Viên pin (x1)
- bo_phan: Viên pin OPPO Silicon-carbon (x2)
- bo_phan: Viên pin nguyên khối (x2)
- bo_phan: dung lượng pin 5000mAh (x1)
- bo_phan: pin 5000mAh (x1)
- bo_phan: pin 5110mAh (x3)
- bo_phan: tần số làm mới (x5)
- bo_phan: với một lần sạc (x7)
- bo_phan: Điều kiện thử nghiệm thời lượng pin (x1)
- che_do_hoat_dong: Always On Display (x2)
- che_do_hoat_dong: Bật AOD (x10)
- che_do_hoat_dong: Chứng nhận cấp độ kháng bụi IP6X (x3)
- che_do_hoat_dong: Chứng nhận cấp độ kháng nước IPX8 (x6)
- che_do_hoat_dong: Cảnh quan thành phố (x2)
- che_do_hoat_dong: Khi bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x2)
- che_do_hoat_dong: Mạng xã hội (x3)
- che_do_hoat_dong: Phát lại Video (x1)
- che_do_hoat_dong: Quay phim liên tục (x2)
- che_do_hoat_dong: Thời gian nghe (x31)
- che_do_hoat_dong: Thời gian phát lại Video (x1)
- che_do_hoat_dong: Thời lượng pin dài (x23)
- che_do_hoat_dong: Thời lượng pin sau một lần sạc (x10)
- che_do_hoat_dong: bật cảm biến nhịp tim (x3)
- che_do_hoat_dong: bật cảm biến nhịp tim trong khi tập luyện (x2)
- che_do_hoat_dong: bật tính năng Chủ Động Khử Tiếng Ồn (x7)
- che_do_hoat_dong: bật tính năng Chủ Động Khử Tiếng ồn (x2)
- che_do_hoat_dong: bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x8)
- che_do_hoat_dong: cho người dùng tính năng Thiết Bị Trợ Thính (x8)
- che_do_hoat_dong: chế độ HBM (x2)
- che_do_hoat_dong: chống mồ hôi (x4)
- che_do_hoat_dong: các điều kiện chống nước (x3)
- che_do_hoat_dong: có thể hỗ trợ phát trực tuyến xuyên suốt 21 giờ liên tục (x1)
- che_do_hoat_dong: dưới nắng chói (x1)
- che_do_hoat_dong: hoạt động liên tục (x7)
- che_do_hoat_dong: hoạt động ngoài trời (x1)
- che_do_hoat_dong: khi bật cảm biến nhịp tim trong khi tập luyện (x6)
- che_do_hoat_dong: khi bật tính năng Chủ Động Khử Tiếng Ồn (x10)
- che_do_hoat_dong: khi bật tính năng Chủ Động Khử Tiếng ồn (x2)
- che_do_hoat_dong: khi bật Âm Thanh Không Gian và Theo Dõi Chuyển Động Đầu (x6)
- che_do_hoat_dong: khi âm lượng được đặt ở mức 50% (x1)
- che_do_hoat_dong: khi âm lượng được đặt ở mức 50% và tính năng Chủ Động Khử Tiếng Ồn được bật (x1)
- che_do_hoat_dong: khả năng bảo vệ (x1)
- che_do_hoat_dong: làm tươi màn hình (x1)
- che_do_hoat_dong: mức zoom (x1)
- che_do_hoat_dong: ngay cả dưới nắng chói (x1)
- che_do_hoat_dong: ngay cả trong môi trường sáng (x1)
- che_do_hoat_dong: nghe (x26)
- che_do_hoat_dong: phát trực tuyến (x5)
- che_do_hoat_dong: sạc siêu nhanh (x11)
- che_do_hoat_dong: thưởng (x1)
- che_do_hoat_dong: thời gian sử dụng (x1)
- che_do_hoat_dong: trong khi tập luyện (x1)
- che_do_hoat_dong: trong môi trường sáng (x1)
- che_do_hoat_dong: tính năng Chủ Động Khử Tiếng Ồn được bật (x1)
- che_do_hoat_dong: tính năng Chủ Động Khử Tiếng ồn được bật (x1)
- che_do_hoat_dong: tăng thời gian nghe (x3)
- che_do_hoat_dong: tập luyện (x2)
- che_do_hoat_dong: và tính năng Chủ Động Khử Tiếng Ồn được bật (x4)
- che_do_hoat_dong: với một lần sạc (x4)
- che_do_hoat_dong: zoom lần lượt từ (x10)
- che_do_hoat_dong: âm lượng được đặt ở mức 50% và tính năng Chủ Động Khử Tiếng Ồn được bật (x1)
- che_do_hoat_dong: Điều hướng (x1)
- che_do_hoat_dong: Độ sáng cực đại (x2)
- che_do_hoat_dong: Độ sáng siêu cao (x2)
- che_do_hoat_dong: Độ sáng tối đa (x2)
- che_do_hoat_dong: điều chỉnh độ sáng thấp dần (x1)
- che_do_hoat_dong: đối tượng được nhìn thấy khi đi qua cầu (x10)
- che_do_hoat_dong: độ sáng cực đại cục bộ (x3)
- che_do_hoat_dong: độ sáng siêu cao (x2)
- che_do_hoat_dong: độ sáng thấp dần (x1)
- che_do_hoat_dong: độ sáng tối đa (x2)
- che_do_hoat_dong: độ sáng tối đa kích thích (x2)
- che_do_hoat_dong: ở chế độ Always On Display (x1)
- che_do_hoat_dong: ở chế độ Always On Display (AOD) (x1)
- che_do_hoat_dong: ở chế độ HBM (x3)
- dieu_kien_do: -20℃ (x1)
- dieu_kien_do: 10 phút (x5)
- dieu_kien_do: 20% pin (x3)
- dieu_kien_do: 30 phút (x5)
- dieu_kien_do: 5 phút (x11)
- dieu_kien_do: EU: PPS(11V/5A) (x1)
- dieu_kien_do: Khi điện áp đầu vào là 200-240V (x10)
- dieu_kien_do: Non-EU: PPS(11V/3A) (x1)
- dieu_kien_do: PD(9V/1.3A) (x1)
- dieu_kien_do: chế độ Bluetooth codec AAC (x3)
- dieu_kien_do: chỉ cần sạc 5 phút (x1)
- dieu_kien_do: còn ít nhất 20% pin (x1)
- dieu_kien_do: dùng 2 ngày (x2)
- dieu_kien_do: khi âm lượng được đặt ở mức 50% (x3)
- dieu_kien_do: không quá 5°C (x5)
- dieu_kien_do: mức pin sạc 100% (x3)
- dieu_kien_do: mức âm lượng 50% (x3)
- dieu_kien_do: sau một lần sạc (x2)
- dieu_kien_do: sạc 5 phút (x2)
- dieu_kien_do: trong 10 phút (x6)
- dieu_kien_do: trong 30 phút (x6)
- dieu_kien_do: trong nước thường (x2)
- dieu_kien_do: tắt chức năng chống ồn (x3)
- dieu_kien_do: từ 1x (x1)
- dieu_kien_do: với một lần sạc (x5)
- dieu_kien_do: âm lượng được đặt ở mức 50% (x3)
- dieu_kien_do: điện áp đầu vào (x6)
- dieu_kien_do: điện áp đầu vào là 200-240V (x6)
- dieu_kien_do: độ sáng màn hình dưới (x2)
- dieu_kien_do: độ sáng màn hình dưới 70nit (x1)
- dieu_kien_do: độ sâu (x6)
- dieu_kien_do: độ sâu 1,5 m (x10)
- dieu_kien_do: độ sâu 50 m (x10)
- phien_ban: Redmi Note 14 (x2)
- phien_ban: Redmi Note 14 Pro 5G (x2)
- phien_ban: Redmi Note 14 Pro+ 5G (x2)
- phien_ban: cho Galaxy S25 Ultra (x1)
- phu_kien: 5 phút (x1)
- phu_kien: SUPERVOOCTM (x2)
- phu_kien: SUPERVOOCTM2.0 (x10)
- phu_kien: Sạc nhanh HyperCharge 120W (x4)
- phu_kien: VOOC4.0 (x2)
- phu_kien: sạc nhanh (x1)
- phu_kien: với một lần sạc (x26)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 42.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 0,0% (0/205).
