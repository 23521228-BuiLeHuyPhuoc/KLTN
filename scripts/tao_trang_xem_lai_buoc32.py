"""Sinh trang HTML tự chứa để xem lại các tuyên bố khác nhãn giữa nhãn gốc và lần gán lại (Bước 32), ghi data/nhan/trang_xem_lai_buoc32.html.

Chọn các mã có ở data/nhan/gan_lai.jsonl và ở một trong hai tệp nhãn gốc (data/nhan/chinh.jsonl: tập phát triển;
data/nhan/chinh_kiem_tra.jsonl: tập kiểm tra) mà nhãn khác nhau, sắp theo mã. Mỗi tuyên bố một thẻ: hai bên nhãn cạnh nhau,
các đoạn được trích, toàn bộ đoạn của mẫu (có ô lọc), biểu mẫu quyết định và ngăn hướng dẫn gán nhãn. Giao diện xem từng câu một
(thanh trái liệt kê câu, mũi tên trái/phải để chuyển). Nếu có tệp gợi ý (--goi-y) thì câu nào có gợi ý sẽ hiện khung "Gợi ý của
Claude" và chọn sẵn lựa chọn đó, nhưng chỉ tính là đã quyết sau khi người thực hiện bấm "Xác nhận". Trang không chứa đầu ra của
hệ thống nào. Quyết định lưu trong localStorage (khóa xem_lai_buoc32_v2) và tải về được thành quyet_dinh_buoc32.jsonl. Trang không
tải gì từ mạng.

Tệp gợi ý: JSON object, khóa là mã tuyên bố, giá trị {quyet_dinh, nhan, dong_d, loai, ly_do, muc}. Mã không thuộc các câu khác nhãn,
quyet_dinh hay nhan lạ thì báo lỗi và dừng. Không có tệp thì trang chạy như không có gợi ý.

Mã ở gan_lai mà không có nhãn gốc, mã có ở cả hai tệp nhãn gốc, tuyên bố hay mẫu thiếu thì báo lỗi rõ và dừng. Mã đoạn bằng chứng
không tìm thấy trong doan.jsonl chỉ hiện cảnh báo trong thẻ.

Chạy: .venv/Scripts/python.exe -X utf8 scripts/tao_trang_xem_lai_buoc32.py [--gan-lai P] [--nhan-goc P ...] [--tuyen-bo P]
[--nguon DIR] [--huong-dan P] [--goi-y P] [--ra data/nhan/trang_xem_lai_buoc32.html] [--ghi-de]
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
TEP_GOI_Y = GOC / "data" / "nhan" / "goi_y_xem_lai_buoc32.json"
TEP_RA = GOC / "data" / "nhan" / "trang_xem_lai_buoc32.html"

NHAN = ("DUNG", "SAI", "LECH", "CHUA_DU")
QUYET_DINH = ("giu_goc", "theo_gan_lai", "nhan_khac", "chua_chac")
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


def doc_goi_y(duong, ma_hop_le):
    """{mã: gợi ý} từ tệp JSON gợi ý. ValueError nếu mã không thuộc ma_hop_le, quyet_dinh/nhan lạ hoặc sai kiểu."""
    ten = Path(duong).name
    try:
        with open(duong, encoding="utf-8-sig") as f:
            goc = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"gợi ý {ten}: không đọc được JSON ({e})") from None
    if not isinstance(goc, dict):
        raise ValueError(f"gợi ý {ten}: phải là JSON object khóa theo mã tuyên bố")
    ra = {}
    for ma, g in goc.items():
        if ma not in ma_hop_le:
            raise ValueError(f"gợi ý {ten}: mã {ma} không thuộc các câu khác nhãn")
        if not isinstance(g, dict):
            raise ValueError(f"gợi ý {ten}: mã {ma} phải là object")
        if g.get("quyet_dinh") not in QUYET_DINH:
            raise ValueError(f"gợi ý {ten}: mã {ma} có quyet_dinh lạ {g.get('quyet_dinh')!r}")
        if g.get("nhan") not in NHAN:
            raise ValueError(f"gợi ý {ten}: mã {ma} có nhan lạ {g.get('nhan')!r}")
        for khoa in ("dong_d", "loai"):
            if g.get(khoa) is not None and not isinstance(g[khoa], str):
                raise ValueError(f"gợi ý {ten}: mã {ma} có {khoa} không phải chuỗi")
        for khoa in ("ly_do", "muc"):
            if not isinstance(g.get(khoa, ""), str):
                raise ValueError(f"gợi ý {ten}: mã {ma} có {khoa} không phải chuỗi")
        ra[ma] = {"quyet_dinh": g["quyet_dinh"], "nhan": g["nhan"], "dong_d": g.get("dong_d") or None,
                  "loai": g.get("loai") or None, "ly_do": g.get("ly_do", ""), "muc": g.get("muc", "")}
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


def dung_du_lieu(khac, tuyen_bo, thu_muc_nguon, huong_dan, goi_y=None):
    """Dữ liệu JSON nhúng vào trang: thẻ cho từng tuyên bố khác nhãn, đoạn mỗi mẫu một lần, văn bản hướng dẫn."""
    goi_y = goi_y or {}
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
            "goc": ban_goc, "gan_lai": ban_gl, "goi_y": goi_y.get(ma),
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
* { box-sizing: border-box; }
html, body { height: 100%; }
body { margin: 0; display: flex; flex-direction: column; overflow: hidden; background: #f5f6f8; color: #1f2430;
  font: 15px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
button { font: inherit; cursor: pointer; border: 1px solid #c9ced8; background: #fff; color: #1f2430; border-radius: 8px; padding: 6px 12px; }
button:hover { background: #eef1f6; }
button:disabled { opacity: .45; cursor: default; }
button.chinh { background: #2f5fd0; border-color: #2f5fd0; color: #fff; font-weight: 600; padding: 9px 22px; }
button.chinh:hover { background: #2549a8; }
.thanh-tren { flex: none; display: flex; align-items: center; gap: 18px; padding: 8px 18px; background: #fff; border-bottom: 1px solid #dde1e8;
  box-shadow: 0 1px 4px rgba(20,30,60,.06); z-index: 5; flex-wrap: wrap; }
.thanh-tren h1 { font-size: 17px; margin: 0; white-space: nowrap; }
.tien-do { display: flex; align-items: center; gap: 10px; flex: 1; min-width: 220px; }
#dem { font-weight: 600; white-space: nowrap; }
.vach { flex: 1; height: 8px; background: #e3e6ec; border-radius: 4px; overflow: hidden; min-width: 80px; }
#vach-day { height: 100%; width: 0; background: #2e9a4d; transition: width .2s; }
.nut-nhom { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
#thong-bao { font-size: 13px; color: #5b6475; }
#tom-tat { flex: none; background: #fffdf4; border-bottom: 1px solid #eee5b8; padding: 4px 18px; font-size: 13.5px; color: #4a4a3a; }
#tom-tat summary { cursor: pointer; font-weight: 600; }
#tom-tat ul { margin: 4px 0 6px; padding-left: 20px; }
.khung-ngoai { flex: 1; display: flex; min-height: 0; }
#ds-trai { flex: none; width: 280px; overflow-y: auto; background: #fff; border-right: 1px solid #dde1e8; padding: 6px 0; }
.muc-ds { display: block; width: 100%; text-align: left; border: 0; border-radius: 0; border-left: 4px solid transparent; background: transparent;
  padding: 7px 12px 7px 10px; }
.muc-ds:hover { background: #f1f4f9; }
.muc-ds.dang-chon { background: #e8eefc; border-left-color: #2f5fd0; }
.muc-ds .hang1 { display: flex; align-items: center; gap: 8px; font-weight: 600; font-size: 13.5px; }
.muc-ds .tb-ds { display: block; font-size: 12.5px; color: #5b6475; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 1px; }
.cham { width: 11px; height: 11px; border-radius: 50%; background: #b9bfca; flex: none; }
.cham.xong { background: #2e9a4d; }
.cham.chac { background: #f08c1a; }
.cham.thieu { background: #d83a3a; }
#vung-chinh { flex: 1; overflow-y: auto; padding: 22px 28px 70px; }
#noi-dung-cau { max-width: 1100px; margin: 0 auto; }
#chon-cau { display: none; width: 100%; margin-bottom: 14px; font: inherit; padding: 8px; }
.hang-nav { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 14px; }
.hang-nav .so-cau { color: #5b6475; font-size: 13.5px; }
.the { background: #fff; border-radius: 10px; box-shadow: 0 1px 3px rgba(20,30,60,.10); padding: 20px 24px; margin-bottom: 20px; }
.tuyen-bo { font-size: 22px; font-weight: 700; line-height: 1.35; margin: 0 0 6px; }
.phu { font-size: 13px; color: #6a7384; }
.trich { margin: 10px 0 0; padding: 6px 12px; border-left: 4px solid #c3c9d4; background: #f7f8fa; color: #39404f; white-space: pre-wrap; border-radius: 0 6px 6px 0; }
.hai-cot { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.cot { border: 1px solid #e1e4ea; border-radius: 10px; padding: 14px 16px; min-width: 0; }
.cot h3 { margin: 0; font-size: 16px; }
.cot .chu-thich { font-size: 12.5px; color: #7a8294; margin-bottom: 8px; }
.hang { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: 6px 0; padding: 3px 4px; border-radius: 6px; }
.nhan-truong { font-size: 12px; color: #7a8294; margin-top: 10px; text-transform: uppercase; letter-spacing: .03em; }
.huy-hieu { display: inline-block; padding: 2px 12px; border-radius: 999px; font-weight: 700; font-size: 14px; }
.n-DUNG { background: #d9f2e0; color: #17692f; }
.n-SAI { background: #fadcdc; color: #a12222; }
.n-LECH { background: #fde5c8; color: #94500a; }
.n-CHUA_DU { background: #dcebfb; color: #1f5a96; }
.chip { display: inline-block; padding: 1px 9px; border-radius: 6px; background: #eceff4; border: 1px solid #dde1e8; font-size: 13px; }
.khac { background: #fff3b8; }
.chip.khac { border-color: #e6cf62; }
.van-ban { white-space: pre-wrap; overflow-wrap: anywhere; }
.ly-do { margin: 2px 0; white-space: pre-wrap; overflow-wrap: anywhere; }
.ghi-chu { font: 12.5px/1.45 ui-monospace, Consolas, monospace; color: #5b6475; white-space: pre-wrap; overflow-wrap: anywhere; }
.goi-y { border-left: 5px solid #7c4dd6; background: #f6f1ff; }
.goi-y .tieu-de-the { color: #4b2a9a; }
.ket-luan { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-weight: 600; margin: 6px 0; }
.can-cu { margin-top: 8px; font-size: 13.5px; color: #4a4f5e; }
.lien-ket { border: 0; background: none; padding: 0; color: #2f5fd0; text-decoration: underline; border-radius: 0; }
.lien-ket:hover { background: none; color: #1d3f93; }
.tieu-de-the { margin: 0 0 8px; font-size: 16px; }
details.khung { border: 1px solid #e1e4ea; border-radius: 8px; padding: 8px 12px; margin: 12px 0 0; background: #fcfcfd; }
details.khung > summary { cursor: pointer; font-weight: 600; font-size: 14px; }
.doan { border-top: 1px dashed #d8dce4; padding: 8px 0; font-size: 14px; }
.doan .dau-doan { margin-bottom: 3px; color: #5b6475; font-size: 13px; }
.doan .ma { font-weight: 700; color: #1f2430; }
.nho { font-size: 11.5px; background: #e1ebfb; border-radius: 4px; padding: 0 6px; margin-left: 6px; }
.canh-bao { color: #b3261e; font-weight: 600; font-size: 13.5px; margin: 6px 0; }
mark { background: #ffd54a; border-radius: 2px; }
.lua-chon { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 12px; }
.lc { position: relative; display: flex; flex-direction: column; justify-content: center; gap: 4px; min-height: 64px; padding: 10px 14px;
  border: 2px solid #d5d9e2; border-radius: 10px; cursor: pointer; background: #fff; }
.lc:hover { border-color: #9fb3e6; }
.lc input { position: absolute; opacity: 0; pointer-events: none; }
.lc.chon { border-color: #2f5fd0; background: #eaf0ff; }
.lc:focus-within { outline: 2px solid #9fb3e6; outline-offset: 2px; }
.lc-chu { font-weight: 600; }
.lc-nhan { align-self: flex-start; font-size: 11.5px; background: #7c4dd6; color: #fff; border-radius: 999px; padding: 0 9px; }
.nhan-khac { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 12px; }
.nhan-khac select { font: inherit; padding: 6px 8px; border-radius: 8px; border: 1px solid #c9ced8; }
textarea { width: 100%; min-height: 80px; font: inherit; padding: 8px 10px; border: 1px solid #c9ced8; border-radius: 8px; resize: vertical; }
.hang-xn { display: flex; align-items: center; gap: 14px; margin-top: 12px; flex-wrap: wrap; }
.trang-thai-xn { font-size: 13.5px; font-weight: 600; }
.trang-thai-xn.xong { color: #17692f; }
#bang-hd { position: fixed; top: 0; right: 0; bottom: 0; width: 45vw; min-width: 360px; max-width: 100vw; z-index: 20; background: #fff;
  border-left: 1px solid #b9bfca; padding: 10px 16px; overflow: auto; box-shadow: -6px 0 18px rgba(20,30,60,.22);
  transform: translateX(105%); visibility: hidden; transition: transform .2s, visibility .2s; }
#bang-hd.mo { transform: translateX(0); visibility: visible; }
#bang-hd .nen-tren { position: sticky; top: -10px; background: #fff; padding: 6px 0; display: flex; gap: 8px; align-items: center; flex-wrap: wrap; z-index: 1; }
#bang-hd .muc-luc a { display: block; font-size: 13px; color: #1d4a99; cursor: pointer; padding: 1px 0; }
#bang-hd .dong { white-space: pre-wrap; font-size: 14px; }
#tim-hd { font: inherit; padding: 5px 8px; border: 1px solid #c9ced8; border-radius: 8px; flex: 1; min-width: 120px; }
@media (max-width: 900px) {
  #ds-trai { display: none; }
  #chon-cau { display: block; }
  #vung-chinh { padding: 14px 14px 60px; }
  .hai-cot { grid-template-columns: 1fr; }
  #bang-hd { width: 92vw; min-width: 0; }
}
@media (max-width: 600px) { .lua-chon { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<header class="thanh-tren">
<h1>Bước 32: xem lại câu khác nhãn</h1>
<div class="tien-do"><span id="dem"></span><div class="vach"><div id="vach-day"></div></div></div>
<div class="nut-nhom">
<button id="nut-hd" type="button">Hướng dẫn gán nhãn</button>
<button id="nut-tai" type="button">Tải quyết định</button>
<button id="nut-nhap" type="button">Nhập lại</button>
<input id="tep-nhap" type="file" accept=".jsonl,.json,.txt" style="display:none">
<span id="thong-bao"></span>
</div>
</header>
<details id="tom-tat">
<summary>Cách xem lại</summary>
<ul>
<li>Xem từng câu, đối chiếu với hướng dẫn gán nhãn (nút &ldquo;Hướng dẫn gán nhãn&rdquo;), rồi tự chọn nhãn nào đúng.</li>
<li>Nhãn chuẩn chỉ sửa khi sai rõ ràng (kế hoạch Bước 32); mọi lần sửa ghi vào <code>ket_qua/sua_nhan.md</code>.</li>
<li>Bạn quyết từng câu. Gợi ý của Claude chỉ dựa trên hướng dẫn gán nhãn và tài liệu, không dùng đầu ra của P hay đối chứng; câu chỉ tính là đã quyết sau khi bạn bấm &ldquo;Xác nhận&rdquo;.</li>
</ul>
</details>
<div class="khung-ngoai">
<nav id="ds-trai"></nav>
<div id="vung-chinh">
<select id="chon-cau"></select>
<div id="noi-dung-cau"></div>
</div>
</div>
<aside id="bang-hd">
<div class="nen-tren">
<button id="nut-dong-hd" type="button">Đóng (Esc)</button>
<input id="tim-hd" type="search" placeholder="Tìm chữ trong hướng dẫn">
<span id="so-khop" class="phu"></span>
</div>
<details><summary>Mục lục</summary><div id="muc-luc" class="muc-luc"></div></details>
<div id="noi-dung-hd"></div>
</aside>
<script type="application/json" id="du-lieu">__DU_LIEU__</script>
<script>
"use strict";
(function () {
  var DU_LIEU = JSON.parse(document.getElementById("du-lieu").textContent);
  var KHOA = "xem_lai_buoc32_v2";
  var KHOA_UI = "xem_lai_buoc32_v2_ui";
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
  var TEN_LC = {};
  LUA_CHON.forEach(function (c) { TEN_LC[c[0]] = c[1]; });
  var LY_DO_TU_DONG = "Theo gợi ý của Claude";
  var THE = DU_LIEU.the;
  var trang_thai = {};
  var ui = {};
  var hien = 0;
  var phan_ds = [];   // [{nut, cham, tuy_chon}] theo thứ tự câu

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
  function cat(s, n) { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1) + "…" : s; }

  function luu() {
    try { localStorage.setItem(KHOA, JSON.stringify(trang_thai)); } catch (e) { bao("Không lưu được vào trình duyệt: " + e.message); }
  }
  function luu_ui() {
    try { localStorage.setItem(KHOA_UI, JSON.stringify(ui)); } catch (e) { /* bỏ qua */ }
  }
  function nap() {
    try {
      var s = localStorage.getItem(KHOA);
      if (s) trang_thai = JSON.parse(s) || {};
    } catch (e) { trang_thai = {}; }
    try {
      var u = localStorage.getItem(KHOA_UI);
      if (u) ui = JSON.parse(u) || {};
    } catch (e) { ui = {}; }
  }
  // Trạng thái mặc định của một câu: có gợi ý thì chọn sẵn theo gợi ý nhưng chưa xác nhận.
  function mac_dinh(the) {
    var g = the.goi_y;
    var t = { quyet_dinh: null, nhan: "", dong_d: "", loai: "", ly_do: "", luc: null, xac_nhan: false };
    if (g) {
      t.quyet_dinh = g.quyet_dinh;
      if (g.quyet_dinh === "nhan_khac") { t.nhan = g.nhan || ""; t.dong_d = g.dong_d || ""; t.loai = g.loai || ""; }
    }
    return t;
  }
  function cua(the) {
    if (!trang_thai[the.id]) trang_thai[the.id] = mac_dinh(the);
    return trang_thai[the.id];
  }
  // Nhãn, dòng D, loại mới theo lựa chọn hiện tại (null hết nếu chưa chọn hoặc chưa chắc).
  function moi_cua(the, t) {
    var q = t.quyet_dinh;
    if (q === "giu_goc") return { nhan: the.goc.nhan, dong_d: the.goc.dong_d || null, loai: the.goc.loai || null };
    if (q === "theo_gan_lai") return { nhan: the.gan_lai.nhan, dong_d: the.gan_lai.dong_d || null, loai: the.gan_lai.loai || null };
    if (q === "nhan_khac") return { nhan: t.nhan || null, dong_d: t.dong_d || null, loai: t.loai || null };
    return { nhan: null, dong_d: null, loai: null };
  }
  function theo_goi_y(the, t) {
    var g = the.goi_y;
    if (!g || !t.quyet_dinh || t.quyet_dinh !== g.quyet_dinh) return false;
    return t.quyet_dinh === "chua_chac" || moi_cua(the, t).nhan === g.nhan;
  }
  // null nếu lựa chọn không cần lý do, "" nếu hợp lệ, chuỗi cảnh báo nếu thiếu.
  function kiem(the, t) {
    var q = t.quyet_dinh;
    if (q !== "theo_gan_lai" && q !== "nhan_khac") return null;
    if (q === "nhan_khac" && !t.nhan) return "Chưa chọn nhãn mới.";
    if (!(t.ly_do && t.ly_do.trim()) && !theo_goi_y(the, t)) return "Thiếu lý do và mục hướng dẫn căn cứ.";
    return "";
  }
  function da_quyet(the, t) {
    if (!t.xac_nhan) return false;
    if (t.quyet_dinh === "giu_goc") return true;
    return (t.quyet_dinh === "theo_gan_lai" || t.quyet_dinh === "nhan_khac") && kiem(the, t) === "";
  }
  // "chua" | "xong" | "chac" | "thieu"
  function mau_cham(the, t) {
    if (t.xac_nhan) {
      if (t.quyet_dinh === "chua_chac") return "chac";
      return da_quyet(the, t) ? "xong" : "thieu";
    }
    return (t.luc && kiem(the, t)) ? "thieu" : "chua";
  }
  var KY_HIEU = { chua: "○", xong: "✓", chac: "?", thieu: "!" };

  function cap_nhat_ds() {
    var n = 0;
    THE.forEach(function (the, i) {
      var t = cua(the), m = mau_cham(the, t);
      if (da_quyet(the, t)) n++;
      var p = phan_ds[i];
      if (!p) return;
      p.cham.className = "cham" + (m === "chua" ? "" : " " + m);
      p.nut.className = "muc-ds" + (i === hien ? " dang-chon" : "");
      p.tuy_chon.textContent = KY_HIEU[m] + " " + the.id + " — " + cat(the.tuyen_bo, 60);
    });
    document.getElementById("dem").textContent = "Đã quyết " + n + "/" + THE.length;
    document.getElementById("vach-day").style.width = (THE.length ? 100 * n / THE.length : 0) + "%";
  }

  function huy_hieu(nhan) { return tao("span", "huy-hieu n-" + nhan, TEN_NHAN[nhan] || nhan); }
  function chip(chu, khac) { return tao("span", "chip" + (khac ? " khac" : ""), chu); }

  function khac_nhau(a, b) {
    function tap(x) { return x.bang_chung.slice().sort().join(","); }
    return {
      nhan: a.nhan !== b.nhan,
      dong_d: (a.dong_d || "") !== (b.dong_d || ""),
      loai: (a.loai || "") !== (b.loai || ""),
      bang_chung: tap(a) !== tap(b)
    };
  }
  function cot_nhan(tieu_de, chu_thich, nh, kh) {
    var c = tao("div", "cot");
    c.appendChild(tao("h3", null, tieu_de));
    c.appendChild(tao("div", "chu-thich", chu_thich));
    var h1 = tao("div", "hang" + (kh.nhan ? " khac" : ""));
    h1.appendChild(huy_hieu(nh.nhan));
    c.appendChild(h1);
    var h2 = tao("div", "hang");
    h2.appendChild(chip("Dòng D: " + (nh.dong_d || "không"), kh.dong_d));
    h2.appendChild(chip("Loại: " + (nh.loai || "không"), kh.loai));
    c.appendChild(h2);
    c.appendChild(tao("div", "nhan-truong", "Bằng chứng"));
    var h3 = tao("div", "hang" + (kh.bang_chung ? " khac" : ""));
    if (nh.bang_chung.length) nh.bang_chung.forEach(function (m) { h3.appendChild(chip(m, false)); });
    else h3.appendChild(tao("span", "phu", "(không dẫn đoạn nào)"));
    c.appendChild(h3);
    c.appendChild(tao("div", "nhan-truong", "Câu trích"));
    c.appendChild(tao("div", "trich", nh.trich || "(không)"));
    c.appendChild(tao("div", "nhan-truong", "Lý do"));
    c.appendChild(tao("p", "ly-do", nh.ly_do || "(không)"));
    if (nh.ghi_chu) {
      c.appendChild(tao("div", "nhan-truong", "Ghi chú"));
      c.appendChild(tao("div", "ghi-chu", nh.ghi_chu));
    }
    return c;
  }

  // Tách câu trích thành các mẩu (theo " | " và xuống dòng), gộp khoảng trắng; bỏ mẩu quá ngắn để khỏi tô bừa.
  function tach_trich(s) {
    var kq = [];
    String(s || "").split(/\s*\|\s*|\r?\n/).forEach(function (p) {
      p = p.replace(/\s+/g, " ").trim();
      if (p.length >= 3 && kq.indexOf(p) < 0) kq.push(p);
    });
    return kq;
  }
  // Đoạn văn với các mẩu trùng khớp được bọc <mark>; so sau khi gộp khoảng trắng, vị trí ánh xạ về chữ gốc.
  function noi_dung_to(chu, mau) {
    var e = tao("div", "van-ban");
    var norm = "", map = [], truoc_cach = false, i;
    for (i = 0; i < chu.length; i++) {
      if (/\s/.test(chu.charAt(i))) {
        if (norm.length && !truoc_cach) { norm += " "; map.push(i); }
        truoc_cach = true;
      } else { norm += chu.charAt(i); map.push(i); truoc_cach = false; }
    }
    var kh = [];
    mau.forEach(function (m) {
      var vt = 0, k;
      while ((k = norm.indexOf(m, vt)) >= 0) { kh.push([map[k], map[k + m.length - 1] + 1]); vt = k + m.length; }
    });
    kh.sort(function (a, b) { return a[0] - b[0]; });
    var gop = [];
    kh.forEach(function (x) {
      var l = gop[gop.length - 1];
      if (l && x[0] <= l[1]) l[1] = Math.max(l[1], x[1]); else gop.push([x[0], x[1]]);
    });
    var vt = 0;
    gop.forEach(function (x) {
      if (x[0] > vt) e.appendChild(document.createTextNode(chu.slice(vt, x[0])));
      e.appendChild(tao("mark", null, chu.slice(x[0], x[1])));
      vt = x[1];
    });
    if (vt < chu.length) e.appendChild(document.createTextNode(chu.slice(vt)));
    return e;
  }

  function dung_doan_trich(the) {
    var k = tao("details", "khung");
    k.open = true;
    k.appendChild(tao("summary", null, "Đoạn được trích"));
    var mau = tach_trich(the.goc.trich).concat(tach_trich(the.gan_lai.trich));
    if (!the.doan_trich.length && !the.thieu.length) k.appendChild(tao("div", "phu", "(hai lần đều không dẫn đoạn nào)"));
    the.doan_trich.forEach(function (d) {
      var e = tao("div", "doan");
      var dau = tao("div", "dau-doan");
      dau.appendChild(tao("span", "ma", d.id));
      dau.appendChild(document.createTextNode(d.muc ? " | " + d.muc : ""));
      if (d.goc_dan) dau.appendChild(tao("span", "nho", "gốc dẫn"));
      if (d.gan_lai_dan) dau.appendChild(tao("span", "nho", "gán lại dẫn"));
      e.appendChild(dau);
      e.appendChild(noi_dung_to(d.noi_dung, mau));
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
    o.style.cssText = "width:100%;margin:8px 0;padding:6px 8px;font:inherit;border:1px solid #c9ced8;border-radius:8px";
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
        var dau = tao("div", "dau-doan");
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

  function dung_goi_y(the) {
    var g = the.goi_y;
    var k = tao("section", "the goi-y");
    k.appendChild(tao("h3", "tieu-de-the", "Gợi ý của Claude (chỉ để tham khảo, bạn quyết)"));
    var kl = tao("div", "ket-luan");
    kl.appendChild(tao("span", null, TEN_LC[g.quyet_dinh] || g.quyet_dinh));
    kl.appendChild(huy_hieu(g.nhan));
    if (g.dong_d) kl.appendChild(chip("Dòng D: " + g.dong_d, false));
    if (g.loai) kl.appendChild(chip("Loại: " + g.loai, false));
    k.appendChild(kl);
    k.appendChild(tao("p", "ly-do", g.ly_do));
    if (g.muc) {
      var cc = tao("div", "can-cu");
      var lk = tao("button", "lien-ket", "Căn cứ");
      lk.type = "button";
      lk.title = "Mở hướng dẫn gán nhãn và tìm mục này";
      lk.addEventListener("click", function () { mo_hd(g.muc.split(/[;,]/)[0].trim()); });
      cc.appendChild(lk);
      cc.appendChild(document.createTextNode(": " + g.muc));
      k.appendChild(cc);
    }
    return k;
  }

  function dung_bieu_mau(the, t) {
    var g = the.goi_y;
    var f = tao("section", "the");
    f.appendChild(tao("h3", "tieu-de-the", "Quyết định của bạn"));
    var luoi = tao("div", "lua-chon");
    var the_lc = {};
    var hop_khac = tao("div", "nhan-khac");
    var canh_bao = tao("div", "canh-bao");
    var ly_do = tao("textarea");
    var nut = tao("button", "chinh", "Xác nhận");
    nut.type = "button";
    var trang = tao("span", "trang-thai-xn");
    ly_do.placeholder = g ? "Lý do, mục hướng dẫn căn cứ (có thể để trống nếu bạn xác nhận đúng gợi ý của Claude)"
                          : "Lý do, mục hướng dẫn căn cứ";
    ly_do.value = t.ly_do || "";

    function cap_nhat() {
      QUYET_DINH.forEach(function (q) {
        the_lc[q].className = "lc" + (t.quyet_dinh === q ? " chon" : "");
        the_lc[q].firstChild.checked = t.quyet_dinh === q;
      });
      hop_khac.style.display = t.quyet_dinh === "nhan_khac" ? "" : "none";
      s_nhan.value = t.nhan || ""; s_d.value = t.dong_d || ""; s_loai.value = t.loai || "";
      ly_do.value = t.ly_do || "";
      var loi = kiem(the, t);
      canh_bao.textContent = loi ? "Chưa xác nhận được: " + loi : "";
      if (t.xac_nhan) { trang.textContent = "Đã xác nhận"; trang.className = "trang-thai-xn xong"; }
      else { trang.textContent = "Chưa xác nhận"; trang.className = "trang-thai-xn"; }
      nut.textContent = t.xac_nhan ? "Xác nhận lại" : "Xác nhận";
    }
    function doi() {
      t.luc = new Date().toISOString();
      t.xac_nhan = false;
      if (t.ly_do === LY_DO_TU_DONG && !theo_goi_y(the, t)) t.ly_do = "";
      luu();
      cap_nhat();
      cap_nhat_ds();
    }

    LUA_CHON.forEach(function (lc) {
      var lb = tao("label", "lc");
      var r = tao("input");
      r.type = "radio";
      r.name = "qd";
      r.value = lc[0];
      r.addEventListener("change", function () { t.quyet_dinh = lc[0]; doi(); });
      lb.appendChild(r);
      lb.appendChild(tao("span", "lc-chu", lc[1]));
      if (g && g.quyet_dinh === lc[0]) lb.appendChild(tao("span", "lc-nhan", "Claude chọn sẵn"));
      luoi.appendChild(lb);
      the_lc[lc[0]] = lb;
    });
    f.appendChild(luoi);

    function chon(cac, khi_doi, trong) {
      var s = tao("select");
      var rong = tao("option", null, trong);
      rong.value = "";
      s.appendChild(rong);
      cac.forEach(function (c) {
        var o = tao("option", null, c[1]);
        o.value = c[0];
        s.appendChild(o);
      });
      s.addEventListener("change", function () { khi_doi(s.value); });
      return s;
    }
    var s_nhan = chon(Object.keys(TEN_NHAN).map(function (k) { return [k, TEN_NHAN[k]]; }),
      function (v) { t.nhan = v; doi(); }, "(chọn nhãn)");
    var s_d = chon(DONG_D.map(function (k) { return [k, k]; }), function (v) { t.dong_d = v; doi(); }, "(dòng D)");
    var s_loai = chon(LOAI.map(function (k) { return [k, k]; }), function (v) { t.loai = v; doi(); }, "(không có loại)");
    hop_khac.appendChild(s_nhan);
    hop_khac.appendChild(s_d);
    hop_khac.appendChild(s_loai);
    f.appendChild(hop_khac);

    f.appendChild(tao("div", "phu", "Lý do, mục hướng dẫn căn cứ (bắt buộc khi chọn “Lần gán lại đúng” hoặc “nhãn khác”, trừ khi xác nhận đúng gợi ý):"));
    ly_do.addEventListener("input", function () {
      t.ly_do = ly_do.value;
      t.luc = new Date().toISOString();
      t.xac_nhan = false;
      luu();
      var loi = kiem(the, t);
      canh_bao.textContent = loi ? "Chưa xác nhận được: " + loi : "";
      trang.textContent = "Chưa xác nhận"; trang.className = "trang-thai-xn";
      nut.textContent = "Xác nhận";
      cap_nhat_ds();
    });
    f.appendChild(ly_do);
    f.appendChild(canh_bao);

    nut.addEventListener("click", function () {
      if (!t.quyet_dinh) { canh_bao.textContent = "Hãy chọn một lựa chọn trước khi xác nhận."; return; }
      var loi = kiem(the, t);
      if (loi) { canh_bao.textContent = "Chưa xác nhận được: " + loi; return; }
      if (!(t.ly_do && t.ly_do.trim()) && theo_goi_y(the, t)) t.ly_do = LY_DO_TU_DONG;
      t.xac_nhan = true;
      t.luc = new Date().toISOString();
      luu();
      cap_nhat();
      cap_nhat_ds();
      sang_cau_chua_xac_nhan();
    });
    var hang = tao("div", "hang-xn");
    hang.appendChild(nut);
    hang.appendChild(trang);
    f.appendChild(hang);
    cap_nhat();
    return f;
  }

  function dung_cau(the) {
    var t = cua(the);
    var goc = tao("div");
    var dau = tao("section", "the");
    dau.appendChild(tao("h2", "tuyen-bo", the.tuyen_bo));
    dau.appendChild(tao("div", "phu", the.id + " · tập " + the.tap + " · mẫu " + the.ma_mau + " · thuộc tính: " + the.thuoc_tinh +
      (the.url_nguon ? " · nguồn: " + the.url_nguon : "")));
    if (the.cau_goc) dau.appendChild(tao("blockquote", "trich", the.cau_goc));
    goc.appendChild(dau);

    var so = tao("section", "the");
    var kh = khac_nhau(the.goc, the.gan_lai);
    var hai = tao("div", "hai-cot");
    hai.appendChild(cot_nhan("Nhãn gốc", the.tap === "phát triển" ? "bạn gán tay" : "Gemini soạn nháp, bạn duyệt", the.goc, kh));
    hai.appendChild(cot_nhan("Lần gán lại 15/12", "bạn gán lại mù", the.gan_lai, kh));
    so.appendChild(hai);
    so.appendChild(dung_doan_trich(the));
    so.appendChild(dung_tat_ca_doan(the));
    goc.appendChild(so);

    if (the.goi_y) goc.appendChild(dung_goi_y(the));
    goc.appendChild(dung_bieu_mau(the, t));
    return goc;
  }

  function nav(huong) {
    var hang = tao("div", "hang-nav");
    var truoc = tao("button", null, "← Câu trước");
    truoc.type = "button";
    truoc.disabled = hien <= 0;
    truoc.addEventListener("click", function () { chon_cau(hien - 1); });
    var sau = tao("button", null, "Câu sau →");
    sau.type = "button";
    sau.disabled = hien >= THE.length - 1;
    sau.addEventListener("click", function () { chon_cau(hien + 1); });
    hang.appendChild(truoc);
    hang.appendChild(tao("span", "so-cau", "Câu " + (hien + 1) + "/" + THE.length));
    hang.appendChild(sau);
    return hang;
  }

  function ve_cau() {
    var v = document.getElementById("noi-dung-cau");
    v.textContent = "";
    if (!THE.length) { v.appendChild(tao("p", "phu", "Không có câu nào khác nhãn.")); return; }
    v.appendChild(nav());
    v.appendChild(dung_cau(THE[hien]));
    document.getElementById("chon-cau").value = String(hien);
    cap_nhat_ds();
  }
  function chon_cau(i) {
    if (i < 0 || i >= THE.length) return;
    hien = i;
    ui.cau = i;
    luu_ui();
    ve_cau();
    document.getElementById("vung-chinh").scrollTop = 0;
    if (phan_ds[i] && phan_ds[i].nut.scrollIntoView) phan_ds[i].nut.scrollIntoView({ block: "nearest" });
  }
  function sang_cau_chua_xac_nhan() {
    for (var k = 1; k < THE.length; k++) {
      var i = (hien + k) % THE.length;
      if (!cua(THE[i]).xac_nhan) { chon_cau(i); return; }
    }
    bao("Đã xác nhận hết các câu. Nhớ bấm “Tải quyết định”.");
  }

  function dung_ds() {
    var nav_ds = document.getElementById("ds-trai");
    var sel = document.getElementById("chon-cau");
    THE.forEach(function (the, i) {
      var nut = tao("button", "muc-ds");
      nut.type = "button";
      var h1 = tao("span", "hang1");
      var cham = tao("span", "cham");
      h1.appendChild(cham);
      h1.appendChild(document.createTextNode(the.id));
      nut.appendChild(h1);
      nut.appendChild(tao("span", "tb-ds", the.tuyen_bo));
      nut.title = the.tuyen_bo;
      nut.addEventListener("click", function () { chon_cau(i); });
      nav_ds.appendChild(nut);
      var o = tao("option");
      o.value = String(i);
      sel.appendChild(o);
      phan_ds.push({ nut: nut, cham: cham, tuy_chon: o });
    });
    sel.addEventListener("change", function () { chon_cau(parseInt(sel.value, 10)); });
  }

  function ket_xuat() {
    var bay_gio = new Date().toISOString();
    return THE.map(function (the) {
      var t = cua(the);
      var xn = !!t.xac_nhan && QUYET_DINH.indexOf(t.quyet_dinh) >= 0;
      var q = xn ? t.quyet_dinh : null;
      var moi = xn ? moi_cua(the, t) : { nhan: null, dong_d: null, loai: null };
      var g = the.goi_y;
      return JSON.stringify({
        id: the.id, tap: the.tap, quyet_dinh: q,
        nhan_moi: moi.nhan, dong_d_moi: moi.dong_d, loai_moi: moi.loai,
        ly_do: t.ly_do || "", nhan_goc: the.goc.nhan, nhan_gan_lai: the.gan_lai.nhan,
        luc: t.luc || bay_gio,
        goi_y_claude: g ? g.quyet_dinh : null,
        nhan_goi_y: g ? g.nhan : null,
        theo_goi_y: xn && theo_goi_y(the, t),
        da_xac_nhan: xn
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
    THE.forEach(function (the) { co[the.id] = the; });
    var n = 0, bo = 0;
    chu.split(/\r?\n/).forEach(function (dong) {
      if (!dong.trim()) return;
      var b;
      try { b = JSON.parse(dong); } catch (e) { bo++; return; }
      if (!b || !co[b.id]) { bo++; return; }
      var the = co[b.id];
      var q = QUYET_DINH.indexOf(b.quyet_dinh) >= 0 ? b.quyet_dinh : null;
      var xn = q !== null && b.da_xac_nhan !== false;  // tệp cũ không có da_xac_nhan: coi là đã xác nhận
      var t = mac_dinh(the);
      t.luc = typeof b.luc === "string" ? b.luc : null;
      if (typeof b.ly_do === "string") t.ly_do = b.ly_do;
      if (xn) {
        t.quyet_dinh = q;
        t.xac_nhan = true;
        if (q === "nhan_khac") {
          t.nhan = TEN_NHAN[b.nhan_moi] ? b.nhan_moi : "";
          t.dong_d = DONG_D.indexOf(b.dong_d_moi) >= 0 ? b.dong_d_moi : "";
          t.loai = LOAI.indexOf(b.loai_moi) >= 0 ? b.loai_moi : "";
        } else { t.nhan = ""; t.dong_d = ""; t.loai = ""; }
      }
      trang_thai[the.id] = t;
      n++;
    });
    luu();
    ve_cau();
    bao("Đã nhập " + n + " dòng" + (bo ? ", bỏ " + bo + " dòng không dùng được." : "."));
  }

  // Ngăn hướng dẫn: chữ giữ xuống dòng, mục lục từ dòng bắt đầu bằng "#", ô tìm tô sáng.
  var dong_hd = DU_LIEU.huong_dan.split("\n");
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
      if (!dong) e.appendChild(document.createTextNode(" "));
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
  function mo_hd(tim) {
    document.getElementById("bang-hd").classList.add("mo");
    if (tim !== undefined) { document.getElementById("tim-hd").value = tim; ve_hd(); }
  }
  function hd_dang_mo() { return document.getElementById("bang-hd").classList.contains("mo"); }

  nap();
  dung_ds();
  var tom_tat = document.getElementById("tom-tat");
  tom_tat.open = ui.hd_mo !== false;
  tom_tat.addEventListener("toggle", function () { ui.hd_mo = tom_tat.open; luu_ui(); });
  if (typeof ui.cau === "number" && ui.cau >= 0 && ui.cau < THE.length) hien = ui.cau;
  ve_cau();
  ve_hd();
  dung_muc_luc();
  document.getElementById("tim-hd").addEventListener("input", ve_hd);
  document.getElementById("nut-hd").addEventListener("click", function () {
    var b = document.getElementById("bang-hd");
    if (hd_dang_mo()) b.classList.remove("mo"); else mo_hd();
  });
  document.getElementById("nut-dong-hd").addEventListener("click", function () {
    document.getElementById("bang-hd").classList.remove("mo");
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") { document.getElementById("bang-hd").classList.remove("mo"); return; }
    if (ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
    if (ev.ctrlKey || ev.altKey || ev.metaKey || ev.shiftKey || hd_dang_mo()) return;
    var el = ev.target, ten = el && el.tagName;
    if (ten === "TEXTAREA" || ten === "SELECT" || (ten === "INPUT" && el.type !== "radio" && el.type !== "checkbox") ||
        (el && el.isContentEditable)) return;
    ev.preventDefault();
    chon_cau(hien + (ev.key === "ArrowLeft" ? -1 : 1));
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
    ap.add_argument("--goi-y", type=Path, default=TEP_GOI_Y,
                    help="tệp gợi ý của Claude, JSON khóa theo mã (mặc định data/nhan/goi_y_xem_lai_buoc32.json; không có tệp thì không gợi ý)")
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
        if Path(args.goi_y).exists():
            goi_y = doc_goi_y(args.goi_y, {k[0] for k in khac})
        else:
            goi_y = {}
            print(f"không thấy tệp gợi ý {args.goi_y}; trang chạy không có gợi ý")
        du_lieu = dung_du_lieu(khac, doc_tuyen_bo(args.tuyen_bo), args.nguon, huong_dan, goi_y)
    except ValueError as e:
        sys.exit(str(e))
    html = tao_html(du_lieu)
    args.ra.parent.mkdir(parents=True, exist_ok=True)
    args.ra.write_text(html, encoding="utf-8", newline="\n")
    n_doan = sum(len(v) for v in du_lieu["doan_mau"].values())
    print(f"{len(du_lieu['the'])} tuyên bố ({len(goi_y)} có gợi ý), {n_doan} đoạn nhúng ({len(du_lieu['doan_mau'])} mẫu), "
          f"{args.ra.stat().st_size / 1024:.0f} KB")
    print(f"đã ghi {args.ra}")


if __name__ == "__main__":
    main()
