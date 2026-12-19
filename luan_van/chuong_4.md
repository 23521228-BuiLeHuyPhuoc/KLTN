# Chương 4. Dữ liệu và thực nghiệm

Chương này trình bày dữ liệu, cách đánh giá P và kết quả trên tập kiểm tra. Mục 4.1 đến 4.5 mô tả cách xây dựng dữ liệu, hướng dẫn gán nhãn, độ tin cậy của nhãn, thiết lập thực nghiệm và các hệ đối chứng. Mục 4.6 báo kết quả và kết luận ba giả thuyết. Mục 4.7 phân tích đóng góp của từng thành phần, mục 4.8 phân tích lỗi của P theo nguồn gốc, mục 4.9 thảo luận ý nghĩa của các kết quả. Mục 4.10 nêu các mối đe dọa đến tính hợp lệ.

## 4.1. Xây dựng dữ liệu

Dữ liệu gồm bốn phần: tài liệu chính hãng của 12 mẫu sản phẩm, 104 bài quảng cáo do LLM sinh qua CopyPro, 325 tuyên bố tách tay từ các bài này, và 108 biến thể của tập cặp tối thiểu. Bảng 4.1 tóm tắt số lượng của từng phần theo hai tập.

### 4.1.1. Mẫu sản phẩm và tài liệu chính hãng

Đề tài chọn có chủ đích 12 mẫu thuộc ba nhóm sản phẩm của phạm vi (5 điện thoại, 4 tai nghe, 3 đồng hồ) và bốn hãng (Apple, Samsung, Xiaomi, OPPO; Redmi tính vào Xiaomi). Mỗi mẫu phải có trang tiếng Việt do chính hãng công bố, với ít nhất ba thông số bằng số kèm điều kiện sử dụng, cách đo hoặc cách thử. Trang của cửa hàng, đánh giá của khách hàng và bài tổng hợp không được dùng thay cho trang hãng. Khi điều kiện thử nằm ở trang giới thiệu hay hướng dẫn sử dụng của đúng mẫu, trang đó được lưu thêm làm nguồn bổ sung; ví dụ điều kiện thử 5ATM của Galaxy Watch8 chỉ có ở trang 149 của hướng dẫn sử dụng tiếng Việt.

Các trang được kiểm tra theo tiêu chí trên ngày 15/10/2026, rồi lưu bằng trình duyệt tự động ngày 19–20/10/2026: mã HTML, ảnh chụp toàn trang và văn bản, kèm thời điểm lưu và mã băm. Văn bản của mỗi trang được chia thành đoạn theo bố cục trang, mỗi đoạn có mã riêng để làm bằng chứng. Kho tài liệu D(s) của 12 mẫu có 1.245 đoạn, ít nhất là AirPods 4 (12 đoạn) và nhiều nhất là Galaxy Watch8 (626 đoạn, phần lớn từ hướng dẫn sử dụng).

Hai tập được chia theo mẫu sản phẩm ngày 15/10/2026, trước khi sinh quảng cáo hay gán nhãn. Tập phát triển gồm iPhone 17, Xiaomi 15T, Galaxy Buds3 Pro và Apple Watch SE 3; tập kiểm tra gồm 8 mẫu còn lại. Cả hai tập có đủ ba nhóm sản phẩm, và tập kiểm tra có đủ bốn hãng. Chia theo mẫu bảo đảm mọi tuyên bố về một sản phẩm nằm cùng một tập, nên luật và tệp cấu hình viết trên tập phát triển không dựa vào tài liệu của mẫu kiểm tra. Tập phát triển không có mẫu nào của OPPO và chỉ có tai nghe của Samsung; vì vậy tập kiểm tra thử cả khả năng khái quát sang hãng và loại sản phẩm mới. Từ ngày chia, mọi lựa chọn thiết kế chỉ dựa trên tập phát triển; mục 4.10.4 nêu những chỗ quy tắc này không được giữ trọn.

### 4.1.2. Quảng cáo

Quảng cáo được sinh qua chính API tạo bài của CopyPro, với câu lệnh ghép giống hệt cách giao diện CopyPro ghép khi người dùng bấm tạo bài. Mỗi lần gọi sinh một bài, ngành Công nghệ, giọng văn Chuyên nghiệp, độ dài vừa; các tham số còn lại giữ như CopyPro tự đặt (nhiệt độ 0,75, top-p 0,9). Ba yếu tố được thay đổi:

- LLM sinh: Gemini 3.6 Flash của Google và GPT-OSS-120B gọi qua Groq.
- Loại bài: mô tả sản phẩm, bài mạng xã hội và trang giới thiệu (landing page).
- Chế độ sinh: chỉ nhập tên sản phẩm, hoặc nhập thêm đoạn thông số chính hãng vào ô "Thông tin bổ sung", như người dùng chép bảng thông số từ trang hãng.

Hai mẫu thu thập thử đầu tiên (iPhone 17 và Galaxy Buds3 Pro, gọi là bộ thử) có 12 bài mỗi mẫu, đủ mọi tổ hợp 2 LLM × 3 loại bài × 2 chế độ. Mười mẫu còn lại có 8 bài mỗi mẫu (2 LLM × 2 chế độ × 2 loại bài), loại bài bị bỏ ra xoay vòng giữa các mẫu. Tổng cộng có 104 bài: 40 bài thuộc tập phát triển và 64 bài thuộc tập kiểm tra. LLM sinh và chế độ sinh cân bằng trong cả hai tập.

### 4.1.3. Tuyên bố

Tuyên bố được tách tay theo mục 2 của hướng dẫn gán nhãn. Mỗi tuyên bố nói về một trong 16 thuộc tính của phạm vi và mang một giá trị. Tuyên bố có tên sản phẩm, giữ nguyên cụm điều kiện và từ chỉ kiểu giá trị của câu gốc ("lên đến", "luôn"), và bỏ lời khen không có số. Câu nêu hai giá trị được tách thành hai tuyên bố. Một con số lặp lại với cùng điều kiện trong cùng bài chỉ giữ lần nhắc đầu tiên.

Với tập kiểm tra, người thực hiện tách trên một trang công cụ có sẵn bản nháp do quy tắc tất định sinh ra. Sau đó Claude (Anthropic) rà lại cả 216 dòng và dò mọi con số có đơn vị trong 64 bài để tìm tuyên bố bị sót; mọi đề xuất sửa đều được người thực hiện duyệt từng mục. Lượt rà này sửa hoặc thêm 66/216 dòng, gồm 19 tuyên bố bị sót. 11 bài của tập kiểm tra không có tuyên bố nào trong phạm vi, phần lớn là bài Gemini sinh chỉ từ tên sản phẩm.

Kết quả là 325 tuyên bố thường: 109 tuyên bố ở tập phát triển (66 của bộ thử) và 216 tuyên bố ở tập kiểm tra, lấy từ 53/64 bài. Trong tập kiểm tra, 180/216 tuyên bố đến từ bài có đoạn thông số trong yêu cầu sinh, vì khi chỉ có tên sản phẩm, LLM sinh ít khi nêu con số.

### 4.1.4. Nhãn chuẩn

Mỗi tuyên bố có một trong bốn nhãn của mục 1.2, kèm dòng quyết định D1–D6, đoạn bằng chứng, câu trích nguyên văn và lý do theo hướng dẫn gán nhãn (mục 4.2). Nhãn được tạo theo ba cách tùy phần dữ liệu:

- Tập phát triển, trừ bộ thử: người thực hiện gán tay.
- Bộ thử: Claude gán nháp, người thực hiện duyệt từng câu.
- Tập kiểm tra: Gemini (qua công cụ Antigravity) đọc hướng dẫn và gán nháp; người thực hiện duyệt từng câu và đồng ý cả 216 câu. Claude rà lại toàn bộ với đoạn tài liệu và nêu 4 ca biên, người thực hiện chốt từng ca.

Ngày 16/12/2026, trước khi khóa cấu hình, hướng dẫn được sửa thành bản 3 (mục 4.2) và nhãn của mọi phần dữ liệu được sửa theo các quy tắc mới. Ở tập kiểm tra, 17/216 nhãn đổi lớp; phân bố nhãn đổi từ 172 Đúng, 23 Lệch điều kiện, 4 Sai, 17 Chưa đủ thông tin thành 159 Đúng, 30 Lệch điều kiện, 14 Sai, 13 Chưa đủ thông tin. Sau khi khóa cấu hình (tag `khoa-cau-hinh`, 17/12/2026), không nhãn nào của tập kiểm tra được sửa. Như vậy nhãn chuẩn của tập kiểm tra là nhãn có AI hỗ trợ do một người duyệt, không phải nhãn hai người gán độc lập; mục 4.3 đo độ nhất quán của bộ nhãn này và mục 4.10.1 bàn về ảnh hưởng của nó.

### 4.1.5. Tập cặp tối thiểu

Tập cặp tối thiểu gồm 108 biến thể, mỗi biến thể khác một tuyên bố Đúng của dữ liệu ở đúng một chỗ, theo năm loại biến đổi:

- bỏ điều kiện, ví dụ bỏ cụm "với bộ sạc 40W";
- đổi điều kiện sang một điều kiện có trong tài liệu mà ở đó giá trị kém hơn, ví dụ "khi tắt chống ồn" thành "khi bật chống ồn";
- đổi bộ phận, ví dụ gán thời lượng tính cả hộp sạc cho riêng tai nghe;
- đổi kiểu giá trị, tức thêm từ khẳng định cho một mức "lên đến";
- đổi giá trị sang con số không có ở điều kiện nào.

Loại thứ sáu của đề cương, đổi phiên bản, không có biến thể nào vì không trang hãng nào ghi giá trị khác nhau theo phiên bản. Tuyên bố gốc lấy từ 158 tuyên bố Đúng của 10 mẫu ngoài bộ thử, sau khi bỏ 52 tuyên bố dành cho lần gán lại ở mục 4.3, để việc viết biến thể không làm lộ nhãn của các câu đó. Claude đọc lại tài liệu của 10 mẫu và viết 108 biến thể từ 94 tuyên bố gốc. Trước khi viết, mọi con số dùng để đổi giá trị được dò để không trùng số nào của đúng sản phẩm.

Nhãn của từng biến thể được gán riêng, không suy ra từ loại biến đổi: Gemini gán nháp, người thực hiện duyệt và sửa 2 câu, rồi Claude đối chiếu với nhãn suy từ cách tạo và thấy khớp 105/108. Biến thể đi theo tập của tuyên bố gốc: 19 biến thể ở tập phát triển và 89 biến thể ở tập kiểm tra, thuộc 37 cụm bài.

**Bảng 4.1.** Thống kê dữ liệu theo tập

| Phần | Chiều | Tập phát triển | Tập kiểm tra | Tổng |
|---|---|---|---|---|
| Mẫu sản phẩm | Điện thoại / tai nghe / đồng hồ | 2 / 1 / 1 | 3 / 3 / 2 | 5 / 4 / 3 |
| Tài liệu | Số đoạn | 209 | 1.036 | 1.245 |
| Bài quảng cáo | Tổng | 40 | 64 | 104 |
| | Gemini / GPT-OSS | 20 / 20 | 32 / 32 | 52 / 52 |
| | Chỉ tên / tên kèm thông số | 20 / 20 | 32 / 32 | 52 / 52 |
| Tuyên bố thường | Tổng | 109 | 216 | 325 |
| | Điện thoại / tai nghe / đồng hồ | 64 / 31 / 14 | 110 / 61 / 45 | 174 / 92 / 59 |
| | Gemini / GPT-OSS | 50 / 59 | 93 / 123 | 143 / 182 |
| | Chỉ tên / tên kèm thông số | 22 / 87 | 36 / 180 | 58 / 267 |
| | Đúng / Lệch / Sai / Chưa đủ | 58 / 28 / 11 / 12 | 159 / 30 / 14 / 13 | 217 / 58 / 25 / 25 |
| Biến thể cặp tối thiểu | Tổng | 19 | 89 | 108 |
| | Bỏ điều kiện / đổi điều kiện / đổi bộ phận / đổi kiểu giá trị / đổi giá trị | 3 / 4 / 0 / 5 / 7 | 16 / 19 / 9 / 16 / 29 | 19 / 23 / 9 / 21 / 36 |
| | Đúng / Lệch / Sai / Chưa đủ | 1 / 10 / 7 / 1 | 7 / 50 / 28 / 4 | 8 / 60 / 35 / 5 |

*Nguồn: `ket_qua/kiem_tra/bang/thong_ke_du_lieu.csv`; số đoạn đếm từ `data/nguon/*/doan.jsonl`. Nhãn là nhãn chuẩn sau khi sửa theo hướng dẫn bản 3, cũng là nhãn đã niêm phong khi khóa cấu hình.*

Tập kiểm tra lệch về nhãn Đúng hơn tập phát triển (73,6% so với 53,2%). Phần lớn tuyên bố Lệch điều kiện của tập phát triển nằm ở bộ thử (18/28), nơi tất cả tổ hợp sinh đều có mặt; tập kiểm tra không có bộ thử. Tập cặp tối thiểu bù cho số tuyên bố Lệch ít của tập kiểm tra: 50/89 biến thể của tập này có nhãn Lệch điều kiện.

## 4.2. Hướng dẫn gán nhãn

Hướng dẫn gán nhãn (`data/huong_dan_gan_nhan.md`) là văn bản dùng chung cho ba việc: gán nhãn chuẩn, đặc tả bộ quyết định của P (mục 3.8), và phần hướng dẫn trong câu lệnh của hai đối chứng B1, B2 (mục 4.5). Vì hướng dẫn đi vào câu lệnh của đối chứng, mọi ví dụ trong hướng dẫn chỉ lấy từ 4 mẫu của tập phát triển hoặc từ sản phẩm giả định; hướng dẫn không chứa tên, trang hay con số của mẫu kiểm tra.

Hướng dẫn có các phần chính sau:

- Quy trình gán: tách tuyên bố; tìm thông số cùng sản phẩm và thuộc tính trong tài liệu; xác định điều kiện của tuyên bố; đi lần lượt D1 đến D6 và dừng ở dòng đầu tiên thỏa; ghi nhãn.
- Tài liệu nào là bằng chứng: chỉ tài liệu của đúng mẫu, không dùng hiểu biết ngoài tài liệu; khi trang thông số chính và trang bổ sung mâu thuẫn thì theo trang chính.
- Cách hiểu thông thường cho từng điều kiện bắt buộc khi tuyên bố không nêu, khớp với tệp cấu hình (mục 3.7) và đã đối chiếu với khảo sát người đọc (mục 4.3.2).
- Các quy tắc so sánh: hướng thuận lợi của từng thuộc tính, chữ "lên đến" và từ khẳng định, điều kiện dạng số, độ sáng, mã kháng nước, điều kiện ngoài cấu hình và cách đọc cụm điều kiện trong tuyên bố.
- Thứ tự quyết định D1–D6, cũng là thứ tự mà bộ quyết định của P cài đặt (Bảng 3.5).
- Cách ghi một nhãn: dòng D, loại biến đổi, các đoạn bằng chứng, câu trích nguyên văn, lý do theo mẫu câu, và ghi chú về cách hiểu mặc định đã dùng.
- 51 ví dụ có nhãn và lý do. Các ví dụ này cũng là kiểm thử hồi quy của bộ quyết định.

Hướng dẫn qua ba bản. Bản 1 (27/10/2026) viết từ 18 ví dụ của kế hoạch. Bản 2 (01–02/11/2026) chốt 19 quy tắc và 7 quyết định sau khi gán thử bộ thử. Bản 3 (16/12/2026) ra đời sau lần gán lại mù ở mục 4.3 và đổi năm chỗ:

- QT1: giá trị chỉ khớp khi bằng giá trị công bố trong ngưỡng 1%. Con số kém thuận lợi hơn ở cùng điều kiện không còn được coi là khớp; đây là chỗ khác đề cương, lý do nêu ở mục 3.2.
- QT3: "Luôn Bật" đi cùng con số độ sáng là lời hứa luôn đạt mức đó.
- QT4: tuyên bố sạc nhanh của tai nghe phải nêu cách sạc trong hộp sạc nếu hãng đo theo cách này.
- QT5: khi tài liệu mâu thuẫn, bảng thông số chính thắng trang bổ sung.
- QT6: tuyên bố độ sáng không nêu phần diện tích đo thì hiểu là toàn màn hình.

QT2 (đổi cách hiểu "hơn", "trên" đứng trước con số) được đề xuất rồi rút lại ngay trong ngày. Bản 3 được chốt trước khi khóa cấu hình; nhãn của mọi phần dữ liệu, mã của P và câu lệnh của B1, B2 đều cập nhật theo bản 3, và B1, B2 được chạy lại trên tập phát triển.

## 4.3. Độ tin cậy của nhãn

### 4.3.1. Độ nhất quán của nhãn chuẩn

Kế hoạch đo hai hệ số kappa (công thức 2.6): kappa trong một người, so lần gán đầu với một lần gán lại mù, và kappa giữa hai người trên khoảng 60 tuyên bố. Đề tài không có người gán thứ hai; ngày 04/12/2026, CBHD đồng ý bỏ phần này. Vì vậy mục này chỉ báo kappa trong một người, đo qua hai lần gán lại mù:

- 52 tuyên bố (20% tập chính ngoài bộ thử, chọn ngẫu nhiên phân tầng theo tập và nhóm sản phẩm), gồm 9 tuyên bố tập phát triển và 43 tuyên bố tập kiểm tra, gán lại ngày 15/12/2026.
- 30 tuyên bố của bộ thử, gán lại ngày 04/12/2026.

Trang gán lại ẩn nhãn cũ và xáo thứ tự tuyên bố. Lần gán lại cách lần gán đầu từ 19 đến 32 ngày. Số đo được tính trước khi xem lại các câu khác nhãn. Với tập kiểm tra và bộ thử, nhãn gốc là nhãn có AI hỗ trợ (mục 4.1.4), nên số đo của hai phần này là mức người thực hiện, khi gán mù, đồng ý với bộ nhãn có AI hỗ trợ mà chính người đó đã duyệt.

**Bảng 4.2.** Độ nhất quán giữa lần gán đầu và lần gán lại mù (trước khi xem lại)

| Phần | Số tuyên bố | Đồng ý 4 nhãn | Kappa 4 nhãn | Đồng ý Lệch hay không Lệch | Kappa riêng Lệch |
|---|---|---|---|---|---|
| Tập phát triển, gán tay | 9 | 5/9 (55,6%) | 0,122 | 6/9 (66,7%) | −0,174 |
| Tập kiểm tra, có AI hỗ trợ | 43 | 31/43 (72,1%) | 0,166 | 36/43 (83,7%) | −0,087 |
| **Cộng: 52 tuyên bố tập chính** | 52 | 36/52 (69,2%) | **0,166** | 42/52 (80,8%) | **−0,106** |
| Bộ thử, có AI hỗ trợ | 30 | 15/30 (50,0%) | 0,271 | 18/30 (60,0%) | 0,268 |
| **Gộp cả 82 tuyên bố** | 82 | 51/82 (62,2%) | **0,295** | 60/82 (73,2%) | **0,234** |

*Nguồn: `ket_qua/do_tin_cay_nhan.md`, `ket_qua/bo_thu/nhat_quan_luot3.md`. "Kappa riêng Lệch" là kappa của hai lớp Lệch điều kiện và không Lệch.*

Độ nhất quán của nhãn chuẩn thấp, và thấp nhất ở nhãn Lệch điều kiện. Theo thang của Landis và Koch [26], kappa 0,166 của 52 tuyên bố ở mức "nhẹ" và kappa 0,295 của 82 tuyên bố ở mức "khá". Tỷ lệ đồng ý 69,2% cao hơn kappa nhiều vì 44/52 nhãn gốc là Đúng: khi một nhãn chiếm phần lớn, phần trùng do ngẫu nhiên đã cao sẵn. Kappa riêng Lệch của 52 tuyên bố âm: mỗi lần gán có 5 tuyên bố Lệch, nhưng không trùng tuyên bố nào. Các cặp khác nhau nhiều nhất là gốc Đúng, gán lại Sai (5 tuyên bố) hay Lệch (4), và gốc Lệch, gán lại Đúng (4). Mẫu nhỏ nên các hệ số này dao động mạnh; đề tài không tính khoảng tin cậy cho chúng.

Kết quả này không đạt tiêu chí kappa riêng Lệch từ 0,6 trở lên mà kế hoạch đặt cho điểm dừng sau khi gán thử. Kế hoạch có phương án lùi: thay nhãn Lệch điều kiện bằng ba nhãn cộng một cờ "thiếu hoặc đổi điều kiện". Người thực hiện chọn giữ bốn nhãn. Lý do là cờ này đòi cùng một phán đoán như nhãn Lệch nên không gỡ được độ đồng thuận thấp, trong khi đổi phương án phải gán lại toàn bộ nhãn và chạy lại mọi hệ. Độ tin cậy thấp của nhãn được ghi làm giới hạn (mục 4.10.1).

Sau khi tính số, người thực hiện xem lại 16 tuyên bố khác nhãn của lần gán 52 tuyên bố, có tham khảo gợi ý của Claude dựa trên hướng dẫn và tài liệu. 7/16 nhãn gốc được sửa, cùng lúc với việc chuyển sang hướng dẫn bản 3; 6 trong 7 nhãn sửa trùng nhãn của lần gán lại. Bảng 4.2 giữ số đo trước khi xem lại.

### 4.3.2. Khảo sát cách hiểu của người đọc

Khảo sát xác nhận phần lớn cách hiểu thông thường mà tệp cấu hình dùng, và làm đổi hai cách hiểu. Khi tuyên bố không nêu điều kiện, nhãn chuẩn và P đều dùng cách hiểu thông thường ghi trong tệp cấu hình, nên các cách hiểu này ảnh hưởng trực tiếp đến nhãn. Đề tài hỏi người đọc qua một phiếu 15 câu (27–28/10/2026). Mỗi câu là một câu quảng cáo do CopyPro sinh cho mẫu tập phát triển, kèm câu hỏi người đọc hiểu con số đó ở điều kiện nào. Tiêu chí được ghi trước khi thu phiếu: câu nào có quá nửa số người hiểu khác cấu hình thì sửa cấu hình và hướng dẫn.

Phiếu thu được 10 người trả lời, đạt mức 5–10 người của đề cương nhưng chưa đạt mức 20–30 người của kế hoạch. Mẫu lệch về người trẻ học công nghệ thông tin (9/10 người 18–24 tuổi, 8/10 người học hoặc làm công nghệ thông tin). Kết quả chính như sau:

- "Xem video" của điện thoại: 9/10 người không hiểu là xem video tải sẵn như cấu hình đang ghi. Đã sửa: cụm này nay coi như chưa nêu hoạt động, và hệ dùng hoạt động kém thuận lợi nhất.
- Độ sáng điện thoại không nêu chế độ hiển thị: 7/10 người hiểu khác chế độ tiêu chuẩn, nhưng không cách hiểu nào được quá nửa. Đã sửa: điều kiện này không còn cách hiểu mặc định, nên tuyên bố độ sáng không nêu chế độ là Chưa đủ thông tin.
- Chế độ nguồn của đồng hồ và loại zoom: mỗi câu có 6/10 người hiểu khác (chế độ tiết kiệm pin, zoom kỹ thuật số). Hai cách hiểu này được giữ, lệch khỏi tiêu chí đặt trước. Lý do: cùng 10 người lại chọn chế độ thường cho câu "pin 32 giờ" ở một câu kiểm chéo; mỗi câu chỉ vượt ngưỡng đúng một người; và đổi theo tiêu chí sẽ làm các tuyên bố mà 4/10 người hiểu theo cách bất lợi cho họ được chấm Đúng. Đề tài bù bằng phân tích độ nhạy với hai cách hiểu thay thế (mục 4.6.2).
- Quy tắc "bỏ chữ lên đến vẫn khớp" được ủng hộ: chỉ 1/10 người hiểu con số không kèm "lên đến" là chắc chắn hơn con số có "lên đến", khớp với báo cáo của FTC [21].
- 4/10 người hiểu thời lượng pin tai nghe là tính cả hộp sạc, trái với nguyên tắc "bộ phận chính" của đề cương. Nguyên tắc này được giữ và ghi làm giới hạn.

## 4.4. Thiết lập thực nghiệm

**Khóa cấu hình và chạy một lần.** Mọi lựa chọn thiết kế (luật, tệp cấu hình, câu lệnh, k, cách tách từ) đều làm trên tập phát triển. Trước khi chạy tập kiểm tra, mô hình, dấu vân tay câu lệnh của từng hệ, k, ngưỡng, mã băm của tệp cấu hình, hướng dẫn gán nhãn và các tệp nhãn được ghi vào tệp khóa (`ket_qua/khoa_cau_hinh.md`), commit và gắn tag `khoa-cau-hinh` ngày 17/12/2026. Tập kiểm tra được chạy đúng một lần sau đó, cùng ngày. Sau khi thấy kết quả, đề tài không sửa hệ nào; chỗ sửa duy nhất nằm ở cách chấm đầu–cuối và được báo kèm số cũ (mục 4.6.6).

**Mô hình và tham số.** P (bước trích xuất), B0, B1, B2 và bước tách tuyên bố tự động dùng cùng một LLM là `gpt-oss:120b` qua Ollama Cloud, nhiệt độ 0, mức suy luận trung bình, trần 8.192 token đầu ra (tách tự động 4.096). Đầu ra bị cắt thì được gọi lại một lần với trần gấp đôi. Mỗi tuyên bố chỉ được thử một lần như vậy; nếu vẫn không có kết quả, hệ trả LOI và LOI được tính là một nhãn sai. Mọi lời gọi đi qua bộ nhớ đệm, nên chạy lại cho kết quả giống hệt. Truy hồi dùng BM25 [16] với tham số mặc định của thư viện rank-bm25, tách âm tiết và k = 5. Hai lựa chọn này được chốt trên tập phát triển: ở k = 5, tách âm tiết đưa bằng chứng vào top 5 ở 106/107 tuyên bố, tách từ ở 107/107. Đề tài giữ tách âm tiết vì chênh lệch chỉ một tuyên bố, trong khi đổi cách tách phải chạy lại trích xuất. Ngưỡng sai số khi so giá trị là 1%, lấy từ hướng dẫn gán nhãn (mục 3.2).

**Quy tắc công bằng.** Mọi hệ nhận cùng tuyên bố tách tay và cùng 5 đoạn truy hồi. Các hệ dùng LLM dùng cùng mô hình và cùng tham số. Câu lệnh của B0, B1, B2 được chạy một lần trên tập phát triển, bằng số lần thử dành cho câu lệnh trích xuất của P (một lần); các lần sửa P sau đó nằm ở luật và tệp cấu hình, không ở chữ của câu lệnh. Không câu lệnh nào chứa ví dụ của tập kiểm tra.

**Chỉ số.** FAR (công thức 2.5) là chỉ số chính và luôn được báo cùng Recall của nhãn Đúng. Ngoài ra đề tài báo Precision, Recall, F1 của từng nhãn và Macro-F1 trên bốn nhãn. B0 và B3 không có nhãn Lệch điều kiện nên F1 Lệch của hai hệ này bằng 0. Các khối của P được đo riêng: Recall@k của truy hồi; độ đúng trích xuất, tức tỷ lệ tuyên bố mà mọi trường của bộ thông số được trích đúng, chấm tay trên 50 tuyên bố tập phát triển và 30 tuyên bố tập kiểm tra; Precision và Recall của tách tự động so với tách tay. Cuối cùng là kết quả đầu–cuối khi tách tự động rồi kiểm chứng, và thời gian, chi phí mỗi tuyên bố.

**Thống kê.** Khoảng tin cậy 95% tính bằng bootstrap [27] theo cụm bài quảng cáo: mỗi vòng lấy lại có hoàn lại các bài, kèm mọi tuyên bố của bài, 1000 vòng, seed 2026. Lấy theo cụm vì các tuyên bố của cùng một bài không độc lập với nhau; biến thể cặp tối thiểu được gom vào cụm của bài chứa tuyên bố gốc. FAR của P được so với từng đối chứng bằng kiểm định McNemar chính xác [28] trên các tuyên bố có nhãn chuẩn khác Đúng. Phép so dùng quyết định "gán Đúng hay không": b là số tuyên bố P gán Đúng còn đối chứng không gán Đúng, c là chiều ngược lại. Với họ bốn đối chứng B0–B3, giá trị p được hiệu chỉnh theo Holm [29]. Recall Đúng được kiểm theo kiểu "không kém hơn": đạt khi cận dưới khoảng tin cậy của hiệu (P trừ đối chứng có Recall Đúng cao nhất) lớn hơn −5 điểm phần trăm. Tiêu chí của ba giả thuyết (Bảng 4.4) được ghi trong kế hoạch trước khi chạy tập kiểm tra. Các bảng theo nhóm sản phẩm, hãng và loại biến đổi chỉ để mô tả, không kiểm định, vì mỗi ô ít mẫu. Tỷ lệ trong phân tích lỗi dùng khoảng tin cậy Wilson [30].

## 4.5. Các hệ đối chứng

P được so với bốn đối chứng và hai bản bỏ thành phần, theo Bảng 2 của đề cương. Ba đối chứng B0, B1, B2 dùng LLM ở mức khác nhau, còn B3 là hệ kiểm chứng tiếng Việt đã huấn luyện sẵn:

- **B0** đại diện cho kiểm chứng ba nhãn phổ biến theo cách đặt nhãn của FEVER [2]. LLM nhận tuyên bố và 5 đoạn truy hồi, trả một trong ba nhãn Supported, Refuted, Not enough info, lần lượt ánh xạ sang Đúng, Sai, Chưa đủ thông tin. B0 không bao giờ trả Lệch điều kiện.
- **B1** tách riêng tác động của bộ quyết định. LLM nhận bộ thông số mà P đã trích ở cả hai phía (sau neo nguồn) cùng mục 3–7 của hướng dẫn gán nhãn, rồi gán bốn nhãn. B1 không thấy chữ của tuyên bố hay đoạn tài liệu, nên B1 chỉ khác P ở chỗ LLM kết luận thay cho bộ quyết định A–D và tệp cấu hình.
- **B2** là cách khắc phục chỉ bằng câu lệnh, theo hướng đặt thêm nhãn trung gian như AVeriTeC [3]. LLM nhận tuyên bố, 5 đoạn truy hồi và mục 3–7 của hướng dẫn, gồm định nghĩa bốn nhãn và bốn ví dụ của tập phát triển, rồi gán bốn nhãn.
- **B3** là mô hình `SemViQA/tc-infoxlm-viwikifc` của SemViQA [7], phân loại ba nhãn, được huấn luyện trên ViWikiFC [19]. B3 nhận tuyên bố cùng 5 đoạn ghép lại, cắt ở 256 token; mô hình và cách đưa đoạn được chọn trên tập phát triển. Nhãn được ánh xạ như B0.
- **P−ĐK** và **P−NN** là hai bản bỏ thành phần ở mục 3.10: P−ĐK bỏ đối chiếu điều kiện, P−NN bỏ neo nguồn và kiểm tra đầy đủ. Cả hai dùng chính đầu ra LLM của P.

Trên 109 tuyên bố tập phát triển, Macro-F1 của các hệ là: P 0,930, B1 0,654, B2 0,586, B0 0,383 và B3 0,293. FAR tương ứng của P, B1, B2, B0 là 0/51, 11/51, 14/51 và 40/51. Đề cương còn có đối chứng B4 (LLM mạnh hơn, có chế độ suy luận) làm mốc tham chiếu ở phần mở rộng; đề tài chưa chạy B4.

## 4.6. Kết quả

Mọi số trong mục này đo trên tập kiểm tra, chạy đúng một lần với cấu hình đã khóa trước khi chạy (tag `khoa-cau-hinh`). Tập kiểm tra gồm 8 mẫu sản phẩm của 4 hãng, 64 bài quảng cáo, 216 tuyên bố từ quảng cáo thông thường (gọi tắt là tuyên bố thường) lấy từ 53 bài, và 89 biến thể của tập cặp tối thiểu. Nhãn chuẩn của 216 tuyên bố thường gồm 159 Đúng, 30 Lệch điều kiện, 14 Sai và 13 Chưa đủ thông tin.

Khoảng tin cậy (KTC) 95% tính bằng bootstrap theo cụm bài quảng cáo, 1000 vòng, vì các tuyên bố của cùng một bài không độc lập với nhau. So sánh FAR giữa hai hệ dùng kiểm định McNemar chính xác trên các tuyên bố có nhãn chuẩn khác Đúng; với họ bốn đối chứng B0–B3, giá trị p được hiệu chỉnh Holm. FAR (tỷ lệ chấp nhận nhầm) là tỷ lệ tuyên bố có nhãn chuẩn khác Đúng mà hệ gán Đúng; mẫu số của FAR trên tuyên bố thường là 57.

### 4.6.1. Kết quả chính trên tuyên bố thường

P có FAR thấp nhất trong bảy hệ, nhưng cũng có Macro-F1 thấp nhất (Bảng 4.3). P chỉ chấp nhận nhầm 1 trong 57 tuyên bố không đúng (1,8%), trong khi đối chứng tốt nhất về FAR là B2 chấp nhận nhầm 15 tuyên bố (26,3%). Ngược lại, P chỉ nhận ra 37 trong 159 tuyên bố Đúng (Recall Đúng 23,3%) và đạt Macro-F1 0,278, thấp hơn mọi đối chứng.

**Bảng 4.3.** Kết quả chính trên 216 tuyên bố thường (KTC 95% bootstrap theo cụm bài)

| Hệ | FAR | KTC FAR | Precision Đúng | Recall Đúng | F1 Đúng | F1 Sai | F1 Lệch | F1 Chưa đủ | Macro-F1 | KTC Macro-F1 |
|---|---|---|---|---|---|---|---|---|---|---|
| P | 1,8% (1/57) | 0,0–5,7% | 0,974 | 23,3% | 0,376 | 0,476 | 0,107 | 0,153 | 0,278 | 0,157–0,350 |
| B0 | 57,9% (33/57) | 42,1–74,1% | 0,823 | 96,2% | 0,887 | 0,690 | 0 | 0,357 | 0,483 | 0,386–0,568 |
| B1 | 29,8% (17/57) | 19,4–42,6% | 0,877 | 76,1% | 0,815 | 0,667 | 0,303 | 0,421 | 0,551 | 0,447–0,637 |
| B2 | 26,3% (15/57) | 13,5–41,5% | 0,906 | 90,6% | 0,906 | 0,722 | 0,415 | 0,320 | 0,591 | 0,467–0,710 |
| B3 | 49,1% (28/57) | 34,5–65,7% | 0,818 | 79,2% | 0,805 | 0,414 | 0 | 0,387 | 0,402 | 0,310–0,477 |
| P−ĐK | 47,4% (27/57) | 32,1–62,7% | 0,842 | 90,6% | 0,873 | 0,611 | 0 | 0,229 | 0,428 | 0,336–0,514 |
| P−NN | 3,5% (2/57) | 0,0–8,6% | 0,939 | 19,5% | 0,323 | 0,545 | 0,154 | 0,135 | 0,289 | 0,177–0,367 |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/bang_chinh.csv`. P, B1, P−ĐK, P−NN mỗi hệ có 1 tuyên bố lỗi kỹ thuật (trích xuất trả rỗng hai lần), tính là một nhãn sai.*

Bảng 4.3 cho thấy P chọn cách từ chối kết luận thay vì đoán. P trả Chưa đủ thông tin cho 144/216 tuyên bố (66,7%), trong đó có 99 tuyên bố Đúng. Khi P đã trả Đúng thì gần như chắc chắn đúng: 37 trong 38 lần (Precision Đúng 0,974, cao nhất bảng). Các đối chứng dùng LLM trực tiếp (B0–B2) làm ngược lại: kết luận gần như mọi tuyên bố, nên Recall Đúng cao (76,1–96,2%) nhưng chấp nhận nhầm từ một phần tư đến hơn một nửa số tuyên bố không đúng. Hình 4.1 và Hình 4.2 vẽ lại FAR và Macro-F1 của bảy hệ.

**Hình 4.1.** FAR của bảy hệ trên tuyên bố thường, kèm KTC 95% (`ket_qua/kiem_tra/hinh/chinh/far_theo_he.png`)

**Hình 4.2.** Macro-F1 của bảy hệ trên tuyên bố thường, kèm KTC 95% (`ket_qua/kiem_tra/hinh/chinh/macro_f1_theo_he.png`)

P chấp nhận nhầm ít hơn từng đối chứng với ý nghĩa thống kê. Trên 57 tuyên bố không đúng, không có tuyên bố nào P chấp nhận mà đối chứng từ chối (b = 0 với cả bốn đối chứng), còn số tuyên bố đối chứng chấp nhận mà P từ chối là 32 (B0), 16 (B1), 14 (B2) và 27 (B3). Sau hiệu chỉnh Holm, cả bốn phép so có p < 0,001.

Ma trận nhầm lẫn của P (Hình 4.3) chỉ ra hai kiểu sai chính. Kiểu thứ nhất là trả Chưa đủ thông tin khi nhãn chuẩn là Đúng (99 tuyên bố), Lệch (25) hay Sai (8): tổng cộng 132 trong 159 lỗi. Kiểu thứ hai là trả Lệch cho 23 tuyên bố Đúng. Cả 23 tuyên bố này đến từ năm lỗi về điều kiện, mỗi lỗi lặp lại trong nhiều bài của cùng một mẫu (mục 4.8). Chỉ 1 tuyên bố Lệch bị P nhận thành Đúng; đây là lỗi duy nhất làm FAR của P khác 0.

**Hình 4.3.** Ma trận nhầm lẫn của P và B2 trên tuyên bố thường (`ket_qua/kiem_tra/hinh/chinh/nham_lan_P.png`, `nham_lan_B2.png`)

Kết quả trên tập kiểm tra kém xa tập phát triển. Trên 109 tuyên bố của tập phát triển, P đạt Macro-F1 0,930 và FAR 0/51; B2 đạt 0,586 và FAR 14/51. Như vậy Macro-F1 của P giảm từ 0,930 xuống 0,278, còn của B2 gần như giữ nguyên (0,586 và 0,591). Số trên tập phát triển của P lạc quan, vì luật quyết định và tệp cấu hình được sửa trên chính tập này. Số đó đo trên kết quả trích xuất đã lưu, gọi `gpt-oss-120b` qua Groq; tập kiểm tra gọi cùng mô hình qua Ollama như mục 3.5.1 ghi. Mục 4.9 bàn về khoảng cách này.

### 4.6.2. Kết luận ba giả thuyết

Cả ba giả thuyết đều không đạt, ở cả mức phát biểu của đề cương lẫn mức ý nghĩa thống kê (Bảng 4.4). Tiêu chí của từng mức được ghi trong kế hoạch trước khi chạy tập kiểm tra. Mức "đạt theo phát biểu" so giá trị trên tập kiểm tra; mức "có ý nghĩa thống kê" đòi thêm McNemar sau hiệu chỉnh có p < 0,05 và KTC của hiệu nằm hoàn toàn về phía có lợi cho P. Giả thuyết được kiểm trên tuyên bố thường; kết quả trên tập cặp tối thiểu báo riêng ở mục 4.6.3.

**Bảng 4.4.** Kết luận giả thuyết trên 216 tuyên bố thường

| Giả thuyết | Tiêu chí | Số đo | Đạt theo phát biểu | Có ý nghĩa thống kê |
|---|---|---|---|---|
| H1 (CH1) | FAR(P) thấp hơn từng đối chứng B0–B3 | P 1,8%; B0–B3 từ 26,3% đến 57,9%; McNemar sau Holm p < 0,001 với cả bốn | Phần này đạt | Phần này đạt |
| | Recall Đúng của P không thấp hơn quá 5 điểm phần trăm so với đối chứng có Recall Đúng cao nhất (B0) | P 23,3%, B0 96,2%; hiệu −73,0 điểm, KTC [−79,8; −64,7] | Không đạt | Không đạt |
| | **Kết luận H1** | | **Không đạt** | **Không đạt** |
| H2 (CH2) | F1 Lệch của P cao hơn B1 và B2 | P 0,107; B1 0,303; B2 0,415. Hiệu P − B1: −0,196 [−0,309; −0,063]; P − B2: −0,308 [−0,522; −0,105] | Không đạt | Không đạt |
| H3 (CH3) | FAR(P) thấp hơn FAR(P−NN) | P 1/57, P−NN 2/57; McNemar p = 1,0 (b = 0, c = 1) | Phần này đạt | Không đạt |
| | F1 Lệch của P cao hơn P−NN | P 0,107, P−NN 0,154; hiệu −0,047 [−0,171; 0,070] | Không đạt | Không đạt |
| | **Kết luận H3** | | **Không đạt** | **Không đạt** |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/gia_thuyet.csv`, `mcnemar.csv`.*

**H1 không đạt vì vế Recall Đúng.** Vế về FAR đạt rõ ở cả hai mức: P chấp nhận nhầm ít hơn mọi đối chứng và mọi phép so đều có ý nghĩa. Nhưng H1 còn đòi P không đánh đổi quá nhiều tuyên bố Đúng, và P đánh đổi rất nhiều: Recall Đúng thấp hơn B0 73,0 điểm phần trăm, xa ngưỡng 5 điểm.

**H2 không đạt và kết quả đi ngược giả thuyết.** P phát hiện Lệch điều kiện kém hơn cả hai đối chứng dùng LLM trực tiếp, và KTC của cả hai hiệu nằm hoàn toàn dưới 0. Nghĩa là B1 và B2 phát hiện Lệch tốt hơn P với mức chắc chắn thống kê.

**H3 không đạt.** P có FAR thấp hơn P−NN một tuyên bố (1/57 so với 2/57), nhưng chênh lệch này không có ý nghĩa (p = 1,0). F1 Lệch của P còn thấp hơn P−NN, dù KTC của hiệu chứa 0. Trên tập kiểm tra, việc bỏ neo nguồn không làm P tệ đi một cách đo được.

Kết luận không đổi khi đổi cách hiểu ở một số nhãn chuẩn. Bước 37 chấm lại theo cách người đọc hiểu cho 7 tuyên bố có nhãn phụ thuộc cách hiểu, và theo hai mặc định thay thế của tệp cấu hình (zoom kỹ thuật số, chế độ nguồn điện thấp); mỗi phép đổi chỉ đổi từ 0 đến 5 nhãn. Ở mọi bản, P vẫn có FAR thấp nhất, Macro-F1 thấp nhất, và cả ba giả thuyết vẫn không đạt (`ket_qua/kiem_tra/bang/do_nhay_nguoi_doc.csv`). Phép đổi mạnh hơn, đổi mọi nhãn có ghi chú cách hiểu mặc định (144/216 nhãn) thành Chưa đủ thông tin, thì đảo thứ hạng: P có Macro-F1 cao nhất (0,288) và FAR 10,6%, còn B2 có FAR 65,0%. Phép đổi này là cận trên, không phải cách chấm của đề tài, nhưng cho thấy thứ hạng Macro-F1 phụ thuộc mạnh vào giả định cách hiểu thông thường.

### 4.6.3. Tập cặp tối thiểu

Trên tập cặp tối thiểu, P vẫn có FAR thấp nhất nhưng bắt được ít biến thể Lệch (Bảng 4.5). P chấp nhận nhầm 1 trong 82 biến thể không đúng (1,2%), bằng P−NN và thấp hơn B2 (7,3%). P gán Lệch rất chính xác: 12 trong 13 lần gán Lệch là đúng (Precision Lệch 0,92). Nhưng P chỉ bắt được 12 trong 50 biến thể Lệch; 37 biến thể Lệch còn lại P trả Chưa đủ thông tin.

**Bảng 4.5.** Kết quả trên 89 biến thể của tập cặp tối thiểu (37 cụm)

| Hệ | FAR | Recall Đúng | Macro-F1 | F1 Lệch | KTC F1 Lệch |
|---|---|---|---|---|---|
| P | 1,2% (1/82) | 2/7 | 0,335 | 0,381 | 0,226–0,537 |
| B0 | 26,8% (22/82) | 7/7 | 0,260 | 0 | |
| B1 | 11,0% (9/82) | 4/7 | 0,503 | 0,729 | 0,614–0,826 |
| B2 | 7,3% (6/82) | 3/7 | 0,598 | 0,778 | 0,706–0,854 |
| B3 | 54,9% (45/82) | 6/7 | 0,223 | 0 | |
| P−ĐK | 41,5% (34/82) | 7/7 | 0,418 | 0,387 | 0,209–0,556 |
| P−NN | 1,2% (1/82) | 2/7 | 0,343 | 0,333 | 0,145–0,509 |

| F1 Lệch theo loại biến đổi | Số biến thể Lệch | P | B1 | B2 |
|---|---|---|---|---|
| Bỏ điều kiện | 7 | 0 | 0,333 | 0,533 |
| Đổi điều kiện | 19 | 0,417 | 0,812 | 0,774 |
| Đổi kiểu giá trị | 16 | 0,400 | 0,857 | 0,933 |
| Đổi bộ phận | 7 | 0,600 | 0,667 | 0,769 |

*Nguồn: `ket_qua/kiem_tra/bang/cap_toi_thieu/bang_chinh.csv`, `loai_bien_doi.csv`. Biến thể "đổi giá trị" (29) có nhãn chuẩn chủ yếu là Sai nên không có dòng F1 Lệch.*

Tập cặp tối thiểu được dựng để mỗi biến thể chỉ khác tuyên bố gốc ở một chỗ, nên bảng này cho thấy rõ chỗ yếu của P. Với biến thể bỏ điều kiện, P không bắt được biến thể nào. Với biến thể đổi điều kiện, phép biến đổi thường đưa vào một cụm điều kiện mới ("khi ngâm ở độ sâu 3 m", "bơi ở biển", "phát trực tuyến"). Tệp cấu hình không có cụm đó, nên P không xác định được điều kiện của tuyên bố và trả Chưa đủ thông tin thay vì Lệch. So với B2, P có FAR thấp hơn nhưng chênh lệch không có ý nghĩa (b = 1, c = 6, p sau Holm 0,125); so với B0, B1 và B3 thì có ý nghĩa.

### 4.6.4. Theo nhóm sản phẩm, hãng, LLM sinh và chế độ sinh

P tệ nhất ở đồng hồ và ở hai hãng có sản phẩm hoàn toàn mới so với tập phát triển (Bảng 4.6). Macro-F1 của P trên 45 tuyên bố đồng hồ chỉ 0,082, so với 0,491 của B2. Theo hãng, P đạt 0,381 với Xiaomi nhưng chỉ 0,104 với OPPO và 0,105 với Samsung. Tập phát triển không có mẫu nào của OPPO, và chỉ có tai nghe của Samsung; điện thoại và đồng hồ Samsung của tập kiểm tra đều là loại sản phẩm mới của hãng này.

**Bảng 4.6.** Kết quả của P và B2 theo nhóm (mô tả, không kiểm định)

| Chiều | Giá trị | n | FAR của P | Macro-F1 của P | FAR của B2 | Macro-F1 của B2 |
|---|---|---|---|---|---|---|
| Nhóm | Điện thoại | 110 | 0/26 | 0,298 | 9/26 | 0,645 |
| | Tai nghe | 61 | 1/27 | 0,287 | 5/27 | 0,488 |
| | Đồng hồ | 45 | 0/4 | 0,082 | 1/4 | 0,491 |
| Hãng | Apple | 41 | 0/10 | 0,258 | 1/10 | 0,582 |
| | OPPO | 42 | 0/11 | 0,104 | 7/11 | 0,467 |
| | Samsung | 57 | 0/7 | 0,105 | 1/7 | 0,823 |
| | Xiaomi | 76 | 1/29 | 0,381 | 6/29 | 0,555 |
| LLM sinh | gemini-3.6-flash | 93 | 0/12 | 0,097 | 6/12 | 0,343 |
| | gpt-oss-120b | 123 | 1/45 | 0,326 | 9/45 | 0,594 |
| Chế độ sinh | Chỉ tên sản phẩm | 36 | 0/25 | 0,339 | 2/25 | 0,623 |
| | Tên kèm thông số | 180 | 1/32 | 0,138 | 13/32 | 0,374 |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/theo_nhom.csv`. Mẫu số FAR ở nhiều nhóm nhỏ (4 đến 12), nên các số này chỉ để mô tả.*

Khoảng cách theo hãng khớp với dự đoán ghi trước khi chạy tập kiểm tra. Khi khóa cấu hình, đề tài đã dự đoán độ bao phủ của tệp cấu hình với OPPO và Samsung thấp hơn các hãng còn lại, vì cách viết trên trang điện thoại OPPO, điện thoại và đồng hồ Samsung chưa có trong tập phát triển (`data/cau_hinh/bao_phu_dieu_kien.md`, mục 7). Kết quả đúng hướng: tỷ lệ tuyên bố ra Chưa đủ thông tin do điều kiện lạ là 35,1% với Samsung và 23,8% với OPPO, so với 11,8% với Xiaomi và 9,8% với Apple (`ket_qua/kiem_tra/bang/chinh/bao_phu.csv`). Ở chiều chế độ sinh, cả bảy hệ đều có Macro-F1 thấp hơn trên tuyên bố có thông số. Lý do chủ yếu nằm ở cách tính: nhóm này không có tuyên bố Sai nào (mục 4.6.8), nên F1 của nhãn Sai bằng 0 với mọi hệ và Macro-F1 của nhóm tối đa chỉ 0,75. Vì vậy chỉ nên so các hệ với nhau trong cùng một nhóm, không so một hệ giữa hai nhóm.

### 4.6.5. Truy hồi, trích xuất và tách tuyên bố tự động

Truy hồi không phải nguồn lỗi đáng kể, nhưng trích xuất trên tập kiểm tra kém hơn hẳn tập phát triển (Bảng 4.7). Với 212/216 tuyên bố có bằng chứng chuẩn, BM25 đưa ít nhất một đoạn bằng chứng vào top 5 ở 99,1% tuyên bố (Hình 4.4). Ngược lại, độ đúng trích xuất phía tài liệu (mọi trường của bộ thông số đều đúng) chỉ 21,4%, so với 72,7% ở tập phát triển.

**Bảng 4.7.** Truy hồi, độ đúng trích xuất và tách tuyên bố tự động

| Phần | Số đo | Tập kiểm tra | Tập phát triển |
|---|---|---|---|
| Truy hồi BM25, tách âm tiết | Recall@1 | 87,3% | |
| | Recall@3 | 99,1% | |
| | Recall@5 (k đã khóa) | 99,1% | |
| | Recall@8 | 99,5% | |
| Trích xuất của P, cả bộ thông số đúng | Phía tuyên bố | 19/30 (63,3%) | 41/50 (82,0%) |
| | Phía tài liệu | 6/28 (21,4%) | 32/44 (72,7%) |
| Trích xuất của P−NN, cả bộ thông số đúng | Phía tuyên bố | 17/30 (56,7%) | |
| | Phía tài liệu | 7/28 (25,0%) | |
| Tách tuyên bố tự động | Precision | 90,2% | 89,4% |
| | Recall | 85,6% | 92,7% |

**Hình 4.4.** Recall@k của BM25 trên tuyên bố thường của tập kiểm tra (`ket_qua/kiem_tra/hinh/chinh/recall_k.png`)

*Nguồn: `ket_qua/kiem_tra/bang/chinh/recall_k.csv`, `tach_tu_dong.csv`; `ket_qua/kiem_tra/do_dung_trich_xuat/`. Độ đúng trích xuất chấm trên 30 tuyên bố chọn ngẫu nhiên phân tầng theo mẫu; phía tài liệu không chấm 2 tuyên bố có đoạn bằng chứng nằm ngoài top 5 (tính 2 tuyên bố này là bỏ sót thì P đạt 6/30).*

Trích xuất phía tài liệu sai chủ yếu ở điều kiện. Theo từng trường, P đúng giá trị ở 25/28 phiếu tài liệu nhưng chỉ đúng phần điều kiện ở 6/28. Hai kiểu sai lặp lại nhiều nhất là bỏ sót điều kiện hãng ghi rõ (zoom kỹ thuật số, dung lượng điển hình, chống ồn bật hay tắt, bộ phận của tai nghe) và đưa tiêu đề hay nhãn dòng vào điều kiện ("Độ bền", "Thời gian phát lại Video (Giờ)"). Phía tuyên bố, 3/4 lỗi giá trị là tuyên bố sạc nhanh mà P lấy số phút sạc làm giá trị. Đáp án trích xuất của tập kiểm tra do Opus soạn nháp, người thực hiện dò lại đủ 30 tuyên bố và không sửa ô nào; giới hạn này ghi ở mục 4.10.

Tách tuyên bố tự động giữ được chất lượng của tập phát triển về Precision, còn Recall giảm 7,1 điểm. Đồng hồ có Recall thấp nhất (68,9%).

### 4.6.6. Kết quả đầu–cuối

Khi tách tuyên bố tự động thay cho tách tay, P gần như không tệ thêm trên các tuyên bố tách được, nhưng tuyên bố bị sót làm FAR theo cách nhìn của người dùng tăng mạnh (Bảng 4.8). Bước tách tự động ra 205 tuyên bố từ 64 bài; 185 tuyên bố ghép được với tuyên bố tách tay theo quy tắc ghép một đối một (cùng bài, cùng thuộc tính, cùng giá trị sau chuẩn hóa) và nhận nhãn chuẩn của tuyên bố tách tay. Khi một tuyên bố có nhiều ứng viên, phép ghép chọn cách ghép có nhiều cặp nhất, rồi ưu tiên cặp có câu gốc trong bài giống nhau nhất; nhờ vậy, ở bài có hai câu cùng con số (như "Zoom 100x" và "Zoom kỹ thuật số lên đến 100x"), tuyên bố tự động không nhận nhầm nhãn của câu kia. Phép ghép không xét điều kiện, và đây là chủ ý. Nhãn chuẩn là nhãn của câu trong bài. Nếu máy tách đúng câu nhưng làm rơi điều kiện (chẳng hạn "zoom quang học 3x" thành "zoom 3x"), đó là lỗi của hệ đầu–cuối và cần được chấm; bắt cùng điều kiện sẽ loại các cặp này và che lỗi đó.

**Bảng 4.8.** Kết quả đầu–cuối của P trên quảng cáo của tập kiểm tra

| Bản | n | FAR | Recall Đúng | Macro-F1 (KTC) |
|---|---|---|---|---|
| Tách tự động, 185 cặp ghép được | 185 | 6,4% (3/47) | 27/138 | 0,271 (0,156–0,349) |
| Tách tay, cùng 185 tuyên bố | 185 | 2,1% (1/47) | 30/138 | 0,272 (0,135–0,350) |
| Tách tự động, tính cả 31 tuyên bố bị sót là không cảnh báo | 216 | 22,8% (13/57) | 48/159 | 0,286 (0,180–0,362) |

*Nguồn: `ket_qua/kiem_tra/bang/dau_cuoi/dau_cuoi.csv`.*

Trên 185 cặp, Macro-F1 của P gần như bằng nhau khi tách tay và tách tự động (0,272 và 0,271). Rủi ro chính khi dùng thật là tuyên bố bị sót: 31 tuyên bố tách tay không được tách tự động, trong đó 10 tuyên bố có nhãn khác Đúng. Nếu coi tuyên bố bị sót là tuyên bố P không cảnh báo, FAR tăng lên 22,8%. Hai trong số này là câu "Zoom 100x" nhãn Lệch của hai bài Galaxy S25 Ultra: máy chỉ tách câu "Zoom kỹ thuật số" cùng con số trong bài, nên câu thiếu điều kiện, đúng loại câu cần cảnh báo, không được kiểm. Giới hạn còn lại của cách chấm là câu gốc do máy chép lại có thể sai vài chữ, nên khi hai câu trong bài rất giống nhau, phép ghép vẫn có thể chọn nhầm. Chương 5 dùng lại kết quả này khi đánh giá tính năng trên CopyPro.

### 4.6.7. Thời gian và chi phí

P chậm và tốn hơn các đối chứng dùng LLM trực tiếp, nhưng vẫn ở mức dùng được cho một bài quảng cáo (Bảng 4.9). Mỗi tuyên bố, P cần trung bình 10,4 giây và 0,0033 USD, vì P gọi LLM trích xuất từ tuyên bố và từ 5 đoạn tài liệu. B1 và B2 cần khoảng 4 giây và 0,003 USD. Mỗi bài quảng cáo, P cần khoảng 42 giây và 0,013 USD.

**Bảng 4.9.** Thời gian và chi phí mỗi tuyên bố (`gpt-oss:120b`, giá 0,15 và 0,60 USD mỗi triệu token vào và ra)

| Hệ | Giây, trung bình (trung vị) | Token | USD |
|---|---|---|---|
| P (trích xuất) | 10,4 (9,7) | 9.159 | 0,0033 |
| B0 | 2,7 (2,6) | 1.927 | 0,0005 |
| B1 | 3,9 (3,5) | 16.254 | 0,0027 |
| B2 | 4,3 (4,1) | 16.271 | 0,0028 |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/chi_phi.csv`. Bộ quyết định của P chạy bằng Python, thời gian không đáng kể so với lời gọi LLM.*

### 4.6.8. Tỷ lệ Lệch điều kiện và Sai theo chế độ sinh

Khi không có thông số trong yêu cầu, LLM sinh quảng cáo hay viết sai con số; khi có thông số, LLM giữ đúng con số nhưng hay bỏ điều kiện (Bảng 4.10). Trên 36 tuyên bố sinh chỉ từ tên sản phẩm, 14 tuyên bố có nhãn Sai (38,9%). Trên 180 tuyên bố sinh từ tên kèm đoạn thông số, không tuyên bố nào Sai, nhưng 27 tuyên bố Lệch điều kiện (15,0%). Hình 4.5 vẽ hai tỷ lệ này.

**Bảng 4.10.** Tỷ lệ tuyên bố Lệch điều kiện và Sai theo nhãn chuẩn (KTC 95% bootstrap theo cụm bài)

| Chiều | Giá trị | n | Lệch | KTC Lệch | Sai | KTC Sai |
|---|---|---|---|---|---|---|
| Chế độ sinh | Chỉ tên sản phẩm | 36 | 8,3% (3) | 0,0–18,9% | 38,9% (14) | 20,6–57,2% |
| | Tên kèm thông số | 180 | 15,0% (27) | 9,6–21,5% | 0% (0) | |
| LLM sinh | gemini-3.6-flash | 93 | 12,9% (12) | 6,2–21,8% | 0% (0) | |
| | gpt-oss-120b | 123 | 14,6% (18) | 8,2–21,2% | 11,4% (14) | 4,8–21,0% |
| Loại bài | Mô tả sản phẩm | 64 | 9,4% (6) | 1,5–19,3% | 7,8% (5) | 1,4–19,5% |
| | Trang giới thiệu | 86 | 17,4% (15) | 10,2–24,8% | 5,8% (5) | 0,0–15,1% |
| | Bài mạng xã hội | 66 | 13,6% (9) | 4,4–23,3% | 6,1% (4) | 0,0–15,9% |
| Chế độ × LLM | Chỉ tên, gemini | 8 | 25,0% (2) | 0,0–57,1% | 0% (0) | |
| | Chỉ tên, gpt-oss | 28 | 3,6% (1) | 0,0–12,5% | 50,0% (14) | 29,6–70,8% |
| | Có thông số, gemini | 85 | 11,8% (10) | 4,6–20,3% | 0% (0) | |
| | Có thông số, gpt-oss | 95 | 17,9% (17) | 10,5–26,1% | 0% (0) | |
| Cả tập | | 216 | 13,9% (30) | 9,0–19,1% | 6,5% (14) | 2,6–11,6% |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/ty_le_lech_sai_theo_chieu.csv`, `ty_le_theo_che_do.csv`.*

**Hình 4.5.** Tỷ lệ Lệch điều kiện và Sai theo hai chế độ sinh (`ket_qua/kiem_tra/hinh/chinh/ty_le_che_do.png`)

Cả 14 tuyên bố Sai đến từ gpt-oss-120b ở chế độ chỉ tên sản phẩm: một nửa số tuyên bố gpt-oss viết khi không có thông số là sai con số. Gemini ở cùng chế độ không viết sai con số nào, vì gemini gần như tránh nêu con số khi không có thông số. Trong 16 bài gemini sinh chỉ từ tên, chỉ 6 bài có tuyên bố thông số, tổng cộng 8 tuyên bố. Với gpt-oss, 15/16 bài có tuyên bố thông số, tổng cộng 28 tuyên bố. Các tuyên bố Sai tập trung ở dung lượng pin, thời lượng pin và công suất sạc.

Lệch điều kiện chủ yếu là bỏ điều kiện. Trong 30 tuyên bố Lệch, 25 tuyên bố bỏ điều kiện mà hãng ghi kèm con số, 3 tuyên bố đổi điều kiện, 1 tuyên bố đổi kiểu giá trị và 1 tuyên bố đổi bộ phận. Thuộc tính hay bị bỏ điều kiện nhất là thời lượng pin (10 tuyên bố, ví dụ bỏ "kèm hộp sạc" hay "tắt chống ồn"), sạc nhanh (6), dung lượng pin (4, bỏ kiểu định mức) và zoom (4, bỏ "kỹ thuật số"). Theo loại bài, trang giới thiệu có tỷ lệ Lệch cao nhất (17,4%), nhưng KTC của ba loại bài chồng lên nhau, nên chưa thể nói loại bài nào khiến LLM bỏ điều kiện nhiều hơn.

## 4.7. Phân tích thành phần

Đối chiếu điều kiện là thành phần giữ FAR của P thấp; neo nguồn không có đóng góp đo được trên tập kiểm tra (Bảng 4.11). Bỏ bước đối chiếu điều kiện (P−ĐK) làm FAR tăng từ 1,8% lên 47,4% trên tuyên bố thường và từ 1,2% lên 41,5% trên tập cặp tối thiểu. Bỏ neo nguồn (P−NN) gần như không đổi gì trên tập kiểm tra, trong khi ở tập phát triển việc bỏ neo nguồn làm Macro-F1 giảm từ 0,930 xuống 0,790.

**Bảng 4.11.** Phân tích thành phần: P, P−ĐK, P−NN

| Tập | Hệ | FAR | Recall Đúng | F1 Lệch | Macro-F1 |
|---|---|---|---|---|---|
| Tuyên bố thường, tập kiểm tra | P | 1,8% (1/57) | 23,3% | 0,107 | 0,278 |
| | P−ĐK | 47,4% (27/57) | 90,6% | 0 | 0,428 |
| | P−NN | 3,5% (2/57) | 19,5% | 0,154 | 0,289 |
| Cặp tối thiểu, tập kiểm tra | P | 1,2% (1/82) | 2/7 | 0,381 | 0,335 |
| | P−ĐK | 41,5% (34/82) | 7/7 | 0,387 | 0,418 |
| | P−NN | 1,2% (1/82) | 2/7 | 0,333 | 0,343 |
| Tuyên bố thường, tập phát triển | P | 0/51 | | | 0,930 |
| | P−ĐK | 35/51 | | | 0,493 |
| | P−NN | 1/51 | | | 0,790 |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/bang_chinh.csv`, `cap_toi_thieu/bang_chinh.csv`; tập phát triển: `scripts/do_p_phat_trien.py` (nhật ký 16/12).*

Đối chiếu điều kiện chặn đúng kiểu lỗi mà nó được thiết kế để chặn. Không có bước này, P−ĐK chỉ so con số, nên con số đúng ở một điều kiện khác cũng được nhận là Đúng; vì thế F1 Lệch của P−ĐK bằng 0 trên tuyên bố thường. McNemar giữa P và P−ĐK cho b = 0, c = 26 trên tuyên bố thường và b = 0, c = 33 trên tập cặp tối thiểu: mọi tuyên bố P−ĐK từ chối đúng thì P cũng từ chối. Cái giá là Recall Đúng giảm từ 90,6% xuống 23,3%, vì P từ chối cả những tuyên bố có điều kiện mà P không hiểu được.

Neo nguồn không giúp được trên tập kiểm tra vì lỗi trích xuất ở đây là chữ có thật trong tài liệu nhưng bị đặt sai chỗ. Neo nguồn chỉ bỏ được giá trị hay cụm điều kiện không xuất hiện trong văn bản, tức là phần LLM tự thêm. Ở tập kiểm tra, các cụm thừa phổ biến nhất là tiêu đề, câu hỏi của mục hỏi đáp và tên thuộc tính; các cụm này có trong văn bản nên qua được neo nguồn (mục 4.8). Độ đúng trích xuất của P và P−NN vì vậy gần bằng nhau (Bảng 4.7).

## 4.8. Phân tích lỗi

Khoảng hai phần ba lỗi của P bắt đầu ở bước trích xuất, một phần tư ở tệp cấu hình chưa bao phủ, và không lỗi nào do truy hồi hay tách tuyên bố (Bảng 4.12). P sai ở 159/216 tuyên bố thường. Từ đó, đề tài chọn ngẫu nhiên 60 lỗi (seed 20261217) và đọc đủ nhãn chuẩn, đầu ra và dấu vết quyết định của P, 5 đoạn truy hồi và các trường trích xuất ở cả hai phía. Nguồn gốc của một lỗi là bước mà nếu chỉ sửa bước đó thì P có thể ra đúng nhãn. Lỗi do tệp cấu hình được xếp riêng: LLM đã trả đúng cụm chữ, nhưng tệp cấu hình không có cụm đó nên bộ quyết định không hiểu được điều kiện.

**Bảng 4.12.** Nguồn gốc của 60 lỗi của P (chọn ngẫu nhiên từ 159 lỗi; KTC 95% Wilson)

| Nguồn gốc | Số lỗi | Tỷ lệ | KTC 95% |
|---|---|---|---|
| Tách tuyên bố | 0 | 0% | 0–6,0% |
| Truy hồi | 0 | 0% | 0–6,0% |
| Trích xuất | 39 | 65,0% | 52,4–75,8% |
| Quyết định: tệp cấu hình chưa bao phủ | 16 | 26,7% | 17,1–39,0% |
| Quyết định: luật quyết định | 5 | 8,3% | 3,6–18,1% |
| Nhãn chuẩn | 0 | 0% | 0–6,0% |

| Nhóm lỗi | Số lỗi |
|---|---|
| Tiêu đề, tên thuộc tính hay câu hỏi bị lấy làm điều kiện | 17 |
| Điều kiện trích sai hoặc bỏ sót | 16 |
| Cụm điều kiện thật chưa có trong tệp cấu hình | 14 |
| Bộ đọc giá trị chưa nhận đơn vị hay mã ("ngày", IP69) | 3 |
| Kiểu giá trị mặc định không dùng để loại mục | 3 |
| Số ghi kèm đơn vị ("3x") | 2 |
| Thuộc tính có nhiều mức bị coi là tài liệu mâu thuẫn | 2 |
| Củ sạc đi kèm chưa ghi được trong tệp cấu hình | 2 |
| Nhầm vai giá trị và điều kiện khi trích | 1 |

*Nguồn: `ket_qua/kiem_tra/phan_tich_loi/phan_loai_60.csv`, `ket_qua/kiem_tra/bang/phan_tich_loi.csv`.*

Xét theo kiểu lỗi, 55/60 lỗi là sai điều kiện và 5/60 là thiếu bằng chứng; không có lỗi sai sản phẩm hay sai phiên bản. Phía gây lỗi chủ yếu là tài liệu (40 lỗi), sau đó là tuyên bố (19 lỗi). Trên toàn bộ 159 lỗi, chỉ 1 lỗi có top 5 không chứa đoạn bằng chứng nào của nhãn chuẩn, khớp với Recall@5 99,1% ở mục 4.6.5.

Nhóm lỗi lớn nhất là LLM đưa chữ không phải điều kiện vào điều kiện. LLM ghi tiêu đề nhóm ("Độ bền", "Pin dung lượng lớn"), tên thuộc tính, câu hỏi của mục hỏi đáp hay tên tính năng vào trường điều kiện khác. Thiết kế của P chặn mọi cụm điều kiện không hiểu được (dòng D1a) để không kết luận khi chưa biết điều kiện, nên mỗi cụm thừa như vậy biến một tuyên bố Đúng thành Chưa đủ thông tin. Nhóm thứ hai là trích sai điều kiện, gồm cả trường hợp làm P gán Lệch cho tuyên bố Đúng.

Năm trường hợp sau minh họa các nhóm lỗi chính.

1. **Câu hỏi bị lấy làm điều kiện.** Tuyên bố "Galaxy S25 Ultra có dung lượng pin 5000 mAh" đúng với tài liệu ("Dung lượng pin (mAh, Typical) 5000"). Truy hồi lấy đủ đoạn, LLM trích đúng 5000 mAh, nhưng ghi câu hỏi "Pin Galaxy S25 Ultra sử dụng được bao lâu?" làm điều kiện của mục tài liệu. P dừng ở D1a và trả Chưa đủ thông tin.
2. **Điều kiện trích nhầm làm P gán Lệch cho tuyên bố Đúng.** Tuyên bố "OPPO Find X8 sạc nhanh SuperVOOC 80W" đúng với tài liệu ("sạc có dây SuperVOOC 80W hoặc sạc không dây AirVOOC 50W", trong hộp có củ sạc). LLM gắn "bộ tiếp hợp 50W, sạc không dây" cho mục 80W. P kết luận 80W chỉ đạt với bộ tiếp hợp khác đồ trong hộp và trả Lệch. Lỗi này lặp lại ở 8 tuyên bố của cùng mẫu, vì nhiều bài nói cùng một ý.
3. **Tệp cấu hình chưa có cách viết của hãng mới.** Tuyên bố "AirPods Pro 3 có thời lượng pin lên đến 8 giờ nghe liên tục khi bật Chủ Động Khử Tiếng Ồn" đúng với tài liệu. Tệp cấu hình có "khử tiếng ồn chủ động" nhưng không có thứ tự chữ của Apple, nên cụm không được hiểu và P trả Chưa đủ thông tin.
4. **Luật quyết định với thuộc tính nhiều mức.** Tài liệu Redmi Note 14 Pro+ ghi "thu phóng quang học 2X và 4X". LLM trích đúng cả hai mục, nhưng luật D1b coi hai giá trị khác nhau ở cùng điều kiện là tài liệu mâu thuẫn. Với zoom, hai mức là hai ống kính chứ không phải mâu thuẫn; đặc tả chưa phân biệt thuộc tính một giá trị với thuộc tính liệt kê nhiều mức.
5. **Lỗi chấp nhận nhầm duy nhất.** Tuyên bố "Redmi Buds 6 Pro có thời lượng pin 36 giờ cùng hộp sạc" có nhãn chuẩn Lệch, vì hãng đo 36 giờ khi tắt chống ồn. Điều kiện này nằm ở một chú thích riêng; LLM trích mục 36 giờ không kèm điều kiện đó, và cụm "tắt chức năng chống ồn" cũng chưa có trong tệp cấu hình. Vì thế cách hiểu mặc định (bật chống ồn) không được dùng và P trả Đúng.

Không lỗi nào có nguồn gốc chính là nhãn chuẩn, và đề tài không sửa nhãn nào. Trong 60 lỗi, có 5 lỗi mà nhãn chuẩn phụ thuộc cách hiểu mặc định; nếu đổi theo cách người đọc hiểu thì tối đa 3 lỗi trong số đó thành đúng. Số này nhỏ và không đổi kết luận của Bảng 4.12. Phân tích cũng tìm thấy một chỗ tài liệu tự mâu thuẫn: trang OPPO Find X8 ghi 5630 mAh là giá trị định mức ở bảng thông số chính nhưng là dung lượng tiêu chuẩn ở trang bổ sung. Nhãn chuẩn theo trang chính, đúng quy tắc QT5 của hướng dẫn gán nhãn.

## 4.9. Thảo luận

### 4.9.1. P đổi độ phủ lấy độ an toàn

Kết quả quan trọng nhất là P gần như không chấp nhận nhầm, nhưng từ chối kết luận ở hai phần ba số tuyên bố. Câu hỏi nghiên cứu CH1 hỏi liệu tách đọc và kết luận có giảm được tỷ lệ chấp nhận nhầm hay không. Câu trả lời là có, và rất rõ: FAR 1,8% so với ít nhất 26,3% của các đối chứng, mọi phép so đều có ý nghĩa. Nhưng H1 không đạt, vì đề cương đặt thêm điều kiện P không được đánh đổi quá nhiều tuyên bố Đúng, và P đã đánh đổi 76,7% số tuyên bố Đúng.

Hai đặc điểm này đi cùng nhau vì cùng một nguyên tắc thiết kế. P chỉ kết luận khi đã xác định được điều kiện của tuyên bố và của mục tài liệu (mục 3.8). Khi gặp cụm điều kiện không hiểu được, P trả Chưa đủ thông tin thay vì đoán. Trên tập phát triển, tệp cấu hình hiểu được gần hết các cụm, nên nguyên tắc này hiếm khi bị kích hoạt; trên tập kiểm tra thì ngược lại.

Với CopyPro, đặc điểm này có ý nghĩa thực tế. Khi P trả Đúng, tuyên bố gần như chắc chắn đúng (37/38), nên người viết có thể bỏ qua các tuyên bố này. Khi P trả Sai, 5 trong 7 lần là đúng. Khi P trả Lệch, tín hiệu còn rất nhiễu: chỉ 3 trong 26 lần là đúng, vì năm lỗi về điều kiện lặp lại trong nhiều bài. Phần lớn tuyên bố còn lại P trả Chưa đủ thông tin, nghĩa là P chưa thay được người duyệt mà chỉ thu hẹp phần người duyệt phải đọc. Một hệ như B2 kết luận được nhiều hơn, nhưng cứ bốn tuyên bố không đúng thì nhận nhầm một, và người dùng không biết đó là tuyên bố nào.

### 4.9.2. P chưa phát hiện Lệch điều kiện tốt hơn LLM trực tiếp

Câu trả lời cho CH2 là không: ở tập kiểm tra, P phát hiện Lệch điều kiện kém hơn B1 và B2 với mức chắc chắn thống kê. Nguyên nhân nằm ở chỗ P cần biết điều kiện là gì mới gán được Lệch. Ở tuyên bố thường, khi điều kiện của tài liệu không được hiểu, P trả Chưa đủ thông tin (25/30 tuyên bố Lệch). Ở tập cặp tối thiểu, các phép đổi điều kiện đưa vào cụm mới mà tệp cấu hình không có, nên P cũng trả Chưa đủ thông tin.

Khi P đã gán Lệch trên tập cặp tối thiểu thì gần như luôn đúng (Precision Lệch 0,92). Điều này cho thấy cách đối chiếu điều kiện của P đúng về nguyên tắc; chỗ thiếu là độ bao phủ của tệp cấu hình. Trước khi chạy tập kiểm tra, đề tài đã đo độ bao phủ trên 3 trang sản phẩm chưa dùng để viết luật: tệp cấu hình nhận ra 46,4% số cụm điều kiện, dưới mức 80% mà kế hoạch đặt ra (Bước 16). Kết quả trên tập kiểm tra là hệ quả đã thấy trước của con số này.

Trên tuyên bố thường, F1 Lệch của P còn bị kéo xuống bởi 23 tuyên bố Đúng bị gán Lệch. Các tuyên bố này không phải 23 lỗi độc lập mà là năm lỗi về điều kiện, mỗi lỗi lặp lại trong nhiều bài của cùng một mẫu (mục 4.8). Đây cũng là lý do KTC được tính theo cụm bài: số tuyên bố lớn hơn số quan sát độc lập.

### 4.9.3. Neo nguồn có ích trên tập phát triển nhưng không trên tập kiểm tra

CH3 hỏi về đóng góp của neo nguồn, và trên tập kiểm tra câu trả lời là không đo được. Trên tập phát triển, bỏ neo nguồn làm Macro-F1 giảm 0,140 điểm (0,930 xuống 0,790), vì ở đó LLM có tự thêm giá trị và cụm không có trong văn bản. Trên tập kiểm tra, lỗi trích xuất phổ biến nhất là chữ có thật trong văn bản nhưng không phải điều kiện. Neo nguồn kiểm "chữ này có trong đoạn không", nên không bắt được kiểu lỗi này. Muốn bắt được, phép kiểm phải xét vai trò của cụm chữ (tiêu đề, câu hỏi, tên thuộc tính) chứ không chỉ sự có mặt của nó.

### 4.9.4. Vì sao tập kiểm tra khác xa tập phát triển

Khoảng cách từ 0,930 xuống 0,278 cho thấy luật và tệp cấu hình của P không khái quát sang mẫu và hãng mới. Ba quan sát ủng hộ cách giải thích này. Thứ nhất, P tệ nhất ở điện thoại OPPO, điện thoại và đồng hồ Samsung, các loại sản phẩm không có trong tập phát triển, đúng như dự đoán ghi trước khi chạy (mục 4.6.4). Thứ hai, B2 đọc thẳng đoạn tài liệu, không dùng tệp cấu hình, và giữ Macro-F1 gần như nguyên giữa hai tập (0,586 và 0,591). Thứ ba, độ đúng trích xuất phía tài liệu giảm từ 72,7% xuống 21,4%, chủ yếu ở trường điều kiện: trang của hãng mới có bố cục khác (mục hỏi đáp, bảng nhiều cột, chú thích tách rời), trong khi câu lệnh trích xuất và các luật kiểm sau trích xuất được viết dựa trên trang của tập phát triển.

So P với B1 tách được phần nào của khoảng cách đến từ bước kết luận. B1 nhận đúng bộ thông số P đã trích, nhưng để LLM kết luận thay cho bộ quyết định và tệp cấu hình. Macro-F1 của B1 giảm từ 0,654 xuống 0,551, ít hơn nhiều so với P. Như vậy, với cùng đầu vào trích xuất, LLM kết luận trên mẫu mới tốt hơn bộ quyết định dựa trên tệp cấu hình; đổi lại, B1 chấp nhận nhầm 17/57 tuyên bố, còn P chỉ 1/57.

Tập kiểm tra cũng lệch về nhãn Đúng hơn tập phát triển (73,6% so với 53,2%). Vì P mất điểm chủ yếu ở tuyên bố Đúng, phân bố này làm Macro-F1 của P thấp hơn so với một tập cân bằng hơn.

### 4.9.5. Những gì có thể sửa

Phân tích lỗi chỉ ra các chỗ sửa cụ thể, nhưng đề tài không sửa trên tập kiểm tra vì cấu hình đã khóa. Theo Bảng 4.12, sửa câu lệnh trích xuất để LLM không ghi tiêu đề, câu hỏi và tên thuộc tính vào điều kiện sẽ nhắm vào nhóm lỗi lớn nhất (17/60). Bổ sung bộ đọc giá trị cho đơn vị "ngày" và mã IP69 sửa được 15/159 lỗi trên toàn tập. Hai chỗ của luật quyết định (thuộc tính nhiều mức, kiểu giá trị mặc định) sửa được 5/60 lỗi. Phần khó nhất là độ bao phủ của tệp cấu hình: thêm cụm bằng tay luôn đi sau cách viết của hãng mới. Một hướng là để LLM đề xuất ánh xạ cụm lạ vào tập điều kiện đóng, rồi kiểm ánh xạ bằng neo nguồn. Chương 6 bàn tiếp các hướng này.

### 4.9.6. Ý nghĩa cho việc sinh quảng cáo

Bảng 4.10 cho thấy loại lỗi của quảng cáo do LLM sinh phụ thuộc vào việc có đưa thông số vào yêu cầu hay không. Không có thông số, gpt-oss viết sai con số ở một nửa số tuyên bố, còn gemini tránh nêu con số. Có thông số, cả hai mô hình giữ đúng con số nhưng bỏ điều kiện ở 15,0% số tuyên bố, chủ yếu là các điều kiện đo của pin, sạc và zoom. Với CopyPro, điều này có hai hệ quả. Luôn đưa đoạn thông số vào yêu cầu sinh sẽ loại gần hết lỗi Sai. Lỗi còn lại khi đó là Lệch điều kiện, đúng loại lỗi mà kiểm chứng thông số có điều kiện nhắm tới, và cũng là loại P hiện phát hiện kém nhất. Vì vậy cải thiện khả năng phát hiện Lệch là hướng có giá trị thực tế nhất cho bản sau.

## 4.10. Mối đe dọa đến tính hợp lệ

Mục này nêu những điểm có thể làm kết quả của chương sai lệch, theo năm nhóm. Với mỗi điểm, đề tài nêu ảnh hưởng có thể có và cách đã dùng để giảm ảnh hưởng đó.

### 4.10.1. Nhãn chuẩn

**Người gán nhãn là tác giả, và không có người gán thứ hai.** Mọi nhãn chuẩn do một người gán hoặc duyệt, và người đó cũng thiết kế P. Hướng dẫn gán nhãn đồng thời là đặc tả của bộ quyết định, nên nhãn có thể nghiêng về cách hiểu mà P cài đặt. Độ nhất quán trong một người thấp (kappa 0,166 trên 52 tuyên bố) và thấp nhất ở nhãn Lệch điều kiện (kappa âm), nghĩa là ranh giới giữa Lệch điều kiện và Đúng chưa ổn định ngay cả với một người (mục 4.3.1). Vì vậy mọi số đo của chương có nhiễu nhãn đáng kể, nhất là F1 Lệch. Đề tài giảm ảnh hưởng này bằng ba cách: hướng dẫn chi tiết có 51 ví dụ; mỗi nhãn ghi dòng D, đoạn bằng chứng và lý do để người khác kiểm lại được; và phân tích độ nhạy theo cách hiểu của người đọc (mục 4.6.2). Trong 60 lỗi của P được đọc kỹ ở mục 4.8, không lỗi nào có nguồn gốc chính là nhãn chuẩn.

**Nhãn và đáp án có AI hỗ trợ.** Nhãn tập kiểm tra do Gemini gán nháp; người thực hiện duyệt từng câu nhưng không sửa câu nào ở lượt duyệt, nên có thể đã bị bản nháp dẫn dắt. Nhãn tập cặp tối thiểu cũng do Gemini gán nháp, và Gemini thấy loại biến đổi khi gán, nên nhãn nháp có thể suy từ loại thay vì từ tài liệu; lần đối chiếu độc lập của Claude (khớp 105/108) bù một phần. Đáp án độ đúng trích xuất của tập kiểm tra do Claude (Opus) soạn nháp, người thực hiện dò lại đủ 30 tuyên bố và không sửa ô nào. Gemini cùng họ với một trong hai LLM sinh quảng cáo; P và các đối chứng dùng `gpt-oss:120b`, không dùng Gemini, nên bản nháp nhãn không cùng họ với hệ được chấm.

**Cách hiểu thông thường dựa trên khảo sát nhỏ.** Khảo sát người đọc chỉ có 10 người, phần lớn học công nghệ thông tin, trong khi 144/216 nhãn tập kiểm tra có dùng ít nhất một cách hiểu mặc định. Phân tích độ nhạy cho thấy đổi riêng các cách hiểu có tranh cãi không đổi kết luận, nhưng đổi mọi nhãn có dùng cách hiểu mặc định thành Chưa đủ thông tin thì đảo thứ hạng Macro-F1 (mục 4.6.2). Thứ hạng Macro-F1 giữa P và các đối chứng vì vậy phụ thuộc vào giả định cách hiểu thông thường. FAR của P thấp nhất ở mọi bản đổi riêng cách hiểu có tranh cãi; ở bản đổi mạnh, FAR của P vẫn thấp hơn nhiều so với B2 (10,6% so với 65,0%).

### 4.10.2. Dữ liệu và khả năng khái quát

**Quảng cáo do LLM sinh, không phải quảng cáo thật.** Mọi bài được sinh qua CopyPro bằng hai LLM, theo hai chế độ nhập và ba loại bài cố định. Quảng cáo do người viết, như trên sàn thương mại điện tử, có thể có kiểu lỗi và bố cục khác (cường điệu, so sánh với sản phẩm khác, lồng khuyến mãi). Kết quả của chương vì vậy áp cho đúng bối cảnh của đề tài là kiểm bài do CopyPro sinh. Ngoài ra, ở chế độ tên kèm thông số, đoạn thông số đưa vào yêu cầu được chép từ chính tài liệu hãng, nên chữ của quảng cáo gần với chữ của bằng chứng. Điều này có thể làm truy hồi dễ hơn so với quảng cáo thật (Recall@5 99,1%).

**Tập kiểm tra nhỏ.** Tập kiểm tra có 8 mẫu, 64 bài và 216 tuyên bố, nhưng chỉ 57 tuyên bố có nhãn khác Đúng (30 Lệch điều kiện, 14 Sai, 13 Chưa đủ thông tin). Mỗi tuyên bố bị chấp nhận nhầm đổi FAR 1,8 điểm phần trăm, và khoảng tin cậy của Macro-F1 rộng khoảng 0,2. Các tuyên bố của cùng một mẫu thường lặp lại một ý qua nhiều bài, nên một lỗi của P có thể lặp ở nhiều tuyên bố (23 tuyên bố Đúng bị gán Lệch đến từ năm lỗi). Bootstrap theo cụm bài xử lý phụ thuộc trong một bài, nhưng chưa xử lý phụ thuộc giữa các bài cùng mẫu, nên khoảng tin cậy có thể hẹp hơn thực tế. Một số ô rất nhỏ: đồng hồ chỉ có 4 tuyên bố khác Đúng, loại đổi bộ phận chỉ có 9 biến thể (thêm hay bớt một câu đúng đổi khoảng 11 điểm phần trăm). Các kết luận theo nhóm chỉ để mô tả.

**Mẫu chọn có chủ đích.** 12 mẫu thuộc ba nhóm sản phẩm và bốn hãng, chọn theo tiêu chí có trang tiếng Việt chính hãng với thông số kèm điều kiện. Kết quả chưa đủ để kết luận cho mọi sản phẩm, hãng hay loại tài liệu.

### 4.10.3. Phép so giữa các hệ

**B3 được huấn luyện ngoài miền.** Mô hình của SemViQA được huấn luyện trên ViWikiFC, dữ liệu lấy từ Wikipedia, không phải thông số sản phẩm. Kết quả thấp của B3 vì vậy phản ánh khoảng cách miền nhiều hơn là giới hạn của kiến trúc. Đề tài không huấn luyện lại B3 vì không có dữ liệu huấn luyện trong miền; B3 chỉ đóng vai mốc của hệ kiểm chứng tiếng Việt sẵn có.

**LLM kiểm chứng cùng họ với LLM sinh.** GPT-OSS-120B vừa sinh 123/216 tuyên bố của tập kiểm tra (qua Groq), vừa là LLM của P, B0, B1 và B2 (qua Ollama Cloud). Một mô hình có thể khó nhận ra kiểu lỗi mà chính nó hay mắc. Theo quy tắc công bằng, kết quả được chia theo LLM sinh (Bảng 4.6). B2 chấp nhận nhầm ít hơn trên tuyên bố của GPT-OSS so với của Gemini (9/45 so với 6/12), và cả P lẫn B2 đều có Macro-F1 cao hơn trên tuyên bố của GPT-OSS, nên chưa thấy dấu hiệu hệ kiểm chứng dễ dãi với văn bản cùng họ. Tuy vậy hai nhóm còn khác nhau về phân bố nhãn (cả 14 tuyên bố Sai đều từ GPT-OSS), nên không tách riêng được tác động của việc cùng họ.

**Hai máy chủ LLM giữa hai tập.** Số đo của P trên tập phát triển dùng kết quả trích xuất gọi `gpt-oss-120b` qua Groq; trên tập kiểm tra, P gọi cùng mô hình qua Ollama Cloud như các đối chứng. Trên tập phát triển, B0 chạy trên cả hai máy chủ trùng 104/109 nhãn (kappa 0,773), nên hai máy chủ không cho kết quả giống hệt. Một phần nhỏ của khoảng cách giữa hai tập (mục 4.9.4) có thể đến từ khác biệt này.

### 4.10.4. Tập kiểm tra không hoàn toàn mù, và các quyết định sau khi thấy dữ liệu

**Tác giả đã đọc tập kiểm tra trước khi khóa cấu hình.** Tài liệu của mẫu kiểm tra được đọc khi chọn mẫu. Tác giả cũng tách và duyệt nhãn của cả 216 tuyên bố tập kiểm tra trước khi khóa cấu hình, nên đã biết nội dung của tập này, dù chưa thấy đầu ra của hệ nào trên đó.

**Hai quy tắc của hướng dẫn bản 3 bắt nguồn từ ca của tập kiểm tra.** QT4 (sạc nhanh tai nghe trong hộp sạc) và QT5 (bảng thông số chính thắng trang bổ sung) được đặt ra khi xem lại các tuyên bố khác nhãn, trong đó có tuyên bố của AirPods Pro 3 và OPPO Find X8. P được sửa theo hai quy tắc này trước khi khóa cấu hình, và một lỗi của P liên quan đến QT4 lộ ra khi đối chiếu nhãn có câu của tập kiểm tra. Hai quy tắc áp như nhau cho nhãn chuẩn, cho P và cho hướng dẫn trong câu lệnh của B1, B2. Nếu có ảnh hưởng, ảnh hưởng này làm kết quả của P trên tập kiểm tra lạc quan hơn, nên không làm yếu kết luận rằng P chưa khái quát tốt. Tương tự, 3 trang ngoài 12 mẫu dùng để đo độ bao phủ (OPPO Reno14, OPPO Enco Air5 Pro, Galaxy Watch Ultra2; mục 4.9.2) được chọn khi đã biết tập kiểm tra có OPPO và Samsung, và tệp cấu hình được bổ sung luật từ chính 3 trang này. Nội dung luật chỉ lấy từ 3 trang đó, không từ trang của tập kiểm tra, nhưng việc chọn hai hãng này có thể giúp P trên tập kiểm tra.

**Các quyết định sau khi thấy dữ liệu hay kết quả.** Có ba chỗ:

- Cách hiểu chế độ nguồn của đồng hồ và loại zoom được giữ dù khảo sát vượt ngưỡng đặt trước (mục 4.3.2); đề tài báo phân tích độ nhạy với hai cách hiểu thay thế.
- Phép ghép tuyên bố tự động với tuyên bố tách tay trong kết quả đầu–cuối được sửa sau khi thấy kết quả, để ưu tiên cặp có câu gốc giống nhau (mục 4.6.6). Với phép ghép cũ, FAR là 3/49 trên các cặp ghép được và 11/57 khi tính cả tuyên bố bị sót; với phép ghép mới, 3/47 và 13/57. Chỗ sửa làm số của P xấu đi.
- Cách hiểu hai mức "đạt theo phát biểu" và "có ý nghĩa thống kê" của tiêu chí giả thuyết được ghi trước khi chạy, nhưng chưa được CBHD duyệt. Ở cả hai mức, ba giả thuyết đều không đạt, nên kết luận không phụ thuộc vào cách hiểu này.

### 4.10.5. Độ bao phủ của tệp cấu hình

P chỉ hiểu các cụm điều kiện có trong tệp cấu hình, và tệp cấu hình được viết từ tài liệu của tập phát triển. Trước khi khóa cấu hình, đề tài đo độ bao phủ trên 3 trang sản phẩm ngoài 12 mẫu: tệp cấu hình nhận ra 46,4% số cụm điều kiện, dưới mức 80% mà kế hoạch đặt ra. Sau khi bổ sung luật từ chính 3 trang này, tỷ lệ lên 63,7%, nhưng số này lạc quan vì đo trên chính trang dùng để viết luật. Các điều kiện còn thiếu chủ yếu là codec âm thanh và mức âm lượng khi thử pin, màn hình luôn hiển thị, chuẩn lặn và cách thử kháng nước của đồng hồ. Phần lớn lỗi của P trên tập kiểm tra đến từ giới hạn này và từ bước trích xuất (mục 4.8). Đây là giới hạn của P, không phải của nhãn chuẩn: người gán nhãn đọc được các điều kiện này trong tài liệu.

## Ghi chú cho người duyệt

Mục này không đưa lên Google Doc.

- Mục 4.1–4.5 và 4.10 do Opus viết ngày 19/12/2026 (Bước 42), từ `data/THE_DU_LIEU.md`, `ket_qua/kiem_tra/bang/thong_ke_du_lieu.csv`, `ket_qua/do_tin_cay_nhan.md`, `ket_qua/khao_sat_cach_hieu.md`, `ket_qua/sua_nhan.md`, `ket_qua/khoa_cau_hinh.md`, kế hoạch T3.3, T6 và nhật ký. Số đoạn tài liệu (209 và 1.036) Opus đếm từ `data/nguon/*/doan.jsonl`. Câu "7/16 nhãn gốc được sửa, 6 trùng nhãn gán lại" ở 4.3.1 Opus đối chiếu bảng 16 câu của `do_tin_cay_nhan.md` với danh sách sửa ở `sua_nhan.md` và QT6 (`tb-00087`).
- Năm tài liệu mới [26]–[30] (Landis và Koch, Efron và Tibshirani, McNemar, Holm, Wilson) chưa có ghi chú kèm số trang trong `luan_van/ghi_chu_tai_lieu.md`. Thang Landis và Koch nằm ở trang 165 theo trí nhớ của Opus, cần dò lại trước khi nộp (T13).
- Ở 4.10.5, đề tài chưa đếm riêng số cụm điều kiện nằm ngoài sáu loại; văn bản chỉ nói về độ bao phủ của tệp cấu hình.
- B4 (phần mở rộng, Bước 43) ghi là "chưa chạy" ở cuối 4.5; nếu làm Bước 43 thì sửa câu này và thêm kết quả.
- Bảng đã đánh số lại theo thứ tự xuất hiện (19/12): Bảng 4.7–4.11 cũ đổi thành 4.11, 4.7, 4.8, 4.9, 4.10. Các tệp khác (`ket_qua_buoc37.md`, nhật ký) vẫn dùng số cũ theo T6.9.
- Nháp đầu mục 4.6–4.9 do Opus viết ngày 18/12/2026 (Bước 39). Số liệu lấy từ `ket_qua/kiem_tra/ket_qua_buoc37.md`, `ket_qua/phan_tich_loi.md` và các CSV ghi ở chân từng bảng. Bảng 4.10 (số cũ 4.11) mới tính ở Bước 39 (`ty_le_lech_sai_theo_chieu.csv`, cờ `--ty-le-che-do` của `scripts/danh_gia_he.py`); Opus đếm lại độc lập từ nhãn chuẩn và tệp tuyên bố, khớp từng số.
- Quy tắc chấm đầu–cuối (mục 4.6.6) do Claude đề xuất ngày 17/12; người thực hiện duyệt ngày 18/12 kèm chỗ sửa ưu tiên câu gốc. Chỗ sửa làm sau khi đã thấy kết quả: phép ghép tham lam của Bước 29 nối nhầm 3/185 cặp sang câu khác cùng con số (số cũ: FAR 3/49, tính cả câu sót 11/57). Ghi rõ ở `ket_qua/kiem_tra/ket_qua_buoc37.md` mục 6 và nhật ký 18/12.
- Opus đọc 185 cặp và đếm khoảng 33 cặp máy tách đúng câu nhưng làm rơi hoặc đổi điều kiện. Con số này chưa được người thực hiện dò, nên văn bản chỉ nêu ví dụ, không nêu số.
- Cách hiểu hai mức của T6.6 chưa được CBHD duyệt (người thực hiện tự lo, nhật ký 26/11). Văn bản ghi đúng tiêu chí đã ghi trước khi chạy.
- Ở 4.9.4, nhận định "bố cục khác" là diễn giải từ phân tích lỗi, chưa có phép đo riêng. Câu về câu lệnh trích xuất sửa ngày 19/12 cho khớp 4.4: câu lệnh chỉ thử một lần, các lần sửa P nằm ở luật và tệp cấu hình.
