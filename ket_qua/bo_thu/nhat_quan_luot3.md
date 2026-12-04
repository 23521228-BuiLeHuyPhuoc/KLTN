# Độ nhất quán nhãn lượt 3 với lượt 2 (bộ thử)

- Nguồn: `thu_luot3.jsonl` (lượt 3) so với `thu_luot2.jsonl` (lượt 2). Sinh bằng `scripts/do_nhat_quan.py`.
- Số tuyên bố chung hai lượt: 30.
- Chỉ có ở lượt 2, không tính: 36.

## Số đo này là gì

- Nhãn lượt 2 là **Claude gán, người thực hiện duyệt**. Nhãn lượt 3 do **chính người thực hiện gán lại mù** một phần bộ thử, sau vài ngày, vì không tìm được người gán thứ hai.
- Vì vậy kết quả là **độ nhất quán của một người với nhãn chuẩn**, không phải độ đồng thuận giữa hai người. Nó không thay cho kappa giữa hai người gán độc lập; không dùng nó để báo là đã có kappa giữa hai người.
- Người gán lượt 3 cũng là người đã duyệt nhãn lượt 2, nên độ nhất quán ở đây có thể cao hơn so với một người thứ hai chưa thấy nhãn nào.
- Mẫu chung có 30 tuyên bố, trong đó 18 Lệch theo lượt 2. Nếu mẫu được chọn có chủ đích theo nhãn lượt 2 (mọi tuyên bố Lệch cộng một phần ngẫu nhiên của số còn lại) thì tỷ lệ Lệch trong mẫu cao hơn trong cả bộ thử, mà kappa phụ thuộc tỷ lệ này. Với cỡ mẫu nhỏ, kappa dao động mạnh; báo cáo này không tính khoảng tin cậy.

## Kết quả

| Số đo | Giá trị |
|---|---|
| Tỷ lệ đồng ý, bốn nhãn | 15/30 = 50,0% |
| Kappa của Cohen, bốn nhãn (DUNG, SAI, LECH, CHUA_DU) | 0,271 |
| Tỷ lệ đồng ý, Lệch so với không Lệch | 18/30 = 60,0% |
| Kappa của Cohen, riêng nhãn Lệch (Lệch so với không Lệch) | 0,268 |
| Số tuyên bố Lệch | lượt 2: 18, lượt 3: 8 |

Kappa không xác định khi cả hai lượt chỉ dùng cùng một nhãn (không có gì để trừ phần trùng do ngẫu nhiên).

## Bảng nhầm lẫn bốn nhãn (hàng: lượt 2, cột: lượt 3)

| Lượt 2 \ Lượt 3 | DUNG | SAI | LECH | CHUA_DU | Tổng |
|---|---:|---:|---:|---:|---:|
| **DUNG** | 6 | 0 | 1 | 1 | 8 |
| **SAI** | 0 | 1 | 0 | 0 | 1 |
| **LECH** | 7 | 0 | 7 | 4 | 18 |
| **CHUA_DU** | 2 | 0 | 0 | 1 | 3 |
| **Tổng** | 15 | 1 | 8 | 6 | 30 |

## Bảng nhầm lẫn Lệch so với không Lệch (hàng: lượt 2, cột: lượt 3)

| Lượt 2 \ Lượt 3 | LECH | KHONG_LECH | Tổng |
|---|---:|---:|---:|
| **LECH** | 7 | 11 | 18 |
| **KHONG_LECH** | 1 | 11 | 12 |
| **Tổng** | 8 | 22 | 30 |

## Tuyên bố khác nhãn (15)

| Mã | Lượt 2 (dòng D) | Lượt 3 (dòng D) | Tuyên bố |
|---|---|---|---|
| tb-00006 | LECH (D2) | DUNG (D3) | iPhone 17 có thời lượng pin kéo dài hơn 24 giờ liên tục. |
| tb-00008 | LECH (D4) | DUNG (D3) | iPhone 17 có thời lượng pin lên đến 30 giờ |
| tb-00009 | DUNG (D3) | LECH (D4) | iPhone 17 có độ sáng màn hình tối đa ngoài trời lên đến 3000 nit giúp hiển thị rõ ràng dưới mọi điều kiện ánh sáng |
| tb-00016 | LECH (D4) | DUNG (D3) | iPhone 17 có thời lượng pin lên đến 30 giờ |
| tb-00031 | LECH (D4) | DUNG (D3) | iPhone 17 có pin kéo dài tới 30 giờ |
| tb-00041 | LECH (D4) | CHUA_DU (D1b) | Galaxy Buds3 Pro có thời lượng pin khi kết nối âm nhạc lên đến 30 giờ. |
| tb-00046 | LECH (D4) | DUNG (D3) | Galaxy Buds3 Pro cho thời gian đàm thoại lên tới 20 giờ ở chế độ bật ANC |
| tb-00047 | LECH (D4) | CHUA_DU (D1b) | Galaxy Buds3 Pro cho thời gian phát nhạc lên tới 26 giờ ở chế độ bật ANC |
| tb-00048 | CHUA_DU (D1b) | DUNG (D3) | Galaxy Buds3 Pro có thời lượng phát nhạc ấn tượng lên đến 30 giờ khi kết hợp hộp sạc |
| tb-00051 | CHUA_DU (D6) | DUNG (D3) | Galaxy Buds3 Pro có hộp sạc cung cấp thêm 24 giờ |
| tb-00056 | DUNG (D3) | CHUA_DU (D1b) | Galaxy Buds3 Pro có tổng thời lượng pin 24 giờ cùng hộp sạc |
| tb-00058 | LECH (D4) | DUNG (D3) | Galaxy Buds3 Pro có thời lượng pin lên đến 30 giờ (tắt ANC) cho cả nhạc và cuộc gọi |
| tb-00059 | LECH (D4) | CHUA_DU (D1b) | Galaxy Buds3 Pro có thời lượng pin lên đến 26 giờ (bật ANC) cho cả nhạc và cuộc gọi |
| tb-00065 | LECH (D4) | DUNG (D3) | Galaxy Buds3 Pro có thời lượng pin lên tới 30 giờ (tắt ANC) |
| tb-00066 | LECH (D4) | CHUA_DU (D1b) | Galaxy Buds3 Pro có thời lượng pin lên tới 26 giờ (bật ANC) |
