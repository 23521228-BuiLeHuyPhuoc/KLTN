# Phân tích lỗi của P theo nguồn gốc (Bước 38, 17/12/2026)

Tệp này ghi số liệu và quan sát cho Bước 39 (thảo luận) và mục mối đe dọa đến tính hợp lệ (T6.3). Đây chưa phải văn bản Chương 4. Bảng 12 của T6.9 lấy từ mục 2. Độ đúng trích xuất trên tập kiểm tra (bảng 8) nằm ở mục 8 (dò tay xong 18/12).

## 0. Cách làm

- Quần thể là 216 tuyên bố thường của tập kiểm tra, cấu hình chính của P (`gpt-oss_120b_k5_am_tiet`). Một lỗi là một tuyên bố mà nhãn P khác nhãn chuẩn. Có 159 lỗi.
- Mẫu gồm 60 lỗi, chọn ngẫu nhiên đơn giản với seed 20261217 (`ket_qua/kiem_tra/phan_tich_loi/mau_60_loi.json`). `scripts/phan_tich_loi.py` chọn lại mẫu và báo lỗi nếu khác tệp đã lưu.
- Với mỗi lỗi, Opus đọc đủ các phần sau:
  + nhãn chuẩn (dòng D, đoạn bằng chứng, câu trích, lý do);
  + đầu ra của P (dòng D, ghi chú, dấu vết quyết định);
  + 5 đoạn truy hồi;
  + trường trích xuất ở phía tuyên bố và phía tài liệu;
  + các mục mà bước neo nguồn đã bỏ.
- Khi cần, Opus chạy lại hàm đọc giá trị và đọc mã quyết định để xác định bước nào gây ra lỗi.
- Nguồn gốc chính là bước mà nếu chỉ sửa bước đó thì P có thể ra đúng nhãn. Khi phải sửa thêm một bước khác thì bước đó ghi ở cột nguồn phụ.
- Lỗi do cấu hình được xếp vào nguồn gốc "quyết định", nguyên nhân "cấu hình chưa bao phủ". Ở các lỗi này, LLM đã trả đúng cụm chữ. Cấu hình là tri thức mà bước quyết định dùng để hiểu cụm điều kiện, cách hiểu mặc định và phạm vi áp dụng, nên cụm đúng vẫn không được hiểu.
- Không sửa nhãn chuẩn, cấu hình, câu lệnh hay mã P. Cấu hình đã khóa ở Bước 33 (tag `khoa-cau-hinh`).
- Có ba tệp kết quả:
  + Phân loại tay: `ket_qua/kiem_tra/phan_tich_loi/phan_loai_60.csv` (mỗi lỗi một dòng, kèm mô tả).
  + Tổng hợp tự động 159 lỗi: `ket_qua/kiem_tra/phan_tich_loi/tong_hop_loi.csv`.
  + Bảng đếm: `ket_qua/kiem_tra/bang/phan_tich_loi.csv`.
- Chạy lại bằng lệnh `python scripts/phan_tich_loi.py`. Lệnh này chỉ đọc tệp và không gọi LLM.

## 1. Toàn bộ 159 lỗi theo dấu vết của P (tự động)

| Nhãn chuẩn → nhãn P | Toàn bộ | Trong mẫu |
|---|---|---|
| Đúng → Chưa đủ | 99 | 37 |
| Lệch → Chưa đủ | 25 | 10 |
| Đúng → Lệch | 23 | 9 |
| Sai → Chưa đủ | 8 | 3 |
| Lệch → Sai, Sai → Lỗi kỹ thuật, Lệch → Đúng, Chưa đủ → Sai | mỗi loại 1 | 1 (Lệch → Đúng) |

| Nhóm theo dấu vết của P | Toàn bộ | Trong mẫu |
|---|---|---|
| D1a, cụm lạ ở mục tài liệu | 43 | 17 |
| D1b, tài liệu ghi hai giá trị khác nhau | 33 | 13 |
| D1a, cụm của tuyên bố chưa hiểu | 30 | 13 |
| D4, Lệch sai | 23 | 9 |
| D1a, trích xuất thất bại vì đơn vị không đọc được ("ngày") | 11 | 1 |
| D1a, trích xuất thất bại vì số không đọc được ("IP69", "3x") | 7 | 4 |
| D1a, điều kiện không có mặc định | 6 | 2 |
| D5, D6, D3, lỗi kỹ thuật | 6 | 1 |

Có 132 trên 159 lỗi (83,0%) là P trả Chưa đủ khi nhãn chuẩn là Đúng, Lệch hay Sai. Nghĩa là P thường từ chối kết luận chứ ít khi kết luận sai. Chỉ một lỗi là nhận sai một tuyên bố Lệch thành Đúng (tb-00322, trường hợp 5 ở mục 7). Lỗi này chính là FAR 1/57 ở Bước 37.

Mẫu 60 có tỉ lệ các nhóm gần với toàn bộ, trừ nhóm "đơn vị ngày": nhóm này có 11 lỗi ở toàn bộ nhưng chỉ 1 lỗi rơi vào mẫu. Vì vậy mục 2 ước thấp phần "thiếu bằng chứng". Mục 3 bổ sung bằng số đếm trên toàn bộ.

## 2. Phân loại tay 60 lỗi (bảng 12)

KTC 95% tính theo Wilson trên n = 60.

| Nguồn gốc | Số lỗi | Tỉ lệ | KTC 95% |
|---|---|---|---|
| Tách tuyên bố | 0 | 0% | 0–6,0% |
| Truy hồi | 0 | 0% | 0–6,0% |
| Trích xuất | 39 | 65,0% | 52,4–75,8% |
| Quyết định: cấu hình chưa bao phủ | 16 | 26,7% | 17,1–39,0% |
| Quyết định: luật quyết định | 5 | 8,3% | 3,6–18,1% |
| Nhãn chuẩn | 0 (5 lỗi có nhãn phụ thuộc cách hiểu, xem mục 6) | 0% | 0–6,0% |

| Loại lỗi | Số lỗi | Tỉ lệ |
|---|---|---|
| Sai điều kiện | 55 | 91,7% (KTC 81,9–96,4%) |
| Thiếu bằng chứng | 5 | 8,3% |
| Sai sản phẩm | 0 | 0% |
| Sai phiên bản | 0 | 0% |

| Nguyên nhân của 55 lỗi điều kiện | Số lỗi |
|---|---|
| Trích xuất bỏ sót hoặc trích sai | 34 |
| Cấu hình chưa bao phủ hoặc sai phạm vi áp dụng | 16 |
| Quyết định sai dù trường đầu vào đúng | 5 |
| Truy hồi thiếu chú thích | 0 |

Phía gây lỗi: phía tài liệu 40 lỗi, phía tuyên bố 19 lỗi, cả hai phía 1 lỗi.

| Nhóm lỗi | Số lỗi | Mô tả |
|---|---|---|
| Tiêu đề hay tên gọi bị lấy làm điều kiện | 17 | LLM ghi tiêu đề nhóm ("Độ bền", "Pin dung lượng lớn"), tên thuộc tính ("tần số làm mới", chữ "nghe" của "thời gian nghe"), câu hỏi của mục hỏi đáp, tên tính năng ("sạc nhanh thông minh", "hỗ trợ Qi, USB‑C") hay nhãn cột ("Màn hình chính") vào điều kiện tự do, nên P dừng ở D1a. |
| Điều kiện trích sai hoặc bỏ sót | 16 | Ví dụ: gắn bộ tiếp hợp 50W cho mức 80W của OPPO; zoom kỹ thuật số 100x thiếu loại zoom; mục 30 giờ thiếu "kèm hộp sạc"; IP57 chỉ ghi hộp sạc. |
| Cụm điều kiện thật chưa có trong cấu hình | 14 | Ví dụ: "phát video", "không dây", "bật Chủ Động Khử Tiếng Ồn", "Thiết Bị Trợ Thính", "Always On Display", HBM của đồng hồ, điều kiện thử nước (nước thường, 10 phút, 1,5 m). |
| Bộ đọc giá trị chưa bao phủ | 3 | Bộ đọc chưa nhận đơn vị "ngày" và mã IP69 (chữ số nước 9), nên neo nguồn bỏ giá trị của tuyên bố. |
| Kiểu giá trị mặc định không loại mục | 3 | Tuyên bố không nêu kiểu dung lượng. Kiểu mặc định "điển hình" chỉ được ghi chú, không dùng để loại mục "định mức", nên P ra D1b. |
| Số kèm đơn vị | 2 | LLM ghi giá trị là "3x" thay vì "3", nên bộ đọc không đọc được số. |
| Thuộc tính nhiều mức | 2 | Điện thoại có nhiều mức zoom quang học (2X và 4X; 3x và 5x), nhưng luật D1b coi đó là tài liệu mâu thuẫn. |
| Củ sạc đi kèm | 2 | Cấu hình không ghi được "củ sạc 120W đi kèm". Cách hiểu "không mua thêm" nên coi bộ tiếp hợp 120W là đồ mua riêng. |
| Nhầm vai khi trích | 1 | Cả hai phía lấy số phút sạc (5 phút) làm giá trị. |

Nhận xét:

- Khoảng hai phần ba lỗi bắt đầu ở bước trích xuất, chủ yếu ở phía tài liệu. Kiểu lỗi nổi bật nhất là LLM đưa chữ không phải điều kiện vào điều kiện tự do: tiêu đề, câu hỏi, tên thuộc tính, tên tính năng. Thiết kế của P chặn mọi cụm lạ bằng D1a để tránh kết luận khi chưa hiểu điều kiện. Vì vậy mỗi cụm thừa như thế biến một tuyên bố Đúng thành Chưa đủ. Đây là cái giá của thiết kế thận trọng (xem T5.7). Nó giải thích Recall Đúng thấp (23,3%) đi cùng FAR thấp (1,8%) ở Bước 37.
- Khoảng một phần tư lỗi là cấu hình chưa bao phủ. Các cụm này đến từ những hãng chỉ có trong tập kiểm tra, như cách viết của Apple ("Chủ Động Khử Tiếng Ồn") và của Samsung ("phát video", "Always On Display"). Cấu hình đã khóa ở Bước 33 nên không được bổ sung. Đây là bằng chứng cho giới hạn khái quát của cách làm dựa trên cấu hình.
- Chỉ 5 lỗi (8,3%) do luật quyết định sai khi trường đầu vào đúng. Cả 5 thuộc hai chỗ có thể sửa ở bản sau: thuộc tính nhiều mức và kiểu giá trị mặc định. Mục 4 nói rõ hai chỗ này.

## 3. Bổ sung trên toàn bộ 159 lỗi

- Truy hồi: chỉ 1/159 lỗi có top 5 không chứa đoạn bằng chứng nào của nhãn chuẩn. Đó là tb-00190, nhãn chuẩn Lệch, P ra Sai: P so "zoom lên tới 120x" với zoom quang học 3x vì không thấy đoạn ghi 120x. Trong mẫu, một số lỗi thiếu một phần đoạn chuẩn, ví dụ tb-00160 thiếu đoạn #013 ghi "Sạc x 1". Nhưng ở các lỗi đó, đoạn còn lại đủ để kết luận và lỗi nằm ở bước sau. Truy hồi BM25 k = 5 không phải nguồn lỗi đáng kể.
- Trích xuất thất bại ở phía tuyên bố: 18/159 lỗi. Có ba nguyên nhân:
  + 11 lỗi vì đơn vị "ngày" (thời lượng pin và sạc nhanh của Xiaomi Watch S4);
  + 4 lỗi vì mã IP69 (OPPO Find X8);
  + 3 lỗi vì LLM ghi "3x" (Galaxy S25 Ultra).
- 15/18 lỗi trên (11 + 4) là bộ đọc giá trị chưa bao phủ. Nếu thêm "ngày" (quy ra giờ) và chữ số nước 9 thì sửa được cả nhóm. Việc này cũng không được làm trên tập kiểm tra.

## 4. Lỗi của luật quyết định (để thảo luận)

- **Thuộc tính nhiều mức (tb-00236, tb-00217).** Tài liệu Redmi Note 14 Pro+ ghi "thu phóng quang học 2X và 4X". Trích xuất đúng cả hai mục, cùng loại quang học. Tuyên bố "thu phóng quang học 4X" khớp một mức, nhưng D1b thấy hai giá trị khác nhau ở cùng điều kiện nên trả Chưa đủ. Với zoom, nhiều mức là nhiều ống kính, không phải mâu thuẫn. Đặc tả T4.3 chưa phân biệt thuộc tính một giá trị với thuộc tính liệt kê nhiều mức.
- **Kiểu giá trị mặc định (tb-00211, tb-00178, tb-00185).**
  + Tuyên bố "Galaxy S25 Ultra có pin 6000mAh" không nêu kiểu dung lượng. Hướng dẫn hiểu mặc định là điển hình (5.000 mAh), nên 6000 cao hơn mọi giá trị và nhãn là Sai.
  + Mã P chỉ dùng kiểu giá trị để so khi tuyên bố ghi rõ kiểu ("mặc định chỉ ghi chú, so ở khac_biet"). Vì thế mục định mức 4.855 mAh vẫn nằm trong tập so và P ra D1b.
  + Với OPPO, cách hiểu mặc định này cùng luật QT5 (lấy trang chính khi trang bổ sung mâu thuẫn) sẽ cho đúng nhãn chuẩn.
  + Đây là chỗ mã P lệch với hướng dẫn gán nhãn. Không sửa vì đã khóa.

## 5. Ghi chú `nham_vai` và cặp tối thiểu

- Nhãn chuẩn không có ghi chú `nham_vai=<cụm>` nào: 0/216 tuyên bố thường, 0/89 biến thể cặp tối thiểu. Tập kiểm tra không có tuyên bố nào lấy con số chỉ dùng làm điều kiện trong tài liệu (như số phút sạc) để làm giá trị.
- Ở phía P, trích xuất lấy số phút sạc làm giá trị ở 3 tuyên bố có lỗi (tb-00298, tb-00309, tb-00323), đều là sạc nhanh của tai nghe ("5 phút sạc cho 1 giờ / 2 giờ nghe"). Đây là nhầm vai do LLM, không phải do tuyên bố. Trong mẫu, lỗi này là nguồn chính ở 1 lỗi và nguồn phụ ở 1 lỗi.
- Cặp tối thiểu (chỉ tổng hợp tự động, không phân loại tay): P sai 63/89 biến thể.
  + Có 61/63 lỗi là P trả Chưa đủ, phần lớn qua D1a:
    - cụm của tuyên bố chưa hiểu: 27;
    - cụm lạ ở mục tài liệu: 12;
    - trích xuất thất bại: 9.
  + Phép biến đổi thường thêm hay đổi một cụm điều kiện ("khi ngâm ở độ sâu 3 m", "bơi ở biển", "lướt mạng xã hội", "phát trực tuyến"). Cấu hình không có cụm đó nên P không nhận ra điều kiện đã bị đổi và từ chối kết luận, thay vì trả Lệch hay Sai.
  + Đây cũng là lý do F1 Lệch của P thấp.

## 6. Nhãn chuẩn (ghi vào T6.3)

- Không lỗi nào có nguồn gốc chính là nhãn chuẩn. Không sửa nhãn nào.
- 5/60 lỗi có nhãn chuẩn phụ thuộc cách hiểu mặc định. Bước 37 đã đo độ nhạy theo cách hiểu của người đọc cho các nhãn này:
  + Đồng hồ Xiaomi Watch S4 "độ sáng cực đại 2.200 nit" (tb-00135, tb-00140): người dùng không chắc. Nếu đổi sang Chưa đủ thì P đúng.
  + OPPO "độ sáng tối đa 4500 nits" (tb-00167): theo cách hiểu người đọc là Chưa đủ, trùng với P.
  + Zoom 100x, 120x (tb-00164, tb-00214): theo cách hiểu người đọc là Đúng. P vẫn sai (Chưa đủ).
- Vậy có tối đa 3/60 lỗi (5%) mà P có thể được tính đúng nếu đổi cách hiểu mặc định. Số này nhỏ và không đổi kết luận của mục 2.
- Tài liệu OPPO tự mâu thuẫn về dung lượng pin:
  + Bảng thông số chính (#006) ghi "Giá trị định mức: 5630mAh | Giá trị tiêu chuẩn: 5490mAh".
  + Trang bổ sung (#054) ghi 5630 mAh là "dung lượng tiêu chuẩn" và 5.490 mAh là "giá trị định mức".
  + Nhãn chuẩn theo QT5 (lấy trang chính). Đây là ví dụ nên đưa vào T6.3 về độ tin cậy của tài liệu hãng.

## 7. Trường hợp điển hình (đưa vào khóa luận)

1. **Câu hỏi của mục hỏi đáp bị lấy làm điều kiện (tb-00197, Đúng → Chưa đủ).**
   + Tuyên bố: "Galaxy S25 Ultra có dung lượng pin 5000 mAh". Tài liệu ghi "Dung lượng pin (mAh, Typical) 5000".
   + Truy hồi lấy đủ đoạn. LLM trích đúng giá trị 5000 mAh nhưng ghi câu hỏi "Pin Galaxy S25 Ultra sử dụng được bao lâu?" làm điều kiện của mục tài liệu.
   + Luật chặn cụm lạ trả D1a.
   + Ví dụ này cho thấy nhóm lỗi lớn nhất và cái giá của thiết kế thận trọng.
2. **Trích nhầm điều kiện thành Lệch sai (tb-00160, Đúng → Lệch).**
   + Tuyên bố: "OPPO Find X8 sạc nhanh SuperVOOC 80W". Tài liệu ghi "sạc có dây SuperVOOCTM 80W hoặc sạc không dây AirVOOCTM 50W" và có "Sạc x 1" trong hộp.
   + LLM gắn "bộ tiếp hợp 50W, sạc không dây" cho mục 80W.
   + P kết luận 80W chỉ đạt với bộ tiếp hợp khác đồ trong hộp nên ra Lệch. Đây là kiểu lỗi làm P nghi ngờ quá mức một tuyên bố đúng.
3. **Cấu hình chưa bao phủ cách viết của hãng mới (tb-00286, Đúng → Chưa đủ).**
   + Tuyên bố: "AirPods Pro 3 có thời lượng pin lên đến 8 giờ nghe liên tục khi bật Chủ Động Khử Tiếng Ồn". Tài liệu ghi đúng 8 giờ khi bật tính năng này.
   + Cấu hình có "khử tiếng ồn chủ động" nhưng không có thứ tự chữ của Apple, nên cụm không được hiểu và P ra D1a.
4. **Luật D1b với thuộc tính nhiều mức (tb-00236, Đúng → Chưa đủ).**
   + Trích xuất đúng cả hai mục "thu phóng quang học 2X và 4X".
   + P vẫn coi là tài liệu mâu thuẫn. Đây là lỗi của đặc tả, không phải của LLM (mục 4).
5. **Lỗi nhận Lệch thành Đúng duy nhất (tb-00322, Lệch → Đúng).**
   + Tuyên bố: "Redmi Buds 6 Pro có thời lượng pin 36 giờ cùng hộp sạc". Hãng đo 36 giờ khi tắt chống ồn; điều kiện này nằm ở một chú thích riêng ("tắt chức năng chống ồn").
   + Mục 36 giờ được trích không kèm điều kiện đó. Cụm "tắt chức năng chống ồn" cũng chưa có trong cấu hình (chỉ có "tắt chống ồn", "tắt khử ồn"). Vì vậy khóa chế độ chống ồn không áp dụng, cách hiểu mặc định (bật chống ồn) không được dùng, và P ra Đúng.
   + Đây là lỗi duy nhất làm FAR khác 0 và cho thấy điều kiện nằm ở chú thích là điểm yếu còn lại.

## 8. Độ đúng trích xuất trên tập kiểm tra (bảng 8)

Làm ngày 17–18/12/2026.

- Chọn 30/216 tuyên bố, phân tầng theo mẫu, seed 20261217 (`data/nhan/mau_trich_xuat_tay_kiem_tra.json`). Đầu vào chỉ gồm tuyên bố, đoạn và câu trích, không có nhãn (`data/nhan/dau_vao_trich_xuat_tay_kiem_tra.json`).
- Bản nháp: agent Opus soạn từ đầu, không mở nhãn, đầu ra của các hệ hay bản nháp cũ của Sonnet (bản Sonnet bị bỏ trước khi dò). 18/30 câu đánh dấu phân vân (`data/nhan/nhap_trich_xuat_tay_kiem_tra.jsonl`).
- Người thực hiện dò đủ 30/30 câu trên trang `data/nhan/cong_cu_do_trich_xuat_kiem_tra.html` (787 giây, trung vị 17 giây mỗi câu) và **không sửa ô nào**. Đáp án (`data/nhan/trich_xuat_tay_kiem_tra.jsonl`) vì vậy trùng bản nháp AI đã được duyệt. Ở tập phát triển, 22/788 ô (2,8%) đã đổi so với bản nháp. Đây là giới hạn thiên lệch neo, ghi vào T6.3.
- Chấm bằng `scripts/do_dung_trich_xuat.py --buoc "Bước 38, việc 38.4"` như ở tập phát triển. Cách chính không chấm phía tài liệu của 2 câu có đoạn nằm ngoài truy hồi (`tb-00145`, `tb-00263`); cách thứ hai (`--tinh-ngoai-truy-hoi`) tính 2 câu này là bỏ sót. Kết quả: `ket_qua/kiem_tra/do_dung_trich_xuat/` và `ket_qua/kiem_tra/do_dung_trich_xuat_tinh_ngoai_truy_hoi/`.

**Cả phiếu đúng (mọi trường đều đúng):**

| Phía | P | P−NN | P ở tập phát triển |
|---|---|---|---|
| Tuyên bố | 19/30 (63,3%) | 17/30 (56,7%) | 41/50 (82,0%) |
| Tài liệu, không chấm mục ngoài truy hồi | 6/28 (21,4%) | 7/28 (25,0%) | 32/44 (72,7%) |
| Tài liệu, tính mục ngoài truy hồi là bỏ sót | 6/30 (20,0%) | 7/30 (23,3%) | |

Theo từng trường (P, cách chính; bảng đầy đủ trong báo cáo):

| Trường | Tuyên bố | Tài liệu |
|---|---|---|
| Sản phẩm, thông số | 30/30 | 25/28 |
| Giá trị | 26/30 (86,7%) | 25/28 (89,3%) |
| Bộ phận | 28/30 | 20/28 (71,4%) |
| Điều kiện 7 (7a+7b+7c) | 22/30 (73,3%) | 6/28 (21,4%) |

Nhận xét:

- Phía tài liệu sai chủ yếu ở điều kiện: P bỏ sót điều kiện hãng ghi rõ (zoom kỹ thuật số, tần số quét tối đa, dung lượng điển hình, diện tích đo 1%, chống ồn bật/tắt, bộ phận tai nghe), và đưa tiêu đề, nhãn dòng vào điều kiện khác ("Độ bền", "Độ sáng tối đa", "Thời gian phát lại Video (Giờ)", "Thời lượng pin dài"). Đây cùng là hai nhóm lỗi lớn nhất của mục 2.
- Giá trị sai ở 4 câu phía tuyên bố: 3 câu sạc nhanh P lấy số phút sạc làm giá trị (`tb-00134`, `tb-00142`, `tb-00309`; kiểu `nham_vai` của mục 5), 1 câu P không đọc được "15 ngày" (`tb-00145`). Ba câu sạc nhanh đó cũng bỏ sót ở phía tài liệu.
- Bộ phận: P gán mã IP của AirPods cho hộp sạc (`tb-00273`, `tb-00290`), cùng lỗi đã thấy ở Bước 37.
- P−NN (bỏ neo nguồn) gần bằng P: tuyên bố kém hơn 2 câu, tài liệu hơn 1 câu. Neo nguồn không phải chỗ quyết định độ đúng trích xuất ở đây.
- Độ nhạy theo ô phân vân: 3 phiếu tài liệu chỉ sai ở một ô bản nháp đã đánh dấu phân vân (`tb-00128` cụm "dưới nắng chói", `tb-00238` củ sạc 120W đi kèm, `tb-00291` cụm "AirPods Pro và hộp sạc"). Nếu ba ô này theo đầu ra của P, phía tài liệu lên 9/28 (32,1%). Kết luận không đổi: phía tài liệu thấp hơn nhiều so với tập phát triển.
- Đơn vị "ngày" của đáp án quy ra giờ (2 ngày = 48 giờ). Cách quy này không đổi kết quả chấm: P không đọc ra số ngày ở cả 3 câu.
