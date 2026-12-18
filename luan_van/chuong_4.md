# Chương 4. Dữ liệu và thực nghiệm

Chương này trình bày dữ liệu, cách đánh giá P và kết quả trên tập kiểm tra. Mục 4.1 đến 4.5 mô tả cách xây dựng dữ liệu, hướng dẫn gán nhãn, độ tin cậy của nhãn, thiết lập thực nghiệm và các hệ đối chứng. Mục 4.6 báo kết quả và kết luận ba giả thuyết. Mục 4.7 phân tích đóng góp của từng thành phần, mục 4.8 phân tích lỗi của P theo nguồn gốc, mục 4.9 thảo luận ý nghĩa của các kết quả. Mục 4.10 nêu các mối đe dọa đến tính hợp lệ.

<!-- Mục 4.1–4.5 và 4.10 viết ở Bước 42. Bảng 4.1 (thống kê dữ liệu) và Bảng 4.2 (độ tin cậy nhãn) thuộc các mục đó. -->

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

Truy hồi không phải nguồn lỗi đáng kể, nhưng trích xuất trên tập kiểm tra kém hơn hẳn tập phát triển (Bảng 4.8). Với 212/216 tuyên bố có bằng chứng chuẩn, BM25 đưa ít nhất một đoạn bằng chứng vào top 5 ở 99,1% tuyên bố (Hình 4.4). Ngược lại, độ đúng trích xuất phía tài liệu (mọi trường của bộ thông số đều đúng) chỉ 21,4%, so với 72,7% ở tập phát triển.

**Bảng 4.8.** Truy hồi, độ đúng trích xuất và tách tuyên bố tự động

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

Khi tách tuyên bố tự động thay cho tách tay, P gần như không tệ thêm trên các tuyên bố tách được, nhưng tuyên bố bị sót làm FAR theo cách nhìn của người dùng tăng mạnh (Bảng 4.9). Bước tách tự động ra 205 tuyên bố từ 64 bài; 185 tuyên bố ghép được với tuyên bố tách tay theo quy tắc ghép một đối một (cùng bài, cùng thuộc tính, cùng giá trị sau chuẩn hóa) và nhận nhãn chuẩn của tuyên bố tách tay. Khi một tuyên bố có nhiều ứng viên, phép ghép chọn cách ghép có nhiều cặp nhất, rồi ưu tiên cặp có câu gốc trong bài giống nhau nhất; nhờ vậy, ở bài có hai câu cùng con số (như "Zoom 100x" và "Zoom kỹ thuật số lên đến 100x"), tuyên bố tự động không nhận nhầm nhãn của câu kia. Phép ghép không xét điều kiện, và đây là chủ ý. Nhãn chuẩn là nhãn của câu trong bài. Nếu máy tách đúng câu nhưng làm rơi điều kiện (chẳng hạn "zoom quang học 3x" thành "zoom 3x"), đó là lỗi của hệ đầu–cuối và cần được chấm; bắt cùng điều kiện sẽ loại các cặp này và che lỗi đó.

**Bảng 4.9.** Kết quả đầu–cuối của P trên quảng cáo của tập kiểm tra

| Bản | n | FAR | Recall Đúng | Macro-F1 (KTC) |
|---|---|---|---|---|
| Tách tự động, 185 cặp ghép được | 185 | 6,4% (3/47) | 27/138 | 0,271 (0,156–0,349) |
| Tách tay, cùng 185 tuyên bố | 185 | 2,1% (1/47) | 30/138 | 0,272 (0,135–0,350) |
| Tách tự động, tính cả 31 tuyên bố bị sót là không cảnh báo | 216 | 22,8% (13/57) | 48/159 | 0,286 (0,180–0,362) |

*Nguồn: `ket_qua/kiem_tra/bang/dau_cuoi/dau_cuoi.csv`.*

Trên 185 cặp, Macro-F1 của P gần như bằng nhau khi tách tay và tách tự động (0,272 và 0,271). Rủi ro chính khi dùng thật là tuyên bố bị sót: 31 tuyên bố tách tay không được tách tự động, trong đó 10 tuyên bố có nhãn khác Đúng. Nếu coi tuyên bố bị sót là tuyên bố P không cảnh báo, FAR tăng lên 22,8%. Hai trong số này là câu "Zoom 100x" nhãn Lệch của hai bài Galaxy S25 Ultra: máy chỉ tách câu "Zoom kỹ thuật số" cùng con số trong bài, nên câu thiếu điều kiện, đúng loại câu cần cảnh báo, không được kiểm. Giới hạn còn lại của cách chấm là câu gốc do máy chép lại có thể sai vài chữ, nên khi hai câu trong bài rất giống nhau, phép ghép vẫn có thể chọn nhầm. Chương 5 dùng lại kết quả này khi đánh giá tính năng trên CopyPro.

### 4.6.7. Thời gian và chi phí

P chậm và tốn hơn các đối chứng dùng LLM trực tiếp, nhưng vẫn ở mức dùng được cho một bài quảng cáo (Bảng 4.10). Mỗi tuyên bố, P cần trung bình 10,4 giây và 0,0033 USD, vì P gọi LLM trích xuất từ tuyên bố và từ 5 đoạn tài liệu. B1 và B2 cần khoảng 4 giây và 0,003 USD. Mỗi bài quảng cáo, P cần khoảng 42 giây và 0,013 USD.

**Bảng 4.10.** Thời gian và chi phí mỗi tuyên bố (`gpt-oss:120b`, giá 0,15 và 0,60 USD mỗi triệu token vào và ra)

| Hệ | Giây, trung bình (trung vị) | Token | USD |
|---|---|---|---|
| P (trích xuất) | 10,4 (9,7) | 9.159 | 0,0033 |
| B0 | 2,7 (2,6) | 1.927 | 0,0005 |
| B1 | 3,9 (3,5) | 16.254 | 0,0027 |
| B2 | 4,3 (4,1) | 16.271 | 0,0028 |

*Nguồn: `ket_qua/kiem_tra/bang/chinh/chi_phi.csv`. Bộ quyết định của P chạy bằng Python, thời gian không đáng kể so với lời gọi LLM.*

### 4.6.8. Tỷ lệ Lệch điều kiện và Sai theo chế độ sinh

Khi không có thông số trong yêu cầu, LLM sinh quảng cáo hay viết sai con số; khi có thông số, LLM giữ đúng con số nhưng hay bỏ điều kiện (Bảng 4.11). Trên 36 tuyên bố sinh chỉ từ tên sản phẩm, 14 tuyên bố có nhãn Sai (38,9%). Trên 180 tuyên bố sinh từ tên kèm đoạn thông số, không tuyên bố nào Sai, nhưng 27 tuyên bố Lệch điều kiện (15,0%). Hình 4.5 vẽ hai tỷ lệ này.

**Bảng 4.11.** Tỷ lệ tuyên bố Lệch điều kiện và Sai theo nhãn chuẩn (KTC 95% bootstrap theo cụm bài)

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

Đối chiếu điều kiện là thành phần giữ FAR của P thấp; neo nguồn không có đóng góp đo được trên tập kiểm tra (Bảng 4.7). Bỏ bước đối chiếu điều kiện (P−ĐK) làm FAR tăng từ 1,8% lên 47,4% trên tuyên bố thường và từ 1,2% lên 41,5% trên tập cặp tối thiểu. Bỏ neo nguồn (P−NN) gần như không đổi gì trên tập kiểm tra, trong khi ở tập phát triển việc bỏ neo nguồn làm Macro-F1 giảm từ 0,930 xuống 0,790.

**Bảng 4.7.** Phân tích thành phần: P, P−ĐK, P−NN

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

Neo nguồn không giúp được trên tập kiểm tra vì lỗi trích xuất ở đây là chữ có thật trong tài liệu nhưng bị đặt sai chỗ. Neo nguồn chỉ bỏ được giá trị hay cụm điều kiện không xuất hiện trong văn bản, tức là phần LLM tự thêm. Ở tập kiểm tra, các cụm thừa phổ biến nhất là tiêu đề, câu hỏi của mục hỏi đáp và tên thuộc tính; các cụm này có trong văn bản nên qua được neo nguồn (mục 4.8). Độ đúng trích xuất của P và P−NN vì vậy gần bằng nhau (Bảng 4.8).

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

Khoảng cách từ 0,930 xuống 0,278 cho thấy luật và tệp cấu hình của P không khái quát sang mẫu và hãng mới. Ba quan sát ủng hộ cách giải thích này. Thứ nhất, P tệ nhất ở điện thoại OPPO, điện thoại và đồng hồ Samsung, các loại sản phẩm không có trong tập phát triển, đúng như dự đoán ghi trước khi chạy (mục 4.6.4). Thứ hai, B2 đọc thẳng đoạn tài liệu, không dùng tệp cấu hình, và giữ Macro-F1 gần như nguyên giữa hai tập (0,586 và 0,591). Thứ ba, độ đúng trích xuất phía tài liệu giảm từ 72,7% xuống 21,4%, chủ yếu ở trường điều kiện: trang của hãng mới có bố cục khác (mục hỏi đáp, bảng nhiều cột, chú thích tách rời), và câu lệnh trích xuất được chỉnh trên trang của tập phát triển.

So P với B1 tách được phần nào của khoảng cách đến từ bước kết luận. B1 nhận đúng bộ thông số P đã trích, nhưng để LLM kết luận thay cho bộ quyết định và tệp cấu hình. Macro-F1 của B1 giảm từ 0,654 xuống 0,551, ít hơn nhiều so với P. Như vậy, với cùng đầu vào trích xuất, LLM kết luận trên mẫu mới tốt hơn bộ quyết định dựa trên tệp cấu hình; đổi lại, B1 chấp nhận nhầm 17/57 tuyên bố, còn P chỉ 1/57.

Tập kiểm tra cũng lệch về nhãn Đúng hơn tập phát triển (73,6% so với 53,2%). Vì P mất điểm chủ yếu ở tuyên bố Đúng, phân bố này làm Macro-F1 của P thấp hơn so với một tập cân bằng hơn.

### 4.9.5. Những gì có thể sửa

Phân tích lỗi chỉ ra các chỗ sửa cụ thể, nhưng đề tài không sửa trên tập kiểm tra vì cấu hình đã khóa. Theo Bảng 4.12, sửa câu lệnh trích xuất để LLM không ghi tiêu đề, câu hỏi và tên thuộc tính vào điều kiện sẽ nhắm vào nhóm lỗi lớn nhất (17/60). Bổ sung bộ đọc giá trị cho đơn vị "ngày" và mã IP69 sửa được 15/159 lỗi trên toàn tập. Hai chỗ của luật quyết định (thuộc tính nhiều mức, kiểu giá trị mặc định) sửa được 5/60 lỗi. Phần khó nhất là độ bao phủ của tệp cấu hình: thêm cụm bằng tay luôn đi sau cách viết của hãng mới. Một hướng là để LLM đề xuất ánh xạ cụm lạ vào tập điều kiện đóng, rồi kiểm ánh xạ bằng neo nguồn. Chương 6 bàn tiếp các hướng này.

### 4.9.6. Ý nghĩa cho việc sinh quảng cáo

Bảng 4.11 cho thấy loại lỗi của quảng cáo do LLM sinh phụ thuộc vào việc có đưa thông số vào yêu cầu hay không. Không có thông số, gpt-oss viết sai con số ở một nửa số tuyên bố, còn gemini tránh nêu con số. Có thông số, cả hai mô hình giữ đúng con số nhưng bỏ điều kiện ở 15,0% số tuyên bố, chủ yếu là các điều kiện đo của pin, sạc và zoom. Với CopyPro, điều này có hai hệ quả. Luôn đưa đoạn thông số vào yêu cầu sinh sẽ loại gần hết lỗi Sai. Lỗi còn lại khi đó là Lệch điều kiện, đúng loại lỗi mà kiểm chứng thông số có điều kiện nhắm tới, và cũng là loại P hiện phát hiện kém nhất. Vì vậy cải thiện khả năng phát hiện Lệch là hướng có giá trị thực tế nhất cho bản sau.

## Ghi chú cho người duyệt

Mục này không đưa lên Google Doc.

- Nháp đầu do Opus viết ngày 18/12/2026 (Bước 39). Số liệu lấy từ `ket_qua/kiem_tra/ket_qua_buoc37.md`, `ket_qua/phan_tich_loi.md` và các CSV ghi ở chân từng bảng. Bảng 4.11 mới tính ở Bước 39 (`ty_le_lech_sai_theo_chieu.csv`, cờ `--ty-le-che-do` của `scripts/danh_gia_he.py`); Opus đếm lại độc lập từ nhãn chuẩn và tệp tuyên bố, khớp từng số.
- Số bảng theo thứ tự của T6.9 (Bảng 4.N là bảng N của T6.9; Bảng 4.4 là bảng giả thuyết, không có trong T6.9 nên chiếm số 4, Bảng 4.7 là phân tích thành phần). Thứ tự trình bày trong chương khác thứ tự số ở 4.7, 4.8; khi ghép Chương 4 ở Bước 42 cần đánh số lại theo thứ tự xuất hiện.
- Quy tắc chấm đầu–cuối (mục 4.6.6) do Claude đề xuất ngày 17/12; người thực hiện duyệt ngày 18/12 kèm chỗ sửa ưu tiên câu gốc. Chỗ sửa làm sau khi đã thấy kết quả: phép ghép tham lam của Bước 29 nối nhầm 3/185 cặp sang câu khác cùng con số (số cũ: FAR 3/49, tính cả câu sót 11/57). Ghi rõ ở `ket_qua/kiem_tra/ket_qua_buoc37.md` mục 6 và nhật ký 18/12.
- Opus đọc 185 cặp và đếm khoảng 33 cặp máy tách đúng câu nhưng làm rơi hoặc đổi điều kiện. Con số này chưa được người thực hiện dò, nên văn bản chỉ nêu ví dụ, không nêu số.
- Cách hiểu hai mức của T6.6 chưa được CBHD duyệt (người thực hiện tự lo, nhật ký 26/11). Văn bản ghi đúng tiêu chí đã ghi trước khi chạy.
- Ở 4.9.4, nhận định "câu lệnh trích xuất được chỉnh trên trang của tập phát triển" và "bố cục khác" là diễn giải từ phân tích lỗi, chưa có phép đo riêng.
