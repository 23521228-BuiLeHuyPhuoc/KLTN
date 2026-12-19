# Chương 6. Kết luận và hướng phát triển

Khóa luận đặt ra bài toán kiểm chứng tuyên bố thông số có điều kiện ràng buộc trong quảng cáo tiếng Việt do LLM tạo, và đề xuất phương pháp P gồm trích xuất có neo nguồn và bộ quyết định đối chiếu điều kiện. Chương này tổng kết kết quả theo bốn mục tiêu, trả lời ba câu hỏi nghiên cứu, nêu các giới hạn và hướng phát triển.

## 6.1. Kết quả theo mục tiêu

**MT1. Xây dựng dữ liệu kiểm chứng: đã làm.** Đề tài thu thập tài liệu chính hãng tiếng Việt của 12 mẫu sản phẩm thuộc ba nhóm và bốn hãng, chia thành 1.245 đoạn. Từ 104 bài quảng cáo do hai LLM sinh qua CopyPro, đề tài tách tay 325 tuyên bố về thông số và gán bốn nhãn, mỗi nhãn kèm đoạn nguồn, dòng quyết định và lý do. Tập cặp tối thiểu gồm 108 biến thể thuộc năm loại biến đổi. Hướng dẫn gán nhãn qua ba bản và có 51 ví dụ. Độ nhất quán của nhãn còn thấp (kappa 0,166 trong một người, âm ở nhãn Lệch điều kiện), nên dữ liệu dùng được cho so sánh giữa các hệ trên cùng nhãn nhưng còn nhiễu ở ranh giới giữa Đúng và Lệch điều kiện (mục 4.3).

**MT2. Đề xuất và cài đặt phương pháp P: đã làm.** P gồm truy hồi BM25, trích xuất bộ thông số có neo nguồn, chuẩn hóa và bộ quyết định bốn nhãn với các dòng D1–D6, cùng tệp cấu hình cho cụm điều kiện (Chương 3). Mỗi quy tắc của bộ quyết định có kiểm thử riêng, và 51 ví dụ của hướng dẫn gán nhãn được dùng làm kiểm thử hồi quy; toàn bộ 1.761 kiểm thử của repo đạt. Cấu hình được khóa trước khi chạy tập kiểm tra.

**MT3. Đánh giá có đối chứng: đã làm; P không đạt cả ba giả thuyết.** P được so với B0–B3 và hai bản bỏ thành phần trên cùng 216 tuyên bố và cùng 5 đoạn bằng chứng, chạy một lần với cấu hình đã khóa. Kết quả trả lời ba câu hỏi nghiên cứu như sau:

- **CH1.** Đối chiếu tường minh điều kiện làm giảm mạnh tỷ lệ chấp nhận nhầm: FAR của P là 1,8% (1/57), so với 26,3–57,9% của bốn đối chứng, mọi phép so đều có ý nghĩa. Nhưng P đánh đổi quá nhiều tuyên bố Đúng: Recall Đúng chỉ 23,3%, thấp hơn B0 73,0 điểm phần trăm. Vì vậy H1 không đạt.
- **CH2.** Ở dữ liệu của đề tài, quyết định bằng quy tắc không phát hiện Lệch điều kiện tốt hơn để LLM tự gán nhãn. F1 Lệch của P là 0,107, thấp hơn B1 (0,303) và B2 (0,415). Khi P gán Lệch trên tập cặp tối thiểu thì gần như luôn đúng (12/13), nhưng P bỏ lỡ phần lớn các ca Lệch vì không hiểu được cụm điều kiện của chúng. H2 không đạt.
- **CH3.** Đối chiếu điều kiện là thành phần giữ FAR thấp: bỏ thành phần này, FAR tăng từ 1,8% lên 47,4%. Neo nguồn có đóng góp trên tập phát triển (Macro-F1 0,930 so với 0,790) nhưng không đo được trên tập kiểm tra, vì lỗi trích xuất ở đây là chữ có thật trong tài liệu bị đặt sai vai trò. H3 không đạt.

Kết quả của P trên tập kiểm tra kém xa tập phát triển (Macro-F1 0,278 so với 0,930). Phân tích lỗi cho thấy khoảng hai phần ba lỗi bắt đầu ở bước trích xuất và một phần tư ở tệp cấu hình chưa bao phủ cách viết của hãng và sản phẩm mới; không lỗi nào do truy hồi (mục 4.8). Ngoài ba câu hỏi, dữ liệu còn cho một kết quả phụ về cách LLM viết quảng cáo: khi chỉ có tên sản phẩm, GPT-OSS-120B viết sai con số ở một nửa số tuyên bố; khi có đoạn thông số trong yêu cầu, cả hai LLM giữ đúng con số nhưng bỏ hoặc đổi điều kiện ở 15,0% số tuyên bố (mục 4.6.8).

**MT4. Tích hợp vào CopyPro: đã làm.** Tính năng "Kiểm chứng thông số" chạy được từ đầu đến cuối trên CopyPro: người dùng chọn mẫu, bấm kiểm chứng, xem nhãn, đoạn nguồn và lý do của từng tuyên bố, và xem lại kết quả đã lưu (Chương 5). Trên 10 bài của tập kiểm tra, kết quả trên giao diện trùng kết quả gọi thẳng dịch vụ, và một bài cần trung vị 21,1 giây, p90 39,7 giây. Ở trạng thái hiện tại, tính năng đáng tin khi báo Đúng, nhưng chưa thay được người duyệt: phần lớn tuyên bố nhận Chưa đủ thông tin, và bước tách tự động bỏ sót 31/216 tuyên bố.

Tóm lại, khóa luận cho thấy tách việc đọc tài liệu khỏi việc kết luận và đối chiếu điều kiện tường minh giữ được tỷ lệ chấp nhận nhầm rất thấp, nhưng với cách cài đặt hiện tại, cái giá là P từ chối kết luận ở hai phần ba số tuyên bố. Điểm nghẽn không nằm ở nguyên tắc đối chiếu điều kiện mà ở hai chỗ: LLM trích sai vai trò của cụm chữ trong tài liệu, và tệp cấu hình viết tay không theo kịp cách viết của hãng mới.

## 6.2. Giới hạn

Các giới hạn chính đã được phân tích ở mục 4.10 và 5.7; mục này chỉ tóm tắt.

- **Nhãn.** Một người gán hoặc duyệt toàn bộ nhãn, có AI hỗ trợ soạn nháp, và độ nhất quán còn thấp. Hướng dẫn gán nhãn cũng là đặc tả của P. Khảo sát cách hiểu của người đọc chỉ có 10 người.
- **Dữ liệu.** Quảng cáo do LLM sinh, không phải quảng cáo do người viết. Tập kiểm tra nhỏ: 57 tuyên bố có nhãn khác Đúng, 8 mẫu sản phẩm, một số nhóm chỉ có vài tuyên bố.
- **Phép so.** B3 được huấn luyện ngoài miền. LLM kiểm chứng cùng họ với một trong hai LLM sinh. Tác giả đã biết nội dung tập kiểm tra khi khóa cấu hình, và hai quy tắc của hướng dẫn bản 3 bắt nguồn từ ca của tập kiểm tra. Phần mở rộng B4 chưa chạy.
- **Phương pháp.** P chỉ hiểu cụm điều kiện có trong tệp cấu hình; độ bao phủ đo trên 3 trang ngoài dữ liệu chỉ 46,4%. Tập cặp tối thiểu không có biến thể đổi phiên bản, vì không trang hãng nào trong dữ liệu ghi giá trị khác nhau theo phiên bản, nên loại lệch này chưa được đo riêng.
- **Tích hợp.** Tính năng chỉ kiểm 12 mẫu có trong kho tài liệu, phụ thuộc dịch vụ LLM bên ngoài, xử lý lần lượt từng yêu cầu, gửi văn bản chữ thường, và chưa được gộp vào nhánh chính của CopyPro.

## 6.3. Hướng phát triển

Các hướng dưới đây đi từ sửa nhanh đến nghiên cứu tiếp, theo thứ tự lợi ích mà phân tích lỗi gợi ý. Đề tài chưa thử hướng nào trên tập kiểm tra, vì tập này đã dùng một lần.

1. **Sửa bước trích xuất.** Câu lệnh trích xuất cần chỉ rõ tiêu đề nhóm, câu hỏi của mục hỏi đáp và tên thuộc tính không phải là điều kiện. Đây là nhóm lỗi lớn nhất (17/60 lỗi được phân tích). Neo nguồn có thể kiểm thêm vai trò của cụm chữ, ví dụ cụm nằm ở dòng tiêu đề hay câu hỏi thì không nhận làm điều kiện, thay vì chỉ kiểm cụm có trong đoạn hay không.
2. **Sửa bộ đọc giá trị và luật quyết định.** Bổ sung đơn vị "ngày" và mã IP69 sửa được 15/159 lỗi trên toàn tập. Luật quyết định cần phân biệt thuộc tính một giá trị với thuộc tính liệt kê nhiều mức (như hai mức zoom quang học của hai ống kính).
3. **Mở rộng tệp cấu hình bằng LLM có kiểm soát.** Thay vì thêm cụm bằng tay, LLM đề xuất ánh xạ cụm điều kiện lạ vào tập điều kiện đóng của tệp cấu hình, rồi mã nguồn kiểm ánh xạ bằng neo nguồn và các luật hiện có. Cách này giữ được tính kiểm tra được của P mà không phải chờ người viết luật cho mỗi hãng mới.
4. **Kết hợp P với LLM gán nhãn trực tiếp.** P có Precision Đúng 0,974, còn B2 kết luận được phần lớn tuyên bố. Một hệ hai tầng có thể dùng kết luận của P khi P kết luận được, và chỉ dùng B2 cho các tuyên bố P trả Chưa đủ thông tin, kèm cờ độ tin cậy thấp hơn. Hướng này cần đo lại FAR, vì phần do B2 kết luận sẽ mang theo tỷ lệ chấp nhận nhầm của B2.
5. **Đánh giá chắc hơn.** Thêm người gán nhãn thứ hai để đo độ đồng thuận giữa người, thêm quảng cáo do người viết, mở rộng sang hãng và sản phẩm mới, và dựng tập kiểm tra mới chưa ai đọc trước khi khóa cấu hình.
6. **Hoàn thiện tính năng trên CopyPro.** Giữ nguyên chữ hoa khi gửi văn bản, hiển thị các câu có số liệu mà bước tách không đưa vào bảng để người viết biết câu nào chưa được kiểm, và gợi ý câu sửa cho tuyên bố Lệch điều kiện. Ở phía sinh bài, kết quả ở mục 4.6.8 gợi ý CopyPro nên luôn đưa đoạn thông số vào yêu cầu sinh: cách này loại gần hết lỗi Sai, để lại Lệch điều kiện là loại lỗi kiểm chứng thông số có điều kiện nhắm tới.

## Ghi chú cho người duyệt

Mục này không đưa lên Google Doc.

- Nháp đầu do Opus viết ngày 19/12/2026 (Bước 42). Số liệu lấy từ Chương 4 và Chương 5; không có số mới.
- Hướng 4 (hệ hai tầng P rồi B2) là đề xuất của Opus, chưa có trong kế hoạch hay phân tích lỗi; có thể bỏ nếu CBHD thấy chưa đủ cơ sở.
- Kế hoạch đặt Chương 6 dài 2–3 trang; bản này khoảng 3 trang.
