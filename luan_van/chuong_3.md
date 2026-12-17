# Chương 3. Phương pháp đề xuất

Chương này trình bày phương pháp kiểm chứng P. Mục 3.1 nêu ý tưởng chung và sơ đồ của P. Mục 3.2 phát biểu bài toán ở dạng chặt hơn Chương 1, gồm các khái niệm điều kiện, cách hiểu thông thường, ba trạng thái của một điều kiện và bốn nhãn. Các mục 3.3 đến 3.9 lần lượt trình bày bộ thông số bảy trường, bước tách tuyên bố và truy hồi, bước trích xuất có neo nguồn, bước chuẩn hóa, tệp cấu hình, bộ quyết định A–D và cách sinh lý do. Mục 3.10 mô tả hai bản bỏ thành phần dùng để đo đóng góp của từng phần. Mục 3.11 đi qua toàn bộ phương pháp bằng một ví dụ.

## 3.1. Ý tưởng chung

P tách việc kiểm chứng thành hai phần có trách nhiệm khác nhau. LLM chỉ làm việc đọc: trích từ tuyên bố và từ đoạn tài liệu các trường của một bộ thông số, kèm câu gốc cho giá trị và cho từng cụm điều kiện. Mã Python làm mọi việc cần kết luận: kiểm câu gốc có thật, đưa giá trị về cùng cách ghi, xác định điều kiện của tuyên bố và đối chiếu điều kiện đó với điều kiện của từng thông số trong tài liệu để gán nhãn theo một thứ tự quy tắc cố định. Cách chia này nhắm vào hai nguồn lỗi đã nêu ở Chương 2: LLM có thể bỏ hoặc tự thêm điều kiện khi đọc văn bản, và LLM tự gán nhãn thì khó phân biệt một con số đúng với một con số đúng ở điều kiện khác.

Hình 3.1 là sơ đồ của P. Một tuyên bố đi qua sáu bước: truy hồi k đoạn tài liệu bằng BM25; LLM trích bộ thông số của tuyên bố và của mọi giá trị cùng thuộc tính trong k đoạn; Python kiểm neo nguồn; Python hiểu điều kiện theo tệp cấu hình và kiểm tra đầy đủ; bộ quyết định A–D gán nhãn; cuối cùng lý do được ghép từ dấu vết của bộ quyết định. Ba bước giữa (neo nguồn, kiểm tra đầy đủ, bộ quyết định) là phần đề tài đề xuất; các bước còn lại dùng kỹ thuật đã có. Chuẩn hóa không chạy thành một bước riêng: giá trị được đọc và đưa về dạng chuẩn ngay khi neo nguồn, kiểu giá trị được xác định khi kiểm tra đầy đủ, và đơn vị được quy đổi khi so sánh. Hình 3.1 vẽ chuẩn hóa chung khối với kiểm tra đầy đủ cho gọn.

**Hình 3.1.** Sơ đồ phương pháp P (tuyên bố c, mẫu s → BM25 trên D(s) → LLM trích bộ thông số kèm câu gốc → neo nguồn → kiểm tra đầy đủ, chuẩn hóa → bộ quyết định A–D → nhãn y(c), đoạn nguồn e(c), lý do r(c); tệp cấu hình của nhóm sản phẩm cấp dữ liệu cho ba bước sau cùng)

## 3.2. Phát biểu bài toán

Bài toán được nêu ở mục 1.2: với bài quảng cáo q, mẫu sản phẩm s và kho tài liệu chính hãng D(s), hệ thống trả về cho mỗi tuyên bố c trong q một nhãn y(c), đoạn nguồn e(c) và lý do r(c). Mục này nêu rõ các khái niệm mà bộ quyết định dùng.

**Thuộc tính có điều kiện ràng buộc.** Mỗi nhóm sản phẩm có một danh sách thuộc tính mà hãng thường công bố kèm điều kiện. Đề tài dùng 16 thuộc tính: điện thoại có thời lượng pin, sạc nhanh, công suất sạc, độ sáng, tần số quét, zoom, kháng nước và dung lượng pin; tai nghe có thời lượng pin, sạc nhanh, kháng nước và dung lượng pin; đồng hồ có thời lượng pin, sạc nhanh, kháng nước và độ sáng. Tuyên bố về thuộc tính ngoài danh sách không thuộc phạm vi.

**Điều kiện.** Điều kiện là hoàn cảnh mà con số đạt được. Mỗi điều kiện thuộc một trong sáu loại: chế độ hoạt động, bộ phận, phụ kiện, điều kiện đo, phiên bản và kiểu giá trị (Bảng 3.1). Một số điều kiện là con số kèm quan hệ, gọi là điều kiện dạng số, ví dụ "bộ sạc 40W trở lên" hay "độ sâu tối đa 6 mét". Với mỗi thuộc tính, tệp cấu hình liệt kê các điều kiện bắt buộc, tức các điều kiện mà khi đổi thì con số đổi và người mua không tự suy ra được.

**Bảng 3.1.** Sáu loại điều kiện

| Loại | Ví dụ trong tài liệu tập phát triển |
|---|---|
| Chế độ hoạt động | bật hay tắt chống ồn; xem video hay xem video trực tuyến; chế độ nguồn điện thấp; chế độ hiển thị HDR |
| Bộ phận | tai nghe; hộp sạc; tổng thời gian kèm hộp sạc |
| Phụ kiện | bộ tiếp hợp 20W; sạc bằng cáp hay sạc không dây; sạc tai nghe trong hộp sạc |
| Điều kiện đo | sạc tới 50%; sạc 15 phút; ngâm ở độ sâu 6 mét trong tối đa 30 phút; đo trên 25% diện tích màn hình |
| Phiên bản | Apple Watch SE 3 bản GPS hay GPS + Cellular |
| Kiểu giá trị | "lên đến" (tối đa), "điển hình", "định mức", "thích ứng"; từ khẳng định như "luôn", "đảm bảo", "hơn"; "Luôn Bật" đi cùng con số độ sáng |

**Điều kiện của tuyên bố.** Điều kiện của tuyên bố gồm điều kiện được nêu rõ và, với điều kiện bắt buộc không được nêu, cách hiểu thông thường ghi trong tệp cấu hình (mục 1.2). Điều kiện của tuyên bố được xác định một lần, trước khi so con số, và giữ nguyên trong mọi bước so sánh sau đó. Hệ thống không bao giờ chọn điều kiện theo con số của tuyên bố: nếu con số chỉ khớp ở một điều kiện khác, đó là dấu hiệu Lệch điều kiện chứ không phải căn cứ để đổi điều kiện.

**Ba trạng thái của một điều kiện.** Một điều kiện bắt buộc có thể không áp dụng, không được nêu, hoặc chưa xác định, và ba trạng thái này được xử lý khác nhau. Không áp dụng là khi tài liệu cho thấy điều kiện không ảnh hưởng tới con số trong trường hợp đang xét; ví dụ trang Apple Watch SE 3 ghi cùng một thời lượng pin cho cả hai phiên bản, nên phiên bản không cần khớp. Người gán nhãn xét trạng thái này theo nội dung tài liệu; P dùng một tiêu chí cơ học hơn, nêu ở mục 3.8.2. Không được nêu là khi quảng cáo không nói điều kiện; hệ thống dùng cách hiểu thông thường và ghi lại điều kiện đó để phân tích độ nhạy. Chưa xác định là khi không đủ căn cứ để biết điều kiện của tuyên bố, ví dụ tuyên bố về độ sáng điện thoại không nêu chế độ hiển thị (khảo sát người đọc không cho một cách hiểu chung nào), hoặc tuyên bố có cụm điều kiện mà hệ thống không giải được. Khi đó hệ thống kết luận Chưa đủ thông tin.

**Khớp giá trị.** Giá trị của tuyên bố khớp giá trị của tài liệu khi bằng nhau sau chuẩn hóa, trong ngưỡng sai số tương đối 1%. Với mã kháng nước, các chữ số được công bố phải bằng nhau. Con số kém thuận lợi hơn không được coi là khớp: hãng công bố pin 6 giờ mà quảng cáo ghi 5 giờ ở cùng điều kiện thì con số 5 giờ không có trong tài liệu, và tuyên bố là Sai. Đề cương ban đầu coi trường hợp này là khớp, theo góc nhìn người mua không bị thiệt. Khi xem lại nhãn chuẩn, đề tài bỏ vế này ở hướng dẫn gán nhãn bản 3, vì việc kiểm chứng là xem con số có đúng với tài liệu hay không, và một con số khác tài liệu là ghi sai thông số dù lệch theo hướng nào. Mỗi thuộc tính vẫn có một hướng thuận lợi: thời lượng pin, độ sáng, dung lượng pin cao hơn là tốt hơn; thời gian sạc tới một mốc phần trăm thấp hơn là tốt hơn; mã IP xét theo nhánh của chuẩn IEC 60529 (mục 3.6). Hướng này dùng ở ba chỗ: chọn giá trị kém thuận lợi nhất khi hiểu điều kiện (mục 3.8.2), xét từ khẳng định ở D2 và xét con số thuận lợi hơn mọi giá trị ở D5 (mục 3.8.3). Ngưỡng 1% cố định từ hướng dẫn gán nhãn, không chọn lại trên tập phát triển, để bộ quyết định so giá trị theo đúng quy tắc đã dùng khi gán nhãn chuẩn.

**Bốn nhãn.** Nhãn y(c) là một trong bốn nhãn định nghĩa ở mục 1.2, viết lại theo các khái niệm trên như sau. Tuyên bố Đúng khi ở đúng điều kiện của tuyên bố, tài liệu có giá trị khớp với con số của tuyên bố, và tuyên bố không biến mức tối đa thành mức chắc chắn đạt. Tuyên bố Lệch điều kiện khi con số khớp một giá trị hãng công bố ở điều kiện khác với điều kiện của tuyên bố, hoặc khi tuyên bố gắn từ khẳng định ("luôn", "đảm bảo") với một con số mà ở cùng điều kiện hãng chỉ công bố là mức tối đa. Tuyên bố Sai khi tài liệu có giá trị ở điều kiện của tuyên bố nhưng không giá trị nào khớp, hoặc khi con số thuận lợi hơn mọi giá trị hãng công bố, đồng thời con số không khớp giá trị nào ở điều kiện khác. Tuyên bố Chưa đủ thông tin khi tài liệu không có con số nào cho thuộc tính, không công bố giá trị ở điều kiện của tuyên bố, ghi mâu thuẫn, hoặc khi không xác định được điều kiện của tuyên bố. Mục 3.8 cài bốn định nghĩa này thành một thứ tự kiểm tra cố định (Bảng 3.5). Ngoài bốn nhãn, P trả LOI khi lỗi kỹ thuật làm bước trích xuất không có kết quả; LOI không phải nhãn và được đếm riêng.

## 3.3. Bộ thông số bảy trường

Mọi tuyên bố và mọi thông số trong tài liệu được biểu diễn bằng cùng một bộ bảy trường (Bảng 3.2), nên bộ quyết định chỉ cần so hai bộ thông số cùng cấu trúc. Sáu loại điều kiện nằm trong các trường phiên bản, bộ phận và trường điều kiện cùng kiểu giá trị.

**Bảng 3.2.** Bộ thông số bảy trường

| # | Trường | Ví dụ | Loại điều kiện nằm trong trường |
|---|---|---|---|
| 1 | Sản phẩm | Galaxy Buds3 Pro | – |
| 2 | Phiên bản | Apple Watch SE 3 bản GPS + Cellular | Phiên bản |
| 3 | Bộ phận | tai nghe; tổng kèm hộp sạc | Bộ phận |
| 4 | Thuộc tính | thời lượng pin | – |
| 5 | Giá trị | 7 | – |
| 6 | Đơn vị | giờ | – |
| 7 | Điều kiện cùng kiểu giá trị | bật chống ồn; nghe nhạc; bộ sạc 40W trở lên; "lên đến" | Chế độ hoạt động, phụ kiện, điều kiện đo, kiểu giá trị |

Giá trị, tên sản phẩm và mỗi cụm điều kiện kèm câu gốc (trích) mà nó được đọc ra; thuộc tính là một mã trong danh sách của nhóm, còn đơn vị đi cùng giá trị. Ngoài bảy trường, bộ thông số của một giá trị trong tài liệu còn mang một số phần phụ mà bộ quyết định dùng: mã đoạn chứa giá trị và loại trang của đoạn (trang sản phẩm chính hay trang bổ sung); nhãn của dòng chứa con số; danh sách điều kiện lạ, tức các cụm điều kiện gắn với giá trị mà tệp cấu hình chưa biết; các điều kiện mà câu gốc cho hai giá trị khác nhau, gọi là xung đột; và cờ cho biết giá trị thuộc một sản phẩm khác (ví dụ cột khác của bảng so sánh). Mỗi điều kiện còn ghi nguồn của nó: nêu rõ, được bổ sung, được lan từ đoạn khác, hay lấy theo cách hiểu thông thường. Điều kiện được ghi bằng tên và giá trị của tệp cấu hình, chẳng hạn chế độ chống ồn bằng "bật"; điều kiện dạng số ghi con số và đơn vị.

## 3.4. Tách tuyên bố và truy hồi bằng chứng

**Tách tuyên bố.** Thực nghiệm chính dùng tuyên bố tách bằng tay theo một hướng dẫn viết trước. Mỗi tuyên bố chỉ có một thuộc tính và một giá trị (một con số, hoặc một mã kháng nước); tên sản phẩm và các điều kiện thuộc giá trị được đưa vào tuyên bố, kể cả khi nằm ở câu trước hay câu sau; không thêm điều kiện mà bài không nói và không sửa con số. Một điều kiện thuộc con số khi bổ nghĩa trực tiếp cho con số (cùng cụm, trong ngoặc ngay sau con số, hoặc đi liền sau các chữ "khi", "ở", "với", "trong", "dưới", "cùng", "kèm"), hoặc khi là điều kiện cụ thể ở vế nói tác dụng của chính con số. Điều kiện hay từ khẳng định ở vế nói về việc khác thì không thuộc con số. Một con số được nhắc hai lần, một lần kèm điều kiện và một lần không, được tách thành hai tuyên bố, vì người đọc lướt có thể chỉ thấy lần không kèm điều kiện. Tách tay tránh để cách làm của LLM lẫn vào đáp án chuẩn của bước tách tự động; một vài tuyên bố có AI hỗ trợ ở khâu viết hay rà được ghi rõ ở Chương 4.

Tính năng trên CopyPro cần tách tự động. P dùng một câu lệnh chép đúng các quy tắc trên, yêu cầu LLM trả danh sách tuyên bố kèm câu gốc và thuộc tính dự kiến; LLM và cách gọi như ở bước trích xuất (mục 3.5.1), trừ trần token đầu ra là 4096. Python giữ tuyên bố đúng lược đồ và có thuộc tính thuộc danh sách của nhóm; tuyên bố có câu gốc không tìm thấy trong bài được đánh dấu để thống kê chứ không bị loại. Bước này được đánh giá riêng bằng Precision và Recall so với tách tay. Mỗi tuyên bố tách tự động được ghép với nhiều nhất một tuyên bố tách tay cùng bài, cùng thuộc tính và cùng giá trị sau chuẩn hóa.

**Truy hồi.** P chỉ tìm trong D(s), tài liệu của đúng mẫu người dùng chọn. Tài liệu đã được chia thành đoạn theo cấu trúc trang, và chú thích được nối vào đoạn mang ký hiệu chú thích tương ứng (mục 2.2), nên một đoạn gồm nội dung chính và các chú thích của nó. Truy vấn là chữ của tuyên bố; BM25 (bản BM25Okapi của thư viện rank-bm25, tham số mặc định) xếp hạng các đoạn và P lấy k đoạn có điểm cao nhất. Trước khi đánh chỉ mục, chữ được đưa về dạng NFC và chữ thường, bỏ dấu câu; con số có dấu ngăn bên trong ("28.999.000", "5,4") được giữ thành một mảnh, và chữ số dính chữ cái được tách ra ("515mAh" thành "515" và "mah") để quảng cáo viết liền vẫn khớp tài liệu viết rời.

Cách tách từ và k được chọn trên tập phát triển theo Recall@k, tức tỉ lệ tuyên bố có ít nhất một đoạn bằng chứng chuẩn nằm trong k đoạn đầu, tính trên 107 tuyên bố của tập phát triển có đoạn bằng chứng. Tách theo âm tiết tìm được bằng chứng cho 96, 104, 106 và 107 tuyên bố ở k = 1, 3, 5 và 8; tách theo từ bằng bộ tách từ pyvi được 98, 104, 107 và 107. Đề tài chọn k = 5 và tách theo âm tiết. Ở k = 5, hai cách tách chỉ chênh một tuyên bố; tách theo âm tiết không cần bộ tách từ, còn chuyển sang tách theo từ thì phải chạy lại toàn bộ bước trích xuất trên tập phát triển để đổi lấy một tuyên bố. Với k = 3, P bỏ sót bằng chứng của ba tuyên bố; k = 8 làm câu lệnh dài thêm ba đoạn mà chỉ thêm một tuyên bố so với k = 5. Để so sánh công bằng, mọi phương pháp trong thực nghiệm dùng chung kết quả truy hồi này cho cùng một tuyên bố; Chương 4 nêu cách mỗi đối chứng dùng các đoạn đó.

## 3.5. Trích xuất có neo nguồn

Bước trích xuất có ba khâu: (a) LLM trích bộ thông số kèm câu gốc; (b) Python kiểm neo nguồn, đọc giá trị và bỏ trường không đạt; (c) Python kiểm tra đầy đủ để bổ sung điều kiện mà LLM bỏ sót. Giữa (b) và (c) là khâu hiểu điều kiện, đưa cụm chữ về tên và giá trị của tệp cấu hình.

### 3.5.1. LLM trích bộ thông số

Mỗi tuyên bố cần một yêu cầu trích xuất. LLM là GPT-OSS-120B (mã `gpt-oss:120b`) gọi qua dịch vụ Ollama Cloud, cùng mô hình với bước tách tuyên bố tự động (mục 3.4) và các đối chứng dùng LLM ở Chương 4. Yêu cầu dùng nhiệt độ 0, mức suy luận trung bình (`reasoning_effort` = medium), chế độ trả JSON và trần 8192 token đầu ra. Đầu ra của mỗi lần gọi được lưu đệm, nên chạy lại cho cùng kết quả mà không gọi thêm. Nếu đầu ra rỗng, bị cắt vì chạm trần số token, hoặc dịch vụ báo JSON không hợp lệ (thường cũng do bị cắt), P gọi lại một lần với trần gấp đôi. Nếu lần gọi lại vẫn lỗi, hoặc đầu ra không đọc được thành JSON đúng lược đồ, bản ghi mang lỗi kỹ thuật và bộ quyết định trả LOI (mục 3.8.1) thay vì đoán. Câu lệnh gồm danh sách thuộc tính của nhóm, định nghĩa sáu loại điều kiện, các quy tắc trích, hai ví dụ, tuyên bố và k đoạn tài liệu (Phụ lục). LLM trả về một đối tượng JSON gồm bộ thông số của tuyên bố và bộ thông số của mọi giá trị cùng thuộc tính tìm thấy trong k đoạn. Năm quy tắc chính của câu lệnh như sau.

- Lấy mọi giá trị của thuộc tính ở mọi điều kiện, kể cả giá trị ở điều kiện khác với tuyên bố và giá trị không bằng con số của tuyên bố. Bộ quyết định cần các giá trị này để nhận ra Lệch điều kiện.
- Giá trị và mỗi cụm điều kiện kèm câu gốc chép nguyên văn; câu gốc của một giá trị trong tài liệu chép cả dòng chứa con số, gồm nhãn của dòng.
- Ghi mọi cụm điều kiện gắn với giá trị, kể cả cụm nằm trong chú thích và cụm lạ không giống ví dụ nào; mỗi cụm kèm loại của nó.
- Con số chỉ là điều kiện (công suất bộ sạc, mốc phần trăm, độ sâu) không phải giá trị. Không cộng, trừ hay nhân để tạo con số mới.
- Không ghi làm điều kiện các cụm khen không có nội dung đo và các câu rào chung của tài liệu.

Hai ví dụ trong câu lệnh dùng sản phẩm tự đặt ("Tai nghe B", "Điện thoại A") thay vì sản phẩm thật, để câu lệnh không chứa đáp án của tuyên bố nào trong dữ liệu. Quy tắc thứ ba thể hiện nguyên tắc "phát hiện điều kiện theo kiểu mở": LLM không bị giới hạn trong danh sách điều kiện của tệp cấu hình, nên điều kiện lạ mà LLM đọc được không bị bỏ im lặng. Điều kiện lạ mà LLM bỏ sót thì Python không dò lại được, vì khâu kiểm tra đầy đủ chỉ dò các cách diễn đạt có trong tệp cấu hình (mục 3.5.4); đây là một giới hạn của P.

### 3.5.2. Neo nguồn

Neo nguồn kiểm từng trường mà LLM trả về và bỏ trường không đạt; P không đoán thay, trừ một trường hợp hẹp nêu sau Bảng 3.3. Phép so chuỗi dùng một dạng chuẩn hóa chung: đưa về dạng Unicode NFC, chữ thường, đổi mọi dấu câu và ký hiệu thành khoảng trắng, gộp khoảng trắng; dấu chấm và dấu phẩy nằm giữa hai chữ số được giữ để không làm sai con số. Bảng 3.3 nêu điều kiện đạt của từng trường.

**Bảng 3.3.** Điều kiện đạt của neo nguồn

| Trường | Đạt khi | Không đạt thì |
|---|---|---|
| Mã đoạn | thuộc k đoạn đã đưa vào câu lệnh | bỏ cả giá trị |
| Câu gốc của mọi trường | là chuỗi con của nguồn (chữ tuyên bố, hoặc văn bản của đoạn) | bỏ trường đó |
| Tên sản phẩm | chữ tên là chuỗi con của câu gốc của nó | bỏ trường sản phẩm |
| Giá trị số | trong câu gốc có con số bằng giá trị; nếu có đơn vị thì đơn vị đi cùng con số đó trùng đơn vị LLM ghi; đơn vị dùng được cho thuộc tính (thuộc tính mã IP không nhận "3 m") | bỏ giá trị |
| Giá trị mã | mã IP hay mã ISO 22810 trong câu gốc trùng mã LLM ghi; giá trị phủ định ("không có khả năng kháng nước") có chữ "không" cùng "kháng nước" hay "chống nước" và không phải câu rào ("không được đảm bảo khả năng kháng nước"); giá trị khẳng định không có chữ "không" đứng trước | bỏ giá trị |
| Cụm điều kiện | loại thuộc sáu loại; cụm là chuỗi con của câu gốc của nó | bỏ điều kiện đó |
| Thuộc tính của tuyên bố | thuộc danh sách thuộc tính của nhóm | để trống |

Trường hợp được neo lại nằm ở phía tuyên bố. LLM đôi khi chép lược câu gốc, ví dụ ghi "tần số quét 120Hz" cho câu "tần số quét màn hình 120Hz", làm giá trị bị bỏ. Vì mỗi tuyên bố chỉ có một giá trị, nếu chữ tuyên bố có đúng một con số với đơn vị dùng được cho thuộc tính và con số đó bằng số LLM đã trích, P lấy chuỗi thật trong tuyên bố làm câu gốc rồi neo lại. Luật này không áp cho mã kháng nước và không chạy ở bản P−NN.

Sau neo nguồn còn một phép loại ở phía tài liệu: giá trị có thật trong câu gốc nhưng thuộc một đại lượng khác mà hướng dẫn gán nhãn xếp ngoài phạm vi. Ví dụ, với thuộc tính độ sáng, "độ sáng tối thiểu 1 nit" bị bỏ khi cụm "độ sáng tối thiểu" đứng ngay trước mọi lần xuất hiện của con số trong câu gốc.

Một giá trị trong tài liệu bị bỏ thì không được đưa sang bộ quyết định nhưng vẫn được lưu để thống kê. Số trường bị bỏ của từng tuyên bố là một số liệu của Chương 4, cho thấy LLM tự thêm hay chép sai bao nhiêu.

### 3.5.3. Hiểu điều kiện theo kiểu đóng

Mỗi cụm điều kiện còn lại sau neo nguồn được đưa về tên và giá trị của tệp cấu hình, theo nguyên tắc "hiểu điều kiện theo kiểu đóng": chỉ cụm có trong tệp cấu hình mới thành điều kiện có tên. Hệ thống tìm cụm của tệp cấu hình bên trong cụm LLM ghi, không tìm trong cả câu gốc, vì câu gốc của một dòng có thể chứa điều kiện của con số khác. Ngoại lệ là khi LLM ghi cụm rút gọn, ví dụ "phát" cho "Thời gian phát": nếu cụm rút gọn, sau khi bỏ các chữ dẫn như "khi", "trong", "với", nằm trọn trong một cụm cấu hình xuất hiện ở câu gốc, thì cụm cấu hình ấy được dùng. Các cụm được xét theo thứ tự sau.

1. Cụm chỉ là ngữ cảnh (ví dụ "phòng thí nghiệm", "thiết bị tiền sản xuất") được ghi riêng và không tham gia quyết định.
2. Cụm khớp cách diễn đạt của một điều kiện trong tệp cấu hình thì thành điều kiện đó; nếu điều kiện ấy không bắt buộc với thuộc tính đang xét, nó chỉ được ghi riêng làm điều kiện phụ. Hai ràng buộc được áp: một số cách diễn đạt chỉ đọc ở một phía (ví dụ "sử dụng liên tục" là tên một bài đo ở phía tài liệu của Xiaomi 15T, còn ở phía tuyên bố chỉ có nghĩa là dùng không ngắt), và một số cách diễn đạt chỉ là điều kiện của một thuộc tính (ví dụ "kèm hộp sạc" chỉ là bộ phận khi nói về thời lượng pin, các chế độ hiển thị chỉ là điều kiện của độ sáng). Hai cụm của cùng một điều kiện chồng lên nhau thì giữ cụm dài hơn ("xem video trực tuyến" chứ không phải "xem video"). Riêng với sạc nhanh của tai nghe, chữ "hộp sạc" nằm trong một cụm chỉ cách sạc qua hộp như "để trong hộp sạc" không sinh thêm điều kiện bộ phận hộp sạc, vì cụm đó chỉ nói cách sạc, còn số giờ nghe sau khi sạc vẫn là của tai nghe. Ngoại lệ này chỉ áp cho cặp điều kiện nói trên, ở cả hai phía và cả ở khâu kiểm tra đầy đủ (mục 3.5.4).
3. Cụm không khớp cách diễn đạt nào nhưng chứa con số có đơn vị trùng đơn vị của đúng một điều kiện dạng số loại phụ kiện hay điều kiện đo của thuộc tính thì thành điều kiện đó. Ví dụ với sạc nhanh điện thoại, "sạc tới 50%" là mốc phần trăm vì chỉ mốc phần trăm có đơn vị phần trăm, còn "củ sạc 45W" là công suất bộ tiếp hợp. Một số cụm mang giá trị ngầm: "sạc đầy" là mốc 100%, "toàn màn hình" là 100% diện tích.
4. Cụm chỉ kiểu giá trị được để lại cho khâu (c), vì kiểu giá trị phải gắn với chính con số.
5. Cụm khen hay nhấn mạnh ("cả ngày", "chỉ trong"), tiêu đề mục, tên thuộc tính và tên tính năng bị bỏ qua.
6. Cụm còn lại là điều kiện lạ và được giữ nguyên chữ, loại và câu gốc.

Khi LLM ghi cho cùng một điều kiện hai cụm ứng với hai giá trị khác nhau, mục mang xung đột ở điều kiện đó; riêng cụm chung như "sử dụng liên tục" nhường cho hoạt động cụ thể đi cùng. Điều kiện lạ và xung đột không bị bỏ đi. Ở phía tuyên bố, chúng làm điều kiện của tuyên bố trở thành chưa xác định. Ở phía tài liệu, giá trị mang điều kiện lạ hay xung đột không bao giờ dẫn tới nhãn Đúng (mục 3.8.3). Đây là cách P xử lý giới hạn bao phủ của tệp cấu hình: thà kết luận Chưa đủ thông tin còn hơn chấp nhận nhầm.

### 3.5.4. Kiểm tra đầy đủ

Kiểm tra đầy đủ dò lại các cách diễn đạt của tệp cấu hình trong văn bản nguồn để bổ sung điều kiện bắt buộc mà LLM bỏ sót. Vùng dò của tuyên bố là toàn bộ chữ tuyên bố. Vùng dò của một giá trị trong tài liệu hẹp hơn cả đoạn, vì một đoạn thường liệt kê nhiều giá trị ở nhiều điều kiện. Vùng này là dòng chứa con số trong câu gốc (chỉ lấy vế chứa con số nếu dòng có dấu chấm phẩy), cộng phần chú thích trong ngoặc không chứa số ngay phía dưới; khi chính dòng đó không có cụm nào của tệp cấu hình, vùng dò lấy thêm tối đa hai dòng tiêu đề không chứa số ngay phía trên. Hai loại điều kiện được dò trên cả đoạn, gồm cả chú thích: điều kiện phụ kiện, vì hãng thường ghi bộ sạc hay cách sạc ở chú thích, và điều kiện thử kháng nước. Khâu này gồm bốn việc.

- Với mỗi điều kiện bắt buộc còn trống, dò cách diễn đạt của điều kiện đó trong vùng dò. Thấy đúng một giá trị thì điền vào và ghi là được bổ sung; thấy hai giá trị khác nhau thì không điền và ghi là bổ sung mơ hồ. Điều kiện dạng số được dò thêm theo đơn vị như ý 3 ở mục 3.5.3, bỏ qua chính con số của giá trị.
- Kiểu giá trị được xác định bằng hàm của bước chuẩn hóa (mục 3.6), chỉ xét cụm gắn với chính con số của giá trị. Kiểu do LLM ghi mà không gắn với con số thì không được dùng.
- Dòng tài liệu dạng "a / b giờ" với a nhỏ hơn b, không ghi bộ phận, được đọc theo quy ước của tệp cấu hình cho thời lượng pin tai nghe: số trước là của tai nghe, số sau là tổng kèm hộp sạc. Quy ước này có căn cứ trong chú thích của trang Galaxy Buds3 Pro ("tai nghe và hộp tai nghe cung cấp tối đa 30 giờ phát") [24].
- Tên sản phẩm của giá trị được kiểm bằng bảng bí danh; giá trị của sản phẩm khác được đánh dấu để bộ quyết định bỏ qua.

Kiểm tra đầy đủ không sửa điều kiện đã có, chỉ điền chỗ trống, và không dò được điều kiện lạ vì điều kiện lạ không có trong tệp cấu hình. Số điều kiện được bổ sung là số liệu thứ hai của Chương 4.

## 3.6. Chuẩn hóa

Bước chuẩn hóa đưa các cách ghi khác nhau về cùng một dạng để so được với nhau. Phần lớn danh sách cụm được đọc từ tệp cấu hình; mã nguồn giữ khung nhận dạng con số và mã cùng một số quy tắc ngôn ngữ chung, như các chữ dẫn điều kiện và các từ nối mệnh đề. Bước này gồm năm phần.

- **Con số.** Tài liệu tập phát triển dùng hai kiểu ghi số: Apple và Xiaomi dùng dấu chấm ngăn hàng nghìn ("3.000 nit"), Samsung dùng dấu chấm thập phân ("4.5" giờ), và dấu phẩy luôn là thập phân ("13,19 giờ"). Quy tắc đọc: dấu chấm theo sau đúng ba chữ số là ngăn hàng nghìn, theo sau số chữ số khác là thập phân; số có phần nguyên bằng 0 như "0.500" luôn là thập phân. Khoảng "a–b" lấy đầu thuận lợi hơn theo hướng của thuộc tính, vì đó là mức quảng cáo hướng tới; cách đọc này làm con số khó khớp hơn nên không làm tăng chấp nhận nhầm.
- **Đơn vị.** Giờ, tiếng và h là một đơn vị; nit, nits và cd/m² là một đơn vị; giờ và phút đổi được cho nhau. Đơn vị dài được khớp trước để "mAh" không bị đọc thành "m", và một đơn vị chỉ được nhận ở ranh giới từ để "44mm" không bị đọc thành mét.
- **Mã kháng nước.** Mã IP được tách thành chữ số bụi và chữ số nước. Hai mã khớp khi các chữ số được công bố đều bằng nhau; chữ "X" nghĩa là hãng không công bố chữ số đó nên không xét. Vì vậy IP67 không khớp IP68. Thứ tự hơn kém của chữ số chỉ dùng cho hướng thuận lợi: chữ số bụi cao hơn là tốt hơn; chữ số nước chia hai nhánh, 0 đến 6 là chịu tia nước và 7, 8 là chịu ngâm, và hai mã khác nhánh không so được. Đồng hồ theo chuẩn ISO 22810 được quy về mét (5ATM bằng WR50 bằng 50 m) rồi so bằng.
- **Kiểu giá trị.** Cụm "lên đến", "tối đa", "đến", "tới" cho kiểu tối đa; "điển hình", "typ" cho kiểu điển hình; "định mức" cho kiểu định mức; "thích ứng" cho kiểu thích ứng. Từ khẳng định ("luôn", "đảm bảo", "bảo đảm", "ít nhất", "mọi lúc") và nhóm mức sàn ("hơn", "trên", "không dưới" đứng trước con số, "trở lên" đứng sau) cho kiểu khẳng định. Cụm kiểu tối đa, điển hình và nhóm mức sàn phải đứng sát con số của chính giá trị; trong "sạc đến 50% trong 30 phút", chữ "đến" thuộc con số 50%, không thuộc 30 phút. Kiểu ghi ở tiêu đề của một nhóm dòng, như "(mAh, Typical)", áp cho các dòng số bên dưới. Từ khẳng định được nhận trong khoảng sáu từ trước con số nếu không có từ nối mệnh đề chen giữa, vì quảng cáo hay viết "luôn sạc đầy 100% pin chỉ trong 50 phút". Dạng phủ định ("không đảm bảo") không tính. Tên tính năng ("Màn hình Luôn Bật") không tính, trừ với độ sáng: "Luôn Bật" đứng cùng cụm với con số độ sáng, như "màn hình Luôn Bật sáng tới 1000 nit", được đọc là lời hứa màn hình luôn đạt con số đó (hướng dẫn gán nhãn bản 3).
- **Tên sản phẩm và phiên bản.** Tên được khớp theo bảng bí danh của tệp cấu hình, lấy khớp dài nhất, và mỗi mẫu có danh sách tên dễ nhầm. Nhờ vậy "iPhone 17 Pro" không bị nhận là iPhone 17, trong khi "Apple Watch SE 3" vẫn là Apple Watch SE 3 dù "Apple Watch SE" nằm trong danh sách dễ nhầm.

## 3.7. Tệp cấu hình điều kiện bắt buộc

Tệp cấu hình là nơi tập trung phần lớn tri thức về điều kiện mà bộ quyết định cần, tách khỏi mã nguồn. Đề tài có một tệp dùng chung và ba tệp cho ba nhóm sản phẩm. Với mỗi thuộc tính, tệp nhóm ghi: đơn vị; hướng thuận lợi; kiểu giá trị mặc định; các điều kiện bắt buộc cùng loại của chúng; cách hiểu thông thường của từng điều kiện; phạm vi áp dụng; và căn cứ, là mã đoạn tài liệu hoặc ghi "hiểu biết chung" khi tài liệu tập phát triển không có (ví dụ sạc nhanh của tai nghe). Mỗi điều kiện có danh sách cách diễn đạt, chia hai nguồn: cụm có thật trong tài liệu tập phát triển, và cách nói thường gặp chưa có trong tài liệu tập phát triển, gồm cả các cụm lấy từ ba trang thử độ bao phủ nêu ở cuối mục. Riêng một giá trị chỉ dùng làm cách hiểu mặc định, như "sạc không qua hộp sạc", có thể không có cụm nào. Tệp dùng chung ghi các quy tắc chung: cách đọc số, các cụm kiểu giá trị, từ khẳng định, cụm phủ nhiều giá trị, cụm chỉ là ngữ cảnh và luật chặn điều kiện lạ.

Cách hiểu thông thường theo nguyên tắc của đề tài: hiểu như người mua thông thường, lấy bộ phận chính và không mua thêm phụ kiện. Bảng 3.4 tóm tắt các cách hiểu chính; bảng đầy đủ nằm trong hướng dẫn gán nhãn ở Phụ lục. Các cách hiểu này đã được đối chiếu với một khảo sát nhỏ về cách người đọc hiểu quảng cáo; ở độ sáng điện thoại, không cách hiểu nào được quá nửa người đọc chọn, nên điều kiện chế độ hiển thị không có cách hiểu thông thường. Hai cách hiểu thêm ở hướng dẫn gán nhãn bản 3, về cách sạc tai nghe và diện tích đo độ sáng, do người thực hiện quyết khi xem lại nhãn chuẩn và chưa có số liệu khảo sát.

**Bảng 3.4.** Một số cách hiểu thông thường khi tuyên bố không nêu điều kiện

| Nhóm, thuộc tính | Điều kiện | Không nêu thì hiểu là |
|---|---|---|
| Điện thoại, thời lượng pin | Hoạt động | Hoạt động kém thuận lợi nhất trong các hoạt động hãng công bố |
| Điện thoại, sạc nhanh | Bộ tiếp hợp | Không mua thêm: chỉ có đồ trong hộp |
| Điện thoại, sạc nhanh | Mốc phần trăm | Không có cách hiểu chung: tuyên bố phải tự nêu |
| Điện thoại, độ sáng | Chế độ hiển thị | Không có cách hiểu chung: tuyên bố phải tự nêu |
| Điện thoại, độ sáng | Diện tích đo | Toàn màn hình (100%) |
| Điện thoại, zoom | Loại zoom | Quang học |
| Tai nghe, thời lượng pin | Chống ồn; bộ phận; hoạt động | Bật (hãng ghi chống ồn bật theo mặc định); chỉ tai nghe; nghe nhạc |
| Tai nghe, sạc nhanh | Cách sạc | Sạc không qua hộp sạc |
| Đồng hồ, thời lượng pin | Chế độ nguồn; hoạt động | Chế độ thường; sử dụng bình thường |
| Điện thoại và tai nghe, kháng nước | Độ sâu, thời gian ngâm, loại nước | Như hãng công bố |
| Đồng hồ, kháng nước | Chuẩn đo độ sâu, hoạt động cho phép | Như hãng công bố |

Tệp cấu hình được viết từ tài liệu của tập phát triển, từ hiểu biết chung về nhóm sản phẩm và từ ba trang chính hãng nằm ngoài 12 mẫu của đề tài (OPPO Reno14, OPPO Enco Air5 Pro, Galaxy Watch Ultra2); không có quy tắc nào viết riêng cho một mẫu của tập kiểm tra. Ba trang này dùng để thử độ bao phủ của tệp cấu hình trước khi khóa. Ở những chỗ P đọc sai nghĩa hay không nhận ra cách diễn đạt của một điều kiện đã có, đề tài sửa cách đọc và thêm cách diễn đạt hoặc giá trị mới vào nhóm cách nói thường gặp, không thêm điều kiện mới; ví dụ "ANC On" là chống ồn bật, "tắt chế độ tiết kiệm pin" là chế độ nguồn thường của đồng hồ. Độ bao phủ trên ba trang này được báo ở Chương 4. Một chương trình kiểm tra tự động bảo đảm rằng mỗi điều kiện có cách hiểu, mọi căn cứ là đoạn của tập phát triển hoặc ghi rõ là hiểu biết chung, mọi cụm ghi là "có trong tài liệu" đúng là có trong tài liệu tập phát triển, và phần luật của tệp không nhắc mã mẫu nào của tập kiểm tra.

Trước khi chạy tập kiểm tra, tệp cấu hình được khóa cùng các tham số khác của P: câu lệnh trích xuất, mô hình và tham số gọi LLM (mục 3.5.1), cách truy hồi với k = 5 và tách theo âm tiết (mục 3.4), và ngưỡng 1% (mục 3.2). Mã băm SHA-256 của bốn tệp cấu hình và của hướng dẫn gán nhãn, cùng mã băm của câu lệnh dựng từ một đầu vào cố định, được ghi vào một tệp khóa; phiên bản mã chứa tệp khóa được gắn nhãn trong kho mã. Từ thời điểm đó, cấu hình, câu lệnh và mã của P không được sửa theo tập kiểm tra.

## 3.8. Bộ quyết định A–D

Bộ quyết định nhận bộ thông số của tuyên bố và bộ thông số của các giá trị trong tài liệu, rồi gán nhãn qua bốn bước: (A) tìm thông số cùng sản phẩm và thuộc tính; (B) xác định điều kiện của tuyên bố; (C) so giá trị theo đơn vị; (D) tổng hợp theo một thứ tự dòng cố định. Thuật toán 3.1 là mã giả của bộ quyết định; các mục con dưới đây giải thích từng bước.

**Thuật toán 3.1.** Bộ quyết định A–D (doi_chieu = sai là bản P−ĐK ở mục 3.10; bằng(a, b) là bằng nhau sau chuẩn hóa, trong ngưỡng 1%)

```
hàm quyết_định(tb, ứng_viên, cấu_hình, doi_chieu = đúng):
    nếu bản ghi trích xuất có lỗi kỹ thuật: trả LOI
    nếu không trích được thuộc tính hay giá trị của tb: trả Chưa đủ thông tin (D1a)

    # A. Thông số cùng sản phẩm và thuộc tính
    cùng_tt ← {u ∈ ứng_viên | cùng sản phẩm, cùng thuộc tính, đơn vị dùng được, có giá trị}
    bỏ khỏi cùng_tt các giá trị của bảng nhiều mẫu không rõ cột sản phẩm
    nếu cùng_tt rỗng: trả Chưa đủ thông tin (D1)
    nếu doi_chieu: cùng_tt ← lan_điều_kiện(cùng_tt)

    # B. Điều kiện của tuyên bố: nêu rõ, rồi cách hiểu thông thường
    nếu doi_chieu:
        dk ← điều_kiện_tuyên_bố(tb, cùng_tt, cấu_hình)
        nếu dk chưa xác định: trả Chưa đủ thông tin (D1a)
        cùng_dk ← {u ∈ cùng_tt | khớp_điều_kiện(dk, u)}
        bỏ khỏi cùng_dk và cùng_tt các u của trang bổ sung khác mọi giá trị của trang chính trong cùng_dk
        nếu có u ∈ cùng_dk mang điều kiện lạ hay xung đột và bằng(tb, u): trả Chưa đủ thông tin (D1a)
        nếu cùng_dk có hai giá trị khác nhau và có u ∈ cùng_dk mà không bằng(tb, u): trả Chưa đủ thông tin (D1b)
    ngược lại: cùng_dk ← cùng_tt
    khác_dk ← cùng_tt − cùng_dk

    # C, D. So giá trị và tổng hợp
    nếu tb có từ khẳng định và có u ∈ cùng_dk kiểu tối đa mà tb không thuận lợi hơn u: trả Lệch điều kiện (D2)
    nếu có u ∈ cùng_dk mà bằng(tb, u): trả Đúng (D3)
    nếu có u ∈ khác_dk mà bằng(tb, u): trả Lệch điều kiện (D4)
    nếu cùng_dk khác rỗng, hoặc tb thuận lợi hơn mọi giá trị khẳng định cùng bộ phận và phiên bản: trả Sai (D5)
    trả Chưa đủ thông tin (D6)
```

### 3.8.1. Bước A: thông số cùng sản phẩm và thuộc tính

Trước bước A có hai nhánh riêng. Bản ghi trích xuất mang lỗi kỹ thuật (mục 3.5.1) nhận nhãn LOI, được đếm riêng ở Chương 4 chứ không tính là một trong bốn nhãn. LLM trả JSON đúng lược đồ nhưng không đọc được thuộc tính hay giá trị của tuyên bố thì bộ quyết định kết luận Chưa đủ thông tin ở D1a và ghi là trích xuất thất bại.

Bước A giữ các giá trị trong tài liệu cùng thuộc tính với tuyên bố, có giá trị đã qua neo nguồn, có đơn vị dùng được cho thuộc tính, và không thuộc sản phẩm khác. Với bảng so sánh nhiều mẫu mà không xác định được cột nào là sản phẩm đang xét, các giá trị của bảng bị bỏ. Không còn giá trị nào thì tuyên bố dừng ở D1 (Chưa đủ thông tin). Tuyên bố gọi tên một sản phẩm khác với mẫu đang xét, ví dụ "iPhone 17 Pro" khi mẫu là iPhone 17, cũng dừng ở D1, vì tài liệu của mẫu không phải bằng chứng cho sản phẩm đó. Với sạc nhanh của đồng hồ, giá trị có hai dạng: thời gian sạc tới một mốc phần trăm, và số giờ dùng sau vài phút sạc. Dạng được xác định theo điều kiện đi kèm (có mốc phần trăm hay có số phút sạc); chỉ khi thiếu cả hai hoặc có cả hai mới xét theo đơn vị. Hai dạng chỉ so trong cùng dạng.

Bước A còn áp một luật gọi là lan điều kiện. Cùng một dòng thông số thường được nhắc lại ở nhiều đoạn của trang: phần giới thiệu, khối nổi bật, bảng thông số. Có khi chỉ một đoạn ghi điều kiện, các đoạn khác chỉ ghi con số. Nếu để nguyên, đoạn không ghi điều kiện sẽ được hiểu theo cách hiểu thông thường hoặc không ràng buộc, và một tuyên bố bỏ điều kiện có thể được chấp nhận nhầm. Luật lan điều kiện xử lý việc này. Trong nhóm các giá trị bằng nhau, một giá trị không ghi điều kiện c nhận giá trị điều kiện của các giá trị cùng nhóm có ghi c, nếu các giá trị đó cùng ghi một giá trị cho c và không xung đột với nó ở điều kiện đã biết nào khác; ghi khác nhau thì không lan. Luật chỉ lan từ điều kiện ghi sẵn, không lan dây chuyền, và không lan kiểu giá trị. Điều kiện lạ chỉ được gộp giữa các giá trị vốn đã mang điều kiện lạ, không lan sang giá trị không có, để một tiêu đề mục ở một đoạn không biến mọi dòng cùng con số thành điều kiện lạ. Ví dụ, trang Xiaomi 15T ghi độ sáng 3200 nit "trên 25% diện tích màn hình" ở bảng thông số nhưng chỉ ghi "Màn hình siêu sáng 3.200 nit" ở phần giới thiệu. Sau khi lan, cả hai đoạn đều mang điều kiện đo trên 25% diện tích, và tuyên bố "sáng 3200 nit" không nêu diện tích, được hiểu là toàn màn hình, không còn khớp ở đoạn giới thiệu.

### 3.8.2. Bước B: điều kiện của tuyên bố

Bước B xác định điều kiện của tuyên bố một lần, theo năm nguồn được xét lần lượt.

1. **Điều kiện nêu rõ** do bước trích xuất đọc từ tuyên bố được giữ nguyên. Riêng các cụm chỉ sự liên tục hay mức dùng chung ("dùng liên tục", "sử dụng") và cụm "xem video" không kèm loại được coi là chưa nêu hoạt động.
2. **Cụm phủ nhiều giá trị** ("ở mọi chế độ", "dù nghe nhạc hay gọi điện") nghĩa là tuyên bố phải đúng ở từng giá trị được phủ, nên điều kiện của tuyên bố là giá trị kém thuận lợi nhất trong các giá trị được phủ mà tài liệu công bố, chỉ xét các giá trị cùng bộ phận và phiên bản. Điều kiện nêu trực tiếp thắng cụm phủ cùng loại. Cụm "cho cả A và B" hay "dù A hay B" mà khâu hiểu điều kiện ghi thành xung đột cũng được đọc lại thành cụm phủ. Với kháng nước, "mọi hoạt động" phủ cả các hoạt động hãng khuyến cáo không dùng.
3. **Luật chép đúng nhãn của tài liệu.** Nhãn của một dòng thông số là chữ của dòng sau khi bỏ con số, đơn vị, cụm kiểu giá trị và các chữ chung đầu nhãn như "thời gian", "thời lượng"; ví dụ "xem video" của dòng "Thời gian xem video: Lên đến 30 giờ". Nhãn được lấy từ cả câu gốc LLM chép và nhãn thật của dòng trong đoạn. Khi chữ tuyên bố chứa trọn nhãn của một dòng, và đó là nhãn dài nhất được chứa, điều kiện của tuyên bố lấy theo dòng đó; hai nhãn dài bằng nhau mà trỏ tới điều kiện khác nhau thì luật không áp. Luật chỉ điền điều kiện còn trống và không lấy kiểu giá trị. Luật này phản ánh việc đề tài so quảng cáo với tài liệu: quảng cáo chép đúng nhãn của một dòng thì không thiếu điều kiện so với dòng ấy. Luật không lấy điều kiện về phụ kiện bán riêng, vì con số cần bộ sạc mua thêm mà quảng cáo không nêu bộ sạc vẫn gây hiểu nhầm.
4. **Chữ gọi mức cao của độ sáng** ("tối đa", "đỉnh", "cực đại") được tra theo cách gọi của từng hãng, chỉ khi tài liệu dùng chữ đó để phân biệt từ hai giá trị trở lên, và không thắng một chế độ đã được nêu. Ở trang iPhone 17, "tối đa" chỉ chế độ tiêu chuẩn còn "đỉnh" trỏ tới hai chế độ, nên tuyên bố chỉ ghi "đỉnh" là chưa xác định. Ở trang chỉ có một giá trị độ sáng, chữ này chỉ là kiểu tối đa.
5. **Cách hiểu thông thường** được dùng cho mỗi điều kiện bắt buộc còn trống và áp dụng được. Một điều kiện áp dụng khi có ít nhất một giá trị trong tài liệu ghi điều kiện đó, hoặc khi thuộc tính chỉ có nghĩa với điều kiện đó (mốc phần trăm của sạc nhanh, chế độ hiển thị của độ sáng điện thoại). Cách hiểu là giá trị cụ thể thì dùng ngay; "kém thuận lợi nhất" thì lấy giá trị điều kiện có con số kém nhất trong tài liệu; "không mua thêm" thì giá trị nào cần bộ tiếp hợp là khác điều kiện; "như hãng công bố" thì không ràng buộc; "không có cách hiểu chung" thì điều kiện chưa xác định. Hai cách hiểu của hướng dẫn bản 3 thuộc loại giá trị cụ thể. Tuyên bố sạc nhanh tai nghe không nêu cách sạc được hiểu là sạc không qua hộp sạc, nên con số hãng đo khi để tai nghe trong hộp sạc là ở điều kiện khác. Tuyên bố độ sáng không nêu phần diện tích được hiểu là toàn màn hình, nên con số đo trên 25% diện tích là ở điều kiện khác.

Tiêu chí áp dụng ở nguồn thứ năm được xét cho mọi điều kiện, kể cả điều kiện lấy từ bốn nguồn đầu, ngay trước khi dùng cách hiểu thông thường. Một điều kiện mà không giá trị nào trong tài liệu ghi, trong khi thuộc tính vẫn có nghĩa khi thiếu nó, bị bỏ khỏi điều kiện của tuyên bố, vì tài liệu không cho căn cứ để so điều kiện đó. Đây là tiêu chí cơ học thay cho phán đoán "không áp dụng" của người gán nhãn (mục 3.2).

Một ngoại lệ được gọi là so thẳng: khi tài liệu chỉ có một con số cho thuộc tính và không giá trị nào mang điều kiện đã biết, điều kiện lạ hay xung đột, tuyên bố không nêu điều kiện được so thẳng với con số đó. Ví dụ, trang Apple Watch SE 3 chỉ ghi "Độ sáng đỉnh 1000 nit", nên tuyên bố "có độ sáng 1000 nit" được so thẳng.

Điều kiện của tuyên bố là chưa xác định, và tuyên bố dừng ngay ở D1a, trong bốn trường hợp: tuyên bố có điều kiện lạ không phải cụm phủ; tuyên bố có xung đột điều kiện không giải được; chữ của tuyên bố trỏ tới nhiều chế độ; hoặc một điều kiện áp dụng không có cách hiểu chung mà tuyên bố không nêu. Cách hiểu thông thường không bao giờ là lý do dừng ở D1a, và con số không khớp ở điều kiện đã xác định cũng không.

### 3.8.3. Bước C và D: so giá trị và thứ tự quyết định

Hai giá trị cùng điều kiện khi mọi điều kiện bắt buộc áp dụng đều khớp: điều kiện chữ thì bằng nhau, điều kiện dạng số thì thỏa quan hệ khai báo trong tệp cấu hình (ví dụ bộ sạc của tuyên bố phải bằng hoặc mạnh hơn mức tối thiểu hãng ghi, độ sâu của tuyên bố phải không quá độ sâu hãng thử), và kiểu giá trị được so khi tuyên bố ghi rõ, trừ kiểu khẳng định được xét riêng ở D2. Bộ quyết định chia các giá trị cùng thuộc tính thành nhóm cùng điều kiện với tuyên bố và nhóm khác điều kiện, rồi đi lần lượt các dòng của Bảng 3.5 và dừng ở dòng đầu tiên thỏa. Hai nhánh LOI và trích xuất thất bại (mục 3.8.1) đứng trước bảng.

**Bảng 3.5.** Thứ tự quyết định

| Dòng | Kiểm tra | Nhãn |
|---|---|---|
| D1 | Tài liệu của đúng sản phẩm không có con số nào cho thuộc tính | Chưa đủ thông tin |
| D1a | Không xác định được điều kiện của tuyên bố; hoặc giá trị bằng con số của tuyên bố mang điều kiện lạ hay xung đột; hoặc không trích được thông số của tuyên bố | Chưa đủ thông tin |
| D1b | Ở điều kiện của tuyên bố, tài liệu ghi hai giá trị khác nhau (sau khi bỏ giá trị của trang bổ sung mâu thuẫn với trang chính), trừ khi con số của tuyên bố bằng mọi giá trị đó | Chưa đủ thông tin, đánh dấu tài liệu mâu thuẫn |
| D2 | Từ khẳng định gắn với con số cho một mức không thuận lợi hơn mức "lên đến" ở cùng điều kiện | Lệch điều kiện |
| D3 | Ở đúng điều kiện của tuyên bố có giá trị bằng con số của tuyên bố | Đúng |
| D4 | Con số của tuyên bố bằng giá trị công bố ở một điều kiện khác | Lệch điều kiện |
| D5 | Con số khác giá trị ở cùng điều kiện, kể cả khi kém thuận lợi hơn; hoặc thuận lợi hơn mọi giá trị khẳng định cùng bộ phận và phiên bản | Sai |
| D6 | Còn lại: tài liệu không công bố giá trị ở điều kiện của tuyên bố | Chưa đủ thông tin |

Bốn điểm của thứ tự này cần giải thích. Thứ nhất, D1a và D1b được thêm vào chuỗi D1–D6 ban đầu, suy ra từ định nghĩa nhãn Chưa đủ thông tin (vế "ghi mâu thuẫn") và từ nguyên tắc "không xác định được điều kiện thì kết luận Chưa đủ thông tin". Hai dòng được đặt trước D2 để một giá trị chưa rõ điều kiện hay một tài liệu mâu thuẫn không dẫn tới Đúng; ngoại lệ duy nhất là con số của tuyên bố bằng mọi giá trị mâu thuẫn, chỉ xảy ra khi các giá trị chênh nhau trong ngưỡng làm tròn. Trước D1b, giá trị của trang bổ sung mâu thuẫn với mọi giá trị của trang sản phẩm chính ở cùng điều kiện bị bỏ, vì trang chính là nơi hãng công bố thông số chính thức (hướng dẫn gán nhãn bản 3); mâu thuẫn ngay trong trang chính vẫn đi D1b. Ví dụ, bảng thông số trên trang chính của OPPO Find X8 ghi giá trị tiêu chuẩn của pin là 5490mAh và giá trị định mức là 5630mAh, còn hai đoạn của trang bổ sung gọi 5630mAh là giá trị tiêu chuẩn; P theo trang chính. Thứ hai, D2 chỉ áp khi tuyên bố có từ khẳng định gắn với con số; tuyên bố chỉ bỏ chữ "lên đến" mà giữ đúng con số vẫn khớp ở D3. Thứ ba, vì khớp giá trị chỉ là bằng nhau, một con số khác giá trị ở đúng điều kiện của tuyên bố đi xuống D4 rồi D5: trùng giá trị ở điều kiện khác thì Lệch điều kiện, không thì Sai, kể cả khi con số thấp hơn mức hãng công bố. Thứ tư, D4 xét mọi điều kiện khác, kể cả hoạt động khác, nên một con số trùng ngẫu nhiên với giá trị của hoạt động khác cũng ra Lệch điều kiện; rủi ro này được đếm riêng trên tập phát triển.

**Luật chặn điều kiện lạ.** Giá trị trong tài liệu mang điều kiện lạ hoặc xung đột không bao giờ dẫn tới Đúng: nếu tuyên bố bằng giá trị này ở cùng điều kiện, kết luận là Chưa đủ thông tin ở D1a với nguyên nhân "điều kiện lạ". Luật này giữ cho FAR không tăng khi tài liệu có điều kiện mà tệp cấu hình chưa biết. Một biến thể nới lỏng của luật, coi các giá trị chỉ khác nhau ở cùng một điều kiện lạ là lựa chọn của người dùng và lấy giá trị kém thuận lợi nhất, được cài thành công tắc trong tệp cấu hình. Cấu hình đã khóa để công tắc này ở trạng thái tắt, nên mọi kết quả của P ở Chương 4 dùng luật chặn như mô tả trên.

**Loại biến đổi.** Với nhãn Lệch điều kiện ở D4, bộ quyết định ghi loại biến đổi bằng cách so điều kiện của tuyên bố với điều kiện của giá trị trùng: điều kiện khác nhau mà tuyên bố không nêu là bỏ điều kiện; nêu rõ khác đi là đổi điều kiện, đổi bộ phận, đổi phiên bản hoặc đổi kiểu giá trị. Nhiều giá trị cùng trùng thì chọn giá trị khác ít điều kiện nhất; nếu hòa thì ưu tiên giá trị khác ở điều kiện tuyên bố nêu rõ, rồi ở bộ phận, phiên bản, kiểu giá trị và điều kiện lạ. Nhãn Sai ghi loại đổi giá trị, trừ khi tuyên bố nêu rõ một bộ phận hay phiên bản mà tài liệu không công bố giá trị khẳng định nào; khi đó loại là đổi bộ phận hay đổi phiên bản.

## 3.9. Sinh lý do

Lý do được ghép từ dấu vết của bộ quyết định theo một mẫu câu cố định cho mỗi dòng (Bảng 3.6), nên lý do luôn khớp với nhãn. Với các dòng D1b, D2, D3 và D4, lý do kèm câu gốc của giá trị mà nhãn dựa vào; câu này đã qua neo nguồn nên có trong tài liệu, xét theo dạng chuẩn hóa chữ ở mục 3.5.2. Khi tuyên bố bỏ chữ "lên đến" mà vẫn khớp, lý do ghi thêm điều này; khi so thẳng, lý do ghi thêm "Tài liệu không nêu điều kiện."

**Bảng 3.6.** Mẫu câu lý do

| Dòng | Mẫu câu |
|---|---|
| LOI | Lỗi kỹ thuật khi trích xuất, chưa có nhãn: {mã lỗi}. |
| D1 | Tài liệu của {sản phẩm} không có thông số {thuộc tính}. |
| D1a | Chưa xác định được điều kiện của tuyên bố: “{cụm điều kiện, tên điều kiện không có cách hiểu chung, hoặc "chưa trích được thông số của tuyên bố"}”. |
| D1b | Tài liệu ghi hai giá trị khác nhau cho {thuộc tính} ở {điều kiện}: “{câu trích 1}” và “{câu trích 2}”. |
| D2 | Tài liệu ghi mức tối đa: “{câu trích}”; tuyên bố viết thành mức chắc chắn đạt. |
| D3 | Khớp với tài liệu: “{câu trích}”. |
| D4 | Giá trị {giá trị} {đơn vị} chỉ đạt khi {điều kiện trong tài liệu}; tuyên bố {nêu hoặc được hiểu là} {điều kiện của tuyên bố}. Nguồn: “{câu trích}”. |
| D5 | Tài liệu ghi {giá trị trong tài liệu} {đơn vị} ở {điều kiện}; tuyên bố ghi {giá trị}. |
| D6 | Tài liệu không công bố {thuộc tính} ở {điều kiện của tuyên bố}. |

Đoạn nguồn e(c) là danh sách mã các đoạn chứa giá trị mà nhãn dựa vào, chọn theo dòng: D3 lấy mọi đoạn có giá trị cùng điều kiện bằng con số của tuyên bố; D2 lấy các đoạn ghi mức tối đa bị viết thành mức chắc chắn; D4 lấy các đoạn có giá trị trùng mà khác điều kiện theo đúng cách với giá trị được chọn; D5 lấy các đoạn ghi giá trị thuận lợi nhất ở điều kiện được so; D1b lấy các đoạn ghi giá trị mâu thuẫn. Nhãn D1 không có đoạn nguồn.

Ngoài nhãn, đoạn nguồn và lý do, P ghi loại biến đổi (mục 3.8.3), cờ tài liệu mâu thuẫn của dòng D1b và các ghi chú cùng mã với bảng ghi chú của hướng dẫn gán nhãn: điều kiện lấy theo cách hiểu thông thường, nhãn dòng được chép theo luật chép đúng nhãn, nguyên nhân dừng ở D1a, từ khẳng định ở D2, hai giá trị mâu thuẫn mà con số của tuyên bố bằng cả hai, và mã các đoạn của trang bổ sung bị bỏ theo quy tắc ưu tiên trang chính. Nhờ dùng chung mã, đầu ra của P so được từng trường với nhãn chuẩn, và ghi chú về cách hiểu thông thường là đầu vào của phân tích độ nhạy.

## 3.10. Các bản bỏ thành phần

Để đo đóng góp của từng thành phần (câu hỏi 3), P có hai cờ cấu hình tạo ra hai bản bỏ thành phần, không sao chép mã.

- **P−ĐK** bỏ bước B cùng các luật đi với nó: lan điều kiện, chọn trang chính, luật chặn điều kiện lạ, D1a do điều kiện chưa xác định và D1b. Nếu giữ D1b, các giá trị khác nhau ở những điều kiện khác nhau sẽ bị coi là tài liệu mâu thuẫn. Mọi giá trị cùng sản phẩm và thuộc tính được coi như cùng điều kiện với tuyên bố, nên chỉ còn so giá trị. P−ĐK vẫn giữ bước A, hai nhánh LOI và trích xuất thất bại, và D2. Kết quả là P−ĐK không bao giờ ra Lệch điều kiện ở D4; nhãn Lệch điều kiện của P−ĐK chỉ đến từ D2.
- **P−NN** bỏ neo nguồn và kiểm tra đầy đủ của bước trích xuất: không kiểm câu gốc, không kiểm mã đoạn thuộc k đoạn, không neo lại giá trị và không dò bổ sung điều kiện. Các việc cần để có bộ thông số vẫn chạy như P: kiểm lược đồ JSON, đọc và chuẩn hóa giá trị, hiểu cụm điều kiện LLM ghi, loại đại lượng khác, lấy kiểu giá trị từ cụm LLM ghi, rồi chạy đủ bộ quyết định. P−NN dùng chính đầu ra LLM của P (cùng bộ nhớ đệm), nên khác biệt giữa hai bản chỉ do hai khâu kiểm.

## 3.11. Ví dụ xuyên suốt

Mục này đi qua P với tuyên bố "Galaxy Buds3 Pro nghe nhạc lên đến 7 giờ khi bật chống ồn". Trang của hãng ghi 7 giờ khi tắt chống ồn và 6 giờ khi bật chống ồn [24]. Các bước dưới đây mô tả cách P xử lý tuyên bố này, không chép đầu ra của một lần chạy cụ thể.

**Truy hồi.** BM25 trả về các đoạn có chữ "thời gian phát", "ANC", "giờ", trong đó có khối "Thời gian phát", bảng thông số và một bảng so sánh các mẫu tai nghe. Khối "Thời gian phát" ghi dọc "Tắt Tính năng ANC / Đến 7 / 30 giờ / BẬT Tính năng ANC / Đến 6 / 26 giờ"; bảng thông số ghi từng dòng như "Thời gian phát nhạc (bật ANC) Lên đến 6" và "Thời gian phát nhạc (Giờ, tắt ANC) Lên đến 7".

**Trích xuất và neo nguồn.** Ở phía tuyên bố, LLM đọc thuộc tính thời lượng pin, giá trị 7 giờ và ba cụm điều kiện "nghe nhạc", "lên đến", "bật chống ồn". Ở phía tài liệu, LLM ghi các giá trị 7, 30, 6 và 26 của khối "Thời gian phát" cùng các dòng của bảng thông số, mỗi giá trị kèm dòng gốc. Neo nguồn kiểm từng câu gốc có trong đoạn và từng con số có trong câu gốc của nó; dòng bảng không ghi đơn vị như "Lên đến 6" vẫn đạt vì con số có mặt và đơn vị lấy theo thuộc tính.

**Hiểu điều kiện và kiểm tra đầy đủ.** "Bật chống ồn" khớp cách diễn đạt của chế độ chống ồn bật, "nghe nhạc" khớp hoạt động nghe nhạc, "Tắt Tính năng ANC" khớp chế độ chống ồn tắt. Dòng "Đến 7 / 30 giờ" không ghi bộ phận và có số trước nhỏ hơn số sau, nên quy ước cặp số gán 7 giờ cho tai nghe và 30 giờ cho tổng kèm hộp sạc. Chữ "Đến" đứng liền "7 / 30" cho kiểu tối đa cho cả hai số.

**Bộ quyết định.** Bước A giữ các giá trị thời lượng pin của Galaxy Buds3 Pro; giá trị của các mẫu khác trong bảng so sánh bị loại. Con số 7 giờ xuất hiện ở cả khối "Thời gian phát" và bảng thông số; điều kiện nào một nơi ghi mà nơi kia chưa ghi (ví dụ bộ phận tai nghe suy từ cặp số) được luật lan điều kiện điền sang, vì hai nơi cùng gắn 7 giờ với chế độ tắt chống ồn và không mâu thuẫn nhau. Bước B xác định điều kiện của tuyên bố: chống ồn bật và nghe nhạc được nêu rõ; bộ phận không nêu nên hiểu là tai nghe. Nhóm cùng điều kiện chỉ có giá trị 6 giờ, nên không có mâu thuẫn ở D1b. Tuyên bố không có từ khẳng định nên bỏ qua D2. Ở D3, 7 giờ không bằng 6 giờ nên không khớp. Ở D4, 7 giờ bằng giá trị ở điều kiện tắt chống ồn, nên nhãn là Lệch điều kiện, loại đổi điều kiện.

**Lý do.** Theo mẫu câu của D4, lý do có dạng: "Giá trị 7 giờ chỉ đạt khi tắt ANC; tuyên bố nêu bật ANC. Nguồn: “Thời gian phát nhạc (Giờ, tắt ANC) Lên đến 7”." Tên điều kiện in theo cách diễn đạt đầu tiên của tệp cấu hình, và câu nguồn là câu gốc của giá trị trùng được chọn. Đoạn nguồn gồm các đoạn chứa giá trị 7 giờ khác điều kiện theo cùng cách với giá trị đó.

**So với P−ĐK.** Bản bỏ đối chiếu điều kiện chỉ so con số. Con số 7 giờ có trong tài liệu nên P−ĐK kết luận Đúng. Đây chính là lỗi chấp nhận nhầm mà P nhắm tới.

## 3.12. Kết chương

Chương này trình bày phương pháp P theo nguyên tắc để LLM đọc và để mã nguồn kết luận. LLM trích bộ thông số kèm câu gốc theo kiểu mở; neo nguồn bỏ những gì không có thật trong văn bản; khâu hiểu điều kiện và kiểm tra đầy đủ đưa điều kiện về tệp cấu hình theo kiểu đóng; bộ quyết định xác định điều kiện của tuyên bố trước rồi mới so con số, theo một thứ tự dòng cố định, và chỉ coi con số là khớp khi bằng giá trị hãng công bố. Các luật cài thêm cho trường hợp thật của tài liệu (lan điều kiện giữa các đoạn, chép đúng nhãn, cặp số gạch chéo, điều kiện dạng số theo đơn vị, ưu tiên trang chính khi tài liệu mâu thuẫn) được kiểm bằng các ví dụ của hướng dẫn gán nhãn và bằng các kiểm thử dựng từ đầu ra thật của LLM. Tệp cấu hình, câu lệnh, mô hình, cách truy hồi và ngưỡng so giá trị được khóa trước khi chạy tập kiểm tra. Chương 4 trình bày dữ liệu, cách đánh giá P so với các đối chứng và kết quả.

## Ghi chú cho người duyệt

Mục này không đưa lên Google Doc.

- Nháp đầu do Opus viết ngày 08/11/2026 (Bước 35), theo mã ở commit `688a14b` (trích xuất), `fde903c` (bộ quyết định), `1cf2e2e` (P đầu-cuối).
- 16/12/2026: đồng bộ với mã sau Bước 28, 30 và 32 (hướng dẫn gán nhãn bản 3: QT1 khớp chỉ khi bằng, QT3 "Luôn Bật" với độ sáng, QT4 cách sạc tai nghe, QT5 trang chính thắng trang bổ sung, QT6 diện tích đo; QT2 đã rút). Codex Astra 6.3 dò chỗ lệch giữa chương và mã (chỉ đọc); Opus kiểm từng chỗ trong mã rồi viết lại. Các chi tiết cài đặt nhỏ (biên đơn vị khi chữ dính nhau, thứ tự ưu tiên trong lựa chọn bằng chứng) không đưa vào thân chương.
- 17/12/2026 (Bước 35): đồng bộ với mã ở tag `khoa-cau-hinh` (commit `5f8aaa2`; `src/`, `data/cau_hinh/` không đổi tới `a8d1338`). Thêm: đoạn "Bốn nhãn" ở 3.2 (T8.1 đòi định nghĩa nhãn); 3.4 chốt BM25 k = 5, tách âm tiết kèm Recall@k trên 107 tuyên bố tập phát triển (thay câu "được chọn trên tập phát triển"); 3.5.1 ghi mô hình `gpt-oss:120b` qua Ollama Cloud, nhiệt độ 0, reasoning_effort medium, trần 8192 (tách tự động 4096), sửa điều kiện gọi lại cho khớp `goi_json`; 3.5.3 thêm điều kiện phụ, cụm dài thắng trong cùng điều kiện, ngoại lệ "hộp sạc" trong cụm cách sạc qua hộp (QT4, commit `c940b34`); 3.5.4 vùng dò chỉ lấy tiêu đề khi dòng không có cụm cấu hình; 3.7 thêm nguồn cụm từ 3 trang thử độ bao phủ (Bước 16, commit `a94cbc5`), kiểm mã mẫu tập kiểm tra, đoạn khóa cấu hình (Bước 33); 3.8.1 tuyên bố gọi sản phẩm khác ra D1; 3.8.2 tiêu chí "áp dụng" xét cho cả điều kiện nêu rõ (`dieu_kien_tuyen_bo`); 3.8.3 công tắc luật chung ở trạng thái tắt trong cấu hình đã khóa (bỏ "chọn trên tập phát triển"); 3.9 các ghi chú P ghi, gồm `uu_tien_trang_chinh` (QT5, hướng dẫn mục 8).
- Hình 3.1 vẽ ngày 08/11 bằng `scripts/ve_hinh_3_1.py` (Sonnet viết, Opus xem ảnh): `luan_van/hinh/hinh_3_1.png` (300 dpi) và `.svg`. Hình vẫn dùng được: văn bản mục 3.1 đã nói chuẩn hóa vẽ chung khối với kiểm tra đầy đủ. Bảng 3.2 lặp T5.1; Bảng 3.5, 3.6 lặp hướng dẫn mục 7, 8.
- Chương 3 cố ý không nêu số liệu của bài báo khác để khỏi cần số trang mới; các chỗ dẫn về cơ sở lý thuyết trỏ về Chương 2. Trích dẫn duy nhất là [24] (trang Galaxy Buds3 Pro). Số liệu đo duy nhất của chương là Recall@k trên tập phát triển ở 3.4 (nguồn: `ket_qua/khoa_cau_hinh.md` mục 3).
- Thuật ngữ "luật cài" (luật thêm để máy chạy được hướng dẫn) không dùng trong thân chương; các luật đó được trình bày như một phần của phương pháp.
- Còn mở cho người thực hiện: (1) ví dụ QT5 ở 3.8.3 lấy từ OPPO Find X8, một mẫu tập kiểm tra (đã đối chiếu đúng với `dt-oppo-findx8#006`, `#023`, `#054`); các ví dụ khác của chương thuộc tập phát triển hoặc ba trang ngoài 12 mẫu, nên cân nhắc giữ kèm ghi rõ nguồn gốc quy tắc hay thay bằng ví dụ tự đặt. (2) Chương 4 phải nói số P trên tập phát triển đo từ trích xuất qua Groq (`openai/gpt-oss-120b`, cùng mô hình), còn tập kiểm tra chạy qua Ollama như 3.5.1 ghi. (3) Chú thích trong `chung.yaml` vẫn ghi `luat_chung_cho_nhieu_gia_tri` và `nguong_bang` "chọn ở Bước 33", nhưng tệp khóa không ghi phép so nào cho công tắc; cấu hình đã khóa nên chỉ sửa được ở văn bản.
- Bản 08/11 đã lên Google Doc ngày 09/11 (tab "Báo cáo khóa luận"). Bản 16/12 và 17/12 chưa cập nhật lên Doc; khi cập nhật, Thuật toán 3.1 đặt trong khung chữ đều, đánh số như bảng.
