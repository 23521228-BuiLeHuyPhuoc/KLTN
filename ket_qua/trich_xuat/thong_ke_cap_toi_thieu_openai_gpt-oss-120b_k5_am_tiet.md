# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/cap_toi_thieu.jsonl; mô hình openai/gpt-oss-120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 19; số lỗi LLM hay lỗi đọc đầu ra: 0.
- Số mục tài liệu: 38 (giữ 36, bị loại 2).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 2 | 2 | 4 |
| dai_luong_khac | 0 | 2 | 2 |
| kieu_khong_gan_so | 1 | 0 | 1 |
| trich_khong_co_trong_nguon | 1 | 0 | 1 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_tiep_hop | 1 | 0 | 1 |
| chuan_do_sau | 2 | 4 | 6 |
| kieu_dung_luong | 0 | 1 | 1 |
| kieu_tan_so | 0 | 4 | 4 |
| moc_phan_tram | 2 | 1 | 3 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 3.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 1/19.
- Số mục tài liệu giữ có dieu_kien_khac: 3/36.

Cụm ở phía tuyên bố:

- che_do_hoat_dong: khi lặn (x1)

Cụm ở phía tài liệu:

- che_do_hoat_dong: Màn hình hỗ trợ tần số quét (x1)
- che_do_hoat_dong: Pin dùng cả ngày (x1)
- che_do_hoat_dong: dùng cả ngày (x1)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 0.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 100,0% (19/19).
