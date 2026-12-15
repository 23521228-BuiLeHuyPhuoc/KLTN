# Thống kê trích xuất có neo nguồn (Bước 22)

## Thiết lập

- Tệp tuyên bố: data/tuyen_bo/thu.jsonl; mô hình gpt-oss:120b; top-5, cách tách am_tiet; max_output_tokens 8192, nhiệt độ 0, JSON mode, qua bộ nhớ đệm.
- neo_nguon = True, kiem_day_du = True.

## Số lượng

- Số tuyên bố: 66; số lỗi LLM hay lỗi đọc đầu ra: 3 (tb-00019: llm_khong_tra_ve_dung: empty_blocked_or_incomplete_response, tb-00026: llm_khong_tra_ve_dung: empty_blocked_or_incomplete_response, tb-00059: json_khong_doc_duoc: Invalid control character at: line 397 column 25 (char 9208)).
- Số mục tài liệu: 461 (giữ 455, bị loại 6).

## Trường bị loại (theo lý do và theo phía)

| Lý do | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| cum_khong_trong_trich | 4 | 74 | 78 |
| dai_luong_khac | 0 | 5 | 5 |
| kieu_khong_gan_so | 1 | 12 | 13 |
| ma_khong_khop | 0 | 1 | 1 |
| trich_khong_co_trong_nguon | 11 | 0 | 11 |

## Điều kiện bổ sung (kiểm tra đầy đủ)

| Điều kiện | Tuyên bố | Tài liệu | Tổng |
| --- | --- | --- | --- |
| bo_phan | 2 | 231 | 233 |
| cach_sac | 1 | 0 | 1 |
| che_do_chong_on | 0 | 38 | 38 |
| che_do_hien_thi | 0 | 2 | 2 |
| dai_luong | 0 | 4 | 4 |
| do_sau | 1 | 1 | 2 |
| gia_tri | 2 | 0 | 2 |
| hoat_dong | 1 | 9 | 10 |
| hoat_dong_bi_cam | 0 | 2 | 2 |
| loai_nuoc | 0 | 3 | 3 |
| loai_zoom | 2 | 6 | 8 |
| moc_phan_tram | 6 | 10 | 16 |
| thoi_gian_ngam | 1 | 2 | 3 |

- Điều kiện thấy hai giá trị khác nhau, không điền (bo_sung_mo_ho): 4.

## Điều kiện lạ (dieu_kien_khac)

- Số tuyên bố có dieu_kien_khac: 4/66.
- Số mục tài liệu giữ có dieu_kien_khac: 1/455.

Cụm ở phía tuyên bố:

- che_do_hoat_dong: video (x1)
- che_do_hoat_dong: ánh sáng mạnh (x1)
- dieu_kien_do: mọi điều kiện ánh sáng (x1)
- phu_kien: hộp sạc nhanh (x1)

Cụm ở phía tài liệu:

- dieu_kien_do: điều kiện thử nghiệm (x1)

## Sản phẩm

- Số mục tài liệu khac_san_pham: 0.

## Thuộc tính so với tách tay (tham khảo, đo chính thức ở Bước 28)

- Tỉ lệ thuoc_tinh trích khớp thuoc_tinh tách tay: 95,5% (63/66).
