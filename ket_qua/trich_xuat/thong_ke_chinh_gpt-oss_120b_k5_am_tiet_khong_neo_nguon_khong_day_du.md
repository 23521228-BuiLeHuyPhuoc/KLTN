# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/tuyen_bo/chinh.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = False, kiem_day_du = False (P−NN).

## Số lượng

- Số tuyên bố: 43; số lỗi LLM hay lỗi đọc đầu ra: 0.
- Số mục tài liệu: 125 (giữ 122, bị loại 3).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| dai_luong_khac | 0 | 3 | 3 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| (không có) | 0 | 0 | 0 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 0.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 0/43.
- Số mục tài liệu giữ có dieu_kien_khac: 3/122.

Cụm ở phía tuyên bố: (không có)

Cụm ở phía tài liệu:

- bo_phan: Cổng sạc USB-C (x2)
- phu_kien: Cổng sạc USB-C (x1)
- phu_kien: hỗ trợ PD3.0 / PD2.0 (x3)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 0.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 100,0% (43/43).
