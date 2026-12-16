# Ghi chú về các tệp nhãn

## `thu.jsonl` là bản trùng

- `thu.jsonl` trùng từng byte với `thu_luot1.jsonl`: nhãn lượt 1 của bộ thử, gán theo hướng dẫn bản 1, **đã hủy**.
- Giữ tệp theo quyết định của người thực hiện ngày 16/12/2026 (T-03 trong `ra_soat/TONG_HOP_BAT_THUONG.md`), để không làm hỏng đường dẫn cũ trong lịch sử commit và nhật ký.
- Không dùng tệp này để đánh giá. Nhãn bộ thử hiện hành là `thu_luot2.jsonl`; các script đã trỏ sang tệp đó từ đợt rà soát 18/11.
- Hai chỗ còn nhắc tên tệp chỉ là chữ, không đọc nhãn: chú thích đầu `scripts/tao_cong_cu_gan_nhan.py` và một chuỗi đường dẫn trong `tests/test_truy_hoi.py`.
