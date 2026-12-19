# Phụ lục

Phụ lục gồm bốn phần được nhắc tới ở Chương 1 và Chương 3: phần hướng dẫn gán nhãn về cách hiểu mặc định, câu lệnh trích xuất, một đoạn tệp cấu hình và danh sách kiểm thử. Bản đầy đủ của từng phần nằm trong kho mã của khóa luận, ở tệp ghi đầu mỗi mục.

## A. Hướng dẫn gán nhãn: cách hiểu mặc định khi tuyên bố không nêu điều kiện

Bảng A.1 liệt kê mọi cách hiểu mặc định của hướng dẫn gán nhãn bản 3 (`data/huong_dan_gan_nhan.md`, mục 5), là bản đầy đủ của Bảng 3.4. Nguyên tắc chung là hiểu như người mua thông thường: bộ phận chính của sản phẩm, không mua thêm phụ kiện. Điều kiện ghi "không có mặc định" thì tuyên bố phải tự nêu; không nêu thì nhãn là Chưa đủ thông tin (dòng D1a). Thứ tự quyết định D1–D6 đã nêu ở Bảng 3.5.

**Bảng A.1.** Cách hiểu mặc định theo nhóm sản phẩm và thuộc tính

| Nhóm | Thuộc tính | Điều kiện | Không nêu thì hiểu là |
|---|---|---|---|
| Điện thoại | Thời lượng pin | Hoạt động | Hoạt động kém thuận lợi nhất trong các hoạt động hãng công bố |
| Điện thoại | Thời lượng pin | Phiên bản | Phiên bản nêu trong tên sản phẩm |
| Điện thoại | Sạc nhanh | Bộ tiếp hợp | Không mua thêm, chỉ có đồ trong hộp |
| Điện thoại | Sạc nhanh | Cách sạc | Sạc bằng cáp |
| Điện thoại | Sạc nhanh | Mốc phần trăm | Không có mặc định |
| Điện thoại | Công suất sạc | Bộ tiếp hợp | Không mua thêm |
| Điện thoại | Công suất sạc | Có dây hay không dây | Có dây |
| Điện thoại | Độ sáng | Chế độ hiển thị | Không có mặc định |
| Điện thoại | Độ sáng | Phần diện tích đo | Toàn màn hình |
| Điện thoại | Tần số quét | Tối đa hay thích ứng | Mức tối đa |
| Điện thoại | Zoom | Quang học hay kỹ thuật số | Quang học |
| Điện thoại | Zoom | Độ phóng đại hay phạm vi thu phóng | Độ phóng đại |
| Điện thoại | Zoom | Chụp ảnh hay quay video | Chụp ảnh |
| Điện thoại | Kháng nước | Độ sâu, thời gian ngâm, loại nước, hoạt động bị cấm | Như hãng công bố |
| Điện thoại | Dung lượng pin | Điển hình hay định mức | Điển hình |
| Điện thoại | Dung lượng pin | Phiên bản | Phiên bản nêu trong tên sản phẩm |
| Tai nghe | Thời lượng pin | Chống ồn | Bật |
| Tai nghe | Thời lượng pin | Bộ phận | Chỉ tai nghe, không tính hộp sạc |
| Tai nghe | Thời lượng pin | Hoạt động | Nghe nhạc |
| Tai nghe | Sạc nhanh | Số phút sạc | Không có mặc định |
| Tai nghe | Sạc nhanh | Bộ phận | Tai nghe |
| Tai nghe | Sạc nhanh | Cách sạc | Không qua hộp sạc (chỉ xét khi hãng đo trong hộp sạc) |
| Tai nghe | Kháng nước | Bộ phận | Tai nghe |
| Tai nghe | Kháng nước | Độ sâu, thời gian ngâm, loại nước, hoạt động bị cấm | Như hãng công bố |
| Tai nghe | Dung lượng pin | Bộ phận | Tai nghe |
| Đồng hồ | Thời lượng pin | Chế độ nguồn | Chế độ thường |
| Đồng hồ | Thời lượng pin | Hoạt động | Sử dụng bình thường |
| Đồng hồ | Thời lượng pin | Phiên bản | Phiên bản nêu trong tên; trang không tách giá trị theo phiên bản thì không áp dụng |
| Đồng hồ | Sạc nhanh | Bộ tiếp hợp | Không mua thêm |
| Đồng hồ | Sạc nhanh | Cáp sạc | Cáp đi kèm |
| Đồng hồ | Sạc nhanh | Mốc phần trăm (thời gian sạc tới một mốc) | Không có mặc định |
| Đồng hồ | Sạc nhanh | Số phút sạc (số giờ dùng sau khi sạc) | Không có mặc định |
| Đồng hồ | Sạc nhanh | Hoạt động sau khi sạc | Sử dụng bình thường |
| Đồng hồ | Kháng nước | Chuẩn và độ sâu | Như hãng công bố |
| Đồng hồ | Kháng nước | Hoạt động được phép | Như hãng công bố; gợi ý hoạt động bị cấm là đổi điều kiện |
| Đồng hồ | Độ sáng | Chế độ hiển thị | Chế độ thông thường; tài liệu chỉ có một con số không kèm điều kiện thì so thẳng |

## B. Câu lệnh trích xuất của P

Đây là câu lệnh đã khóa, chép nguyên văn từ `src/kiemchung/trich_xuat.py`. Chữ trong ngoặc nhọn như {ten_nhom}, {bang_thuoc_tinh}, {tuyen_bo} là chỗ chương trình điền dữ liệu của từng tuyên bố. Câu lệnh của B0, B1 và B2 nằm trong thư mục `src/kiemchung/doi_chung/`.

{{NGUỒN: CAU_LENH_TRICH_XUAT}}

## C. Ví dụ tệp cấu hình điều kiện

Đoạn dưới là cấu hình của thuộc tính thời lượng pin tai nghe trong `data/cau_hinh/tai_nghe.yaml`, đã bỏ các dòng chú thích. Bốn tệp cấu hình của đề tài (`chung.yaml`, `dien_thoai.yaml`, `tai_nghe.yaml`, `dong_ho.yaml`) có cùng cấu trúc, như mô tả ở mục 3.7.

{{NGUỒN: data/cau_hinh/tai_nghe.yaml:6-27}}

## D. Danh sách kiểm thử

Mã Python của đề tài có 1.761 kiểm thử tự động trong thư mục `tests/`, chạy bằng một lệnh `pytest` (Bảng D.1). Kiểm thử dùng LLM giả nên chạy được khi không có mạng và không tốn chi phí gọi LLM. Bộ quyết định được kiểm với 51 ví dụ của hướng dẫn gán nhãn, mỗi dòng D1–D6 có ít nhất một ví dụ.

**Bảng D.1.** Số kiểm thử tự động theo nhóm chức năng

| Nhóm | Số tệp | Số kiểm thử |
|---|---|---|
| Thu thập nguồn, chia đoạn, truy hồi BM25 | 6 | 219 |
| Sinh quảng cáo, tách tuyên bố | 6 | 137 |
| Gọi LLM | 5 | 68 |
| Trích xuất và neo nguồn | 3 | 71 |
| Chuẩn hóa và tệp cấu hình | 4 | 324 |
| Bộ quyết định, sinh lý do và P đầu–cuối | 3 | 284 |
| Các hệ đối chứng | 3 | 128 |
| Dịch vụ kiểm chứng | 2 | 30 |
| Chia tập, khóa cấu hình | 3 | 30 |
| Công cụ gán nhãn và kiểm nhãn | 9 | 348 |
| Chỉ số, thống kê và phân tích lỗi | 9 | 122 |
| **Tổng** | **53** | **1.761** |

## Ghi chú cho người duyệt

- Viết ngày 19/12/2026 (Bước 42, việc 42.4), vì Chương 1 và Chương 3 nhắc tới Phụ lục mà bản thảo chưa có.
- Bảng A.1 chép từ mục 5 của `data/huong_dan_gan_nhan.md`, bỏ cột khóa cấu hình và các mã ví dụ V.
- Khối mã ở B và C do `scripts/dung_khoa_luan_word.py` chép từ nguồn lúc dựng, không gõ tay.
- Số kiểm thử ở Bảng D.1 đếm bằng `pytest --collect-only` ngày 19/12/2026; thêm test thì đếm lại.
