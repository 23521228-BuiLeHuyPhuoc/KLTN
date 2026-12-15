# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/tuyen_bo/chinh.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 43; số lỗi LLM hay lỗi đọc đầu ra: 0.
- Số mục tài liệu: 125 (giữ 121, bị loại 4).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 1 | 3 | 4 |
| dai_luong_khac | 0 | 3 | 3 |
| kieu_khong_gan_so | 1 | 11 | 12 |
| trich_khong_co_trong_nguon | 2 | 2 | 4 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_tiep_hop | 0 | 11 | 11 |
| cap_sac | 0 | 9 | 9 |
| chenh_lech_nhiet_do | 0 | 2 | 2 |
| chuan_do_sau | 2 | 4 | 6 |
| do_sau | 0 | 1 | 1 |
| gia_tri | 1 | 0 | 1 |
| hoat_dong | 0 | 2 | 2 |
| hoat_dong_bi_cam | 0 | 1 | 1 |
| kieu_dung_luong | 0 | 11 | 11 |
| kieu_tan_so | 0 | 14 | 14 |
| loai_nuoc | 0 | 2 | 2 |
| moc_phan_tram | 1 | 2 | 3 |
| so_phut_sac | 0 | 4 | 4 |
| thoi_gian_ngam | 0 | 1 | 1 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 5.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 0/43.
- Số mục tài liệu giữ có dieu_kien_khac: 3/121.

Cụm ở phía tuyên bố: (không có)

Cụm ở phía tài liệu:

- bo_phan: Cổng sạc USB-C (x2)
- phu_kien: Cổng sạc USB-C (x1)
- phu_kien: hỗ trợ PD3.0 / PD2.0 (x3)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 0.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 100,0% (43/43).
