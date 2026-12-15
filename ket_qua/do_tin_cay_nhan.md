# Độ tin cậy nhãn: kappa trong một người (Bước 32)

Số đo trong tệp này tính **trước khi thảo luận thống nhất**, theo đúng thứ tự Bước 32. Việc xem lại các câu khác nhãn và sửa nhãn chuẩn (nếu có) làm sau, ghi ở `ket_qua/sua_nhan.md`, và không đổi các số dưới đây.

## Số đo này là gì

- Không có người gán thứ hai: CBHD đồng ý bỏ người thứ hai ngày 04/12. Vì vậy chỉ có kappa trong một người, không có kappa giữa hai người (phương án dự phòng trong đề cương).
- Người thực hiện gán lại mù 52 tuyên bố tập chính (khóa `gan_lai_buoc32` trong `data/nhan/danh_sach_mau.json`) ngày 15/12/2026, trên trang `data/nhan/cong_cu_gan_nhan_buoc32.html`. Trang ẩn nhãn cũ, xáo thứ tự bằng seed 20261215.
- Lần gán lại ghi ở `data/nhan/gan_lai.jsonl` (lượt 2). `scripts/kiem_nhan.py --gan-lai-buoc32` không báo lỗi. Tổng thời gian 47 phút 46 giây, trung vị 37,5 giây mỗi tuyên bố.
- Nhãn so sánh là nhãn chuẩn hiện tại:
  - 9 câu tập phát triển (`data/nhan/chinh.jsonl`): người thực hiện tự gán tay.
  - 43 câu tập kiểm tra (`data/nhan/chinh_kiem_tra.jsonl`): Gemini soạn nháp, người thực hiện duyệt. Số đo ở phần này là mức người thực hiện, khi gán mù, đồng ý với bộ nhãn có AI hỗ trợ.
- Gộp thêm lượt 3 của bộ thử (30 câu, `ket_qua/bo_thu/nhat_quan_luot3.md`): nhãn lượt 2 của bộ thử do Claude gán, người thực hiện duyệt, nên cũng thuộc phần có AI hỗ trợ.
- Kappa của Cohen tính bằng hàm `kappa_cohen` trong `scripts/do_nhat_quan.py`. "Riêng Lệch" là kappa của hai lớp Lệch so với không Lệch.

## Kết quả

| Phần | Số câu | Đồng ý 4 nhãn | Kappa 4 nhãn | Đồng ý Lệch/không Lệch | Kappa riêng Lệch | Số câu Lệch (gốc, gán lại) |
|---|---:|---:|---:|---:|---:|---|
| Tập phát triển, gán tay | 9 | 5/9 = 55,6% | 0,122 | 6/9 = 66,7% | −0,174 | 2, 1 |
| Tập kiểm tra, AI hỗ trợ | 43 | 31/43 = 72,1% | 0,166 | 36/43 = 83,7% | −0,087 | 3, 4 |
| **52 câu Bước 32** | 52 | 36/52 = 69,2% | **0,166** | 42/52 = 80,8% | **−0,106** | 5, 5 |
| Bộ thử lượt 3, AI hỗ trợ | 30 | 15/30 = 50,0% | 0,271 | 18/30 = 60,0% | 0,268 | 18, 8 |
| Mọi phần có AI hỗ trợ | 73 | 46/73 = 63,0% | 0,314 | 54/73 = 74,0% | 0,272 | 21, 12 |
| **Gộp cả ba phần** | 82 | 51/82 = 62,2% | **0,295** | 60/82 = 73,2% | **0,234** | 23, 13 |

## Bảng nhầm lẫn 52 câu (hàng: nhãn gốc, cột: gán lại)

| Gốc \ Gán lại | DUNG | SAI | LECH | CHUA_DU | Tổng |
|---|---:|---:|---:|---:|---:|
| **DUNG** | 34 | 5 | 4 | 1 | 44 |
| **SAI** | 0 | 0 | 0 | 0 | 0 |
| **LECH** | 4 | 1 | 0 | 0 | 5 |
| **CHUA_DU** | 0 | 0 | 1 | 2 | 3 |
| **Tổng** | 38 | 6 | 5 | 3 | 52 |

## Đọc kết quả

- Theo thang Landis và Koch (1977), kappa 0,166 của 52 câu ở mức "nhẹ" (0,00–0,20). Kappa 0,295 khi gộp 82 câu ở mức "khá" (0,21–0,40).
- Tỷ lệ đồng ý 69,2% nhưng kappa chỉ 0,166, vì 44/52 nhãn gốc là Đúng. Khi một nhãn chiếm phần lớn, phần trùng do ngẫu nhiên đã cao sẵn, nên kappa thấp dù tỷ lệ đồng ý khá.
- Kappa riêng Lệch của 52 câu âm: mỗi lần gán có 5 câu Lệch, nhưng không trùng câu nào. Lệch là nhãn trọng tâm của khóa luận, nên đây là giới hạn cần ghi rõ ở Chương 4.
- Mẫu nhỏ (9 câu ở tập phát triển, 5 câu Lệch ở mỗi lần gán), nên kappa dao động mạnh. Tệp này không tính khoảng tin cậy.
- Ở 16 câu khác nhãn, chiều khác gặp nhiều nhất là gốc Đúng, gán lại Sai (5 câu) hoặc Lệch (4 câu); kế đến là gốc Lệch, gán lại Đúng (4 câu).

## 16 tuyên bố khác nhãn (trước thảo luận)

| Mã | Tập | Gốc (dòng D) | Gán lại (dòng D) | Tuyên bố |
|---|---|---|---|---|
| tb-00072 | phát triển | LECH (D4) | DUNG (D3) | Apple Watch SE 3 hỗ trợ sạc nhanh đạt 80% pin chỉ trong khoảng 45 phút |
| tb-00079 | phát triển | DUNG (D3) | LECH (D4) | Apple Watch SE 3 có màn hình Retina Luôn Bật sáng tới 1000 nit |
| tb-00087 | phát triển | DUNG (D3) | CHUA_DU (D1a) | Xiaomi 15T có màn hình độ sáng 3200 nit (hiển thị rõ nét dưới ánh nắng gắt) |
| tb-00105 | phát triển | LECH (D4) | DUNG (D3) | Xiaomi 15T có sạc HyperCharge công suất 67W |
| tb-00140 | kiểm tra | DUNG (D3) | LECH (D4) | Xiaomi Watch S4 có độ sáng cực đại 2.200 nit |
| tb-00149 | kiểm tra | LECH (D2) | DUNG (D3) | Xiaomi Watch S4 có thời lượng pin thực tế đạt trên 14 ngày |
| tb-00164 | kiểm tra | LECH (D4) | SAI (D5) | OPPO Find X8 chụp ảnh ở mọi khoảng cách đến 120x |
| tb-00168 | kiểm tra | CHUA_DU (D1b) | LECH (D4) | OPPO Find X8 có viên pin Silicon-carbon 5630mAh dung lượng lớn |
| tb-00181 | kiểm tra | DUNG (D3) | LECH (D4) | OPPO Find X8 có 50 W không dây |
| tb-00185 | kiểm tra | DUNG (D3) | SAI (D5) | OPPO Find X8 có pin 5000mAh |
| tb-00251 | kiểm tra | DUNG (D3) | SAI (D5) | Redmi Note 14 Pro+ 5G có pin 5000mAh |
| tb-00264 | kiểm tra | DUNG (D3) | SAI (D5) | Redmi Note 14 Pro+ 5G sạc nhanh 67W |
| tb-00288 | kiểm tra | DUNG (D3) | LECH (D4) | AirPods Pro 3 có tính năng sạc nhanh 5 phút mang lại ngay 1 giờ sử dụng |
| tb-00294 | kiểm tra | DUNG (D3) | SAI (D5) | AirPods Pro 3 sạc nhanh thông minh chỉ 5 phút trong hộp sạc mang lại 1 giờ nghe nhạc không gián đoạn |
| tb-00298 | kiểm tra | DUNG (D3) | SAI (D5) | AirPods Pro 3 chỉ 5 phút trong hộp tăng thời gian nghe thêm 1 giờ với hộp sạc MagSafe (USB‑C) |
| tb-00323 | kiểm tra | LECH (D4) | DUNG (D3) | Redmi Buds 6 Pro chỉ 5 phút sạc nhanh cho 2 giờ phát nhạc |

## Việc còn lại của Bước 32

- Người thực hiện xem 16 câu trên, đối chiếu với hướng dẫn gán nhãn bản 2, và tự quyết nhãn nào đúng. Nhãn chuẩn chỉ sửa khi sai rõ ràng, ghi vào `ket_qua/sua_nhan.md`, không dựa trên đầu ra của hệ thống nào.
- Các việc khác của Bước 32 (5 câu độ sáng, `tb-00304`, ghi chú `tb-00108`) theo kế hoạch.
