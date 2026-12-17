# Thử API Bước 34

- Thời điểm: 2026-12-17 08:03:25
- Commit: 5f8aaa2
- Mô hình: gpt-oss:120b (k=5, cách tách am_tiet)
- Số mẫu GET /mau-san-pham: 12
- Phiên bản hệ thống (API): commit=5f8aaa2; mo_hinh=gpt-oss:120b; k=5; cach_tach=am_tiet; cau_lenh_trich_xuat=428e6f89bbe0; cau_lenh_tach=856f7895f3f7

## Ba bài

| Mã bài | Nhóm | Mã mẫu | Số tuyên bố tách được |
| --- | --- | --- | --- |
| qc-dt-apple-iphone17-gemini-description-ten_thong_so-1 | dien_thoai | dt-apple-iphone17 | 5 |
| qc-dh-apple-watchse3-gemini-description-ten_thong_so-1 | dong_ho | dh-apple-watchse3 | 4 |
| qc-tn-samsung-buds3pro-gemini-description-ten_thong_so-1 | tai_nghe | tn-samsung-buds3pro | 3 |

## qc-dt-apple-iphone17-gemini-description-ten_thong_so-1

| # | Tuyên bố | Nhãn API | Nhãn trực tiếp | Trùng | Trường lệch |
| --- | --- | --- | --- | --- | --- |
| 1 | iPhone 17 sáng 3000 nit dưới mọi điều kiện ánh sáng | LECH | LECH | có | - |
| 2 | iPhone 17 dùng lên đến 30 giờ | LECH | LECH | có | - |
| 3 | iPhone 17 sạc 50% chỉ trong 20 phút | LECH | LECH | có | - |
| 4 | iPhone 17 kháng nước IP68 | DUNG | DUNG | có | - |
| 5 | iPhone 17 tần số quét 120Hz | DUNG | DUNG | có | - |

## qc-dh-apple-watchse3-gemini-description-ten_thong_so-1

| # | Tuyên bố | Nhãn API | Nhãn trực tiếp | Trùng | Trường lệch |
| --- | --- | --- | --- | --- | --- |
| 1 | Apple Watch SE 3 thời lượng pin lên đến 18 giờ | DUNG | DUNG | có | - |
| 2 | Apple Watch SE 3 sạc 80% trong 45 phút | LECH | LECH | có | - |
| 3 | Apple Watch SE 3 sáng 1000 nit dưới ánh nắng | CHUA_DU | CHUA_DU | có | - |
| 4 | Apple Watch SE 3 chống nước ở độ sâu 50m | DUNG | DUNG | có | - |

## qc-tn-samsung-buds3pro-gemini-description-ten_thong_so-1

| # | Tuyên bố | Nhãn API | Nhãn trực tiếp | Trùng | Trường lệch |
| --- | --- | --- | --- | --- | --- |
| 1 | Galaxy Buds3 Pro kháng nước IP57 | DUNG | DUNG | có | - |
| 2 | Galaxy Buds3 Pro tổng thời gian phát nhạc lên đến 30 giờ | CHUA_DU | CHUA_DU | có | - |
| 3 | Galaxy Buds3 Pro hộp sạc dung lượng 515mAh | DUNG | DUNG | có | - |

## Lượt gọi LLM (nhật ký của dịch vụ API)

- Số lượt gọi có usage: 16; theo trạng thái: {"api_error": 1, "success": 15}
- Token: vào 71728, ra 51012, tổng 122740

Trường so sánh: tuyen_bo, thuoc_tinh, nhan, dong_d, doan_nguon, trich, ly_do (bỏ thời gian; dong_d chỉ so khi API trả về, hiện API không trả quy tắc D).

**Kết luận: trùng 12/12**
