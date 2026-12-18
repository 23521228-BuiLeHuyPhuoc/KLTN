# Kết quả Bước 37 trên tập kiểm tra (17/12/2026)

Tệp này ghi số liệu và quan sát, chưa phải văn bản Chương 4. Kết luận giả thuyết làm ở Bước 39, phân tích lỗi theo nguồn gốc làm ở Bước 38.

## 0. Cách tính và cách kiểm

- Chạy lại toàn bộ bằng `bash ket_qua/kiem_tra/lenh_chay/danh_gia.sh`. Lệnh này không gọi LLM và chỉ đọc đầu ra Bước 36 cùng nhãn đã niêm phong.
- Trước khi tính, mã băm của 7 tệp niêm phong trong `ket_qua/khoa_cau_hinh.json` đều khớp.
- KTC 95% tính bằng bootstrap theo cụm quảng cáo (`ma_qc`), 1000 vòng, seed 2026. McNemar dùng bản chính xác, Holm tính trên họ B0–B3.
- Bảng nằm ở `ket_qua/kiem_tra/bang/{chinh,cap_toi_thieu,dau_cuoi}/` và `bang/thong_ke_du_lieu.csv`. Hình nằm ở `ket_qua/kiem_tra/hinh/`.
- Opus tự tính lại FAR, Recall Đúng, Macro-F1, F1 Lệch của 7 hệ trên 216 tuyên bố bằng code riêng: khớp từng chữ số với `bang_chinh.csv`. Chạy lại lần hai cho bảng giống hệt.
- Có sửa một lỗi khi chạy: `danh_gia_he.py` không lọc `--tach-tay` theo `--tap`, nên lần đầu so tách tự động với cả 259 câu tách tay (Recall 71,4%). Nay dùng tệp chỉ gồm 216 câu của tập kiểm tra (`tach_tu_dong/tach_tay_kiem_tra.jsonl`), Recall 85,6%, khớp với báo cáo của bước tách.

## 1. Dữ liệu (bảng 1 của T6.9)

| | Tập phát triển | Tập kiểm tra |
|---|---|---|
| Mẫu sản phẩm | 4 | 8 (3 điện thoại, 3 tai nghe, 2 đồng hồ) |
| Bài quảng cáo | 40 | 64 |
| Tuyên bố thường | 109 | 216 (điện thoại 110, tai nghe 61, đồng hồ 45) |
| Nhãn chuẩn (Đúng / Lệch / Sai / Chưa đủ) | 58 / 28 / 11 / 12 | 159 / 30 / 14 / 13 |
| Biến thể cặp tối thiểu | 19 | 89 (đổi giá trị 29, đổi điều kiện 19, bỏ điều kiện 16, đổi kiểu giá trị 16, đổi bộ phận 9) |

Tập kiểm tra lệch về nhãn Đúng (159/216, tức 73,6%), nhiều hơn tập phát triển (58/109, tức 53,2%).

## 2. Kết quả chính: 216 tuyên bố thường, 53 bài

| Hệ | FAR | KTC 95% | Recall Đúng | Macro-F1 | KTC 95% | F1 Lệch |
|---|---|---|---|---|---|---|
| P | 1,8% (1/57) | 0,0–5,7% | 23,3% (37/159) | 0,278 | 0,157–0,350 | 0,107 |
| B0 | 57,9% (33/57) | 42,1–74,1% | 96,2% | 0,483 | 0,386–0,568 | 0 |
| B1 | 29,8% (17/57) | 19,4–42,6% | 76,1% | 0,551 | 0,447–0,637 | 0,303 |
| B2 | 26,3% (15/57) | 13,5–41,5% | 90,6% | 0,591 | 0,467–0,710 | 0,415 |
| B3 | 49,1% (28/57) | 34,5–65,7% | 79,2% | 0,402 | 0,310–0,477 | 0 |
| P−ĐK | 47,4% (27/57) | 32,1–62,7% | 90,6% | 0,428 | 0,336–0,514 | 0 |
| P−NN | 3,5% (2/57) | 0,0–8,6% | 19,5% | 0,289 | 0,177–0,367 | 0,154 |

LOI: P, B1, P−ĐK, P−NN mỗi hệ 1 (tb-00300, trích xuất rỗng hai lần, giữ theo mục 3.5.1).

McNemar trên 57 câu khác Đúng: P chấp nhận nhầm ít hơn cả bốn đối chứng, và không có câu nào P chấp nhận mà đối chứng từ chối (b = 0).

| P so với | b | c | p sau Holm |
|---|---|---|---|
| B0 | 0 | 32 | < 0,001 |
| B1 | 0 | 16 | < 0,001 |
| B2 | 0 | 14 | < 0,001 |
| B3 | 0 | 27 | < 0,001 |
| P−ĐK (ngoài họ Holm) | 0 | 26 | < 0,001 (chưa hiệu chỉnh) |
| P−NN (ngoài họ Holm) | 0 | 1 | 1,0 (chưa hiệu chỉnh) |

So với tập phát triển: P đạt Macro-F1 0,930 và FAR 0/51 ở đó, B2 đạt 0,586 và 14/51. Số của P trên tập phát triển lạc quan vì P đã được sửa trên chính tập này (đã ghi từ trước). Trên tập kiểm tra, Macro-F1 của P rơi xuống 0,278, còn của các đối chứng gần như giữ nguyên.

## 3. Giả thuyết theo T6.6 (chỉ ghi số, kết luận ở Bước 39)

- **H1: không đạt ở cả hai mức.**
  + Phần FAR đạt rõ: P thấp hơn cả bốn đối chứng, McNemar sau Holm có p < 0,001 với từng đối chứng.
  + Phần Recall Đúng trượt xa: P đạt 23,3%, còn đối chứng có Recall Đúng cao nhất là B0 với 96,2%. Hiệu là −73,0 điểm phần trăm, KTC [−79,8; −64,7], dưới ngưỡng −5.
- **H2: không đạt.** F1 Lệch của P là 0,107, B1 0,303, B2 0,415. KTC của hiệu P−B1 [−0,309; −0,063] và P−B2 [−0,522; −0,105] nằm hẳn dưới 0.
- **H3: không đạt.**
  + FAR của P là 1/57, của P−NN là 2/57. McNemar có p = 1,0 (b = 0, c = 1).
  + F1 Lệch của P (0,107) thấp hơn P−NN (0,154), KTC của hiệu [−0,171; 0,070] chứa 0.

## 4. Vì sao P thấp (mô tả; phân tích nguồn gốc ở Bước 38)

**P từ chối kết luận quá nhiều.** P ra Chưa đủ thông tin ở 144/216 câu (tập phát triển: D1a 9/109). Trong 159 câu Đúng, có 99 câu ra Chưa đủ thông tin. Theo dòng D:

| Lý do | Số câu |
|---|---|
| D1a, điều kiện lạ của tài liệu (`dieu_kien_la`) | 43 |
| D1b, tài liệu ghi hai giá trị khác nhau | 37 |
| D1a, cụm lạ hay xung đột khác | 31 |
| D1a, trích xuất thất bại | 18 |
| D1a, khóa không có mặc định | 8 |
| D1, D6 | 7 |

**23 câu Đúng bị gán Lệch, đều ở D4.** Các câu này là cùng một lỗi trích điều kiện lặp lại trong một mẫu:
- OPPO Find X8, 8 câu: nguồn ghi "sạc có dây 80W hoặc sạc không dây 50W", LLM trích con số kia thành điều kiện bộ tiếp hợp.
- AirPods 4 và AirPods Pro 3, 7 câu kháng nước: IP54, IP57 bị gán cho hộp sạc.
- Redmi Note 14 Pro+ 5G, 4 câu: đòi bộ tiếp hợp 120W cho tuyên bố 120W.
- Galaxy S25 Ultra, 3 câu: zoom kỹ thuật số 100x bị coi là quang học.
- AirPods 4, 1 câu: thời lượng pin kèm hộp sạc.

Vì mỗi mẫu có nhiều quảng cáo nói cùng một ý, một lỗi trích xuất ở trang nguồn lặp lại nhiều lần. Đây cũng là lý do KTC phải tính theo cụm.

**Đối chiếu dự đoán ghi trước** (`data/cau_hinh/bao_phu_dieu_kien.md` mục 7): dự đoán đúng hướng. OPPO và Samsung (tập phát triển không có mẫu OPPO, và chỉ có tai nghe Samsung; sửa 18/12, bản trước ghi nhầm "hai hãng không có trong tập phát triển") có tỷ lệ tuyên bố ra Chưa đủ thông tin do điều kiện lạ cao nhất:

| Hãng | Tuyên bố | Do điều kiện lạ | Giá trị bằng chứng có điều kiện lạ |
|---|---|---|---|
| Samsung | 57 | 35,1% | 29,5% |
| OPPO | 42 | 23,8% | 34,5% |
| Xiaomi | 76 | 11,8% | 29,5% |
| Apple | 41 | 9,8% | 76,1% |
| Cả tập | 216 | 19,9% | 36,8% |

Theo nhóm sản phẩm, đồng hồ tệ nhất: Macro-F1 của P 0,082 trên 45 câu (B2 0,491).

## 5. Tập cặp tối thiểu: 89 biến thể, 37 cụm

| Hệ | FAR | Recall Đúng | Macro-F1 | F1 Lệch (KTC) |
|---|---|---|---|---|
| P | 1,2% (1/82) | 2/7 | 0,335 | 0,381 (0,226–0,537) |
| B0 | 26,8% (22/82) | 7/7 | 0,260 | 0 |
| B1 | 11,0% (9/82) | 4/7 | 0,503 | 0,729 (0,614–0,826) |
| B2 | 7,3% (6/82) | 3/7 | 0,598 | 0,778 (0,706–0,854) |
| B3 | 54,9% (45/82) | 6/7 | 0,223 | 0 |
| P−ĐK | 41,5% (34/82) | 7/7 | 0,418 | 0,387 |
| P−NN | 1,2% (1/82) | 2/7 | 0,343 | 0,333 |

- P gán Lệch rất chính xác (Precision Lệch 0,92) nhưng chỉ bắt được 12/50 câu Lệch. 37 câu Lệch ra Chưa đủ thông tin.
- McNemar P so với B2: b = 1, c = 6, p sau Holm 0,125, không có ý nghĩa. So với B0, B1, B3 thì có ý nghĩa.
- F1 Lệch của P theo loại: bỏ điều kiện 0 (0/7), đổi điều kiện 0,417, đổi kiểu giá trị 0,400, đổi bộ phận 0,600. B2 đạt 0,533, 0,774, 0,933, 0,769. Bảng đủ ở `bang/cap_toi_thieu/loai_bien_doi.csv`.

## 6. Lượt đầu–cuối (bảng 9)

**Quy tắc chấm (đề xuất của Claude ngày 17/12, người thực hiện duyệt 18/12 kèm một chỗ sửa).** Kế hoạch chưa định cách chấm (rà soát R1-08, T-15). Đề xuất dùng lại quy tắc ghép đã chốt ở Bước 29 từ trước khi chạy tập kiểm tra:
- Ghép một đối một khi cùng bài, cùng thuộc tính, cùng giá trị sau chuẩn hóa.
- Sửa 18/12, sau khi đã thấy kết quả: khi một câu có nhiều câu ứng viên, chọn cách ghép có nhiều cặp nhất, rồi ưu tiên cặp có câu gốc trong bài giống nhau nhất (`ghep_uu_tien_cau_goc` trong `scripts/danh_gia_dau_cuoi.py`). Phép ghép tham lam của Bước 29 lấy câu ứng viên đầu tiên, nên ở bài có hai câu cùng con số, câu máy tách của câu này có thể nhận nhãn của câu kia. Opus đọc đủ 185 cặp và thấy 3 cặp như vậy: hai bài Galaxy S25 Ultra (câu máy tách lấy từ "Zoom kỹ thuật số lên đến/tới 100x" ghép với câu tách tay của câu "Zoom 100x"), một bài Redmi ("3000 nit dưới ánh nắng mạnh" ghép với "độ sáng cực đại 3000 nit"). Cách ghép mới đổi 4 cặp (3 cặp trên và một cặp 120 Hz không đổi nghĩa), số cặp vẫn 185 và vẫn đúng các câu tự động cũ, nên Precision, Recall tách ở mục 7 không đổi.
- Không xét điều kiện, và đây là chủ ý: nhãn chuẩn là nhãn của câu trong bài, câu tách tay là bản chuẩn của câu đó. Máy tách đúng câu nhưng làm rơi điều kiện (khoảng 33/185 cặp theo Opus đọc, ví dụ "zoom quang học 3x" thành "zoom 3x", bỏ "cùng hộp sạc", "không dây") là lỗi đầu–cuối cần chấm; bắt cùng điều kiện sẽ loại các cặp này và giấu lỗi.
- Cặp ghép được lấy nhãn chuẩn của câu tách tay.
- Câu tự động không ghép được chỉ đếm, không vào chỉ số.
- Một dòng tính thêm cả câu bị sót, coi như P không cảnh báo, tức cách nhìn của người dùng CopyPro.

Giới hạn còn lại: câu gốc do máy chép có thể sai vài chữ, nên ưu tiên câu gốc giống nhất vẫn có thể chọn nhầm khi hai câu trong bài rất giống nhau.

| Bản | n | FAR | Recall Đúng | Macro-F1 (KTC) |
|---|---|---|---|---|
| P đầu–cuối, 185 cặp ghép | 185 | 6,4% (3/47) | 27/138 | 0,271 (0,156–0,349) |
| P tách tay, cùng 185 câu | 185 | 2,1% (1/47) | 30/138 | 0,272 (0,135–0,350) |
| P đầu–cuối, tính cả 31 câu sót | 216 | 22,8% (13/57) | 48/159 | 0,286 (0,180–0,362) |

- Tách tự động ra 205 câu, ghép được 185 (Precision 90,2%, Recall 85,6%).
- 20 câu tự động không ghép được: P ra Chưa đủ thông tin 15, Lệch 4, Đúng 1.
- 31 câu tách tay bị sót: Đúng 21, Lệch 7, Sai 2, Chưa đủ thông tin 1.
- Trên 185 cặp, P cho cùng nhãn ở 134 cặp.
- Tách tự động gần như không làm P tệ thêm trên các câu ghép được (Macro-F1 0,271 so với 0,272). Rủi ro chính khi dùng thật là câu bị sót: 10 câu không Đúng bị sót đẩy FAR lên 22,8%.
- So với số chấm theo phép ghép tham lam ngày 17/12 (FAR 3/49, 1/49 và 11/57; Recall Đúng 27/136, 30/136, 50/159; sót 8 câu không Đúng): hai câu "Zoom 100x" nhãn Lệch thật ra bị máy bỏ sót (máy chỉ tách câu "Zoom kỹ thuật số" của cùng bài), phép ghép cũ đã che việc đó.

## 7. Truy hồi, tách tự động, thời gian, chi phí (bảng 8, 10)

- **Recall@k của BM25** (bằng chứng chuẩn có ở 212/216 câu; tách âm tiết là cấu hình đã khóa): @1 87,3%, @3 99,1%, @5 99,1%, @8 99,5%. Truy hồi không phải nguyên nhân chính của lỗi.
- **Tách tự động:** Precision 90,2%, Recall 85,6% (tập phát triển 89,4% và 92,7%). Đồng hồ thấp nhất, Recall 68,9%.
- **Thời gian và chi phí mỗi tuyên bố** (gpt-oss:120b, giá 0,15 và 0,60 USD mỗi triệu token vào, ra):

| Hệ | Giây trung bình (trung vị) | Token | USD |
|---|---|---|---|
| P (trích xuất) | 10,4 (9,7) | 9159 | 0,0033 |
| B0 | 2,7 (2,6) | 1927 | 0,0005 |
| B1 | 3,9 (3,5) | 16254 | 0,0027 |
| B2 | 4,3 (4,1) | 16271 | 0,0028 |

  Mỗi bài, P cần khoảng 42 giây và 0,013 USD. Bảng đủ ở `bang/chinh/chi_phi.csv`.

## 8. Tỷ lệ Lệch và Sai theo chế độ sinh (bảng 11)

| Chế độ | n | Lệch | Sai |
|---|---|---|---|
| Chỉ tên sản phẩm (`ten`) | 36 | 8,3% | 38,9% |
| Tên kèm thông số (`ten_thong_so`) | 180 | 15,0% | 0% |

Khi không có thông số trong yêu cầu, LLM sinh quảng cáo hay bịa con số (Sai). Khi có thông số, LLM giữ đúng con số nhưng hay bỏ hoặc đổi điều kiện (Lệch).

## 9. Độ nhạy

- **Đổi mọi nhãn có `mac_dinh` thành Chưa đủ thông tin** (cận trên; 144/216 nhãn đổi): thứ hạng đảo ngược.
  + FAR: P 10,6%, P−NN 10,6%, B1 56,9%, B2 65,0%, B3 65,0%, P−ĐK 74,4%, B0 81,9%.
  + Macro-F1: P 0,288 cao nhất, P−NN 0,279, B1 0,200, B2 0,180.
  + Như vậy kết luận về Macro-F1 phụ thuộc mạnh vào giả định cách hiểu mặc định của tệp cấu hình.
- **Đổi nhóm `ngoai_bang`** (4 nhãn): gần như không đổi.
- **Bỏ 37 ca D1b của P:** FAR của P 1/37, Recall Đúng 37/142 (26,1%). Không có ca `mau_thuan_khop_ca_hai`.
- **Chấm theo cách người đọc hiểu và hai mặc định thay thế** (17/12, `bash ket_qua/kiem_tra/lenh_chay/do_nhay.sh`, bảng `bang/do_nhay_nguoi_doc.csv`). Nhãn thay thế do người thực hiện chọn trong hộp thoại, Claude chỉ đề xuất phương án; quyết định ghi ở `do_nhay_mac_dinh/nhan_thay_the.json`.
  + Nhóm `chep_nhan` (7 câu thường, 1 biến thể): 2 câu OPPO "độ sáng tối đa 4500 nits" (hãng đo ở 1% màn hình) đổi từ Đúng thành Chưa đủ thông tin. Giữ nguyên 3 câu AirPods 4 "thời gian nghe" (người đọc hiểu là nghe nhạc, đúng phép đo của hãng) và biến thể 6000 nits (vẫn Sai vì cao hơn mọi số hãng ghi). 2 câu Xiaomi Watch S4 "độ sáng cực đại 2.200 nit": người thực hiện chưa chắc, nên bản chính giữ Đúng, tính thêm hai bản Lệch và Chưa đủ thông tin.
  + Zoom kỹ thuật số: 4 câu và 1 biến thể "zoom 100x/120x" đổi từ Lệch thành Đúng. P, P−ĐK, P−NN chạy lại bộ quyết định với `loai_zoom = ky_thuat_so` (`scripts/do_nhay_mac_dinh.py`, không gọi LLM, không sửa tệp cấu hình; bản chạy với cấu hình gốc ra giống từng byte kết quả Bước 36). P đổi 4 nhãn, P−NN đổi 7. B0–B3 không dùng cấu hình nên giữ đầu ra.
  + Chế độ nguồn điện thấp: không nhãn nào đổi, ở cả nhãn chuẩn lẫn đầu ra của P. Trang Xiaomi Watch S4 và Galaxy Watch8 không ghi số giờ ở chế độ tiết kiệm pin, nên 21 câu có `mac_dinh=che_do_nguon` cho cùng kết quả với cách hiểu nào cũng vậy. Người thực hiện đồng ý giữ.

| Bản (216 câu thường) | FAR của P | Macro-F1 của P | FAR của B2 | Macro-F1 của B2 | Macro-F1 cao nhất |
|---|---|---|---|---|---|
| Chính thức | 1/57 | 0,278 | 15/57 | 0,591 | B2 |
| Người đọc (`chep_nhan`) | 1/59 | 0,285 | 17/59 | 0,583 | B2 |
| Như trên, đồng hồ thành Lệch | 1/61 | 0,285 | 19/61 | 0,578 | B2 |
| Như trên, đồng hồ thành Chưa đủ | 1/61 | 0,291 | 19/61 | 0,576 | B2 |
| Zoom kỹ thuật số | 1/53 | 0,281 | 13/53 | 0,600 | B2 |
| Chế độ nguồn điện thấp | 1/57 | 0,278 | 15/57 | 0,591 | B2 |

  + Kết luận không đổi: ở mọi bản, P có FAR thấp nhất và Macro-F1 thấp nhất; H1, H2, H3 trên 216 câu thường đều không đạt.
  + Một chỗ đổi trên tập cặp tối thiểu, bản zoom kỹ thuật số: H3 "theo phát biểu" thành đạt, vì P−NN chấp nhận nhầm thêm 1 biến thể (FAR 2/81 so với 1/81 của P). Mức ý nghĩa thống kê vẫn không đạt (McNemar p = 1,0). Chỗ đổi này chỉ dựa trên 1 câu.
  + Khác với phép đổi mọi `mac_dinh` ở trên (144 nhãn), các phép này chỉ đổi 0–5 nhãn, nên không làm đảo thứ hạng.

## 10. Hình

`hinh/chinh/`: `far_theo_he.png`, `macro_f1_theo_he.png`, `nham_lan_P.png`, `nham_lan_B2.png`, `recall_k.png`, `ty_le_che_do.png`. `hinh/cap_toi_thieu/`: FAR, Macro-F1, nhầm lẫn của P và B2. Trục số ghi dấu phẩy thập phân.
