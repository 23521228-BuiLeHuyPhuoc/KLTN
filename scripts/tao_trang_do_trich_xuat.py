"""Bước 28, việc 28.3: sinh trang HTML để người thực hiện dò bản nháp gán tay bảy trường (T5.1) của 50 tuyên bố tập phát triển.

Một tệp HTML tự chứa (CSS, JavaScript viết thẳng, dữ liệu nhúng dưới dạng JSON, không tải gì từ mạng), phục vụ qua
`python -m http.server` như các trang gán nhãn sẵn có (scripts/tao_cong_cu_gan_nhan.py). Đầu vào:
- --vao: tệp dữ liệu đầu vào (50 tuyên bố kèm đoạn bằng chứng, từ vựng điều kiện theo nhóm/thuộc tính, sáu kiểu giá trị);
- --nhap: bản nháp JSONL do AI soạn, định dạng ở dinh_dang_trich_xuat_tay.md (mỗi dòng: id, tuyen_bo, bang_chung, ghi_chu).
Trang không hiện đầu ra nào của hệ thống P; người dò chỉ sửa bản nháp. Câu thiếu trong bản nháp được thay bằng phiếu trống (báo ở
stderr); mã đoạn của phiếu tài liệu luôn lấy theo tệp đầu vào, và câu không có bằng chứng thì chỉ có phiếu tuyên bố.

Giữ nguyên với trang gán nhãn: lưu tạm vào localStorage (khóa do_trich_xuat_v1) nên tải lại trang không mất, đồng hồ từng câu dừng khi
không thao tác quá 3 phút, số chú thích hiện bằng sup.dau-ct (đầu vào có thể kèm "dau": [[vị_trí, "12"], ...] cho đoạn).
Nút "Xuất JSONL" tải về đủ mọi câu: da_do, o_sua (đường dẫn các ô đổi so với bản nháp, như tuyen_bo.dieu_kien.hoat_dong), giay.
Câu chưa bấm "Đã dò xong" xuất với da_do = false (kèm các sửa đã làm, nếu có).

Chạy: .venv/Scripts/python.exe -X utf8 scripts/tao_trang_do_trich_xuat.py --vao <dau_vao.json> --nhap <nhap.jsonl> --ra <trang.html>
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import sys

KHOA_LUU = "do_trich_xuat_v1"
TEP_XUAT = "dap_an_trich_xuat_tay.jsonl"
NGHI_MS = 3 * 60 * 1000   # như trang gán nhãn: không thao tác quá 3 phút thì đồng hồ dừng
DON_VI_CO_SAN = ("gio", "phut", "nit", "W", "mAh", "Hz", "x", "m", "phan_tram")


def doc_jsonl(duong):
    with open(duong, encoding="utf-8-sig") as f:
        return [json.loads(d) for d in f if d.strip()]


def _chuoi_dkk(x):
    """Một phần tử dieu_kien_khac thành chuỗi: bản nháp có thể ghi chuỗi hay {"cum": ...} như đầu ra của P."""
    return x.get("cum", "") if isinstance(x, dict) else str(x)


def chuan_phieu(phieu, ma_mau, ma_doan=None):
    """Phiếu đủ chín khóa (kèm ma_doan, dong khi ma_doan khác None) từ một phiếu bản nháp có thể thiếu khóa."""
    p = phieu or {}
    ra = {"san_pham": p.get("san_pham") or ma_mau, "thuoc_tinh": p.get("thuoc_tinh"), "gia_tri": p.get("gia_tri"),
          "don_vi": p.get("don_vi"), "dieu_kien": dict(p.get("dieu_kien") or {}),
          "dieu_kien_khac": [_chuoi_dkk(x) for x in p.get("dieu_kien_khac") or []],
          "kieu_gia_tri": p.get("kieu_gia_tri") or "khong_neu", "cum_kieu": p.get("cum_kieu")}
    if ma_doan is not None:
        ra["ma_doan"] = ma_doan
        ra["dong"] = p.get("dong") or ""
    return ra


def _ky(nhap):
    return hashlib.sha1(json.dumps(nhap, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:10]


def don_vi_cua_tu_vung(tu_vung):
    """Danh sách khóa đơn vị: các đơn vị cố định của T5.1 rồi mọi đơn vị thêm có trong từ vựng (phut_hoac_gio tách đôi)."""
    ds = list(DON_VI_CO_SAN)
    for v in tu_vung.values():
        thu = [*(v.get("don_vi") or "").split("_hoac_"), *((x.get("dang_so") or {}).get("don_vi") for x in v["dieu_kien"].values())]
        ds.extend(d for d in thu if d and d != "ma_ip")
    return list(dict.fromkeys(ds))


def nap_du_lieu(dau_vao, nhap, nhap_cu=None):
    """(dữ liệu nhúng, danh sách cảnh báo). nhap: các dòng bản nháp. Mã không có trong đầu vào là lỗi (ValueError).

    nhap_cu: các dòng bản nháp mà trang đang dùng trước đây (tùy chọn). Câu nào có bản nháp đổi so với bản cũ thì nhúng thêm
    "nhap_cu" (hai phiếu cũ); lúc nạp phần đã dò, ô nào người dò chưa sửa (còn bằng bản cũ) thì trang lấy theo bản nháp mới."""
    ma = [t["id"] for t in dau_vao["tuyen_bo"]]
    if len(set(ma)) != len(ma):
        raise ValueError("đầu vào có mã tuyên bố trùng")
    theo_ma = {}
    for d in nhap:
        if d["id"] in theo_ma:
            raise ValueError(f"bản nháp có mã trùng: {d['id']}")
        theo_ma[d["id"]] = d
    la = sorted(set(theo_ma) - set(ma))
    if la:
        raise ValueError("bản nháp có mã không thuộc đầu vào: " + ", ".join(la))
    canh_bao = []
    thieu = [i for i in ma if i not in theo_ma]
    if thieu:
        canh_bao.append(f"{len(thieu)} câu chưa có bản nháp, dùng phiếu trống: " + ", ".join(thieu))
    cac_tb = []
    for t in dau_vao["tuyen_bo"]:
        d = theo_ma.get(t["id"]) or {}
        bc = t.get("bang_chung")
        if bc is None and d.get("bang_chung"):
            canh_bao.append(f"{t['id']}: đầu vào không có bằng chứng nhưng bản nháp có phiếu tài liệu, bỏ phiếu đó")
        if bc is not None and not d.get("bang_chung") and d:
            canh_bao.append(f"{t['id']}: đầu vào có bằng chứng nhưng bản nháp không có phiếu tài liệu, dùng phiếu trống")
        nhap_tb = {"tuyen_bo": chuan_phieu(d.get("tuyen_bo"), t["ma_mau"]),
                   "bang_chung": chuan_phieu(d.get("bang_chung"), t["ma_mau"], bc["ma_doan"]) if bc else None,
                   "ghi_chu": d.get("ghi_chu") or "",
                   # cờ "nên xem kỹ": bản nháp tự ghi phan_van; bản nháp cũ không có khóa này thì cứ có ghi chú là gắn cờ
                   "phan_van": bool(d.get("phan_van", bool(d.get("ghi_chu"))))}
        nhap_tb["ky"] = _ky(nhap_tb)
        tb = {**t, "nhap": nhap_tb}
        cu = (nhap_cu or {}).get(t["id"])
        if cu is not None:
            phieu_cu = {"tuyen_bo": chuan_phieu(cu.get("tuyen_bo"), t["ma_mau"]),
                        "bang_chung": chuan_phieu(cu.get("bang_chung"), t["ma_mau"], bc["ma_doan"]) if bc else None}
            if phieu_cu != {k: nhap_tb[k] for k in phieu_cu}:
                tb["nhap_cu"] = phieu_cu
        cac_tb.append(tb)
    du_lieu = {"trang": {"khoa": KHOA_LUU, "tep_xuat": TEP_XUAT, "nghi_ms": NGHI_MS, "so_cau": len(cac_tb)},
               "kieu_gia_tri": dau_vao["kieu_gia_tri"], "tu_vung": dau_vao["tu_vung"],
               "don_vi": don_vi_cua_tu_vung(dau_vao["tu_vung"]), "tuyen_bo": cac_tb}
    return du_lieu, canh_bao


def json_nhung(du_lieu):
    """JSON an toàn để đặt trong thẻ <script type="application/json">: không để lọt '<' (chặn '</script>')."""
    return json.dumps(du_lieu, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


TIEU_DE = "Dò bản nháp trích xuất tay - tập phát triển"
TIEU_DE_DAI = TIEU_DE + " (Bước 28, việc 28.3)"


def dung_html(du_lieu, tieu_de=TIEU_DE, tieu_de_dai=TIEU_DE_DAI):
    """tieu_de vào thẻ title, tieu_de_dai vào h1; mặc định giữ đúng trang Bước 28."""
    return (MAU_HTML.replace("__TIEU_DE_DAI__", html.escape(tieu_de_dai)).replace("__TIEU_DE__", html.escape(tieu_de))
            .replace("__DU_LIEU__", json_nhung(du_lieu)))


# Mẫu HTML. Chuỗi thô (r"""), nên các \n... bên trong là của JavaScript. Không dùng ba dấu nháy kép trong đây.
MAU_HTML = r"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TIEU_DE__</title>
<style>
:root {
  --nen: #f4f5f7; --khung: #ffffff; --chu: #1c2026; --phu: #5a6370; --vien: #d3d8df;
  --nhan: #1d5fc4; --nhan-nen: #e5eefc; --mark: #ffe27a; --mark-chu: #1c2026;
  --loi: #b3261e; --loi-nen: #fdecea; --tot: #1a7f37; --tot-nen: #e6f4ea; --canh-bao-nen: #fff4d6; --sua-nen: #ffe9c2; --sua-vien: #d98200;
}
@media (prefers-color-scheme: dark) {
  :root {
    --nen: #14171a; --khung: #1d2227; --chu: #e6e9ed; --phu: #9ba4af; --vien: #383f47;
    --nhan: #7db0ff; --nhan-nen: #1f3556; --mark: #7a6400; --mark-chu: #ffffff;
    --loi: #ff8f86; --loi-nen: #3b1f1d; --tot: #5fd37a; --tot-nen: #1b3324; --canh-bao-nen: #3d3412; --sua-nen: #4a3410; --sua-vien: #e09a2a;
  }
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html, body { margin: 0; }
body { font: 15px/1.5 system-ui, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; background: var(--nen);
       color: var(--chu); height: 100vh; display: flex; flex-direction: column; }
code { font-family: Consolas, "Courier New", monospace; font-size: 0.92em; background: var(--nhan-nen); padding: 0 4px; border-radius: 3px; }
h1 { font-size: 16px; margin: 0; }
h2 { font-size: 14px; margin: 0 0 8px; }
button { font: inherit; cursor: pointer; border: 1px solid var(--vien); background: var(--khung); color: var(--chu); border-radius: 6px; padding: 5px 10px; }
button:hover:not(:disabled) { border-color: var(--nhan); }
button:disabled { opacity: 0.55; cursor: default; }
button.chinh { background: var(--nhan); border-color: var(--nhan); color: #fff; font-weight: 600; }
button.nho { padding: 1px 8px; font-size: 13px; }
input[type=text], input[type=number], select, textarea { font: inherit; color: var(--chu); background: var(--khung);
  border: 1px solid var(--vien); border-radius: 6px; padding: 4px 8px; width: 100%; min-width: 0; }
textarea { resize: vertical; }
.phu { color: var(--phu); font-size: 13px; margin: 4px 0; }
.phu-nho { color: var(--phu); font-size: 12px; }

#dau { padding: 8px 14px; background: var(--khung); border-bottom: 1px solid var(--vien); }
#dau .nhac { margin: 4px 0 0; font-size: 13.5px; }
#canh-bao, #canh-bao-nhap { margin: 6px 0 0; padding: 6px 10px; background: var(--canh-bao-nen); border: 1px solid #d9a400; border-radius: 6px; font-size: 13px; }

#luoi { flex: 1; min-height: 0; display: grid; grid-template-columns: 250px minmax(0, 1fr) minmax(0, 1.05fr); gap: 12px; padding: 12px; }
#luoi > * { min-height: 0; overflow: auto; }
.khung { background: var(--khung); border: 1px solid var(--vien); border-radius: 8px; padding: 10px 12px; margin-bottom: 12px; }

#cot-trai { display: flex; flex-direction: column; overflow: hidden; }
#cot-trai .khung { flex: none; }
#tien-do-chu { font-weight: 600; margin: 4px 0; }
progress { width: 100%; height: 12px; }
.nut-cot { display: flex; flex-direction: column; gap: 5px; margin-top: 8px; }
#ds { list-style: none; margin: 0; padding: 0; flex: 1; min-height: 0; overflow: auto; background: var(--khung); border: 1px solid var(--vien); border-radius: 8px; }
#ds li { margin: 0; }
.muc { display: flex; gap: 6px; width: 100%; text-align: left; border: 0; border-bottom: 1px solid var(--vien); border-radius: 0; background: transparent; padding: 5px 8px; align-items: baseline; }
.muc .dau-gan { width: 1.1em; flex: none; color: var(--phu); }
.muc .ma-muc { flex: none; font-family: Consolas, monospace; font-size: 12.5px; color: var(--phu); }
.muc .tt { min-width: 0; font-size: 13px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.muc .co-ghi-chu { color: var(--sua-vien); flex: none; }
.muc.xong .dau-gan { color: var(--tot); font-weight: 700; }
.muc.dang-mo { background: var(--nhan-nen); }

.the-dau { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.the-dau .ma { font-family: Consolas, monospace; font-weight: 700; }
.dong-ho { font-family: Consolas, monospace; font-size: 20px; font-weight: 700; font-variant-numeric: tabular-nums; margin-left: auto; }
.dong-ho.dung { color: var(--phu); }
.tuyen-bo { font-size: 18px; font-weight: 700; margin: 8px 0 4px; }
.ghi-chu-ai { margin: 0 0 12px; padding: 8px 12px; background: var(--canh-bao-nen); border: 2px solid var(--sua-vien); border-radius: 8px; font-weight: 600; white-space: pre-wrap; overflow-wrap: anywhere; }
.ghi-chu-ai small { display: block; font-weight: 400; color: var(--phu); margin-bottom: 2px; }
.bai { white-space: pre-wrap; overflow-wrap: anywhere; max-height: 50vh; overflow: auto; position: relative; padding: 6px 8px; border: 1px solid var(--vien); border-radius: 6px; font-size: 14px; }
.bai mark { background: var(--mark); color: var(--mark-chu); border-radius: 2px; padding: 0 1px; }
.cau-trich { white-space: pre-wrap; overflow-wrap: anywhere; font-style: italic; font-size: 13.5px; border-left: 3px solid var(--vien); padding-left: 8px; margin: 4px 0 0; }
.dau-ct, .so-ct { user-select: none; -webkit-user-select: none; }
.dau-ct { font-size: 0.7em; line-height: 0; color: var(--nhan); font-weight: 600; cursor: help; }

details.hd { border: 1px solid var(--vien); border-radius: 6px; margin: 8px 0 0; }
details.hd > summary { cursor: pointer; font-weight: 700; font-size: 13px; padding: 4px 10px; background: var(--nen); border-radius: 6px; }
.hd-nd { font-size: 13px; padding: 6px 10px 8px; }
.hd-nd ul { margin: 0; padding-left: 20px; }

.phieu { border: 1px solid var(--vien); border-radius: 8px; padding: 8px 10px; margin-bottom: 12px; background: var(--khung); }
.phieu.tai-lieu { border-color: #d9a400; }
.phieu h2 { margin-bottom: 4px; }
.hang { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 2px 8px; align-items: start; padding: 4px 4px 4px 6px; border-top: 1px solid var(--vien); border-left: 3px solid transparent; }
.hang:first-of-type { border-top: 0; }
.hang.sua { background: var(--sua-nen); border-left-color: var(--sua-vien); }
.hang > .ten { font-size: 13px; font-weight: 600; padding-top: 5px; }
.hang > .ten small { display: block; font-weight: 400; color: var(--phu); font-size: 11.5px; }
.hang .ctl { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
.hang .ctl > button { align-self: flex-start; }
.hang .ctl .cap { display: flex; gap: 6px; align-items: center; }
.hang .ctl .cap > label { flex: none; font-size: 12.5px; color: var(--phu); min-width: 56px; }
.hang .ctl .cap > select.dv, .hang .ctl .cap > input.so { flex: 1; }
.hang .khong-ap-dung { color: var(--phu); padding-top: 5px; font-style: italic; }
.hang input.sai { border-color: var(--loi); background: var(--loi-nen); }
.hang .hien { font-size: 12px; color: var(--phu); }
.hang .hien.loi { color: var(--loi); font-weight: 600; }
.hang .chi-doc { font-family: Consolas, monospace; font-size: 13px; padding-top: 5px; overflow-wrap: anywhere; }
.dkk-dong { display: flex; gap: 6px; }
.dkk-dong input { flex: 1; }
.hang .lan { display: flex; gap: 6px; align-items: center; font-size: 12.5px; color: var(--loi); }
.canh-bao-dong { font-size: 12px; color: var(--loi); font-weight: 600; }

.hang-nut { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 8px 0 4px; }
.hang-nut .chinh { margin-left: auto; }
#loi { margin-top: 8px; padding: 6px 10px; background: var(--loi-nen); color: var(--loi); border: 1px solid var(--loi); border-radius: 6px; font-size: 13.5px; }
#loi ul { margin: 0; padding-left: 18px; }
#tin { color: var(--tot); font-size: 13px; margin: 6px 0 0; }
#trang-thai-cau { font-weight: 600; font-size: 13px; }

@media (max-width: 1100px) {
  body { height: auto; display: block; }
  #luoi { display: block; padding: 8px; }
  #luoi > * { overflow: visible; }
  #cot-trai { overflow: visible; }
  #ds { max-height: 40vh; margin-bottom: 12px; }
}
</style>
</head>
<body>
<header id="dau">
  <h1>__TIEU_DE_DAI__</h1>
  <p class="nhac">Mỗi câu có hai phiếu: phiếu của tuyên bố và phiếu của dòng tài liệu được tô vàng. Chỉ ghi điều kiện chữ nêu rõ, <b>KHÔNG</b> ghi cách hiểu mặc định. Dòng tài liệu tính cả tiêu đề nhóm ngay phía trên và chú thích của đoạn. Bản nháp do AI soạn: sửa ô sai, ô đúng để nguyên, rồi bấm <b>Đã dò xong</b>.</p>
  <details class="hd">
    <summary>Cách điền từng dòng của phiếu</summary>
    <div class="hd-nd"><ul>
      <li><b>Sản phẩm</b>: mã mẫu (nút "Điền mã mẫu"); tuyên bố nói về sản phẩm khác thì <code>khac:&lt;tên trong chữ&gt;</code>.</li>
      <li><b>Phiên bản</b>, <b>Bộ phận</b>: chỉ chọn khi chữ nêu rõ; thuộc tính không có khóa đó thì ghi "không áp dụng".</li>
      <li><b>Giá trị</b>: số đã chuẩn hóa (ghi 3000, không ghi 3.000; 13,19 hoặc 13.19 đều được). Mã IP ghi như IP68, IPX4, IP6X, trang tự đổi thành bụi/nước.</li>
      <li><b>Điều kiện</b>: mỗi khóa một dòng; rê chuột lên tên dòng hay giá trị để xem các cụm diễn đạt. Điều kiện thật mà từ vựng không có thì ghi vào "Điều kiện khác", chép đúng chữ.</li>
      <li><b>Kiểu giá trị</b> và <b>cụm kiểu</b>: chữ kiểu đúng như văn bản ("lên đến", "luôn", "(typ)"); không có thì "không ghi cụm kiểu nào".</li>
      <li>Ô bạn đổi khác bản nháp được tô màu cam.</li>
    </ul></div>
  </details>
  <p id="canh-bao" role="alert" hidden></p>
  <div id="canh-bao-nhap" role="alert" hidden></div>
</header>
<div id="luoi">
  <aside id="cot-trai">
    <div class="khung">
      <div id="tien-do-chu">Đã dò 0/0</div>
      <progress id="tien-do" max="1" value="0"></progress>
      <div class="nut-cot">
        <button id="btn-xuat" type="button" class="chinh">Xuất JSONL</button>
        <button id="btn-tam-dung" type="button">Tạm dừng</button>
      </div>
      <p class="phu" id="trang-thai-dh"></p>
    </div>
    <ol id="ds"></ol>
  </aside>
  <main id="cot-giua">
    <div class="khung">
      <div class="the-dau">
        <span class="ma" id="ma-cau"></span><span class="phu-nho" id="vi-tri-cau"></span><span id="trang-thai-cau"></span>
        <span class="dong-ho" id="dong-ho">00:00</span>
      </div>
      <div class="tuyen-bo" id="chu-tuyen-bo"></div>
      <div class="phu-nho" id="thong-tin-cau"></div>
    </div>
    <div class="ghi-chu-ai" id="ghi-chu-ai" hidden><small>Chỗ AI phân vân (bản nháp ghi chú):</small><span id="ghi-chu-nd"></span></div>
    <div class="khung" id="khung-doan" hidden>
      <h2>Đoạn tài liệu <span class="ma" id="ma-doan"></span> (dòng của bản nháp được tô vàng)</h2>
      <div class="bai" id="bai"></div>
      <div class="phu-nho" style="margin-top:8px">Câu trích của người gán nhãn:</div>
      <div class="cau-trich" id="cau-trich"></div>
    </div>
    <div class="khung" id="khung-khong-bc" hidden><span class="phu">Câu này không có bằng chứng trong tài liệu: chỉ có phiếu của tuyên bố.</span></div>
  </main>
  <section id="cot-phai">
    <div id="phieu"></div>
    <div id="loi" role="alert" hidden></div>
    <div class="hang-nut">
      <button id="btn-truoc" type="button">&larr; Trước</button>
      <button id="btn-sau" type="button">Sau &rarr;</button>
      <button id="btn-xong" type="button" class="chinh">Đã dò xong câu này</button>
    </div>
    <p id="tin"></p>
  </section>
</div>
<script id="du-lieu" type="application/json">__DU_LIEU__</script>
<script>
'use strict';
const DL = JSON.parse(document.getElementById('du-lieu').textContent);
const TRANG = DL.trang, TB = DL.tuyen_bo, TV = DL.tu_vung, KIEU = DL.kieu_gia_tri, DON_VI = DL.don_vi;
const KHOA = TRANG.khoa, NGHI_MS = TRANG.nghi_ms;

/* >>> LOGIC: phần thuần (test chạy riêng khối này trong node) */
// Giá trị người dò gõ -> giá trị của phiếu: số ("13,19" = 13.19), mã IP ("IP68" -> {bui: 6, nuoc: 8}, "IPX4" -> {bui: null, nuoc: 4}) hoặc rỗng.
function doiGiaTri(chu) {
  const t = String(chu == null ? '' : chu).trim();
  if (t === '') return { ok: true, gia_tri: null };
  const m = /^IP\s*([0-9X])\s*([0-9X])$/i.exec(t);
  if (m) {
    const f = (c) => (/x/i.test(c) ? null : Number(c));
    return { ok: true, gia_tri: { bui: f(m[1]), nuoc: f(m[2]) } };
  }
  if (/^-?\d+([.,]\d+)?$/.test(t)) return { ok: true, gia_tri: Number(t.replace(',', '.')) };
  return { ok: false, gia_tri: null };
}
// Ngược lại: giá trị của phiếu -> chữ trong ô (mã IP hiện như IP68, IPX4).
function hienGiaTri(v) {
  if (v == null) return '';
  if (typeof v === 'object') return 'IP' + (v.bui == null ? 'X' : v.bui) + (v.nuoc == null ? 'X' : v.nuoc);
  return String(v);
}
const laSo = (v) => v && typeof v === 'object' && !Array.isArray(v) && 'so' in v;
const chuoiDKK = (x) => (x && typeof x === 'object' ? String(x.cum == null ? '' : x.cum) : String(x));
// Phiếu (dạng đặc tả) -> trạng thái làm việc của các ô (chữ). Điều kiện dạng số là {so: chữ, don_vi}.
function wTuPhieu(p) {
  const w = {
    san_pham: p.san_pham || '', thuoc_tinh: p.thuoc_tinh || '', gia_tri_chu: hienGiaTri(p.gia_tri), don_vi: p.don_vi || '',
    dk: {}, dieu_kien_khac: (p.dieu_kien_khac || []).map(chuoiDKK), kieu_gia_tri: p.kieu_gia_tri || 'khong_neu', cum_kieu: p.cum_kieu || ''
  };
  for (const [k, v] of Object.entries(p.dieu_kien || {})) {
    w.dk[k] = laSo(v) ? { so: v.so == null ? '' : String(v.so), don_vi: v.don_vi || '' } : v;
  }
  if ('ma_doan' in p) { w.ma_doan = p.ma_doan; w.dong = p.dong || ''; }
  return w;
}
const soHopLe = (s) => /^-?\d+([.,]\d+)?$/.test(String(s).trim());
// Ngược lại: trạng thái làm việc -> phiếu đúng đặc tả. Ô số trống thì bỏ khóa; ô chọn "(không nêu)" cũng bỏ khóa.
function phieuTuW(w) {
  const dk = {};
  for (const [k, v] of Object.entries(w.dk)) {
    if (laSo(v)) {
      const s = String(v.so).trim();
      if (s !== '') dk[k] = { so: soHopLe(s) ? Number(s.replace(',', '.')) : NaN, don_vi: v.don_vi || null };
    } else if (v !== '' && v != null) dk[k] = v;
  }
  const p = {
    san_pham: w.san_pham.trim() || null, thuoc_tinh: w.thuoc_tinh || null, gia_tri: doiGiaTri(w.gia_tri_chu).gia_tri,
    don_vi: w.don_vi || null, dieu_kien: dk, dieu_kien_khac: w.dieu_kien_khac.map((c) => c.trim()).filter((c) => c),
    kieu_gia_tri: w.kieu_gia_tri || 'khong_neu', cum_kieu: w.cum_kieu.trim() || null
  };
  if ('ma_doan' in w) { p.ma_doan = w.ma_doan; p.dong = w.dong.trim(); }
  return p;
}
// Lỗi chặn "Đã dò xong": giá trị không hiểu, ô số điều kiện không phải số.
function loiPhieu(w, ten) {
  const l = [];
  if (!doiGiaTri(w.gia_tri_chu).ok) l.push(ten + ': giá trị "' + w.gia_tri_chu + '" không hiểu được (ghi số hoặc mã IP như IP68).');
  for (const [k, v] of Object.entries(w.dk)) {
    if (laSo(v) && String(v.so).trim() !== '' && !soHopLe(v.so)) l.push(ten + ': điều kiện ' + k + ' phải là số (đang là "' + v.so + '").');
  }
  return l;
}
const canon = (x) => (Array.isArray(x) ? x.map(canon) : x && typeof x === 'object'
  ? Object.fromEntries(Object.keys(x).sort().map((k) => [k, canon(x[k])])) : (typeof x === 'number' && Number.isNaN(x) ? 'NaN' : x));
const bangNhau = (a, b) => JSON.stringify(canon(a)) === JSON.stringify(canon(b));
// Đường dẫn các ô khác nhau giữa hai phiếu (goc, moi), có tiền tố phia: tuyen_bo.gia_tri, bang_chung.dieu_kien.hoat_dong...
function duongSua(phia, goc, moi) {
  const ra = [];
  const them = (d) => ra.push(phia + '.' + d);
  for (const k of ['san_pham', 'thuoc_tinh', 'gia_tri', 'don_vi']) if (!bangNhau(goc[k], moi[k])) them(k);
  const khoa = [...new Set([...Object.keys(goc.dieu_kien), ...Object.keys(moi.dieu_kien)])];
  for (const k of khoa) if (!bangNhau(goc.dieu_kien[k], moi.dieu_kien[k])) them('dieu_kien.' + k);
  for (const k of ['dieu_kien_khac', 'kieu_gia_tri', 'cum_kieu']) if (!bangNhau(goc[k], moi[k])) them(k);
  if ('dong' in moi && !bangNhau(goc.dong, moi.dong)) them('dong');
  return ra;
}
// Vị trí [bắt đầu, kết thúc) của dòng trong văn bản đoạn, hoặc null.
function timDong(nd, dong) {
  const t = String(dong || '');
  if (!t.trim()) return null;
  let i = nd.indexOf(t), d = t;
  if (i < 0) { d = t.trim(); i = nd.indexOf(d); }
  if (i < 0) {   // trang web tách một dòng thông số thành nhiều dòng: chỗ ghép bằng dấu cách hay xuống dòng đều tìm được
    const m = new RegExp(t.trim().split(/\s+/).map(s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('\\s+')).exec(nd);
    return m ? [m.index, m.index + m[0].length] : null;
  }
  return [i, i + d.length];
}
// Cắt văn bản đoạn thành mảnh {chu, mark} và {dau} (số chú thích dau = [[vị trí, "12"], ...]); ghép các {chu} lại luôn được đúng văn bản.
function chiaDoan(nd, dau, vung) {
  const ds = (dau || []).slice().sort((a, b) => a[0] - b[0]);
  const diem = new Set([0, nd.length]);
  for (const [vt] of ds) diem.add(Math.min(Math.max(vt, 0), nd.length));
  if (vung) { diem.add(vung[0]); diem.add(vung[1]); }
  const cac = [...diem].sort((a, b) => a - b);
  const ra = [];
  let k = 0;
  for (let i = 0; i < cac.length; i++) {
    const a = cac[i];
    while (k < ds.length && Math.min(Math.max(ds[k][0], 0), nd.length) <= a) ra.push({ dau: ds[k++][1] });
    if (i + 1 < cac.length) ra.push({ chu: nd.slice(a, cac[i + 1]), mark: !!vung && a >= vung[0] && cac[i + 1] <= vung[1] });
  }
  return ra;
}
// S21 của trang gán nhãn: không thao tác quá nghiMs thì thời gian cộng vào ms_nghi thay vì ms.
const quaNghi = (bayGio, hoatDongCuoi, nghiMs) => bayGio - hoatDongCuoi > nghiMs;
function congGio(r, dt, nghi) { if (nghi) r.ms_nghi += dt; else r.ms += dt; }
// Bản nháp đổi: ô người dò chưa sửa (còn bằng bản nháp cũ) lấy theo bản mới; ô đã sửa giữ nguyên. Trả số ô đã cập nhật.
function capNhatOChuaSua(w, cu, moi) {
  const bang = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  let n = 0;
  for (const k of Object.keys(moi)) {
    if (k === 'dk' || bang(w[k], moi[k]) || !bang(w[k], cu[k])) continue;
    w[k] = moi[k]; n++;
  }
  for (const k of new Set([...Object.keys(cu.dk), ...Object.keys(moi.dk)])) {
    if (bang(w.dk[k], moi.dk[k]) || !bang(w.dk[k], cu.dk[k])) continue;
    if (moi.dk[k] === undefined) delete w.dk[k]; else w.dk[k] = moi.dk[k];
    n++;
  }
  return n;
}
/* <<< LOGIC */

const $ = (id) => document.getElementById(id);
function el(tag, cls, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text !== undefined) e.textContent = text;
  return e;
}

/* ---------- Trạng thái, lưu và nạp ---------- */

const state = { idx: 0, tamDung: false, ban_ghi: {} };
let luuOk = true, lanLuu = 0, chuaLuuGio = false, canhBaoNap = '', doiNhap = [], soCapNhat = 0;
function banGhiMoi(tb) {
  const n = tb.nhap;
  const phieu = () => ({ tuyen_bo: wTuPhieu(n.tuyen_bo), bang_chung: n.bang_chung ? wTuPhieu(n.bang_chung) : null });
  // goc: bản nháp mà bản làm việc dựa vào; bản nháp đổi thì so với goc để biết ô nào người dò chưa sửa
  return { w: phieu(), goc: phieu(), da_do: false, ms: 0, ms_nghi: 0, ky: n.ky };
}
function bg(i) {
  const tb = TB[i];
  if (!state.ban_ghi[tb.id]) state.ban_ghi[tb.id] = banGhiMoi(tb);
  return state.ban_ghi[tb.id];
}
const coW = (w) => w && typeof w === 'object' && typeof w.san_pham === 'string' && w.dk && typeof w.dk === 'object' && Array.isArray(w.dieu_kien_khac);
function luu() {
  lanLuu = Date.now(); chuaLuuGio = false;
  try {
    localStorage.setItem(KHOA, JSON.stringify({ v: 1, idx: state.idx, ban_ghi: state.ban_ghi }));
    if (!luuOk) { luuOk = true; capNhatCanhBao(); }
  } catch (e) {
    if (luuOk) { luuOk = false; capNhatCanhBao(); }
  }
}
function nap() {
  try {
    const t = localStorage.getItem(KHOA);
    if (!t) return;
    let d;
    try { d = JSON.parse(t); } catch (e) {
      try { localStorage.setItem(KHOA + '_hong', t); } catch (e2) { /* bỏ qua */ }
      canhBaoNap = 'Dữ liệu cũ trong trình duyệt bị hỏng nên không đọc được (đã chép sang khóa ' + KHOA + '_hong). Bắt đầu lại từ bản nháp.';
      return;
    }
    if (Number.isInteger(d.idx) && d.idx >= 0 && d.idx < TB.length) state.idx = d.idx;
    for (const tb of TB) {
      const x = d.ban_ghi && d.ban_ghi[tb.id];
      if (!x || typeof x !== 'object' || !coW(x.w && x.w.tuyen_bo) || (tb.nhap.bang_chung && !coW(x.w.bang_chung))) continue;
      const m = banGhiMoi(tb);
      m.w.tuyen_bo = x.w.tuyen_bo;
      if (tb.nhap.bang_chung) {
        m.w.bang_chung = x.w.bang_chung;
        m.w.bang_chung.ma_doan = tb.nhap.bang_chung.ma_doan;   // mã đoạn chỉ đọc: luôn theo đầu vào, kể cả khi đổi đoạn trích
        // dòng cũ không còn nằm trong đoạn (đoạn trích đã đổi) thì lấy dòng của bản nháp mới
        const vb = tb.bang_chung && tb.bang_chung.van_ban_doan;
        if (vb && !timDong(vb, m.w.bang_chung.dong) && timDong(vb, tb.nhap.bang_chung.dong)) { m.w.bang_chung.dong = tb.nhap.bang_chung.dong; soCapNhat++; }
      }
      m.da_do = !!x.da_do;
      m.ms = Number.isFinite(x.ms) && x.ms > 0 ? x.ms : 0;
      m.ms_nghi = Number.isFinite(x.ms_nghi) && x.ms_nghi > 0 ? x.ms_nghi : 0;
      m.ky = typeof x.ky === 'string' ? x.ky : tb.nhap.ky;
      if (m.ky !== tb.nhap.ky) {
        doiNhap.push(tb.id); m.ky = tb.nhap.ky;
        for (const phia of ['tuyen_bo', 'bang_chung']) {
          if (!tb.nhap[phia]) continue;
          const cu = x.goc && coW(x.goc[phia]) ? x.goc[phia] : tb.nhap_cu && tb.nhap_cu[phia] ? wTuPhieu(tb.nhap_cu[phia]) : null;
          if (cu) soCapNhat += capNhatOChuaSua(m.w[phia], cu, wTuPhieu(tb.nhap[phia]));
        }
      }
      state.ban_ghi[tb.id] = m;
    }
  } catch (e) {
    luuOk = false;
  }
}
function capNhatCanhBao() {
  const o = $('canh-bao'), t = [];
  if (!luuOk) t.push('Không lưu được vào trình duyệt (localStorage bị chặn hoặc hỏng). Trang vẫn chạy, nhưng nhớ bấm "Xuất JSONL" thường xuyên; đóng trang là mất phần chưa xuất.');
  if (canhBaoNap) t.push(canhBaoNap);
  o.hidden = !t.length;
  o.textContent = t.join(' ');
  const n = $('canh-bao-nhap');
  n.hidden = !doiNhap.length;
  n.textContent = doiNhap.length ? 'Bản nháp của ' + doiNhap.length + ' câu đã đổi so với lúc bạn bắt đầu dò (' + doiNhap.join(', ') + '). ' + (soCapNhat ? soCapNhat + ' ô bạn chưa sửa đã lấy theo bản nháp mới; ' : '') + 'các ô bạn đã sửa được giữ.' : '';
}

/* ---------- Đồng hồ ---------- */

let last = Date.now();
let hoatDongCuoi = Date.now();
function canDem() { return !state.tamDung && document.visibilityState === 'visible' && document.hasFocus() && !bg(state.idx).da_do; }
function dangDem() { return canDem() && !quaNghi(Date.now(), hoatDongCuoi, NGHI_MS); }
function mmss(giay) {
  return String(Math.floor(giay / 60)).padStart(2, '0') + ':' + String(giay % 60).padStart(2, '0');
}
function capNhatDongHo() {
  const r = bg(state.idx), dem = dangDem();
  $('dong-ho').textContent = mmss(Math.floor(r.ms / 1000));
  $('dong-ho').classList.toggle('dung', !dem);
  let tt = 'Đang đếm giờ.';
  if (!dem) {
    if (state.tamDung) tt = 'Đã tạm dừng (bấm "Tiếp tục").';
    else if (r.da_do) tt = 'Câu đã dò xong nên đồng hồ dừng; sửa lại thì đếm tiếp.';
    else if (document.visibilityState !== 'visible') tt = 'Trang đang ẩn nên đồng hồ dừng.';
    else if (!document.hasFocus()) tt = 'Cửa sổ chưa được chọn nên đồng hồ dừng (bấm vào trang để đếm tiếp).';
    else tt = 'Không thao tác quá ' + Math.round(NGHI_MS / 60000) + ' phút nên đồng hồ dừng (thao tác lại để đếm tiếp).';
  }
  if (r.ms_nghi > 0) tt += ' Đã bỏ ' + Math.round(r.ms_nghi / 1000) + ' giây lúc không thao tác.';
  $('trang-thai-dh').textContent = tt;
  $('btn-tam-dung').textContent = state.tamDung ? 'Tiếp tục' : 'Tạm dừng';
}
function tick() {
  const now = Date.now();
  const dt = Math.min(Math.max(now - last, 0), 1000);
  last = now;
  if (dt > 0 && canDem()) { congGio(bg(state.idx), dt, quaNghi(now, hoatDongCuoi, NGHI_MS)); chuaLuuGio = true; }
  capNhatDongHo();
  if (chuaLuuGio && now - lanLuu > 5000) luu();
}

/* ---------- Danh sách và tiến độ ---------- */

let dsNut = [];
function ngan(s, n) {
  s = s.normalize('NFC');
  if (s.length <= n) return s;
  const c = s.slice(0, n), k = c.lastIndexOf(' ');
  return (k > n / 2 ? c.slice(0, k) : c) + '…';
}
function dungDanhSach() {
  const ol = $('ds');
  ol.textContent = '';
  dsNut = TB.map((tb, i) => {
    const li = el('li'), b = el('button', 'muc');
    b.type = 'button'; b.dataset.i = String(i);
    b.append(el('span', 'dau-gan'), el('span', 'ma-muc', tb.id), el('span', 'tt', ngan(tb.tuyen_bo, 40)));
    if (tb.nhap.phan_van) { const f = el('span', 'co-ghi-chu', '⚑'); f.title = 'Nên xem kỹ: AI phân vân hoặc Opus đã sửa'; b.append(f); }
    li.append(b); ol.append(li);
    return b;
  });
}
function capNhatDanhSach() {
  let xong = 0;
  dsNut.forEach((b, i) => {
    const r = bg(i);
    if (r.da_do) xong++;
    b.classList.toggle('xong', r.da_do);
    b.classList.toggle('dang-mo', i === state.idx);
    b.querySelector('.dau-gan').textContent = r.da_do ? '✓' : '·';
    b.title = r.da_do ? 'Đã dò' : 'Chưa dò';
  });
  $('tien-do-chu').textContent = 'Đã dò ' + xong + '/' + TB.length;
  $('tien-do').max = TB.length; $('tien-do').value = xong;
}

/* ---------- Văn bản đoạn ---------- */

function veDoan(cuonDen) {
  const tb = TB[state.idx], bc = tb.bang_chung;
  $('khung-doan').hidden = !bc; $('khung-khong-bc').hidden = !!bc;
  if (!bc) return;
  $('ma-doan').textContent = bc.ma_doan;
  const w = bg(state.idx).w.bang_chung;
  const nd = bc.van_ban_doan, vung = timDong(nd, w.dong);
  const goc = $('bai');
  goc.textContent = '';
  for (const m of chiaDoan(nd, bc.dau, vung)) {
    if (m.chu !== undefined) { if (m.mark) goc.append(el('mark', null, m.chu)); else goc.append(m.chu); }
    else goc.append(el('sup', 'dau-ct', m.dau));
  }
  $('cau-trich').textContent = bc.cau_trich_cua_nhan || '';
  if (cuonDen) { const m = goc.querySelector('mark'); goc.scrollTop = m ? Math.max(0, m.offsetTop - goc.clientHeight / 3) : 0; }
}

/* ---------- Phiếu ---------- */

function tuVungCua(nhom, tt) { return (tt && TV[nhom + '/' + tt]) || null; }
function tuyChon(dsChon, giaTri, ghiChu) {
  const s = el('select');
  const co = new Set();
  for (const [v, nhan, goiY] of dsChon) {
    const o = el('option', null, nhan); o.value = v; if (goiY) o.title = goiY; s.append(o); co.add(v);
  }
  if (giaTri !== '' && !co.has(giaTri)) { const o = el('option', null, giaTri + ' (ngoài từ vựng)'); o.value = giaTri; s.append(o); }
  s.value = giaTri;
  if (ghiChu) s.title = ghiChu;
  return s;
}
function hang(ten, phu, duong, noiDung, goiY) {
  const h = el('div', 'hang');
  if (duong) h.dataset.duong = duong;
  const t = el('div', 'ten', ten);
  if (phu) t.append(el('small', null, phu));
  if (goiY) t.title = goiY;
  const c = el('div', 'ctl');
  c.append(...(Array.isArray(noiDung) ? noiDung : [noiDung]));
  h.append(t, c);
  return h;
}
const cumCua = (gt) => Object.entries(gt || {}).map(([v, ds]) => v + ': ' + (ds || []).join(' | ')).join('\n');

function dungPhieu(phia, tieuDe, tb, r) {
  const w = r.w[phia];
  const goc = el('section', 'phieu' + (phia === 'bang_chung' ? ' tai-lieu' : ''));
  goc.dataset.phia = phia;
  goc.append(el('h2', null, tieuDe));
  const V = tuVungCua(tb.nhom, w.thuoc_tinh);
  const dk = V ? V.dieu_kien : {};
  // Sau mỗi sửa: bản ghi quay về "chưa dò", lưu, tô màu ô đổi, vẽ lại dòng tài liệu.
  const sua = (veLai) => { suaXong(); if (phia === 'bang_chung') veDoan(false); if (veLai) dungForm(); };

  // (1) Sản phẩm
  const sp = el('input'); sp.type = 'text'; sp.value = w.san_pham;
  sp.addEventListener('input', () => { w.san_pham = sp.value; sua(); });
  const dien = el('button', 'nho', 'Điền mã mẫu'); dien.type = 'button';
  dien.addEventListener('click', () => { w.san_pham = tb.ma_mau; sp.value = tb.ma_mau; sua(); });
  goc.append(hang('1. Sản phẩm', 'mã mẫu hay khac:<tên>', phia + '.san_pham', [sp, dien]));

  // (2), (3) Phiên bản, bộ phận: các khóa điều kiện có loại tương ứng; (7) các khóa còn lại
  const dongKhoa = (khoa) => {
    const m = dk[khoa];
    const hien = w.dk[khoa];
    if (m.dang_so) {
      const so = el('input', 'so'); so.type = 'text'; so.inputMode = 'decimal'; so.placeholder = 'số';
      const dv = tuyChon(DON_VI.map((d) => [d, d]), laSo(hien) && hien.don_vi ? hien.don_vi : m.dang_so.don_vi);
      dv.className = 'dv';
      so.value = laSo(hien) ? hien.so : '';
      const ghi = () => {
        if (so.value.trim() === '') delete w.dk[khoa]; else w.dk[khoa] = { so: so.value, don_vi: dv.value };
        so.classList.toggle('sai', so.value.trim() !== '' && !soHopLe(so.value));
        sua();
      };
      so.addEventListener('input', ghi); dv.addEventListener('change', ghi);
      so.classList.toggle('sai', so.value.trim() !== '' && !soHopLe(so.value));
      const cap = el('div', 'cap'); cap.append(so, dv);
      return [cap];
    }
    const ds = [['', '(không nêu)'], ...Object.entries(m.gia_tri || {}).map(([v, cum]) => [v, v + (cum && cum.length ? '  [' + cum[0] + ']' : ''), (cum || []).join(' | ')])];
    const s = tuyChon(ds, typeof hien === 'string' ? hien : '');
    s.addEventListener('change', () => { if (s.value === '') delete w.dk[khoa]; else w.dk[khoa] = s.value; sua(); });
    return [s];
  };
  const dongLoai = (loai, ten) => {
    const khoa = Object.keys(dk).filter((k) => dk[k].loai === loai);
    if (!khoa.length) { goc.append(hang(ten, null, null, el('div', 'khong-ap-dung', 'không áp dụng'))); return; }
    for (const k of khoa) goc.append(hang(ten, khoa.length > 1 ? k : null, phia + '.dieu_kien.' + k, dongKhoa(k), cumCua(dk[k].gia_tri)));
  };
  dongLoai('phien_ban', '2. Phiên bản');
  dongLoai('bo_phan', '3. Bộ phận');

  // (4) Thông số
  const dsTt = [['', '(không có)'], ...Object.keys(TV).filter((k) => k.startsWith(tb.nhom + '/')).map((k) => [k.slice(tb.nhom.length + 1), k.slice(tb.nhom.length + 1)])];
  const tt = tuyChon(dsTt, w.thuoc_tinh);
  tt.addEventListener('change', () => { w.thuoc_tinh = tt.value; sua(true); });
  goc.append(hang('4. Thông số', 'thuộc tính', phia + '.thuoc_tinh', tt));

  // (5) Giá trị
  const gt = el('input'); gt.type = 'text'; gt.value = w.gia_tri_chu; gt.placeholder = 'số hoặc mã IP (IP68, IPX4)';
  const hien = el('div', 'hien');
  const capHien = () => {
    const d = doiGiaTri(gt.value);
    gt.classList.toggle('sai', !d.ok);
    hien.classList.toggle('loi', !d.ok);
    hien.textContent = !d.ok ? 'Không hiểu giá trị này.' : d.gia_tri !== null && typeof d.gia_tri === 'object' ? 'Mã IP → ' + JSON.stringify(d.gia_tri) : d.gia_tri === null ? 'Không có giá trị (null).' : '';
  };
  gt.addEventListener('input', () => { w.gia_tri_chu = gt.value; capHien(); sua(); });
  capHien();
  goc.append(hang('5. Giá trị', 'đã chuẩn hóa', phia + '.gia_tri', [gt, hien]));

  // (6) Đơn vị: đơn vị của thuộc tính trước, rồi các đơn vị còn lại
  const rieng = V ? (V.don_vi || '').split('_hoac_').filter((d) => d && d !== 'ma_ip') : [];
  const dsDv = [['', '(không có)'], ...rieng.map((d) => [d, d]), ...DON_VI.filter((d) => !rieng.includes(d)).map((d) => [d, d])];
  const dv = tuyChon(dsDv, w.don_vi);
  dv.addEventListener('change', () => { w.don_vi = dv.value; sua(); });
  goc.append(hang('6. Đơn vị', V && V.don_vi === 'ma_ip' ? 'mã IP: không có' : null, phia + '.don_vi', dv));

  // (7) Điều kiện
  for (const k of Object.keys(dk)) {
    if (dk[k].loai === 'phien_ban' || dk[k].loai === 'bo_phan') continue;
    const m = dk[k];
    goc.append(hang('7. ' + k, m.loai + (m.dang_so ? ' (số)' : ''), phia + '.dieu_kien.' + k, dongKhoa(k), cumCua(m.gia_tri)));
  }
  for (const k of Object.keys(w.dk)) {   // khóa không có trong từ vựng của thuộc tính này
    if (dk[k]) continue;
    const x = el('div', 'lan'); x.append('Khóa ngoài từ vựng: ' + JSON.stringify(w.dk[k]) + ' ');
    const xoa = el('button', 'nho', 'Xóa'); xoa.type = 'button';
    xoa.addEventListener('click', () => { delete w.dk[k]; sua(true); });
    x.append(xoa);
    goc.append(hang('7. ' + k, 'ngoài từ vựng', phia + '.dieu_kien.' + k, x));
  }
  // Điều kiện khác: thêm, xóa được
  const dkk = el('div'), dsDkk = el('div', 'ctl');
  const veDkk = (focusCuoi) => {
    dsDkk.textContent = '';
    w.dieu_kien_khac.forEach((c, i) => {
      const d = el('div', 'dkk-dong'), o = el('input'); o.type = 'text'; o.value = c; o.placeholder = 'chép đúng chữ của cụm điều kiện';
      o.addEventListener('input', () => { w.dieu_kien_khac[i] = o.value; sua(); });
      const xoa = el('button', 'nho', 'Xóa'); xoa.type = 'button';
      xoa.addEventListener('click', () => { w.dieu_kien_khac.splice(i, 1); veDkk(false); sua(); });
      d.append(o, xoa); dsDkk.append(d);
      if (focusCuoi && i === w.dieu_kien_khac.length - 1) o.focus();
    });
    const them = el('button', 'nho', '+ Thêm điều kiện khác'); them.type = 'button';
    them.addEventListener('click', () => { w.dieu_kien_khac.push(''); veDkk(true); sua(); });
    dsDkk.append(them);
  };
  veDkk(false);
  dkk.append(dsDkk);
  goc.append(hang('7. Điều kiện khác', 'từ vựng không có khóa ứng', phia + '.dieu_kien_khac', dkk));

  // Kiểu giá trị và cụm kiểu
  const kg = tuyChon(Object.entries(KIEU).map(([v, cum]) => [v, v, Array.isArray(cum) ? cum.join(' | ') : cum]), w.kieu_gia_tri);
  kg.addEventListener('change', () => { w.kieu_gia_tri = kg.value; sua(); });
  goc.append(hang('7. Kiểu giá trị', null, phia + '.kieu_gia_tri', kg, Object.entries(KIEU).map(([v, c]) => v + ': ' + (Array.isArray(c) ? c.join(' | ') : c)).join('\n')));
  const ck = el('input'); ck.type = 'text'; ck.value = w.cum_kieu; ck.placeholder = 'chữ kiểu đúng như văn bản: lên đến, luôn, (typ)';
  ck.addEventListener('input', () => { w.cum_kieu = ck.value; sua(); });
  goc.append(hang('7. Cụm kiểu', 'cum_kieu', phia + '.cum_kieu', ck));

  if (phia === 'bang_chung') {
    const dong = el('textarea'); dong.rows = 2; dong.value = w.dong;
    const canh = el('div', 'canh-bao-dong');
    const capCanh = () => { canh.textContent = w.dong.trim() && !timDong(tb.bang_chung.van_ban_doan, w.dong) ? 'Dòng này không nằm nguyên văn trong đoạn.' : ''; };
    dong.addEventListener('input', () => { w.dong = dong.value; capCanh(); sua(); });
    capCanh();
    goc.append(hang('Dòng tài liệu', 'dong (tô vàng)', phia + '.dong', [dong, canh]));
    goc.append(hang('Mã đoạn', 'chỉ đọc', null, el('div', 'chi-doc', w.ma_doan)));
  }
  return goc;
}

function dungForm() {
  const tb = TB[state.idx], r = bg(state.idx), goc = $('phieu');
  goc.textContent = '';
  goc.append(dungPhieu('tuyen_bo', 'Phiếu của tuyên bố', tb, r));
  if (tb.bang_chung) goc.append(dungPhieu('bang_chung', 'Phiếu của dòng tài liệu (' + tb.bang_chung.ma_doan + ')', tb, r));
  toMau();
}
// Tô màu cam các dòng mà ô đổi khác bản nháp.
function toMau() {
  const tb = TB[state.idx], r = bg(state.idx);
  for (const phia of ['tuyen_bo', 'bang_chung']) {
    const goc = tb.nhap[phia];
    if (!goc) continue;
    const dsSua = new Set(duongSua(phia, phieuTuW(wTuPhieu(goc)), phieuTuW(r.w[phia])));
    document.querySelectorAll('.phieu[data-phia="' + phia + '"] .hang[data-duong]').forEach((h) => h.classList.toggle('sua', dsSua.has(h.dataset.duong)));
  }
}
function oSua(i) {
  const tb = TB[i], r = bg(i), ra = [];
  for (const phia of ['tuyen_bo', 'bang_chung']) {
    if (tb.nhap[phia]) ra.push(...duongSua(phia, phieuTuW(wTuPhieu(tb.nhap[phia])), phieuTuW(r.w[phia])));
  }
  return ra;
}
// Sau một sửa của người dò: câu đã dò thì quay về chưa dò (phải bấm lại), đồng hồ đếm tiếp.
function suaXong() {
  hoatDongCuoi = Date.now();
  const r = bg(state.idx);
  if (r.da_do) { r.da_do = false; capNhatDanhSach(); hienTin(''); }
  toMau(); capNhatTrangThaiCau(); luu();
}
function capNhatTrangThaiCau() { $('trang-thai-cau').textContent = bg(state.idx).da_do ? '✓ đã dò' : 'chưa dò'; }

/* ---------- Mở một câu, điều hướng ---------- */

function hienTin(chu) { $('tin').textContent = chu; }
function hienLoi(ds) {
  const o = $('loi');
  o.textContent = ''; o.hidden = !ds.length;
  if (!ds.length) return;
  const ul = el('ul');
  for (const d of ds) ul.append(el('li', null, d));
  o.append(ul);
}
function mo(i) {
  tick(); luu();
  state.idx = Math.min(Math.max(i, 0), TB.length - 1);
  last = Date.now();
  const tb = TB[state.idx];
  $('ma-cau').textContent = tb.id;
  $('vi-tri-cau').textContent = '(' + (state.idx + 1) + '/' + TB.length + ' · ' + tb.ma_mau + ')';
  $('chu-tuyen-bo').textContent = tb.tuyen_bo;
  $('thong-tin-cau').textContent = tb.thuoc_tinh_tach_tay ? 'Thuộc tính khi tách tay: ' + tb.thuoc_tinh_tach_tay : '';
  $('ghi-chu-ai').hidden = !tb.nhap.ghi_chu;
  $('ghi-chu-nd').textContent = tb.nhap.ghi_chu;
  $('btn-truoc').disabled = state.idx === 0; $('btn-sau').disabled = state.idx === TB.length - 1;
  hienLoi([]); hienTin('');
  dungForm(); veDoan(true); capNhatDanhSach(); capNhatTrangThaiCau(); capNhatDongHo(); luu();
  const b = dsNut[state.idx]; if (b) b.scrollIntoView({ block: 'nearest' });
}
function hoanTat() {
  const i = state.idx, r = bg(i);
  const loi = [...loiPhieu(r.w.tuyen_bo, 'Phiếu tuyên bố'), ...(r.w.bang_chung ? loiPhieu(r.w.bang_chung, 'Phiếu tài liệu') : [])];
  if (loi.length) { hienLoi(loi); return; }
  const w = r.w.bang_chung;
  if (w && !w.dong.trim() && !confirm('Phiếu tài liệu chưa có "Dòng tài liệu". Vẫn đánh dấu đã dò?')) return;
  if (w && w.dong.trim() && !timDong(TB[i].bang_chung.van_ban_doan, w.dong) && !confirm('Dòng tài liệu không nằm nguyên văn trong đoạn. Vẫn đánh dấu đã dò?')) return;
  tick();
  hienLoi([]);
  r.da_do = true;
  if (i < TB.length - 1) { mo(i + 1); return; }
  capNhatDanhSach(); capNhatTrangThaiCau(); capNhatDongHo(); luu();
  hienTin('Đã dò câu cuối cùng.');
}

/* ---------- Xuất ---------- */

function taiXuong(ten, noiDung, mime) {
  const blob = new Blob([noiDung], { type: mime + ';charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = ten;
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}
function banGhiXuat(i) {
  const tb = TB[i], r = bg(i);
  const tuyenBo = phieuTuW(r.w.tuyen_bo);
  const bangChung = r.w.bang_chung ? phieuTuW(r.w.bang_chung) : null;
  const giay = Math.round(r.ms / 1000);
  return { id: tb.id, tuyen_bo: tuyenBo, bang_chung: bangChung, ghi_chu: tb.nhap.ghi_chu, da_do: r.da_do, o_sua: oSua(i), giay: r.da_do ? Math.max(1, giay) : giay };
}
function xuat() {
  tick(); luu();
  const loi = [];
  TB.forEach((tb, i) => {
    const r = bg(i);
    const l = [...loiPhieu(r.w.tuyen_bo, 'Phiếu tuyên bố'), ...(r.w.bang_chung ? loiPhieu(r.w.bang_chung, 'Phiếu tài liệu') : [])];
    if (l.length) loi.push(tb.id + ': ' + l.join(' '));
  });
  if (loi.length) { hienLoi(['Sửa trước khi xuất:', ...loi]); return; }
  const con = TB.filter((_, i) => !bg(i).da_do).length;
  if (con > 0 && !confirm('Còn ' + con + ' câu chưa dò: vẫn xuất đủ ' + TB.length + ' dòng, câu chưa dò ghi da_do = false. Tiếp tục?')) return;
  hienLoi([]);
  taiXuong(TRANG.tep_xuat, TB.map((_, i) => JSON.stringify(banGhiXuat(i))).join('\n') + '\n', 'application/x-ndjson');
}

/* ---------- Sự kiện ---------- */

$('ds').addEventListener('click', (e) => { const b = e.target.closest('button.muc'); if (b) mo(Number(b.dataset.i)); });
$('btn-truoc').addEventListener('click', () => mo(state.idx - 1));
$('btn-sau').addEventListener('click', () => mo(state.idx + 1));
$('btn-xong').addEventListener('click', hoanTat);
$('btn-xuat').addEventListener('click', xuat);
$('btn-tam-dung').addEventListener('click', () => { tick(); state.tamDung = !state.tamDung; last = Date.now(); capNhatDongHo(); });
for (const ten of ['keydown', 'mousedown', 'mousemove', 'wheel', 'touchstart', 'scroll']) {
  document.addEventListener(ten, () => { hoatDongCuoi = Date.now(); }, { capture: true, passive: true });
}
document.addEventListener('visibilitychange', () => { tick(); last = Date.now(); if (document.visibilityState !== 'visible') luu(); capNhatDongHo(); });
window.addEventListener('beforeunload', () => { tick(); luu(); });

nap();
capNhatCanhBao();
dungDanhSach();
mo(state.idx);
setInterval(tick, 250);
</script>
</body>
</html>
"""


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Sinh trang HTML dò bản nháp trích xuất tay (Bước 28, việc 28.3).")
    ap.add_argument("--vao", type=Path, required=True, help="tệp JSON đầu vào (tuyen_bo, tu_vung, kieu_gia_tri)")
    ap.add_argument("--nhap", type=Path, required=True, help="bản nháp JSONL (id, tuyen_bo, bang_chung, ghi_chu)")
    ap.add_argument("--ra", type=Path, required=True, help="đường dẫn HTML sinh ra")
    ap.add_argument("--nhap-cu", type=Path, help="bản nháp trang đang dùng trước đây: ô người dò chưa sửa sẽ lấy theo bản nháp mới")
    ap.add_argument("--tieu-de", default=TIEU_DE, help="tiêu đề trang (thẻ title); h1 thêm phần trong ngoặc của --buoc")
    ap.add_argument("--buoc", default="Bước 28, việc 28.3", help="ghi chú bước trong ngoặc ở h1")
    ap.add_argument("--khoa-luu", default=KHOA_LUU, help="khóa localStorage; trang khác tập dữ liệu nên dùng khóa khác")
    ap.add_argument("--tep-xuat", default=TEP_XUAT, help="tên tệp JSONL khi bấm Xuất JSONL")
    args = ap.parse_args(argv)
    with open(args.vao, encoding="utf-8-sig") as f:
        dau_vao = json.load(f)
    try:
        nhap_cu = {d["id"]: d for d in doc_jsonl(args.nhap_cu)} if args.nhap_cu else None
        du_lieu, canh_bao = nap_du_lieu(dau_vao, doc_jsonl(args.nhap), nhap_cu)
    except ValueError as e:
        sys.exit(str(e))
    for c in canh_bao:
        print("cảnh báo:", c, file=sys.stderr)
    du_lieu["trang"]["khoa"], du_lieu["trang"]["tep_xuat"] = args.khoa_luu, args.tep_xuat
    args.ra.parent.mkdir(parents=True, exist_ok=True)
    args.ra.write_text(dung_html(du_lieu, args.tieu_de, f"{args.tieu_de} ({args.buoc})"), encoding="utf-8", newline="\n")
    so_bc = sum(1 for t in du_lieu["tuyen_bo"] if t["bang_chung"])
    print(f"đã sinh {args.ra}: {len(du_lieu['tuyen_bo'])} tuyên bố ({so_bc} có bằng chứng), {len(dau_vao['tu_vung'])} nhóm/thuộc tính, "
          f"{args.ra.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
