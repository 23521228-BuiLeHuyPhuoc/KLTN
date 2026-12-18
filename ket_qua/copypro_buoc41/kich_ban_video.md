# Kịch bản quay video Bước 41 (2–3 phút)

Luồng cần quay theo kế hoạch: tạo quảng cáo → kiểm chứng → sửa tuyên bố lệch → kiểm chứng lại.

## Chuẩn bị (không quay)

- Ba phần đang chạy trên máy: dịch vụ kiểm chứng (cổng 8000), backend CopyPro (4000), giao diện CopyPro (3000). Nếu đã tắt, nhờ Claude bật lại.
- Mở `http://localhost:3000`, đăng nhập tài khoản thử (email và mật khẩu ghi trong `BAN_GIAO_CLAUDE.md`, tệp ở máy).
- Mỗi lần kiểm chứng mất khoảng 30–60 giây. Khi dựng video, cắt bớt đoạn chờ và chèn chữ "đang kiểm chứng, khoảng 1 phút".

## Các cảnh

| Cảnh | Làm gì | Nói gì (gợi ý) | Thời lượng |
|---|---|---|---|
| 1 | Vào "Tạo nội dung AI", chọn ngành Công nghệ, loại "Mô tả sản phẩm" | Giới thiệu: CopyPro sinh quảng cáo, khóa luận thêm bước kiểm chứng thông số | 15 giây |
| 2 | Gõ tên "OPPO Find X8", từ khóa "pin 5630mAh, sạc nhanh 80W, màn hình 120Hz, độ sáng 4500 nit, zoom 120x, IP68", bấm "Tạo 3 phiên bản" | Quảng cáo do LLM viết có thể sai hoặc bỏ điều kiện của thông số | 20 giây |
| 3 | Ở phiên bản 1, chọn mẫu "OPPO Find X8", bấm "Kiểm chứng thông số", chờ kết quả | Hệ thống tách tuyên bố, tìm đoạn trong tài liệu chính hãng, so giá trị và điều kiện | 30 giây (cắt đoạn chờ) |
| 4 | Lướt bảng kết quả: màu và chữ nhãn Đúng, Lệch điều kiện, Sai, Chưa đủ thông tin | Mỗi tuyên bố có một nhãn | 15 giây |
| 5 | Bấm "Xem nguồn và lý do" ở dòng Lệch điều kiện: đọc đoạn nguồn và lý do | Lý do chỉ ra điều kiện bị bỏ hoặc bị đổi | 25 giây |
| 6 | Bấm "Chỉnh sửa", sửa câu bị Lệch theo lý do (thêm điều kiện còn thiếu, ví dụ "có dây"), lưu | Người viết sửa câu theo gợi ý | 25 giây |
| 7 | Bấm "Kiểm chứng thông số" lần nữa, chờ, chỉ vào nhãn mới của câu vừa sửa | Kiểm chứng lại sau khi sửa | 30 giây (cắt đoạn chờ) |
| 8 | Bấm "Xem chi tiết": trang chi tiết bài hiện lại kết quả đã lưu | Kết quả lưu cùng bài | 10 giây |

## Lưu ý

- LLM viết bài khác nhau mỗi lần, nên câu bị Lệch và nhãn sau khi sửa có thể khác kịch bản. Nếu lần đầu không có câu Lệch, bấm "Tạo lại" hoặc chọn phiên bản 2, 3.
- Nhãn sau khi sửa có thể vẫn là "Chưa đủ thông tin": P còn nhiều Chưa đủ thông tin trên mẫu mới (Chương 4). Nếu vậy, vẫn giữ cảnh này và nói rõ đây là giới hạn đã biết.
- Bảng hiện tuyên bố bằng chữ thường vì backend đổi bài sang chữ thường trước khi kiểm (T7.3).
