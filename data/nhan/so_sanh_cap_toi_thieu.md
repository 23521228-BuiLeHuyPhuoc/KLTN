# Đối chiếu nhãn tập cặp tối thiểu (Bước 25)

So nhãn chuẩn `data/nhan/cap_toi_thieu_nhan.jsonl` (Gemini gán nháp trong Antigravity, người thực hiện duyệt và cho sửa hai câu) với nhãn Claude suy từ cách tạo lúc viết biến thể ngày 27/11 (`data/nhan/cap_toi_thieu_du_kien_claude.jsonl`, giữ ngoài repo tới khi có nhãn chuẩn). Hai bên lập độc lập, nhưng Gemini đã đọc `data/cap_toi_thieu.jsonl`, tệp có trường `loai`.

- Khớp nhãn: 105/108; khớp cả nhãn và dòng D: 105/108.
- Ba câu khác nhau:

| Biến thể | Nhãn chuẩn | Claude dự kiến | Kết luận |
|---|---|---|---|
| ct-00111-doi_gia_tri (Galaxy Watch8, "40 giờ ngay cả khi bật Always On Display") | Lệch D4 `doi_dieu_kien` | Sai D5 | Nhãn chuẩn đúng. Bảng thông số có "Thời gian sử dụng (Giờ, AOD Off) Lên đến 40"; khi viết biến thể Claude dò "40 giờ" nên sót dòng này. Dò lại mọi con số đổi giá trị (kể cả số đứng một mình trong bảng): không còn chỗ trùng nào khác |
| ct-00271-doi_bo_phan (AirPods 4, hộp sạc cho 30 giờ) | Đúng D3 | Lệch D4 `doi_bo_phan` | Người thực hiện chốt Đúng; khác hướng dẫn mục 6.8 ý 6 và khác `tb-00304` (Bước 24). Ghi câu hỏi nhãn; xem lại `tb-00304` ở Bước 32 |
| ct-00299-doi_bo_phan (AirPods Pro 3, hộp sạc cho 24 giờ) | Đúng D3 | Lệch D4 `doi_bo_phan` | Như trên |

- Phân bố nhãn chuẩn: Lệch 59, Sai 35, Đúng 9, Chưa đủ 5. Theo loại: bỏ điều kiện 19 (Đúng 7, Lệch 7, Chưa đủ 5), đổi điều kiện 23 (Lệch), đổi bộ phận 9 (Lệch 7, Đúng 2), đổi kiểu giá trị 21 (Lệch D2), đổi giá trị 36 (Sai 35, Lệch 1).
