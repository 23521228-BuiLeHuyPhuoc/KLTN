# Bước 41: chạy tính năng trên CopyPro (10 bài tập kiểm tra, seed 41)

- Thành công: 10/10 bài; kết quả trùng gọi thẳng dịch vụ: 10/10 bài.
- Thời gian mỗi bài (giây): trung vị 21.1, p90 39.7 (nội suy tuyến tính), nhỏ nhất 4.3, lớn nhất 57.5.
- Số tuyên bố mỗi bài: 2, 7, 5, 0, 1, 4, 1, 1, 2, 3.
## Ghi chú

- Thời gian đo phía máy khách cho lời gọi `verify-specs` của backend CopyPro (backend gọi dịch vụ Python: tách tuyên bố rồi kiểm 4 tuyên bố cùng lúc). Không gồm bước giao diện tự lưu phiên bản và vẽ bảng (dưới 1 giây). Lần chạy đầu, chưa có bộ nhớ đệm LLM cho các bài này.
- "Trùng gọi thẳng dịch vụ": so từng tuyên bố (chữ, thuộc tính, nhãn, mã đoạn, câu trích, lý do) giữa kết quả backend lưu và kết quả gọi thẳng `POST /kiem-chung` với văn bản đã làm sạch như backend. Lời gọi thẳng dùng lại bộ nhớ đệm LLM của lần chạy qua backend, nên phép so kiểm đường truyền (làm sạch văn bản, chuyển tiếp, đổi tên trường, lưu), không kiểm độ ổn định của LLM.
- Thời gian phụ thuộc số tuyên bố: bài 0 tuyên bố 4,3 giây (chỉ bước tách), bài 7 tuyên bố 57,5 giây. Trước khi kiểm song song, một bài 10 tuyên bố mất 111 giây (Bước 40).
- Ảnh: `anh/1_bang_ket_qua_trang_tao_bai.jpg` (bảng kết quả trên trang tạo bài), `anh/2_nguon_va_ly_do_trang_chi_tiet.jpg` (trang chi tiết bài, mở nguồn và lý do của dòng Lệch điều kiện). Bài OPPO Find X8 do Gemini 2.5 Flash viết qua CopyPro.
