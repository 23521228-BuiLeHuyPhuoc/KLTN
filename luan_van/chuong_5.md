# Chương 5. Tích hợp vào CopyPro

Chương này trình bày cách đưa phương pháp P vào CopyPro thành tính năng "Kiểm chứng thông số", ứng với Nội dung 4 và mục tiêu MT4. Mục 5.1 nêu yêu cầu của tính năng. Mục 5.2 mô tả kiến trúc, mục 5.3 mô tả dịch vụ kiểm chứng, mục 5.4 mô tả các thay đổi trong CopyPro và mục 5.5 mô tả giao diện. Mục 5.6 báo kết quả kiểm thử, thời gian chạy và chất lượng đầu–cuối. Mục 5.7 nêu các giới hạn của bản tích hợp.

## 5.1. Yêu cầu của tính năng

Tính năng cho phép người dùng CopyPro kiểm các tuyên bố thông số trong một bài quảng cáo vừa sinh, ngay trên trang tạo bài. Người dùng chọn mẫu sản phẩm mà bài nói tới, bấm "Kiểm chứng thông số", và nhận về danh sách tuyên bố, mỗi tuyên bố có nhãn, đoạn tài liệu chính hãng làm bằng chứng và lý do. Các yêu cầu cụ thể như sau:

- Hệ thống không tự nhận diện sản phẩm; người dùng chọn mẫu trong danh sách các mẫu có trong kho tài liệu, đúng phạm vi đề cương.
- Chỉ kiểm phiên bản bài đang chọn. CopyPro sinh nhiều phiên bản trong một lần và tự lưu một "bản gộp gốc" chứa mọi phiên bản; bản gộp này không được kiểm, vì nó trộn nhiều bài.
- Nhãn hiển thị bằng cả màu và chữ, không chỉ dựa vào màu.
- Kết quả được lưu cùng bài và xem lại được ở trang chi tiết của bài.
- Lỗi của dịch vụ kiểm chứng không làm hỏng trang tạo bài: người dùng thấy thông báo và bấm lại được.

## 5.2. Kiến trúc

Tính năng gồm ba phần: giao diện và backend sẵn có của CopyPro, cùng một dịch vụ kiểm chứng viết bằng Python (Hình 5.1). P được cài đặt bằng Python, còn backend CopyPro chạy Node.js, nên P được bọc thành một dịch vụ riêng có API HTTP thay vì viết lại trong backend. Cách này giữ một bản cài đặt duy nhất của P cho cả thực nghiệm ở Chương 4 lẫn tính năng, và cho phép chạy dịch vụ ở máy khác với CopyPro.

**Hình 5.1.** Kiến trúc của tính năng "Kiểm chứng thông số" (vẽ lại khi chuyển sang Word)

```mermaid
flowchart LR
    UI["Trình duyệt<br/>Next.js"] -->|"1. Bấm kiểm chứng"| BE["Backend CopyPro<br/>Express"]
    BE -->|"2. Gọi API"| SV["Dịch vụ kiểm chứng<br/>FastAPI, Python"]
    SV -->|"3. Kết quả"| BE
    BE -->|"4. Lưu"| DB[("MongoDB")]
    BE -->|"5. Trả về"| UI
```

Một lần kiểm chứng đi qua năm bước:

1. Người dùng chọn mẫu sản phẩm và bấm "Kiểm chứng thông số" cho phiên bản đang chọn. Nếu phiên bản này chưa được lưu thành bài riêng, giao diện lưu trước, rồi gửi yêu cầu kiểm chứng kèm mã của bài riêng đó.
2. Backend lấy nội dung bài (lưu dạng HTML), bỏ thẻ, đổi sang văn bản chữ thường và gọi dịch vụ kiểm chứng.
3. Dịch vụ tách tuyên bố tự động, chạy P cho từng tuyên bố và trả về nhãn, đoạn nguồn và lý do.
4. Backend lưu kết quả vào bài trong MongoDB.
5. Backend trả kết quả cho giao diện; trang chi tiết của bài đọc lại kết quả đã lưu.

## 5.3. Dịch vụ kiểm chứng

Dịch vụ kiểm chứng (`src/kiemchung/api.py`) viết bằng FastAPI và có hai điểm truy cập (Bảng 5.1).

**Bảng 5.1.** API của dịch vụ kiểm chứng

| Phương thức | Đường dẫn | Đầu vào | Đầu ra |
|---|---|---|---|
| GET | `/mau-san-pham` | Không có | Danh sách mẫu có trong kho tài liệu: mã mẫu, tên, nhóm, hãng |
| POST | `/kiem-chung` | `van_ban`: văn bản bài quảng cáo (tối đa 20.000 ký tự); `ma_mau`: mã mẫu sản phẩm | `phien_ban_he_thong`; `ket_qua`: mỗi tuyên bố có `tuyen_bo`, `thuoc_tinh`, `nhan`, `doan_nguon` (mã và nội dung đoạn), `trich`, `ly_do`; `thoi_gian_ms` |

Với một yêu cầu kiểm chứng, dịch vụ làm ba việc. Thứ nhất, dịch vụ tách bài thành tuyên bố bằng bước tách tự động đã đánh giá ở mục 4.6.5, chỉ giữ tuyên bố thuộc các thuộc tính của nhóm sản phẩm đã chọn. Thứ hai, dịch vụ chạy P đầu–cuối cho từng tuyên bố: truy hồi BM25, trích xuất có neo nguồn, chuẩn hóa và bộ quyết định A–D. Thứ ba, dịch vụ ghép nhãn với nội dung các đoạn bằng chứng để giao diện hiển thị được mà không cần đọc lại kho tài liệu.

Dịch vụ chạy đúng cấu hình đã khóa ở Chương 4: `gpt-oss:120b` qua Ollama Cloud, k = 5, tách âm tiết. Các giá trị này được đặt qua biến môi trường khi khởi động. Trường `phien_ban_he_thong` ghi mã commit của mã nguồn, mô hình, k, cách tách, cùng mã băm của câu lệnh trích xuất và câu lệnh tách, nên mỗi kết quả lưu trong CopyPro đều truy được phiên bản P đã tạo ra nó.

Ban đầu dịch vụ kiểm các tuyên bố lần lượt. Khi chạy thật ở Bước 40, một bài 10 tuyên bố mất 111 giây, quá giới hạn chờ 60 giây của backend. Dịch vụ vì vậy kiểm tối đa 4 tuyên bố cùng lúc trong một yêu cầu và trả kết quả theo đúng thứ tự tuyên bố. Mỗi tuyên bố vẫn được kiểm bằng cùng câu lệnh và cùng bộ nhớ đệm, nên kiểm song song không đổi kết quả; một kiểm thử so kết quả khi kiểm lần lượt và khi kiểm 4 tuyên bố cùng lúc và đòi hai kết quả giống hệt. Giữa các yêu cầu, dịch vụ xử lý lần lượt từng yêu cầu một.

Khi LLM không dùng được (hết hạn mức, lỗi mạng, đầu ra không đọc được), dịch vụ trả mã HTTP 503 kèm một mã lỗi ngắn, không kèm khóa API hay chi tiết của nhà cung cấp. Mã mẫu không có trong kho tài liệu trả mã 422. Dịch vụ có `Dockerfile` để đóng gói; ảnh Docker đã được dựng và chạy thử ở Bước 34, không chứa khóa API hay tệp nhãn.

## 5.4. Thay đổi trong CopyPro

Mọi thay đổi nằm trên nhánh `kiem-chung-thong-so` của repo CopyPro. Nhánh này được tạo từ nhánh chính và gộp lại nhánh chính mới nhất ngày 18/12/2026 trước khi chạy thử. Bảng 5.2 liệt kê các thay đổi.

**Bảng 5.2.** Các thay đổi trong CopyPro

| Phần | Tệp | Thay đổi |
|---|---|---|
| Sinh quảng cáo (cho Chương 4) | `backend/src/config/generatorModels.js`, `backend/src/services/aiService.js`, `frontend/src/lib/generatorConfig.ts` và tệp tên hiển thị | Thêm hai LLM sinh Gemini 3.6 Flash và GPT-OSS-120B; cộng thêm 8.192 token cho phần suy luận để bài không bị cắt |
| Dữ liệu | `backend/src/models/Content.js` | Thêm trường `specVerification`: mã mẫu, danh sách kết quả, thời điểm kiểm, phiên bản hệ thống |
| API của backend | `contentRoutes.js`, `contentController.js`, `contentValidation.js` | Thêm `GET /api/contents/spec-products` (chuyển tiếp danh sách mẫu) và `POST /api/contents/:id/verify-specs` (kiểm một bài theo mã mẫu) |
| Gọi dịch vụ | `backend/src/services/specVerificationService.js` (mới) | Đổi HTML sang chữ thường, gọi dịch vụ ở địa chỉ `SPEC_VERIFIER_URL`, chờ tối đa 3 phút, chuẩn hóa tên trường, lưu kết quả |
| Trả kết quả | `backend/src/services/contentService.js` | Thêm `specVerification` vào dữ liệu bài trả cho giao diện |
| Giao diện | `GeneratorResults.tsx`, `Generator.tsx`, `persistGeneratedContent.ts`, `SpecVerificationPanel.tsx` (mới), `ContentDetail.tsx` | Ô chọn mẫu và nút kiểm chứng; lưu phiên bản đang chọn trước khi kiểm; bảng kết quả; hiển thị lại kết quả ở trang chi tiết |
| Kiểm thử | `Generator.specVerification.integration.test.tsx`, `specVerificationRegressionTest.js` | Kiểm thử giao diện cho nút kiểm chứng; kiểm thử hồi quy cho phần gọi dịch vụ của backend |

Backend xử lý lỗi theo từng trường hợp để giao diện báo đúng nguyên nhân: thiếu cấu hình địa chỉ dịch vụ hay không kết nối được thì trả 503, dịch vụ quá 3 phút thì trả 504, dịch vụ trả lỗi hay dữ liệu không đúng dạng thì trả 502. Giới hạn chờ ban đầu là 60 giây; sau khi đo thời gian thật ở Bước 40, giới hạn được nâng lên 3 phút ở backend và 190 giây ở giao diện.

Hai quyết định thiết kế cần nêu rõ. Thứ nhất, kết quả được gắn với bài riêng của phiên bản đã kiểm, không gắn với bản gộp gốc. Nếu phiên bản đang chọn chưa có bài riêng, giao diện gọi cùng hàm lưu như nút "Lưu" trước khi kiểm; nếu đã có, giao diện cập nhật bài đó rồi mới kiểm, để nội dung được kiểm luôn là nội dung người dùng đang thấy. Thứ hai, backend đổi văn bản sang chữ thường trước khi gửi, theo thiết kế trong kế hoạch. Vì vậy bảng kết quả hiển thị tuyên bố ở dạng chữ thường (mục 5.7).

## 5.5. Giao diện

Nút "Kiểm chứng thông số" và ô chọn mẫu sản phẩm nằm ở khung kết quả của trang tạo bài, cạnh điểm chất lượng và tỷ lệ đạo văn mà CopyPro đã có. Nút bị khóa khi chưa chọn mẫu. Trong lúc kiểm, nút hiện trạng thái đang chạy; một bài thường mất từ vài giây đến khoảng một phút (mục 5.6).

Kết quả hiện thành bảng, mỗi dòng một tuyên bố (Hình 5.2). Đầu bảng có số tuyên bố theo từng nhãn, mã mẫu đã chọn và thời điểm kiểm. Mỗi nhãn có màu riêng (Đúng xanh lá, Sai đỏ, Lệch điều kiện cam, Chưa đủ thông tin xám) và luôn kèm chữ tên nhãn. Mỗi dòng có nút "Xem nguồn và lý do" để mở lý do, câu trích và nội dung các đoạn tài liệu chính hãng làm bằng chứng, kèm mã đoạn (Hình 5.3). Trang chi tiết của bài hiển thị lại đúng bảng này từ kết quả đã lưu.

**Hình 5.2.** Bảng kết quả kiểm chứng trên trang tạo bài, với bài OPPO Find X8 do Gemini 2.5 Flash sinh qua CopyPro (`ket_qua/copypro_buoc41/anh/1_bang_ket_qua_trang_tao_bai.jpg`)

**Hình 5.3.** Trang chi tiết bài: mở nguồn và lý do của tuyên bố Lệch điều kiện "sạc nhanh 80W" (`ket_qua/copypro_buoc41/anh/2_nguon_va_ly_do_trang_chi_tiet.jpg`)

Ví dụ ở Hình 5.3 cho thấy cách người viết dùng kết quả. Tuyên bố "sạc nhanh 80W" bị gán Lệch điều kiện, kèm lý do: giá trị 80W chỉ đạt với bộ tiếp hợp 50W trở lên và sạc không dây, trong khi tuyên bố được hiểu là dùng đồ có trong hộp. Đây chính là lỗi điều kiện lặp lại đã phân tích ở mục 4.8 (trường hợp 2): LLM gắn nhầm điều kiện của mức sạc không dây 50W cho mức 80W có dây. Người viết đọc đoạn nguồn ngay dưới lý do và thấy được điều này. Vì vậy tính năng hiện chỉ nên được dùng như công cụ gợi ý chỗ cần đọc lại, không phải công cụ tự sửa bài.

## 5.6. Kiểm thử và đánh giá

### 5.6.1. Kiểm thử phần mềm

Phần tích hợp có ba lớp kiểm thử. Ở dịch vụ Python, các kiểm thử của API dùng LLM giả để kiểm định dạng đầu ra, mã lỗi, giới hạn đầu vào và việc kiểm song song không đổi kết quả; toàn bộ bộ kiểm thử của repo khóa luận (1.761 kiểm thử) đạt. Ở backend, một kiểm thử hồi quy giả lập dịch vụ kiểm chứng để kiểm cách đổi văn bản, cách lưu kết quả và các mã lỗi, kể cả trường hợp quá thời gian. Ở giao diện, bốn kiểm thử tích hợp mới kiểm: nút bị khóa khi chưa chọn mẫu; phiên bản chưa lưu được lưu thành bài riêng rồi mới kiểm, và không kiểm bản gộp; phiên bản đã lưu được cập nhật chứ không tạo bài mới; dịch vụ lỗi thì có thông báo, không có bảng và nút dùng lại được. Sau khi gộp nhánh chính mới nhất, toàn bộ 55 kiểm thử giao diện của CopyPro đạt, kể cả các kiểm thử cũ của trang tạo bài, trang chi tiết và việc lưu bài.

### 5.6.2. Chạy trên dữ liệu thật

Tính năng được chạy thật trên máy với cả ba phần: dịch vụ kiểm chứng, backend nối MongoDB Atlas và giao diện. Có ba lần chạy:

- Bước 34 (17/12/2026), thử nối dây: 3 bài của tập phát triển gửi thẳng tới dịch vụ cho kết quả trùng với chạy trực tiếp bước tách và P ở cả 12/12 tuyên bố.
- Bước 40 (18/12/2026), chạy đủ luồng trên giao diện: tạo một bài OPPO Find X8 bằng Gemini 2.5 Flash, chọn mẫu, kiểm chứng (53 giây, 5 tuyên bố), xem bảng kết quả, rồi mở trang chi tiết thấy lại kết quả đã lưu.
- Bước 41 (18/12/2026), chạy 10 bài của tập kiểm tra qua backend CopyPro, mỗi mẫu kiểm tra một bài và thêm 2 bài chọn ngẫu nhiên. Với từng bài, kết quả CopyPro lưu được so với kết quả gọi thẳng dịch vụ bằng cùng văn bản, theo từng tuyên bố: chữ tuyên bố, thuộc tính, nhãn, mã đoạn nguồn, câu trích và lý do.

Ở Bước 41, cả 10/10 bài chạy thành công và cả 10/10 bài cho kết quả trùng khớp hoàn toàn với gọi thẳng dịch vụ. Lời gọi thẳng dùng lại bộ nhớ đệm LLM của lần chạy qua CopyPro, nên phép so này kiểm phần CopyPro thêm vào (làm sạch văn bản, chuyển tiếp, đổi tên trường, lưu và đọc lại), không kiểm độ ổn định của LLM khi gọi lại.

### 5.6.3. Thời gian

Thời gian kiểm một bài có trung vị 21,1 giây và p90 39,7 giây trên 10 bài của Bước 41 (Bảng 5.3). Thời gian được đo phía máy khách, từ lúc gửi yêu cầu kiểm chứng tới backend đến lúc nhận kết quả. Số này chưa gồm bước giao diện tự lưu phiên bản và vẽ bảng, vốn dưới một giây.

**Bảng 5.3.** Thời gian kiểm chứng 10 bài của tập kiểm tra qua CopyPro

| Mẫu | LLM sinh | Chế độ sinh | Loại bài | Số tuyên bố | Giây | Nhãn P trả về |
|---|---|---|---|---|---|---|
| OPPO Find X8 | GPT-OSS | Chỉ tên | Trang giới thiệu | 2 | 26,3 | Lệch 1, Chưa đủ 1 |
| Galaxy S25 Ultra | GPT-OSS | Kèm thông số | Trang giới thiệu | 7 | 57,5 | Đúng 2, Lệch 2, Chưa đủ 3 |
| Redmi Note 14 Pro+ 5G | Gemini | Kèm thông số | Mạng xã hội | 5 | 23,8 | Đúng 2, Lệch 1, Chưa đủ 2 |
| AirPods Pro 3 | Gemini | Chỉ tên | Mạng xã hội | 0 | 4,3 | Không có tuyên bố |
| AirPods 4 | GPT-OSS | Chỉ tên | Mạng xã hội | 1 | 11,9 | Chưa đủ 1 |
| Redmi Buds 6 Pro | GPT-OSS | Kèm thông số | Mô tả sản phẩm | 4 | 24,1 | Đúng 2, Chưa đủ 2 |
| Galaxy Watch8 | GPT-OSS | Chỉ tên | Mô tả sản phẩm | 1 | 15,9 | Chưa đủ 1 |
| Xiaomi Watch S4 | GPT-OSS | Chỉ tên | Mạng xã hội | 1 | 9,7 | Chưa đủ 1 |
| Redmi Buds 6 Pro | GPT-OSS | Kèm thông số | Trang giới thiệu | 2 | 18,3 | Chưa đủ 2 |
| AirPods Pro 3 | GPT-OSS | Kèm thông số | Mô tả sản phẩm | 3 | 37,7 | Lệch 1, Chưa đủ 2 |
| **Cả 10 bài** | | | | **26** | **trung vị 21,1; p90 39,7** | **Đúng 6, Lệch 5, Chưa đủ 15** |

*Nguồn: `ket_qua/copypro_buoc41/thoi_gian.csv`, `tom_tat.md`; `scripts/do_tinh_nang_copypro.py`. p90 tính bằng nội suy tuyến tính. Lần chạy đầu, chưa có bộ nhớ đệm LLM cho các bài này.*

Thời gian tăng theo số tuyên bố. Bài không có tuyên bố nào chỉ tốn bước tách (4,3 giây); bài 7 tuyên bố mất 57,5 giây. Mọi bài đều xong trong giới hạn chờ 3 phút. Kiểm song song 4 tuyên bố là điều kiện để đạt mức này: trước đó, một bài 10 tuyên bố mất 111 giây. Chi phí LLM của P khoảng 0,0033 USD mỗi tuyên bố (Bảng 4.9), tức khoảng 0,02 USD cho một bài 7 tuyên bố, chưa tính bước tách.

### 5.6.4. Chất lượng đầu–cuối

Chất lượng của tính năng là chất lượng đầu–cuối đã đo ở mục 4.6.6 (Bảng 4.8), vì tính năng chạy đúng chuỗi tách tự động rồi P với cấu hình đã khóa. Ba điểm của kết quả đó có ý nghĩa trực tiếp với người dùng CopyPro:

- Khi P trả Đúng, tuyên bố gần như chắc chắn đúng; FAR trên các tuyên bố tách được là 6,4% (3/47).
- Phần lớn tuyên bố nhận Chưa đủ thông tin, nên người viết vẫn phải tự đọc lại phần lớn bài. Kết quả của 10 bài ở Bảng 5.3 cùng xu hướng: 15/26 tuyên bố nhận Chưa đủ thông tin.
- Bước tách tự động bỏ sót 31/216 tuyên bố, trong đó 10 tuyên bố không Đúng. Tuyên bố bị sót không xuất hiện trong bảng, nên người dùng không biết nó chưa được kiểm. Tính theo cách nhìn của người dùng, FAR lên 22,8%.

Như vậy, ở trạng thái hiện tại, tính năng đáng tin nhất khi báo một tuyên bố là Đúng, và cần đi kèm lời nhắc rằng bảng không bao gồm mọi câu trong bài.

## 5.7. Giới hạn của bản tích hợp

- **Chữ thường.** Backend gửi văn bản chữ thường theo thiết kế trong kế hoạch, còn kết quả đầu–cuối ở Chương 4 đo trên văn bản giữ nguyên chữ hoa. Ảnh hưởng của việc đổi chữ thường lên bước tách và trích xuất chưa được đo riêng. Phép so ở Bước 41 chỉ cho thấy CopyPro và lời gọi thẳng cho cùng kết quả khi cùng nhận văn bản chữ thường.
- **Thời gian chờ và tải.** Một bài mất từ vài giây đến khoảng một phút, và dịch vụ xử lý lần lượt từng yêu cầu. Khi nhiều người dùng kiểm cùng lúc, yêu cầu sau phải chờ yêu cầu trước; bản hiện tại chưa phù hợp cho tải lớn.
- **Kho tài liệu cố định.** Tính năng chỉ kiểm được 12 mẫu có trong kho tài liệu; thêm mẫu mới cần thu thập trang hãng, chia đoạn và, nếu hãng dùng cách viết mới, bổ sung tệp cấu hình.
- **Phụ thuộc dịch vụ LLM bên ngoài.** Dịch vụ cần Ollama Cloud để tách tuyên bố và trích xuất; khi dịch vụ này lỗi hay hết hạn mức, tính năng trả lỗi 503.
- **Chưa triển khai chính thức.** Tính năng mới chạy trên máy cá nhân với nhánh riêng; nhánh `kiem-chung-thong-so` chưa được gộp vào nhánh chính của CopyPro.

## 5.8. Kết chương

Chương này đã đưa P vào CopyPro thành tính năng "Kiểm chứng thông số" chạy được từ đầu đến cuối: tạo bài, chọn mẫu, kiểm chứng, xem nguồn và lý do, lưu và xem lại. Kết quả trên giao diện trùng kết quả gọi thẳng dịch vụ ở cả 10 bài thử, và một bài cần trung vị 21,1 giây, p90 39,7 giây. Chất lượng của tính năng bị giới hạn bởi chính kết quả của P ở Chương 4: kết luận Đúng đáng tin, nhưng P từ chối kết luận ở phần lớn tuyên bố và bước tách tự động còn bỏ sót. Chương 6 tổng kết các kết quả theo mục tiêu và nêu hướng phát triển.

## Ghi chú cho người duyệt

Mục này không đưa lên Google Doc.

- Nháp đầu do Opus viết ngày 19/12/2026 (Bước 42). Nguồn: kế hoạch T7; `src/kiemchung/api.py`; mã CopyPro trên nhánh `kiem-chung-thong-so` (commit `538516c`); nhật ký Bước 34, 40, 41; `ket_qua/copypro_buoc41/`.
- Hình 5.1 đang là sơ đồ mermaid chép từ T7.1; cần vẽ lại bằng công cụ vẽ khi chuyển sang Word (T8.2: hình tự vẽ, mũi tên thẳng). Hình 5.2, 5.3 là ảnh chụp Claude lấy bằng trình duyệt trong ứng dụng, khung 800 × 600 điểm ảnh; có thể chụp lại ở độ phân giải cao hơn khi quay video.
- Câu "kết quả đầu–cuối ở Chương 4 đo trên văn bản giữ nguyên chữ hoa": `tach_tuyen_bo.ghep_cau_lenh` đưa thẳng `bai["noi_dung"]` của `data/quang_cao` vào câu lệnh tách (Opus kiểm 19/12).
- Video 2–3 phút (Bước 41) chưa quay; chương không nhắc video.
