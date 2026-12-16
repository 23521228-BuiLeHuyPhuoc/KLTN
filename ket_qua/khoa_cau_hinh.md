# Khóa cấu hình (Bước 33)

- Thời điểm sinh: 2026-12-17T00:12:33+07:00
- Commit HEAD lúc sinh: `fbdd56e65612e3d79a93357a1f3cd0052f190303`
- Ghi chú: tag `khoa-cau-hinh` gắn vào commit chứa tệp này.

## 1. Mô hình ngôn ngữ

P (trích xuất), B0, B1, B2 và tách tuyên bố tự động đều dùng `gpt-oss:120b` qua Ollama Cloud (người thực hiện chốt 15/12).

- Nhà cung cấp trong nhật ký: `ollama`; mô hình thực: `gpt-oss:120b`
- Tham số của lần gọi gần nhất (2026-12-16T16:21:19.614990+00:00): `{"max_output_tokens": 8192, "reasoning_effort": "medium", "temperature": 0}`
- Chế độ: `live`, timeout 180.0 giây, thử lại tối đa 2
- Nhiệt độ: 0; trần token ra mặc định (B1, B2, B0): 8192; P: 8192; tách tự động: 4096 (đầu ra bị cắt thì gọi lại một lần với trần gấp đôi)
- Tham số gọi qua Ollama: `{"max_output_tokens": 8192, "reasoning_effort": "medium", "temperature": 0}`

## 2. Câu lệnh

Dấu vân tay là SHA-256 của câu lệnh dựng bằng `ghep_cau_lenh` của hệ với đầu vào giả cố định trong `scripts/khoa_cau_hinh.py` (cùng mã, cùng cấu hình thì cùng mã băm).

| Hệ | Dấu vân tay câu lệnh |
|---|---|
| P | `6690ba10383c00a13a9b41d37b2c58303024e7f1dbee329e8231ef353881cca6` |
| B0 | `a06af64f203fa18f8745ab1423bc2350d278dfd5069816bbca3d685b05e472c0` |
| B1 | `040350dcab58167823036c5a9b648e8ed494346bdef9fffe422c45b8a79dd3f0` |
| B2 | `f9265b80328b7461da288ade7f20e3624d7ef17d20efd7306250a7ccb51f1cb7` |
| tach_tu_dong | `9cd035dc9160233be71ebeb743b6aa395213629342edcc577f4da332e027e125` |

### Tệp dựng câu lệnh của P

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `src/kiemchung/trich_xuat.py` | `d66e921796fc699f4cc2c343e92dfc5e39ad5704083169d2cb8f9572803df2e8` | `dbc8346382a7d6ebac7f71a53ab3183ae312a3d0` |
| `data/cau_hinh/chung.yaml` | `22c2ca629ad9c0cd56a135565a26f3e8126272896ccc3d2116add233d03490d6` | `d9ca22c03bd0c054adf4dd851fbd008601ea59a1` |
| `data/cau_hinh/dien_thoai.yaml` | `a06d8d875ffe18a0e3c10f51b016727a63c8e22f8c2c3b00dee33fc91a05a510` | `0be0b6603d43698df2ca3fe8ad9c294fe49c3195` |
| `data/cau_hinh/tai_nghe.yaml` | `287d8e5b9fa95433782809d1e83306ef851269eed4cae23c9e3098589a9e03f1` | `efa425d51b018ef24ac524511767d250fdb509dc` |
| `data/cau_hinh/dong_ho.yaml` | `4401528de5e79fba8f6085d0d1cc96cbff657cbaac10d224b7bd1602c5a1c715` | `263bab5c4f98b3a58eb312edbf47c44e9374f87d` |

### Tệp dựng câu lệnh của B0

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `src/kiemchung/doi_chung/b0.py` | `cf1e6bb0353dbc6f99bc22f054a2e6b99065fdc6c3eeec636789fa36aee33859` | `71eb9e2e34fff244a312aea6e57aef3dc37283f7` |

### Tệp dựng câu lệnh của B1

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `src/kiemchung/doi_chung/b1.py` | `ca39f429f5b693df5a99b59e4f3dfa2498b5c35a876b7c2abc47466ed53bf4fc` | `0b8c685ba675a84da3911a216c33a3e7b3ba85d7` |
| `src/kiemchung/doi_chung/chung.py` | `8ed391abcdb74e9095f124d5f9448305ab400cc690cb9e6eceb47a09f2cd90b9` | `c7c5c952dd751c3f9e277fac9d4e222419d9f0c8` |
| `src/kiemchung/doi_chung/huong_dan.py` | `94e45f7c8ce9d2313b2e294b1fed26c99dfd27d741d3a90bdf43039430873edc` | `ad6ec7079b977816ee3630c2b548f1b5d29181e5` |
| `data/huong_dan_gan_nhan.md` | `b77760e1296d38b224d94c97d1c80765ba2e5a425eff7cac462b6677d3f3e08a` | `f8dc29d5bb271cb33fa85ff6fa5de4f20f7961ef` |

### Tệp dựng câu lệnh của B2

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `src/kiemchung/doi_chung/b2.py` | `c296600383e2824b05f1f889bb009c04c9cbbb7b13e5a7040df91d88f4ba4a3c` | `afb2422db9e8bf2f4f23bbc1566c2aca11901787` |
| `src/kiemchung/doi_chung/chung.py` | `8ed391abcdb74e9095f124d5f9448305ab400cc690cb9e6eceb47a09f2cd90b9` | `c7c5c952dd751c3f9e277fac9d4e222419d9f0c8` |
| `src/kiemchung/doi_chung/huong_dan.py` | `94e45f7c8ce9d2313b2e294b1fed26c99dfd27d741d3a90bdf43039430873edc` | `ad6ec7079b977816ee3630c2b548f1b5d29181e5` |
| `data/huong_dan_gan_nhan.md` | `b77760e1296d38b224d94c97d1c80765ba2e5a425eff7cac462b6677d3f3e08a` | `f8dc29d5bb271cb33fa85ff6fa5de4f20f7961ef` |

### Tệp dựng câu lệnh của tach_tu_dong

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `src/kiemchung/tach_tuyen_bo.py` | `1c7b6fee9620f787666f78fb0b65bb7caf8da733fc170df748388f351af06ac2` | `a97845bbd08b6bb1e3bdd1bec74b44022cdc834d` |
| `src/kiemchung/trich_xuat.py` | `d66e921796fc699f4cc2c343e92dfc5e39ad5704083169d2cb8f9572803df2e8` | `dbc8346382a7d6ebac7f71a53ab3183ae312a3d0` |
| `data/cau_hinh/chung.yaml` | `22c2ca629ad9c0cd56a135565a26f3e8126272896ccc3d2116add233d03490d6` | `d9ca22c03bd0c054adf4dd851fbd008601ea59a1` |
| `data/cau_hinh/dien_thoai.yaml` | `a06d8d875ffe18a0e3c10f51b016727a63c8e22f8c2c3b00dee33fc91a05a510` | `0be0b6603d43698df2ca3fe8ad9c294fe49c3195` |
| `data/cau_hinh/tai_nghe.yaml` | `287d8e5b9fa95433782809d1e83306ef851269eed4cae23c9e3098589a9e03f1` | `efa425d51b018ef24ac524511767d250fdb509dc` |
| `data/cau_hinh/dong_ho.yaml` | `4401528de5e79fba8f6085d0d1cc96cbff657cbaac10d224b7bd1602c5a1c715` | `263bab5c4f98b3a58eb312edbf47c44e9374f87d` |

## 3. Truy hồi

- BM25Okapi (rank-bm25, tham số mặc định).
- Đang dùng trong mã: P k=5, cách tách `am_tiet`; B0 k=5, `am_tiet`; B2 k=5, `am_tiet`.
- Kế hoạch: cách tách (âm tiết hay từ) và k được chọn trên tập phát triển ở Bước 33.

Recall@k trên tập phát triển (bằng chứng chuẩn: `thu_luot2.jsonl` cho bộ thử, `chinh.jsonl` cho phần phát triển của chính):

| Tập | Cách tách | k=1 | k=3 | k=5 | k=8 |
|---|---|---|---|---|---|
| Bộ thử | âm tiết | 96,9% (62/64) | 98,4% (63/64) | 100,0% (64/64) | 100,0% (64/64) |
| Bộ thử | từ (pyvi) | 100,0% (64/64) | 100,0% (64/64) | 100,0% (64/64) | 100,0% (64/64) |
| Phần phát triển của chinh | âm tiết | 79,1% (34/43) | 95,3% (41/43) | 97,7% (42/43) | 100,0% (43/43) |
| Phần phát triển của chinh | từ (pyvi) | 79,1% (34/43) | 93,0% (40/43) | 100,0% (43/43) | 100,0% (43/43) |
| Gộp tập phát triển | âm tiết | 89,7% (96/107) | 97,2% (104/107) | 99,1% (106/107) | 100,0% (107/107) |
| Gộp tập phát triển | từ (pyvi) | 91,6% (98/107) | 97,2% (104/107) | 100,0% (107/107) | 100,0% (107/107) |

Lý do chọn (chốt 17/12/2026): giữ k = 5, tách âm tiết. Ở k = 5, âm tiết đạt 106/107, tách từ đạt 107/107: chênh một tuyên bố (0,9 điểm %), hai cách bằng nhau ở k = 3 và k = 8. Đổi sang tách từ phải chạy lại trích xuất của P và B0, B2 trên tập phát triển (gọi LLM) và đo lại mọi số, trong khi lợi ích nằm trong một tuyên bố. Tách âm tiết không cần bộ tách từ pyvi. k = 3 thấp hơn (104/107); k = 8 làm câu lệnh dài hơn mà chỉ thêm một tuyên bố.

## 4. Ngưỡng và đối chứng B3

- Ngưỡng sai số khi so giá trị số: 1% (`chuan_hoa.NGUONG_BANG_MAC_DINH`).
- B3: `SemViQA/tc-infoxlm-viwikifc`, cách đưa `ghep` (ghép 5 đoạn), độ dài tối đa 256 token.

## 5. Phiên bản cấu hình

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `data/cau_hinh/chung.yaml` | `22c2ca629ad9c0cd56a135565a26f3e8126272896ccc3d2116add233d03490d6` | `d9ca22c03bd0c054adf4dd851fbd008601ea59a1` |
| `data/cau_hinh/dien_thoai.yaml` | `a06d8d875ffe18a0e3c10f51b016727a63c8e22f8c2c3b00dee33fc91a05a510` | `0be0b6603d43698df2ca3fe8ad9c294fe49c3195` |
| `data/cau_hinh/dong_ho.yaml` | `4401528de5e79fba8f6085d0d1cc96cbff657cbaac10d224b7bd1602c5a1c715` | `263bab5c4f98b3a58eb312edbf47c44e9374f87d` |
| `data/cau_hinh/tai_nghe.yaml` | `287d8e5b9fa95433782809d1e83306ef851269eed4cae23c9e3098589a9e03f1` | `efa425d51b018ef24ac524511767d250fdb509dc` |
| `data/huong_dan_gan_nhan.md` | `b77760e1296d38b224d94c97d1c80765ba2e5a425eff7cac462b6677d3f3e08a` | `f8dc29d5bb271cb33fa85ff6fa5de4f20f7961ef` |
| `data/chia_tap.json` | `39179aeca0b631b5629a2f2bba295aeff12ec03aa63894c2b37ed366bf52a267` | `5c865e8ceecd119339e6e1667371fd87163c2e1a` |
| `data/mau_san_pham.csv` | `9f44937436f149d33ece3061a26061c916c94c731c48b448e3a302ac56ec278e` | `fbed8068bfa1e15d756b275ca344d301a679fe0a` |

## 6. Niêm phong dữ liệu và nhãn

Mã băm tính trên nội dung đã commit; chỉ băm byte, không phân tích nội dung.

| Tệp | SHA-256 (nội dung đã commit) | Blob git |
|---|---|---|
| `data/tuyen_bo/thu.jsonl` | `ad7e06a005536ce3f820239d7a711d9d102e2b6bb13787e80353be384bd51a52` | `a944d035c51e838a36a15f6100f40dd53c00af81` |
| `data/tuyen_bo/chinh.jsonl` | `fb4ea99c0de10e72eadd4d53a2f1f20212f9b048aec8468286a20c13a86d26d9` | `af55fae10d7723fdc0f38a714ec40de02cb6b60d` |
| `data/cap_toi_thieu.jsonl` | `34b110e6fc29584f81311ffac0d9c272e43c8bc1671369d16123769bd363ff8b` | `04fa44fa2907d88843d2357a1f9ddef7d3e20d98` |
| `data/nhan/thu_luot2.jsonl` | `e428080ec420540316bb9d13b88b97dc46875ffb4992ec9a0f7c209a646a052e` | `d19fb3a91ce386e3c991e3d11bacbc2bc0b74c28` |
| `data/nhan/chinh.jsonl` | `f1031a80bb5fc8f8b0117b1824f2bccc9b645492d400edba44091ba54cd7e241` | `82fd3e13aced2da62e95d3e9f7bb3f52803c9ade` |
| `data/nhan/chinh_kiem_tra.jsonl` | `a26bb3b464b160e22bd83727b817b6b486ba78237bc9e23908885047577eac4c` | `52a373d8f88b5a892f38060d1341c7715369b02b` |
| `data/nhan/cap_toi_thieu_nhan.jsonl` | `3a3f6c54a60d9284b64964590ea18d38f79f0d5acf4b529fa382d227bde1a67c` | `db3569b71f1c4626e30021961d5911d2f8f9e76f` |
