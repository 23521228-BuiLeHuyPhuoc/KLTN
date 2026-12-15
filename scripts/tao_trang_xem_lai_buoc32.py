"""Sinh trang HTML tự chứa để xem lại các tuyên bố khác nhãn giữa nhãn gốc và lần gán lại (Bước 32), ghi data/nhan/trang_xem_lai_buoc32.html.

Chọn các mã có ở data/nhan/gan_lai.jsonl và ở một trong hai tệp nhãn gốc (data/nhan/chinh.jsonl: tập phát triển;
data/nhan/chinh_kiem_tra.jsonl: tập kiểm tra) mà nhãn khác nhau, sắp theo mã. Mỗi tuyên bố một thẻ: hai bên nhãn cạnh nhau,
các đoạn được trích, toàn bộ đoạn của mẫu (có ô lọc), biểu mẫu quyết định và bảng hướng dẫn gán nhãn. Trang không chứa đầu ra của
hệ thống nào và không gợi ý nhãn; người thực hiện tự quyết. Quyết định lưu trong localStorage (khóa xem_lai_buoc32_v1) và tải về
được thành quyet_dinh_buoc32.jsonl. Trang không tải gì từ mạng.

Mã ở gan_lai mà không có nhãn gốc, mã có ở cả hai tệp nhãn gốc, tuyên bố hay mẫu thiếu thì báo lỗi rõ và dừng. Mã đoạn bằng chứng
không tìm thấy trong doan.jsonl chỉ hiện cảnh báo trong thẻ.

Chạy: .venv/Scripts/python.exe -X utf8 scripts/tao_trang_xem_lai_buoc32.py [--gan-lai P] [--nhan-goc P ...] [--tuyen-bo P]
[--nguon DIR] [--huong-dan P] [--ra data/nhan/trang_xem_lai_buoc32.html] [--ghi-de]
"""
import argparse
import json
from pathlib import Path
import sys

GOC = Path(__file__).resolve().parents[1]
TEP_GAN_LAI = GOC / "data" / "nhan" / "gan_lai.jsonl"
TEP_NHAN_GOC = (GOC / "data" / "nhan" / "chinh.jsonl", GOC / "data" / "nhan" / "chinh_kiem_tra.jsonl")
TEP_TUYEN_BO = GOC / "data" / "tuyen_bo" / "chinh.jsonl"
THU_MUC_NGUON = GOC / "data" / "nguon"
TEP_HUONG_DAN = GOC / "data" / "huong_dan_gan_nhan.md"
TEP_RA = GOC / "data" / "nhan" / "trang_xem_lai_buoc32.html"

NHAN = ("DUNG", "SAI", "LECH", "CHUA_DU")
TAP_PHAT_TRIEN = "phát triển"
TAP_KIEM_TRA = "kiểm tra"


def doc_jsonl(duong, ten_loai):
    """Danh sách bản ghi của một tệp JSONL (utf-8-sig, bỏ dòng trống). ValueError nói rõ tệp và dòng nếu hỏng."""
    ra = []
    with open(duong, encoding="utf-8-sig") as f:
        for so, dong in enumerate(f, 1):
            if not dong.strip():
                continue
            try:
                ban_ghi = json.loads(dong)
            except json.JSONDecodeError as e:
                raise ValueError(f"{ten_loai} {Path(duong).name} dòng {so}: không đọc được JSON ({e})") from None
            if not isinstance(ban_ghi, dict) or not ban_ghi.get("id"):
                raise ValueError(f"{ten_loai} {Path(duong).name} dòng {so}: thiếu id")
            ra.append(ban_ghi)
    return ra


def doc_nhan(duong):
    """{mã: bản ghi nhãn}. ValueError nếu nhãn lạ hoặc mã lặp trong tệp."""
    ten = Path(duong).name
    ra = {}
    for nh in doc_jsonl(duong, "nhãn"):
        if nh.get("nhan") not in NHAN:
            raise ValueError(f"nhãn {ten}: mã {nh['id']} có nhãn lạ {nh.get('nhan')!r}")
        if nh["id"] in ra:
            raise ValueError(f"nhãn {ten}: mã {nh['id']} lặp")
        ra[nh["id"]] = nh
    return ra


def doc_tuyen_bo(duong):
    return {tb["id"]: tb for tb in doc_jsonl(duong, "tuyên bố")}


def chon_khac_nhan(gan_lai, nhan_goc_theo_tep):
    """Danh sách (mã, tập, nhãn gốc, nhãn gán lại) của các mã khác nhãn, sắp theo mã.

    nhan_goc_theo_tep: [(tập, {mã: nhãn})]. ValueError nếu mã gán lại không có nhãn gốc hoặc có ở nhiều tệp gốc.
    """
    ra = []
    for ma in sorted(gan_lai):
        co = [(tap, nhan[ma]) for tap, nhan in nhan_goc_theo_tep if ma in nhan]
        if not co:
            raise ValueError(f"mã {ma} có ở lần gán lại nhưng không có ở tệp nhãn gốc nào")
        if len(co) > 1:
            raise ValueError(f"mã {ma} có ở cả hai tệp nhãn gốc ({', '.join(t for t, _ in co)})")
        tap, goc = co[0]
        if goc["nhan"] != gan_lai[ma]["nhan"]:
            ra.append((ma, tap, goc, gan_lai[ma]))
    return ra


def doc_doan_mau(thu_muc_nguon, ma_mau):
    """Danh sách đoạn của một mẫu theo thứ tự trong doan.jsonl; ValueError nếu thiếu tệp."""
    duong = Path(thu_muc_nguon) / ma_mau / "doan.jsonl"
    if not duong.exists():
        raise ValueError(f"không thấy {duong} của mẫu {ma_mau}")
    return doc_jsonl(duong, "đoạn")


def _ban_nhan(nh):
    """Phần nhãn đưa vào trang: chỉ các khóa hiển thị, không thêm gì khác."""
    return {
        "nhan": nh["nhan"],
        "dong_d": nh.get("dong_d"),
        "loai": nh.get("loai"),
        "bang_chung": list(nh.get("bang_chung") or []),
        "trich": nh.get("trich") or "",
        "ly_do": nh.get("ly_do") or "",
        "ghi_chu": nh.get("ghi_chu") or "",
    }


def dung_du_lieu(khac, tuyen_bo, thu_muc_nguon, huong_dan):
    """Dữ liệu JSON nhúng vào trang: thẻ cho từng tuyên bố khác nhãn, đoạn mỗi mẫu một lần, văn bản hướng dẫn."""
    the = []
    doan_mau = {}
    for ma, tap, goc, gl in khac:
        if ma not in tuyen_bo:
            raise ValueError(f"mã {ma} không có trong tệp tuyên bố")
        tb = tuyen_bo[ma]
        ma_mau = tb["ma_mau"]
        if ma_mau not in doan_mau:
            doan_mau[ma_mau] = [{"id": d["id"], "muc": d.get("muc") or "", "noi_dung": d.get("noi_dung") or ""}
                                for d in doc_doan_mau(thu_muc_nguon, ma_mau)]
        ban_goc, ban_gl = _ban_nhan(goc), _ban_nhan(gl)
        hop = set(ban_goc["bang_chung"]) | set(ban_gl["bang_chung"])
        doan_trich = []
        for d in doan_mau[ma_mau]:  # giữ thứ tự trong doan.jsonl
            if d["id"] in hop:
                doan_trich.append({**d, "goc_dan": d["id"] in ban_goc["bang_chung"],
                                   "gan_lai_dan": d["id"] in ban_gl["bang_chung"]})
        co_doan = {d["id"] for d in doan_mau[ma_mau]}
        the.append({
            "id": ma, "tap": tap, "ma_mau": ma_mau,
            "thuoc_tinh": tb.get("thuoc_tinh") or "", "tuyen_bo": tb.get("tuyen_bo") or "",
            "cau_goc": tb.get("cau_goc") or "", "url_nguon": tb.get("url_nguon") or "",
            "goc": ban_goc, "gan_lai": ban_gl,
            "doan_trich": doan_trich,
            "thieu": sorted(m for m in hop if m not in co_doan),
        })
    return {"the": the, "doan_mau": doan_mau, "huong_dan": huong_dan}


def nhung_json(du_lieu):
    """JSON an toàn để đặt trong <script type="application/json">: không còn '<', '>', '&' hay dấu ngắt dòng Unicode thô."""
    s = json.dumps(du_lieu, ensure_ascii=False)
    for ky_tu, thay in (("<", "\\u003c"), (">", "\\u003e"), ("&", "\\u0026"), (" ", "\\u2028"), (" ", "\\u2029")):
        s = s.replace(ky_tu, thay)
    return s


def tao_html(du_lieu):
    return MAU_HTML.replace("__DU_LIEU__", nhung_json(du_lieu))


MAU_HTML = r"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bước 32: xem lại các câu khác nhãn</title>
<style>
body { font-family: Segoe UI, Arial, sans-serif; margin: 0; background: #f4f5f7; color: #1d1d1f; line-height: 1.45; }
header { position: sticky; top: 0; z-index: 5; background: #fff; border-bottom: 1px solid #ccc; padding: 8px 16px; }
header h1 { font-size: 1.2em; margin: 0 0 4px; }
header .huong-dan { font-size: 0.9em; color: #444; margin: 0 0 6px; padding-left: 18px; }
.thanh { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
#dem { font-weight: bold; }
button { cursor: pointer; padding: 4px 10px; }
main { max-width: 1200px; margin: 0 auto; padding: 12px 16px 60px; }
.the { background: #fff; border: 1px solid #ccc; border-radius: 6px; padding: 12px 14px; margin-bottom: 18px; }
.the.xong { border-left: 6px solid #2e7d32; }
.the.thieu-ly-do { border-left: 6px solid #c62828; }
.dau { font-size: 0.85em; color: #555; }
.tuyen-bo { font-size: 1.25em; font-weight: bold; margin: 6px 0; }
.cau-goc { font-size: 0.92em; color: #333; background: #fafafa; border-left: 3px solid #bbb; padding: 4px 8px; white-space: pre-wrap; }
.hai-cot { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 10px 0; }
.cot { border: 1px solid #ccc; border-radius: 4px; padding: 6px 10px; }
.cot h3 { margin: 0; font-size: 1em; }
.cot .chu-thich { font-size: 0.8em; color: #666; margin-bottom: 4px; }
.nhan { font-weight: bold; font-size: 1.05em; }
.truong { margin: 3px 0; font-size: 0.92em; }
.truong b { color: #555; }
.van-ban { white-space: pre-wrap; }
.khung { border: 1px solid #ddd; border-radius: 4px; padding: 6px 10px; margin: 8px 0; background: #fcfcfc; }
.khung h4 { margin: 0 0 4px; font-size: 0.95em; }
.doan { border-top: 1px dashed #ccc; padding: 4px 0; font-size: 0.88em; }
.doan .ma { font-weight: bold; }
.nho { font-size: 0.75em; background: #e3eefc; border-radius: 3px; padding: 0 5px; margin-left: 4px; }
.canh-bao { color: #b71c1c; font-weight: bold; font-size: 0.9em; margin: 4px 0; }
.lua-chon label { display: block; margin: 2px 0; }
.nhan-khac { margin: 4px 0 4px 22px; }
.nhan-khac select { margin-right: 8px; }
textarea { width: 100%; box-sizing: border-box; min-height: 60px; font-family: inherit; }
summary { cursor: pointer; font-size: 0.92em; }
#bang-hd { display: none; position: fixed; top: 0; right: 0; bottom: 0; width: min(560px, 92vw); z-index: 10; background: #fff;
  border-left: 2px solid #888; padding: 8px 12px; overflow: auto; box-shadow: -4px 0 12px rgba(0,0,0,.2); }
#bang-hd.mo { display: block; }
#bang-hd .muc-luc a { display: block; font-size: 0.85em; color: #0b4a8f; text-decoration: none; cursor: pointer; }
#bang-hd .dong { white-space: pre-wrap; font-size: 0.88em; }
mark { background: #ffe066; }
#bang-hd .nen-tren { position: sticky; top: -8px; background: #fff; padding: 4px 0; }
@media (max-width: 800px) { .hai-cot { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<header>
<h1>Bước 32: xem lại các câu khác nhãn</h1>
<ul class="huong-dan">
<li>Xem từng câu, đối chiếu với hướng dẫn gán nhãn (nút &ldquo;Hướng dẫn gán nhãn&rdquo;), rồi tự chọn nhãn nào đúng.</li>
<li>Nhãn chuẩn chỉ sửa khi sai rõ ràng (kế hoạch Bước 32); mọi lần sửa ghi vào <code>ket_qua/sua_nhan.md</code>.</li>
<li>Quyết định không dựa trên đầu ra của hệ thống nào.</li>
</ul>
<div class="thanh">
<span id="dem"></span>
<button id="nut-hd" type="button">Hướng dẫn gán nhãn</button>
<button id="nut-tai" type="button">Tải quyết định (quyet_dinh_buoc32.jsonl)</button>
<button id="nut-nhap" type="button">Nhập lại tệp đã tải</button>
<input id="tep-nhap" type="file" accept=".jsonl,.json,.txt" style="display:none">
<span id="thong-bao" class="dau"></span>
</div>
</header>
<aside id="bang-hd">
<div class="nen-tren">
<button id="nut-dong-hd" type="button">Đóng</button>
<input id="tim-hd" type="search" placeholder="Tìm chữ trong hướng dẫn" size="28">
<span id="so-khop" class="dau"></span>
</div>
<details><summary>Mục lục</summary><div id="muc-luc" class="muc-luc"></div></details>
<div id="noi-dung-hd"></div>
</aside>
<main id="danh-sach"></main>
<script type="application/json" id="du-lieu">__DU_LIEU__</script>
<script>
"use strict";
(function () {
  var DU_LIEU = JSON.parse(document.getElementById("du-lieu").textContent);
  var KHOA = "xem_lai_buoc32_v1";
  var TEN_NHAN = { DUNG: "Đúng", SAI: "Sai", LECH: "Lệch điều kiện", CHUA_DU: "Chưa đủ thông tin" };
  var DONG_D = ["D1", "D1a", "D1b", "D2", "D3", "D4", "D5", "D6"];
  var LOAI = ["bo_dieu_kien", "doi_dieu_kien", "doi_bo_phan", "doi_phien_ban", "doi_kieu_gia_tri", "doi_gia_tri"];
  var QUYET_DINH = ["giu_goc", "theo_gan_lai", "nhan_khac", "chua_chac"];
  var LUA_CHON = [
    ["giu_goc", "Nhãn gốc đúng (giữ nguyên)"],
    ["theo_gan_lai", "Lần gán lại đúng (sửa nhãn chuẩn theo lần này)"],
    ["nhan_khac", "Cả hai chưa đúng (ghi nhãn khác)"],
    ["chua_chac", "Chưa chắc"]
  ];
  var trang_thai = {};
  var cap_nhat_the = {};

  function tao(tag, lop, chu) {
    var e = document.createElement(tag);
    if (lop) e.className = lop;
    if (chu !== undefined && chu !== null) e.textContent = chu;
    return e;
  }
  function bo_dau(s) {
    return s.normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").toLowerCase();
  }
  function bao(chu) { document.getElementById("thong-bao").textContent = chu; }

  function luu() {
    try { localStorage.setItem(KHOA, JSON.stringify(trang_thai)); } catch (e) { bao("Không lưu được vào trình duyệt: " + e.message); }
  }
  function nap() {
    try {
      var s = localStorage.getItem(KHOA);
      if (s) trang_thai = JSON.parse(s) || {};
    } catch (e) { trang_thai = {}; }
  }
  function cua(id) {
    if (!trang_thai[id]) trang_thai[id] = { quyet_dinh: null, nhan: "", dong_d: "", loai: "", ly_do: "", luc: null };
    return trang_thai[id];
  }
  // Trả về "" nếu đã quyết hợp lệ, chuỗi cảnh báo nếu thiếu, null nếu chưa quyết hoặc chọn chưa chắc.
  function kiem(t) {
    var q = t.quyet_dinh;
    if (q !== "theo_gan_lai" && q !== "nhan_khac") return null;
    if (q === "nhan_khac" && !t.nhan) return "Chưa chọn nhãn mới.";
    if (!t.ly_do || !t.ly_do.trim()) return "Thiếu lý do và mục hướng dẫn căn cứ.";
    return "";
  }
  function da_quyet(t) {
    if (t.quyet_dinh === "giu_goc") return true;
    return (t.quyet_dinh === "theo_gan_lai" || t.quyet_dinh === "nhan_khac") && kiem(t) === "";
  }
  function dem() {
    var n = 0;
    DU_LIEU.the.forEach(function (the) { if (da_quyet(cua(the.id))) n++; });
    document.getElementById("dem").textContent = "Đã quyết " + n + "/" + DU_LIEU.the.length;
  }

  function truong(cha, ten, gia_tri) {
    var d = tao("div", "truong");
    d.appendChild(tao("b", null, ten + ": "));
    d.appendChild(tao("span", "van-ban", gia_tri));
    cha.appendChild(d);
  }
  function cot_nhan(tieu_de, chu_thich, nh) {
    var c = tao("div", "cot");
    c.appendChild(tao("h3", null, tieu_de));
    c.appendChild(tao("div", "chu-thich", chu_thich));
    c.appendChild(tao("div", "nhan", TEN_NHAN[nh.nhan] || nh.nhan));
    truong(c, "Dòng D", nh.dong_d || "(không)");
    truong(c, "Loại biến đổi", nh.loai || "(không)");
    truong(c, "Mã đoạn bằng chứng", nh.bang_chung.length ? nh.bang_chung.join(", ") : "(không)");
    truong(c, "Câu trích", nh.trich || "(không)");
    truong(c, "Lý do", nh.ly_do || "(không)");
    truong(c, "Ghi chú", nh.ghi_chu || "(không)");
    return c;
  }
  function chon(ten, cac, gia_tri, khi_doi, trong) {
    var s = tao("select");
    var rong = tao("option", null, trong);
    rong.value = "";
    s.appendChild(rong);
    cac.forEach(function (c) {
      var o = tao("option", null, c[1]);
      o.value = c[0];
      s.appendChild(o);
    });
    s.value = gia_tri || "";
    s.addEventListener("change", function () { khi_doi(s.value); });
    return s;
  }

  function dung_doan_trich(the) {
    var k = tao("div", "khung");
    k.appendChild(tao("h4", null, "Đoạn được trích"));
    if (!the.doan_trich.length && !the.thieu.length) k.appendChild(tao("div", "dau", "(hai lần đều không dẫn đoạn nào)"));
    the.doan_trich.forEach(function (d) {
      var e = tao("div", "doan");
      var dau = tao("div");
      dau.appendChild(tao("span", "ma", d.id));
      dau.appendChild(document.createTextNode(d.muc ? " | " + d.muc : ""));
      if (d.goc_dan) dau.appendChild(tao("span", "nho", "gốc dẫn"));
      if (d.gan_lai_dan) dau.appendChild(tao("span", "nho", "gán lại dẫn"));
      e.appendChild(dau);
      e.appendChild(tao("div", "van-ban", d.noi_dung));
      k.appendChild(e);
    });
    the.thieu.forEach(function (m) {
      k.appendChild(tao("div", "canh-bao", "Cảnh báo: không tìm thấy đoạn " + m + " trong doan.jsonl của mẫu " + the.ma_mau + "."));
    });
    return k;
  }

  function dung_tat_ca_doan(the) {
    var d = tao("details", "khung");
    d.appendChild(tao("summary", null, "Tất cả đoạn của mẫu " + the.ma_mau + " (" + DU_LIEU.doan_mau[the.ma_mau].length + ")"));
    var o = tao("input");
    o.type = "search";
    o.placeholder = "Lọc chữ (không phân biệt hoa thường, dấu không bắt buộc)";
    o.size = 50;
    var ds = tao("div");
    d.appendChild(o);
    d.appendChild(ds);
    var phan_tu = null;
    function loc() {
      var q = bo_dau(o.value.trim());
      phan_tu.forEach(function (p) { p.e.style.display = (!q || p.chu.indexOf(q) >= 0) ? "" : "none"; });
    }
    d.addEventListener("toggle", function () {
      if (!d.open || phan_tu) return;
      phan_tu = DU_LIEU.doan_mau[the.ma_mau].map(function (x) {
        var e = tao("div", "doan");
        var dau = tao("div");
        dau.appendChild(tao("span", "ma", x.id));
        dau.appendChild(document.createTextNode(x.muc ? " | " + x.muc : ""));
        e.appendChild(dau);
        e.appendChild(tao("div", "van-ban", x.noi_dung));
        ds.appendChild(e);
        return { e: e, chu: bo_dau(x.id + " " + x.muc + " " + x.noi_dung) };
      });
      loc();
    });
    o.addEventListener("input", function () { if (phan_tu) loc(); });
    return d;
  }

  function dung_bieu_mau(the, the_div) {
    var t = cua(the.id);
    var f = tao("div", "khung lua-chon");
    f.appendChild(tao("h4", null, "Quyết định"));
    var hop_khac = tao("div", "nhan-khac");
    var canh_bao = tao("div", "canh-bao");
    var ly_do = tao("textarea");
    ly_do.placeholder = "Lý do, mục hướng dẫn căn cứ";
    ly_do.value = t.ly_do || "";

    function cap_nhat() {
      hop_khac.style.display = t.quyet_dinh === "nhan_khac" ? "" : "none";
      var loi = kiem(t);
      canh_bao.textContent = loi ? "Chưa tính là đã quyết: " + loi : "";
      the_div.className = "the" + (loi ? " thieu-ly-do" : (da_quyet(t) ? " xong" : ""));
      dem();
    }
    cap_nhat_the[the.id] = function () {
      var rs = f.querySelectorAll("input[type=radio]");
      for (var i = 0; i < rs.length; i++) rs[i].checked = rs[i].value === t.quyet_dinh;
      ly_do.value = t.ly_do || "";
      s_nhan.value = t.nhan || ""; s_d.value = t.dong_d || ""; s_loai.value = t.loai || "";
      cap_nhat();
    };
    function doi() { t.luc = new Date().toISOString(); luu(); cap_nhat(); }

    LUA_CHON.forEach(function (lc) {
      var lb = tao("label");
      var r = tao("input");
      r.type = "radio";
      r.name = "qd-" + the.id;
      r.value = lc[0];
      r.checked = t.quyet_dinh === lc[0];
      r.addEventListener("change", function () { t.quyet_dinh = lc[0]; doi(); });
      lb.appendChild(r);
      lb.appendChild(document.createTextNode(" " + lc[1]));
      f.appendChild(lb);
    });
    var s_nhan = chon("nhan", Object.keys(TEN_NHAN).map(function (k) { return [k, TEN_NHAN[k]]; }), t.nhan,
      function (v) { t.nhan = v; doi(); }, "(chọn nhãn)");
    var s_d = chon("d", DONG_D.map(function (k) { return [k, k]; }), t.dong_d,
      function (v) { t.dong_d = v; doi(); }, "(dòng D)");
    var s_loai = chon("loai", LOAI.map(function (k) { return [k, k]; }), t.loai,
      function (v) { t.loai = v; doi(); }, "(không có loại)");
    hop_khac.appendChild(s_nhan);
    hop_khac.appendChild(s_d);
    hop_khac.appendChild(s_loai);
    f.appendChild(hop_khac);
    f.appendChild(tao("div", "dau", "Lý do, mục hướng dẫn căn cứ (bắt buộc khi chọn “Lần gán lại đúng” hoặc “nhãn khác”):"));
    ly_do.addEventListener("input", function () { t.ly_do = ly_do.value; doi(); });
    f.appendChild(ly_do);
    f.appendChild(canh_bao);
    cap_nhat();
    return f;
  }

  function dung_the(the) {
    var div = tao("section", "the");
    div.id = "the-" + the.id;
    div.appendChild(tao("div", "dau", the.id + " | tập " + the.tap + " | mẫu " + the.ma_mau + " | thuộc tính: " + the.thuoc_tinh +
      (the.url_nguon ? " | nguồn: " + the.url_nguon : "")));
    div.appendChild(tao("div", "tuyen-bo", the.tuyen_bo));
    div.appendChild(tao("div", "cau-goc", the.cau_goc));
    var hai = tao("div", "hai-cot");
    hai.appendChild(cot_nhan("Nhãn gốc",
      the.tap === "phát triển" ? "bạn gán tay" : "Gemini soạn nháp, bạn duyệt", the.goc));
    hai.appendChild(cot_nhan("Lần gán lại 15/12", "bạn gán lại mù", the.gan_lai));
    div.appendChild(hai);
    div.appendChild(dung_doan_trich(the));
    div.appendChild(dung_tat_ca_doan(the));
    div.appendChild(dung_bieu_mau(the, div));
    return div;
  }

  function ket_xuat() {
    var bay_gio = new Date().toISOString();
    return DU_LIEU.the.map(function (the) {
      var t = cua(the.id);
      var q = QUYET_DINH.indexOf(t.quyet_dinh) >= 0 ? t.quyet_dinh : null;
      var nguon = q === "giu_goc" ? the.goc : (q === "theo_gan_lai" ? the.gan_lai : null);
      var moi = { nhan: null, dong_d: null, loai: null };
      if (nguon) moi = { nhan: nguon.nhan, dong_d: nguon.dong_d || null, loai: nguon.loai || null };
      if (q === "nhan_khac") moi = { nhan: t.nhan || null, dong_d: t.dong_d || null, loai: t.loai || null };
      return JSON.stringify({
        id: the.id, tap: the.tap, quyet_dinh: q,
        nhan_moi: moi.nhan, dong_d_moi: moi.dong_d, loai_moi: moi.loai,
        ly_do: t.ly_do || "", nhan_goc: the.goc.nhan, nhan_gan_lai: the.gan_lai.nhan,
        luc: t.luc || bay_gio
      });
    }).join("\n") + "\n";
  }
  function tai_ve() {
    var blob = new Blob([ket_xuat()], { type: "application/x-ndjson;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "quyet_dinh_buoc32.jsonl";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
    bao("Đã tạo tệp quyet_dinh_buoc32.jsonl.");
  }
  function nhap(chu) {
    var co = {};
    DU_LIEU.the.forEach(function (the) { co[the.id] = the; });
    var n = 0, bo = 0;
    chu.split(/\r?\n/).forEach(function (dong) {
      if (!dong.trim()) return;
      var b;
      try { b = JSON.parse(dong); } catch (e) { bo++; return; }
      if (!b || !co[b.id]) { bo++; return; }
      var t = cua(b.id);
      var q = QUYET_DINH.indexOf(b.quyet_dinh) >= 0 ? b.quyet_dinh : null;
      t.quyet_dinh = q;
      t.ly_do = typeof b.ly_do === "string" ? b.ly_do : "";
      t.luc = typeof b.luc === "string" ? b.luc : null;
      if (q === "nhan_khac") {
        t.nhan = TEN_NHAN[b.nhan_moi] ? b.nhan_moi : "";
        t.dong_d = DONG_D.indexOf(b.dong_d_moi) >= 0 ? b.dong_d_moi : "";
        t.loai = LOAI.indexOf(b.loai_moi) >= 0 ? b.loai_moi : "";
      } else { t.nhan = ""; t.dong_d = ""; t.loai = ""; }
      n++;
    });
    luu();
    Object.keys(cap_nhat_the).forEach(function (id) { cap_nhat_the[id](); });
    dem();
    bao("Đã nhập " + n + " dòng" + (bo ? ", bỏ " + bo + " dòng không dùng được." : "."));
  }

  // Bảng hướng dẫn: chữ giữ xuống dòng, mục lục từ dòng bắt đầu bằng "#", ô tìm tô sáng.
  var dong_hd = DU_LIEU.huong_dan.split("\n");
  var phan_tu_hd = [];
  function ve_hd() {
    var q = document.getElementById("tim-hd").value.trim().toLowerCase();
    var khung = document.getElementById("noi-dung-hd");
    khung.textContent = "";
    var so = 0, dau_tien = null;
    dong_hd.forEach(function (dong, i) {
      var e = tao("div", "dong");
      e.id = "hd-" + i;
      if (q) {
        var thap = dong.toLowerCase(), vt = 0, k;
        while ((k = thap.indexOf(q, vt)) >= 0) {
          e.appendChild(document.createTextNode(dong.slice(vt, k)));
          e.appendChild(tao("mark", null, dong.slice(k, k + q.length)));
          vt = k + q.length; so++;
          if (!dau_tien) dau_tien = e;
        }
        e.appendChild(document.createTextNode(dong.slice(vt)));
      } else { e.textContent = dong; }
      if (!dong) e.appendChild(document.createTextNode(" "));
      khung.appendChild(e);
    });
    document.getElementById("so-khop").textContent = q ? so + " chỗ khớp" : "";
    if (dau_tien) dau_tien.scrollIntoView({ block: "center" });
  }
  function dung_muc_luc() {
    var ml = document.getElementById("muc-luc");
    dong_hd.forEach(function (dong, i) {
      var m = /^(#+)\s+(.*)$/.exec(dong);
      if (!m) return;
      var a = tao("a", null, m[2]);
      a.style.paddingLeft = ((m[1].length - 1) * 12) + "px";
      a.addEventListener("click", function () {
        var e = document.getElementById("hd-" + i);
        if (e) e.scrollIntoView({ block: "start" });
      });
      ml.appendChild(a);
    });
  }

  nap();
  var ds = document.getElementById("danh-sach");
  DU_LIEU.the.forEach(function (the) { ds.appendChild(dung_the(the)); });
  dem();
  ve_hd();
  dung_muc_luc();
  document.getElementById("tim-hd").addEventListener("input", ve_hd);
  document.getElementById("nut-hd").addEventListener("click", function () {
    document.getElementById("bang-hd").classList.toggle("mo");
  });
  document.getElementById("nut-dong-hd").addEventListener("click", function () {
    document.getElementById("bang-hd").classList.remove("mo");
  });
  document.getElementById("nut-tai").addEventListener("click", tai_ve);
  document.getElementById("nut-nhap").addEventListener("click", function () { document.getElementById("tep-nhap").click(); });
  document.getElementById("tep-nhap").addEventListener("change", function (ev) {
    var tep = ev.target.files[0];
    if (!tep) return;
    var doc = new FileReader();
    doc.onload = function () { nhap(String(doc.result).replace(/^﻿/, "")); };
    doc.readAsText(tep, "utf-8");
    ev.target.value = "";
  });
})();
</script>
</body>
</html>
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sinh trang HTML xem lại các tuyên bố khác nhãn của Bước 32.")
    ap.add_argument("--gan-lai", type=Path, default=TEP_GAN_LAI, help="mặc định data/nhan/gan_lai.jsonl")
    ap.add_argument("--nhan-goc", type=Path, nargs="+", default=list(TEP_NHAN_GOC),
                    help="tệp nhãn gốc: tệp thứ nhất là tập phát triển, tệp thứ hai là tập kiểm tra "
                         "(mặc định data/nhan/chinh.jsonl data/nhan/chinh_kiem_tra.jsonl)")
    ap.add_argument("--tuyen-bo", type=Path, default=TEP_TUYEN_BO, help="mặc định data/tuyen_bo/chinh.jsonl")
    ap.add_argument("--nguon", type=Path, default=THU_MUC_NGUON, help="thư mục chứa <ma_mau>/doan.jsonl (mặc định data/nguon)")
    ap.add_argument("--huong-dan", type=Path, default=TEP_HUONG_DAN, help="mặc định data/huong_dan_gan_nhan.md")
    ap.add_argument("--ra", type=Path, default=TEP_RA, help="mặc định data/nhan/trang_xem_lai_buoc32.html")
    ap.add_argument("--ghi-de", action="store_true", help="cho phép ghi đè tệp đã có")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if len(args.nhan_goc) > 2:
        sys.exit("--nhan-goc nhận tối đa hai tệp (phát triển, kiểm tra)")
    if args.ra.exists() and not args.ghi_de:
        sys.exit(f"{args.ra} đã có; thêm --ghi-de để ghi đè")
    for duong in (args.gan_lai, *args.nhan_goc, args.tuyen_bo, args.huong_dan):
        if not Path(duong).exists():
            sys.exit(f"không thấy tệp {duong}")
    taps = (TAP_PHAT_TRIEN, TAP_KIEM_TRA)
    try:
        khac = chon_khac_nhan(doc_nhan(args.gan_lai),
                              [(taps[i], doc_nhan(p)) for i, p in enumerate(args.nhan_goc)])
        huong_dan = args.huong_dan.read_text(encoding="utf-8-sig")
        du_lieu = dung_du_lieu(khac, doc_tuyen_bo(args.tuyen_bo), args.nguon, huong_dan)
    except ValueError as e:
        sys.exit(str(e))
    html = tao_html(du_lieu)
    args.ra.parent.mkdir(parents=True, exist_ok=True)
    args.ra.write_text(html, encoding="utf-8", newline="\n")
    n_doan = sum(len(v) for v in du_lieu["doan_mau"].values())
    print(f"{len(du_lieu['the'])} tuyên bố, {n_doan} đoạn nhúng ({len(du_lieu['doan_mau'])} mẫu), "
          f"{args.ra.stat().st_size / 1024:.0f} KB")
    print(f"đã ghi {args.ra}")


if __name__ == "__main__":
    main()
