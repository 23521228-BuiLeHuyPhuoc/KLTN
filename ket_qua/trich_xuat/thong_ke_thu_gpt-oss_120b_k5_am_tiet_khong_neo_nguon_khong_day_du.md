# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/tuyen_bo/thu.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = False, kiem_day_du = False (P−NN).

## Số lượng

- Số tuyên bố: 66; số lỗi LLM hay lỗi đọc đầu ra: 3 (tb-00019: llm_khong_tra_ve_dung: empty_blocked_or_incomplete_response, tb-00026: llm_khong_tra_ve_dung: empty_blocked_or_incomplete_response, tb-00059: json_khong_doc_duoc: Invalid control character at: line 397 column 25 (char 9208)).
- Số mục tài liệu: 461 (giữ 456, bị loại 5).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| dai_luong_khac | 0 | 5 | 5 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| (không có) | 0 | 0 | 0 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 0.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 4/66.
- Số mục tài liệu giữ có dieu_kien_khac: 17/456.

Cụm ở phía tuyên bố:

- che_do_hoat_dong: video (x1)
- che_do_hoat_dong: ánh sáng mạnh (x1)
- dieu_kien_do: mọi điều kiện ánh sáng (x1)
- phu_kien: hộp sạc nhanh (x1)

Cụm ở phía tài liệu:

- che_do_hoat_dong: phát (x16)
- dieu_kien_do: điều kiện thử nghiệm (x1)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 0.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 95,5% (63/66).
