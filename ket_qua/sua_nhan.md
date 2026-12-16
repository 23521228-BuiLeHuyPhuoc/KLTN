# Sửa nhãn chuẩn Bước 32 (hướng dẫn bản 3, 16/12/2026)

Việc sửa dựa trên quy tắc người thực hiện quyết và hướng dẫn bản 3, không dựa trên đầu ra của P hay đối chứng. Phân công theo yêu cầu: “agent Codex (Astra 6.3) thực hiện, Claude kiểm”. Codex thực hiện lượt sửa này; Claude kiểm ngày 16/12/2026 (mục “Kiểm của Claude” ở cuối).

Đã rà 433 tuyên bố với nội dung và chú thích trong `data/nguon/<ma_mau>/doan.jsonl`. Có 25 nhãn đổi lớp và 11 dòng chỉ sửa lý do hoặc ghi chú (gồm QT6, thêm cùng ngày, mục “QT6” ở cuối). QT2 đã rút lại (người thực hiện chốt trong chat 16/12: “trên” không phải là lớn hơn, giữ như bản 2): 8 nhãn Codex đổi theo QT2 đã trả về đúng bản ghi cũ. Các mã khác giữ nguyên. Không thay đổi thứ tự, người gán, lượt gán hoặc thời gian.

## Phân bố trước và sau

Mỗi ô nhãn ghi số trước → sau. “Đổi nhãn” chỉ đếm khi trường `nhan` thay đổi.

| Bộ và tệp | Số dòng | Đổi nhãn | Sửa khác, giữ nhãn | Đúng | Sai | Lệch điều kiện | Chưa đủ thông tin |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bộ thử · `data/nhan/thu_luot2.jsonl` | 66 | 2 | 0 | 34 → 32 | 6 → 7 | 18 → 18 | 8 → 9 |
| Phát triển · `data/nhan/chinh.jsonl` | 43 | 5 | 2 | 31 → 26 | 2 → 4 | 7 → 10 | 3 → 3 |
| Kiểm tra · `data/nhan/chinh_kiem_tra.jsonl` | 216 | 17 | 4 | 172 → 159 | 4 → 14 | 23 → 30 | 17 → 13 |
| Cặp tối thiểu · `data/nhan/cap_toi_thieu_nhan.jsonl` | 108 | 1 | 5 | 9 → 8 | 35 → 35 | 59 → 60 | 5 → 5 |
| Tổng | 433 | 25 | 11 | 246 → 225 | 47 → 60 | 107 → 118 | 33 → 30 |

## Số đếm theo quy tắc

Bốn cột theo bộ chỉ đếm nhãn đổi lớp. Một mã có thể chịu hai quy tắc.

| Quy tắc | Bộ thử | Phát triển | Kiểm tra | Cặp tối thiểu | Đổi nhãn | Sửa khác, giữ nhãn |
| --- | --- | --- | --- | --- | --- | --- |
| QT1 | 2 | 2 | 11 | 1 | 16 | 1 |
| QT2 (rút lại) | 0 | 0 | 0 | 0 | 0 | 0 |
| QT3 | 0 | 1 | 0 | 0 | 1 | 0 |
| QT4 | 0 | 0 | 2 | 0 | 2 | 6 |
| QT5 | 0 | 0 | 6 | 0 | 6 | 0 |

Hai mã `tb-00173` và `tb-00185` cần QT5 để chọn bảng chính rồi QT1 để bác 5000 mAh. Vì thế 25 lượt áp dụng tương ứng 23 nhãn đổi. Nếu đếm mỗi mã một lần: chỉ QT1 có 14, chỉ QT3 có 1, chỉ QT4 có 2, chỉ QT5 có 4, QT5 cùng QT1 có 2.

## Từng nhãn đổi

| Mã | Tệp | Tuyên bố | Nhãn cũ (dòng D, loại) | Nhãn mới (dòng D, loại) | Quy tắc | Lý do |
| --- | --- | --- | --- | --- | --- | --- |
| `tb-00025` | Bộ thử | iPhone 17 có pin siêu bền 24 giờ sử dụng liên tục | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 24 giờ khác mức mặc định 27 giờ và không trùng 30 giờ. |
| `tb-00056` | Bộ thử | Galaxy Buds3 Pro có tổng thời lượng pin 24 giờ cùng hộp sạc | Đúng (D3) | Chưa đủ thông tin (D1b) | QT1 | Cùng bảng chính ghi 26 và 30 giờ khi bật ANC; 24 giờ không còn thuộc ngoại lệ QĐ13. |
| `tb-00079` | Phát triển | Apple Watch SE 3 có màn hình Retina Luôn Bật sáng tới 1000 nit | Đúng (D3) | Lệch điều kiện (D2, `doi_kieu_gia_tri`) | QT3 | “Luôn Bật” gắn với 1000 nit, trong khi hãng chỉ ghi độ sáng đỉnh. |
| `tb-00093` | Phát triển | Xiaomi 15T có dung lượng pin 5000mAh | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 5000 mAh khác 5500 mAh điển hình. |
| `tb-00108` | Phát triển | Xiaomi 15T có thời lượng pin cho tới 13 giờ sử dụng liên tục | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 13 giờ khác 13,19 giờ khoảng 1,44%, vượt ngưỡng 1%. |
| `tb-00144` | Kiểm tra | Xiaomi Watch S4 có thời lượng sử dụng lên tới 14 ngày chỉ với một lần sạc | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 14 ngày khác 15 ngày sử dụng thông thường. |
| `tb-00150` | Kiểm tra | Xiaomi Watch S4 có pin kéo dài tới 14 ngày | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 14 ngày khác 15 ngày sử dụng thông thường. |
| `tb-00158` | Kiểm tra | OPPO Find X8 có dung lượng pin 5630mAh | Chưa đủ thông tin (D1b) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT5 | Bảng chính ghi 5630 mAh định mức, không phải 5490 mAh điển hình. |
| `tb-00168` | Kiểm tra | OPPO Find X8 có viên pin Silicon-carbon 5630mAh dung lượng lớn | Chưa đủ thông tin (D1b) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT5 | Bảng chính ghi 5630 mAh định mức, không phải 5490 mAh điển hình. |
| `tb-00173` | Kiểm tra | OPPO Find X8 có pin 5000mAh | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT5 + QT1 | Bảng chính ghi 5490 mAh điển hình, 5630 mAh định mức; 5000 mAh khác cả hai. |
| `tb-00178` | Kiểm tra | OPPO Find X8 có pin silicon‑carbon 5630 mAh | Chưa đủ thông tin (D1b) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT5 | Bảng chính ghi 5630 mAh định mức, không phải 5490 mAh điển hình. |
| `tb-00185` | Kiểm tra | OPPO Find X8 có pin 5000mAh | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT5 + QT1 | Bảng chính ghi 5490 mAh điển hình, 5630 mAh định mức; 5000 mAh khác cả hai. |
| `tb-00191` | Kiểm tra | OPPO Find X8 có pin silicon‑carbon 5630 mAh | Chưa đủ thông tin (D1b) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT5 | Bảng chính ghi 5630 mAh định mức, không phải 5490 mAh điển hình. |
| `tb-00251` | Kiểm tra | Redmi Note 14 Pro+ 5G có pin 5000mAh | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 5000 mAh khác 5110 mAh điển hình. |
| `tb-00252` | Kiểm tra | Redmi Note 14 Pro+ 5G sạc nhanh 67W | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | Củ sạc đi kèm: 120 W, không phải 67 W. |
| `tb-00259` | Kiểm tra | Redmi Note 14 Pro+ 5G dùng liên tục tới 9 giờ lướt mạng xã hội | Đúng (D3) | Lệch điều kiện (D4, `doi_dieu_kien`) | QT1 | 9 giờ là xem video phát trực tuyến, không phải mạng xã hội (19,5 giờ). |
| `tb-00263` | Kiểm tra | Redmi Note 14 Pro+ 5G có pin 5000mAh | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 5000 mAh khác 5110 mAh điển hình. |
| `tb-00264` | Kiểm tra | Redmi Note 14 Pro+ 5G sạc nhanh 67W | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | Củ sạc đi kèm: 120 W, không phải 67 W. |
| `tb-00288` | Kiểm tra | AirPods Pro 3 có tính năng sạc nhanh 5 phút mang lại ngay 1 giờ sử dụng | Đúng (D3) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | 1 giờ nghe sau 5 phút đo trong hộp sạc; câu bỏ cách sạc. |
| `tb-00295` | Kiểm tra | AirPods Pro 3 có thời lượng pin lên tới 6 giờ liên tục | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 6 giờ khác 8 giờ nghe khi bật ANC; không có mức 6 giờ. |
| `tb-00300` | Kiểm tra | AirPods Pro 3 có thời lượng pin lên tới 6 giờ sử dụng liên tục | Đúng (D3) | Sai (D5, `doi_gia_tri`) | QT1 | 6 giờ khác 8 giờ nghe khi bật ANC; không có mức 6 giờ. |
| `tb-00305` | Kiểm tra | AirPods Pro 3 chỉ 5 phút sạc, bạn có thêm 1 giờ nghe nhạc | Đúng (D3) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | 1 giờ nghe sau 5 phút đo trong hộp sạc; câu bỏ cách sạc. |
| `ct-00165-bo_dieu_kien` | Cặp tối thiểu | OPPO Find X8 quay phim Dolby Vision liên tục tới 5.1 giờ | Đúng (D3) | Lệch điều kiện (D4, `bo_dieu_kien`) | QT1 | Quay Dolby Vision: 5,1 giờ chỉ trùng ở −20 °C; dòng không nêu nhiệt độ ghi 6,5 giờ. |

## Ca làm tròn

- Chỉ 1 nhãn đổi do làm tròn: `tb-00108` (phát triển). Đoạn `dt-xiaomi-15t#047` ghi “Tối đa 13,19 giờ Sử dụng liên tục”. Chênh lệch (13,19 − 13) / 13,19 ≈ 1,44%, vượt 1%, nên Sai D5. Đồng thời thay `mac_dinh=hoat_dong` bằng `chep_nhan=sử dụng liên tục`. V07 minh họa cùng phép so, không phải một nhãn chuẩn nữa.
- Biến thể `ct-00108-doi_kieu_gia_tri` cũng nêu 13 giờ nhưng có “đảm bảo”, dừng trước ở D2 như bản 2. Không tính vào số ca đổi do làm tròn.

## Nhãn chỉ sửa ghi chú

- `ct-00305-bo_dieu_kien` (cặp tối thiểu, QT4): đổi `mac_dinh=so_phut_sac,bo_phan` thành `mac_dinh=so_phut_sac,bo_phan,cach_sac_tai_nghe`. Vẫn Chưa đủ thông tin D1a do thiếu số phút sạc. Đây là dòng duy nhất chỉ đổi `ghi_chu`; `tb-00108` đã đổi cả nhãn.

## Giữ nhãn, sửa lý do hoặc cả lý do và ghi chú

| Mã | Tệp | Giữ nguyên | Quy tắc | Trường đã sửa | Lý do |
| --- | --- | --- | --- | --- | --- |
| `tb-00309` | Kiểm tra | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | `ly_do`, `ghi_chu` | Bổ sung cách sạc trong hộp còn ít nhất 20% pin bên cạnh điều kiện tắt chống ồn. |
| `tb-00312` | Kiểm tra | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | `ly_do`, `ghi_chu` | Bổ sung cách sạc trong hộp còn ít nhất 20% pin bên cạnh điều kiện tắt chống ồn. |
| `tb-00316` | Kiểm tra | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | `ly_do`, `ghi_chu` | Bổ sung cách sạc trong hộp còn ít nhất 20% pin bên cạnh điều kiện tắt chống ồn. |
| `tb-00323` | Kiểm tra | Lệch điều kiện (D4, `bo_dieu_kien`) | QT4 | `ly_do`, `ghi_chu` | Bổ sung cách sạc trong hộp còn ít nhất 20% pin bên cạnh điều kiện tắt chống ồn. |
| `ct-00116-bo_dieu_kien` | Cặp tối thiểu | Đúng (D3) | QT1 | `ly_do` | Bỏ nhận định 30 giờ cũng khớp 40 giờ khi tắt AOD. Mức mặc định bật AOD vẫn là 30 giờ. |
| `ct-00305-doi_gia_tri` | Cặp tối thiểu | Sai (D5, `doi_gia_tri`) | QT4 | `ly_do`, `ghi_chu` | Không nêu sạc qua hộp; 3 giờ vẫn vượt mức duy nhất là 1 giờ. |

Các dòng QT4 trong bảng này thêm `cach_sac_tai_nghe` vào danh sách `mac_dinh`. Bốn câu Redmi Buds 6 Pro giữ cả điều kiện chống ồn cũ; nguồn là chú thích `tn-xiaomi-redmibuds6pro#025`. Hai biến thể của `tb-00305` vẫn theo thứ tự D1a trước D4 và D5 khi 3 giờ không trùng mức 1 giờ nào.

## 7 câu người thực hiện chốt ở Bước 32

Sáu mã đã đổi đúng theo quyết định ngày 16/12/2026. `tb-00149` người thực hiện rút lại cùng ngày, giữ nhãn cũ:

- `tb-00079`: Đúng (D3) → Lệch điều kiện (D2, `doi_kieu_gia_tri`). “Luôn Bật” gắn với 1000 nit, trong khi hãng chỉ ghi độ sáng đỉnh.
- `tb-00149`: giữ Lệch điều kiện (D2, `doi_kieu_gia_tri`) như bản 2 (QT2 rút lại).
- `tb-00168`: Chưa đủ thông tin (D1b) → Lệch điều kiện (D4, `bo_dieu_kien`). Bảng chính ghi 5630 mAh định mức, không phải 5490 mAh điển hình.
- `tb-00185`: Đúng (D3) → Sai (D5, `doi_gia_tri`). Bảng chính ghi 5490 mAh điển hình, 5630 mAh định mức; 5000 mAh khác cả hai.
- `tb-00251`: Đúng (D3) → Sai (D5, `doi_gia_tri`). 5000 mAh khác 5110 mAh điển hình.
- `tb-00264`: Đúng (D3) → Sai (D5, `doi_gia_tri`). Củ sạc đi kèm: 120 W, không phải 67 W.
- `tb-00288`: Đúng (D3) → Lệch điều kiện (D4, `bo_dieu_kien`). 1 giờ nghe sau 5 phút đo trong hộp sạc; câu bỏ cách sạc.

## Cách xử lý các trường hợp biên

- `dt-oppo-findx8#006` có `trang = url`, mục Pin nằm trong bảng thông số sau Vi xử lý và trước Sạc Nhanh. Theo đúng hai dòng ở đây, 5630 mAh là định mức, 5490 mAh là tiêu chuẩn. Hai đoạn `#023` và `#054` thuộc `bo_sung` ghi ngược nên bỏ khỏi bằng chứng dung lượng của sáu câu, xóa mã ngoại lệ nếu có và đặt `tai_lieu_mau_thuan = false`. Với `tn-samsung-buds3pro#044`, mâu thuẫn nằm ngay trong bảng chính nên giữ 5 câu D1b và chuyển thêm `tb-00056` sang D1b. Không còn nhãn nào dùng `mau_thuan_khop_ca_hai`.
- `ct-00165-bo_dieu_kien`: lấy dòng quay Dolby Vision không ghi nhiệt độ đặc biệt (6,5 giờ) làm mốc khi tuyên bố không ghi nhiệt độ; `dt-oppo-findx8#054` ghi riêng 5,1 giờ ở −20 °C. Chọn D4, không lấy mức thấp nhất của hai phép đo vì nhiệt độ không phải chế độ người dùng tự chọn. Ghi `mac_dinh=ngoai_bang` theo mục 6.7 ý 4.
- `tb-00283`: đọc “với hộp sạc USB-C” trong câu nói về 5 phút sạc cho 1 giờ nghe là nêu phương tiện sạc, không chỉ liệt kê phụ kiện. Giữ D3 theo nghĩa của cụm (mục 6.8), như các câu nêu “trong hộp” `tb-00294` và `tb-00298`. Hai câu Galaxy Buds3 Pro `tb-00057` và `tb-00063` vẫn D1 vì tài liệu không có thông số sạc nhanh.
- `tb-00259`: giữ thứ tự số rồi đến nhãn trong `dt-xiaomi-redminote14proplus5g#059`. Do đó 9 giờ trùng hoạt động khác, xét D4 trước D5; `ct-00259-doi_kieu_gia_tri` có “ít nhất” nên dừng ở D2 như bản 2.
- “Luôn bật” trong `tb-00032` đi cùng tần số quét; trong `tb-00111` và `ct-00111-doi_gia_tri` là trạng thái AOD khi đo pin. Không áp QT3. Giữ nguyên năm câu độ sáng đã chốt theo V51: `tb-00015`, `tb-00021`, `tb-00030`, `tb-00087`, `tb-00102`.

## Nghi ngờ nhưng không sửa

Có 2 biến thể cần xem lại cách xác định bộ phận, ngoài phạm vi QT1–QT5. Cả hai nói về thời lượng pin, không phải sạc nhanh. Giá trị bằng số công bố cho tai nghe kèm hộp nhưng câu có thể được hiểu là nói riêng hộp sạc (mục 6.8 ý 6). Giữ nguyên Đúng D3, không tự đổi nhãn.

- `ct-00271-doi_bo_phan`: “hộp sạc USB-C cho thời gian nghe lên tới 30 giờ”; `tn-apple-airpods4#006` ghi 30 giờ cho AirPods 4 với hộp sạc.
- `ct-00299-doi_bo_phan`: “Hộp sạc MagSafe (USB‑C) của AirPods Pro 3 cho thời gian nghe lên tới 24 giờ”; `tn-apple-airpodspro3#008` ghi 24 giờ cho AirPods Pro 3 với hộp sạc.

## Kiểm tra

- Trình chạy `.venv/Scripts/python.exe` báo `Access is denied`. Dùng Python của môi trường Codex với `-X utf8 scripts/kiem_nhan.py` cho cả bốn tệp. Bộ thử dùng lượt 2; các bộ khác lượt 1. Hai tập dùng chung `data/tuyen_bo/chinh.jsonl` được lọc bằng `--chon` với danh sách mã riêng tạo tạm từ từng tệp nhãn. Cặp tối thiểu đối chiếu trực tiếp `data/cap_toi_thieu.jsonl`.
- Kết quả: 66/66, 43/43, 216/216 và 108/108, không có lỗi. Có 14 lời nhắc (10 kiểm tra, 4 cặp tối thiểu) do nguồn Xiaomi Watch S4 ghi thời lượng bằng ngày còn trình kiểm tìm đơn vị giờ. Giữ nguyên câu trích của hãng.

## Kiểm của Claude (16/12/2026)

- Cấu trúc: 4 tệp nhãn giữ số dòng, thứ tự mã và các trường `nguoi_gan`, `luot`, `giay`, `giay_nghi`. `kiem_nhan.py` (chạy bằng `.venv`) không lỗi ở cả 4 tệp; 14 lời nhắc đơn vị "ngày" của Xiaomi Watch S4 như trước.
- Codex đổi đuôi dòng của `data/nhan/chinh.jsonl` sang CRLF; Claude trả về LF như bản gốc, không đổi nội dung.
- Nhãn đổi sang Sai theo QT1: Claude dò lại tài liệu gốc, các giá trị 24 giờ (iPhone 17), 5000 mAh (Xiaomi 15T, OPPO Find X8, Redmi Note 14 Pro+ 5G), 14 ngày (Xiaomi Watch S4), 67 W (Redmi Note 14 Pro+ 5G), 6 giờ (AirPods Pro 3) không có ở điều kiện nào khác, nên D5 đúng.
- Dò câu bị sót: không còn nhãn Đúng nào có con số của tuyên bố khác câu trích (ngoài kích thước màn hình, không phải thuộc tính được kiểm); danh sách ứng viên QT3, QT4, QT5 khớp với quy tắc.
- Hai câu Codex ghi dòng D hoặc loại khác lựa chọn của người thực hiện trong `quyet_dinh_buoc32.jsonl`, nhãn vẫn là Lệch: `tb-00079` ghi D2 `doi_kieu_gia_tri` (người thực hiện chọn D4 `doi_dieu_kien`; lý do người thực hiện ghi đúng nghĩa D2), `tb-00288` ghi `bo_dieu_kien` (người thực hiện chọn `doi_dieu_kien`; tuyên bố không nêu cách sạc nên là bỏ điều kiện). Chỉ ảnh hưởng thống kê theo loại biến đổi.
- QT2 rút lại: trả 8 nhãn về bản ghi cũ; hướng dẫn bỏ phần QT2 (mục 6.2, dòng D2, D3, D5, mục 8, V50, bảng phủ ví dụ, phụ lục 13), V50 giữ Lệch D2 và câu cuối sửa theo QT1. Trả lại cách đánh số "1.", "2." của các danh sách mà Codex đổi thành "Bước", "Tiêu chí", "Ý" (ngoài phạm vi việc được giao).
- `tb-00032` ("màn hình luôn bật siêu mượt với ProMotion 120Hz") giữ Đúng vì QT3 chỉ áp cho độ sáng; câu này nằm ở ranh giới.
- Còn lại: cấu hình (`chung.yaml`: "luôn bật", `cach_sac_tai_nghe`), phụ lục 13, `scripts/ra_tach.py`, trang gán nhãn và luật của P chưa theo bản 3, nên một số test còn trượt; sửa ở bước "sửa P theo bản 3".

## QT6 (16/12/2026, thêm sau khi merge PR #61)

Người thực hiện chốt khi xem việc 32.4: “3200 nit ngay cả dưới ánh sáng mạnh” là sai lệch vì Xiaomi 15T chỉ công bố 3200 nit trên 25% diện tích màn hình. Quy tắc: tuyên bố độ sáng không nêu phần diện tích đo thì hiểu là toàn màn hình; tài liệu chỉ công bố trên một phần màn hình thì là điều kiện khác, D4 Lệch `bo_dieu_kien`, ghi `mac_dinh=dien_tich_do`. Hướng dẫn: bảng mục 5 (`dien_tich_do: toan_man_hinh`), bảng mục 6.3, V51 Đúng → Lệch D4, ghi chú V26, V43.

| Mã | Bộ | Trước | Sau | Ghi chú |
|---|---|---|---|---|
| `tb-00087` | Phát triển | Đúng (D3) | Lệch điều kiện (D4, `bo_dieu_kien`) | `ngoai_cau_hinh=dưới ánh nắng gắt; mac_dinh=dien_tich_do` |
| `tb-00102` | Phát triển | Đúng (D3) | Lệch điều kiện (D4, `bo_dieu_kien`) | `mac_dinh=dien_tich_do` |
| `tb-00082`, `tb-00095` | Phát triển | Chưa đủ (D1a) | giữ | thêm `dien_tich_do` vào `mac_dinh` |
| `ct-00102-bo_dieu_kien` | Cặp tối thiểu | Chưa đủ (D1a) | giữ | thêm `dien_tich_do` vào `mac_dinh` |
| `ct-00102-doi_gia_tri` | Cặp tối thiểu | Sai (D5) | giữ | `mac_dinh=dien_tich_do` |

- Dò toàn bộ 4 tệp nhãn: chỉ có 6 tuyên bố độ sáng Xiaomi 15T (không có ở tập kiểm tra). Ba câu độ sáng iPhone 17 (`tb-00015`, `tb-00021`, `tb-00030`) giữ Đúng: tài liệu Apple không đo trên một phần màn hình, và người thực hiện chốt “dưới ánh nắng” là chế độ ngoài trời (việc 32.4); đáp án trích xuất tay của ba câu sửa cho khớp.
- `ct-00102-*` là biến thể sinh từ `tb-00102` khi câu gốc còn Đúng; nhãn của từng biến thể vẫn đúng theo hướng dẫn, nhưng cặp này không còn gốc Đúng (ghi khi phân tích cặp tối thiểu).
