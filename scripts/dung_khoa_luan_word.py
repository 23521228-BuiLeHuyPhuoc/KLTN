"""Dựng bản Word của khóa luận từ các tệp markdown trong luan_van/ (Bước 42, việc 42.4).

Định dạng theo "Phụ lục 2: Hình thức trình bày khóa luận tốt nghiệp" của Khoa Mạng máy tính và Truyền thông:
A4; Times New Roman 13; giãn dòng 1,5; lề trên 3 cm, dưới 3,5 cm, trái 3,5 cm, phải 2 cm; tên chương đậm cỡ 14,
mục và tiểu mục đậm cỡ 13; không đánh số trang phần đầu (hội đồng, lời cảm ơn, mục lục, danh mục); đánh số trang
từ Tóm tắt khóa luận, ở giữa bên dưới.

Thứ tự: bìa chính, bìa phụ, thông tin hội đồng, lời cảm ơn, mục lục, danh mục hình, danh mục bảng, danh mục từ
viết tắt; rồi tóm tắt, Chương 1–6, tài liệu tham khảo, phụ lục. Phần "Ghi chú cho người duyệt" của mỗi chương bị bỏ.

Danh mục tài liệu theo quy định của Khoa: tách tài liệu tiếng Việt và tiếng Anh, mỗi phần xếp theo bảng chữ cái tên tác giả.
Số trong ngoặc vuông của các chương được đổi theo khi dựng; các tệp markdown giữ số cũ. Cờ --thu-tu-cu giữ nguyên số cũ.

Mục lục và hai danh mục là trường TOC; mở tệp bằng Word rồi cập nhật trường (F9) mới có số trang.
scripts/cap_nhat_word.ps1 làm việc này bằng Word và xuất PDF.

Cần python-docx 1.2.0 (pip install python-docx); không ghi vào requirements.txt vì chỉ dùng để dựng Word.
Chạy: .venv/Scripts/python.exe scripts/dung_khoa_luan_word.py [--ra luan_van/khoa_luan_ban_thao.docx] [--thu-tu-cu]
"""
import argparse
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

GOC = Path(__file__).resolve().parent.parent
LV = GOC / "luan_van"
FONT = "Times New Roman"
FONT_MA = "Consolas"
RONG_CHU = 15.5   # cm: 21 − 3,5 − 2

THONG_TIN = {
    "khoa": "KHOA MẠNG MÁY TÍNH VÀ TRUYỀN THÔNG",
    "sinh_vien": "BÙI LÊ HUY PHƯỚC",
    "mssv": "23521228",
    "ten_viet": "Phương pháp kiểm chứng tuyên bố về thông số kỹ thuật có điều kiện ràng buộc trong quảng cáo",
    "ten_anh": "A method for verifying conditionally constrained technical specification claims in advertising",
    "nganh": "CỬ NHÂN NGÀNH\nMẠNG MÁY TÍNH VÀ TRUYỀN THÔNG DỮ LIỆU",
    "gvhd": "THS. TRẦN HỒNG NGHI",
    "nam": "2026",
}

# Từ viết tắt dùng trong khóa luận, xếp theo bảng chữ cái
VIET_TAT = [
    ("AI", "Trí tuệ nhân tạo (artificial intelligence)"),
    ("API", "Giao diện lập trình ứng dụng (application programming interface)"),
    ("B0–B4", "Các phương pháp đối chứng (mục 4.5)"),
    ("BM25", "Hàm xếp hạng Okapi BM25 dùng trong truy hồi"),
    ("CH1–CH3", "Câu hỏi nghiên cứu 1–3"),
    ("D1–D6", "Các dòng quyết định của bộ quyết định A–D"),
    ("FAR", "Tỷ lệ chấp nhận nhầm (false acceptance rate)"),
    ("FTC", "Ủy ban Thương mại Liên bang Hoa Kỳ (Federal Trade Commission)"),
    ("H1–H3", "Giả thuyết 1–3"),
    ("HTML", "Ngôn ngữ đánh dấu siêu văn bản (HyperText Markup Language)"),
    ("HTTP", "Giao thức truyền siêu văn bản (HyperText Transfer Protocol)"),
    ("IP", "Mã chống bụi và nước (ingress protection)"),
    ("JSON", "Định dạng dữ liệu JavaScript Object Notation"),
    ("KTC", "Khoảng tin cậy"),
    ("LLM", "Mô hình ngôn ngữ lớn (large language model)"),
    ("MT1–MT4", "Mục tiêu cụ thể 1–4"),
    ("NEI", "Không đủ thông tin (not enough info)"),
    ("P", "Phương pháp kiểm chứng đề xuất"),
    ("P−ĐK", "P bỏ đối chiếu điều kiện"),
    ("P−NN", "P bỏ neo nguồn"),
    ("QT1–QT6", "Các quy tắc của hướng dẫn gán nhãn bản 3"),
    ("USD", "Đô la Mỹ"),
]

# Hình không ghi đường dẫn trong chú thích
ANH_RIENG = {"3.1": LV / "hinh" / "hinh_3_1.png"}
# Bề rộng hình (cm); hình không ghi ở đây rộng 13 cm
RONG_HINH = {"3.1": 11.5, "4.1": 12.5, "4.2": 12.5, "4.4": 9.5, "4.5": 9.5, "5.1": 14.5, "5.2": 11.5, "5.3": 11.5}

KIEU_HINH = "Chú thích hình"
KIEU_BANG = "Chú thích bảng"


# ---------- kiểu chữ ----------

def dat_font(rpr_chu, ten=FONT):
    """Đặt font cho mọi bảng mã (ascii, hAnsi, eastAsia, cs) của một phần tử w:rPr hoặc run."""
    rpr = rpr_chu.get_or_add_rPr() if hasattr(rpr_chu, "get_or_add_rPr") else rpr_chu
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(k), ten)
    for k in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(k)) is not None:
            del rf.attrib[qn(k)]


def kieu_doan(doc, ten, co=13, dam=False, nghieng=False, can=WD_ALIGN_PARAGRAPH.JUSTIFY, thut=0.0,
              truoc=0, sau=6, gian=1.5, giu_sau=False, font=FONT, dua=None):
    st = doc.styles[ten] if ten in [s.name for s in doc.styles] else doc.styles.add_style(ten, WD_STYLE_TYPE.PARAGRAPH)
    if dua is not None:
        st.base_style = dua
    st.font.name = font
    st.font.size = Pt(co)
    st.font.bold = dam
    st.font.italic = nghieng
    st.font.color.rgb = RGBColor(0, 0, 0)
    dat_font(st.element.get_or_add_rPr(), font)
    pf = st.paragraph_format
    pf.alignment = can
    pf.first_line_indent = Cm(thut) if thut else Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(truoc)
    pf.space_after = Pt(sau)
    pf.line_spacing = gian
    pf.keep_with_next = giu_sau
    pf.widow_control = True
    return st


def dung_kieu(doc):
    kieu_doan(doc, "Normal", thut=1.0)
    h1 = kieu_doan(doc, "Heading 1", co=14, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, truoc=0, sau=18, giu_sau=True)
    h1.paragraph_format.page_break_before = True
    kieu_doan(doc, "Heading 2", co=13, dam=True, can=WD_ALIGN_PARAGRAPH.LEFT, truoc=12, sau=6, giu_sau=True)
    kieu_doan(doc, "Heading 3", co=13, dam=True, can=WD_ALIGN_PARAGRAPH.LEFT, truoc=10, sau=6, giu_sau=True)
    for ten in ("Heading 1", "Heading 2", "Heading 3"):
        doc.styles[ten].font.italic = False
    kieu_doan(doc, "Tiêu đề phần", co=14, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, sau=18, giu_sau=True)
    kieu_doan(doc, KIEU_BANG, co=12, can=WD_ALIGN_PARAGRAPH.CENTER, truoc=6, sau=6, gian=1.15, giu_sau=True)
    kieu_doan(doc, KIEU_HINH, co=12, can=WD_ALIGN_PARAGRAPH.CENTER, truoc=4, sau=12, gian=1.15)
    kieu_doan(doc, "Chú thích khác", co=12, can=WD_ALIGN_PARAGRAPH.LEFT, truoc=6, sau=4, gian=1.15, giu_sau=True)
    kieu_doan(doc, "Hình", co=12, can=WD_ALIGN_PARAGRAPH.CENTER, truoc=6, sau=0, gian=1.0, giu_sau=True)
    kieu_doan(doc, "Ghi nguồn", co=11, nghieng=True, can=WD_ALIGN_PARAGRAPH.LEFT, truoc=2, sau=10, gian=1.15)
    kieu_doan(doc, "Chữ trong bảng", co=11, can=WD_ALIGN_PARAGRAPH.LEFT, sau=0, gian=1.0)
    kieu_doan(doc, "Cách bảng", co=6, can=WD_ALIGN_PARAGRAPH.LEFT, sau=0, gian=1.0)
    for muc, trai in ((1, 0.0), (2, 0.6), (3, 1.2)):
        st = kieu_doan(doc, f"TOC {muc}", can=WD_ALIGN_PARAGRAPH.LEFT, sau=3, gian=1.2, dam=False)
        st.paragraph_format.left_indent = Cm(trai)
        st.paragraph_format.right_indent = Cm(0.8)
        st.paragraph_format.tab_stops.add_tab_stop(Cm(RONG_CHU), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    kieu_doan(doc, "Tiêu đề tài liệu", dam=True, can=WD_ALIGN_PARAGRAPH.LEFT, truoc=6, sau=6, giu_sau=True)
    kieu_doan(doc, "Mã", co=10, can=WD_ALIGN_PARAGRAPH.LEFT, sau=0, gian=1.0, font=FONT_MA)
    kieu_doan(doc, "Danh sách", can=WD_ALIGN_PARAGRAPH.JUSTIFY, sau=4)
    kieu_doan(doc, "Tài liệu", co=13, can=WD_ALIGN_PARAGRAPH.LEFT, sau=6, gian=1.3)
    kieu_doan(doc, "Bìa", co=14, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, sau=0, gian=1.15)


# ---------- chữ trong đoạn ----------

MAU_INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|(?<![\w*])\*(?!\s)[^*]+?(?<!\s)\*(?![\w*]))")


MAU_TRICH = re.compile(r"\[(\d{1,2})(,\s*tr\.[^\]]*)?\]")
SO_MOI = {}   # số tài liệu trong markdown -> số trong bản Word; rỗng thì giữ nguyên


def doi_trich_dan(chu):
    """[16, tr. 30] -> [<số mới>, tr. 30]; không đổi chữ trong `mã`."""
    if not SO_MOI:
        return chu
    phan = re.split(r"(`[^`]+`)", chu)
    return "".join(p if p.startswith("`") else MAU_TRICH.sub(lambda m: f"[{SO_MOI[int(m.group(1))]}{m.group(2) or ''}]", p)
                   for p in phan)


def ngoac_cong(chu):
    """Đổi ngoặc kép thẳng thành “ ” cho thống nhất cả khóa luận; không đổi chữ trong `mã`."""
    ra, trong_ma, mo = [], False, False
    for k, c in enumerate(chu):
        if c == "`":
            trong_ma = not trong_ma
        elif c == '"' and not trong_ma:
            mo = not mo
            c = "“" if mo else "”"
        ra.append(c)
    return "".join(ra)


def ngat_ma(chu):
    """Chèn dấu cách rộng 0 sau / _ . để đường dẫn dài xuống dòng được, không kéo giãn dòng chữ."""
    return re.sub(r"(?<=[/_.])(?=\w)", "\u200b", chu) if len(chu) > 14 else chu


def them_chu(doan, chu, dam=False, nghieng=False, co=None, goc=True):
    """Thêm chữ có **đậm**, *nghiêng*, `mã` vào đoạn."""
    if goc:
        chu = ngoac_cong(doi_trich_dan(chu))
    for phan in MAU_INLINE.split(chu):
        if not phan:
            continue
        if phan.startswith("**") and phan.endswith("**") and len(phan) > 4:
            them_chu(doan, phan[2:-2], dam=True, nghieng=nghieng, co=co, goc=False)
            continue
        if phan.startswith("`") and phan.endswith("`") and len(phan) > 2:
            r = doan.add_run(ngat_ma(phan[1:-1]))
            r.font.name = FONT_MA
            dat_font(r._r, FONT_MA)
            r.font.size = Pt((co or 13) - 2)
            r.bold, r.italic = dam, nghieng
            continue
        if phan.startswith("*") and phan.endswith("*") and len(phan) > 2:
            them_chu(doan, phan[1:-1], dam=dam, nghieng=True, co=co, goc=False)
            continue
        r = doan.add_run(phan)
        r.bold, r.italic = dam or None, nghieng or None
        if co:
            r.font.size = Pt(co)


def truong(doan, lenh, chu_tam=""):
    """Chèn trường Word (TOC, PAGE) vào đoạn."""
    def run_voi(con):
        r = OxmlElement("w:r")
        r.append(con)
        doan._p.append(r)
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin"); b.set(qn("w:dirty"), "true")
    run_voi(b)
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {lenh} "
    run_voi(it)
    s = OxmlElement("w:fldChar"); s.set(qn("w:fldCharType"), "separate")
    run_voi(s)
    if chu_tam:
        t = OxmlElement("w:t"); t.text = chu_tam
        run_voi(t)
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    run_voi(e)


# ---------- bảng ----------

def o_bang(dong):
    dong = dong.strip()
    if dong.startswith("|"):
        dong = dong[1:]
    if dong.endswith("|"):
        dong = dong[:-1]
    return [c.strip() for c in dong.split("|")]


def to_nen(o, mau="E7E6E6"):
    tcpr = o._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), mau)
    tcpr.append(shd)


def rong_cot(hang, so_cot, co):
    """Bề rộng cột (cm): mỗi cột đủ cho từ dài nhất không ngắt được, phần còn lại chia theo lượng chữ."""
    tron = lambda c: re.sub(r"\*\*|\*", "", c)

    def rong_chu(t, dam, ma):
        # bề rộng gần đúng theo phông Times New Roman (đơn vị: cỡ chữ); `mã` dùng phông đều, nhỏ hơn 2 cỡ
        if ma:
            return len(t) * 0.55 * (co - 2) / co
        n = sum(0.28 if c in ",.;:/ijlt|" else 0.35 if c in "()[]-r" else 0.84 if c in "%m" else 0.58 if c in "−+=<>"
                else 0.74 if c.isupper() else 0.5 for c in t)
        return n * (1.08 if dam else 1.0)

    def dai_tu(c, dam):
        # từ dài nhất không ngắt được; trong `mã` ngắt được sau / _ . , ngoài `mã` ngắt được sau dấu –
        n = 0.0
        for k, p in enumerate(tron(c).split("`")):
            for t in re.split(r"\s|(?<=[/_.])" if k % 2 else r"\s|(?<=–)", p):
                n = max(n, rong_chu(t, dam, k % 2 == 1))
        return n
    cm = co * 2.54 / 72
    le = 0.45   # hai lề trong ô, cộng chút dư
    toi_thieu = [min(max(dai_tu(h[j], i == 0) for i, h in enumerate(hang)) * cm + le, 5.5) for j in range(so_cot)]
    muon = [max(len(tron(h[j])) for h in hang) * 0.5 * cm + le for j in range(so_cot)]
    if sum(muon) <= RONG_CHU:
        return [m * RONG_CHU / sum(muon) for m in muon]
    if sum(toi_thieu) >= RONG_CHU:
        return [t * RONG_CHU / sum(toi_thieu) for t in toi_thieu]
    du = RONG_CHU - sum(toi_thieu)
    them = [max(min(m, 14.0) - t, 0) for m, t in zip(muon, toi_thieu)]
    return [t + du * x / sum(them) for t, x in zip(toi_thieu, them)]


def ve_bang(doc, dong_bang):
    hang = [o_bang(d) for d in dong_bang]
    hang = [h for i, h in enumerate(hang) if not (i == 1 and all(re.fullmatch(r":?-{2,}:?", c) for c in h))]
    so_cot = max(len(h) for h in hang)
    hang = [h + [""] * (so_cot - len(h)) for h in hang]
    co = 11 if so_cot <= 5 else (10 if so_cot <= 8 else 9)
    rong = rong_cot(hang, so_cot, co)
    bang = doc.add_table(rows=len(hang), cols=so_cot)
    bang.style = doc.styles["Table Grid"]
    bang.alignment = WD_TABLE_ALIGNMENT.CENTER
    bang.autofit = False
    for j, gc in enumerate(bang._tbl.tblGrid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(rong[j] / 2.54 * 1440)))
    for i, h in enumerate(hang):
        for j, chu in enumerate(h):
            o = bang.cell(i, j)
            o.width = Cm(rong[j])
            p = o.paragraphs[0]
            p.style = doc.styles["Chữ trong bảng"]
            them_chu(p, chu, dam=(i == 0), co=co)
            if i == 0:
                to_nen(o)
    trpr = bang.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trpr.append(th)
    n = len(bang.rows)
    for i, r in enumerate(bang.rows):
        if i < n - 1 and (n <= 8 or i < 2 or i == n - 2):
            for o in r.cells:
                o.paragraphs[0].paragraph_format.keep_with_next = True
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); r._tr.get_or_add_trPr().append(cs)
    return bang


# ---------- hình ----------

MAU_HINH = re.compile(r"^\*\*Hình (\d+\.\d+)\.\*\*\s*(.*)$")


def ve_hinh(doc, so, chu):
    duong = re.findall(r"`([^`]+\.(?:png|jpg|jpeg))`", chu)
    chu_thich = re.sub(r"\s*\((?:`[^`]+`(?:,\s*)?)+\)\s*$", "", chu).strip()
    tep = []
    if duong:
        goc = (GOC / duong[0]).parent
        tep = [GOC / duong[0]] + [goc / d if "/" not in d else GOC / d for d in duong[1:]]
    elif so in ANH_RIENG:
        tep = [ANH_RIENG[so]]
    for t in tep:
        if not t.is_file():
            raise FileNotFoundError(f"Hình {so}: thiếu {t}")
    p = doc.add_paragraph(style="Hình")
    if len(tep) == 1:
        rong = RONG_HINH.get(so, 13.0)
        p.add_run().add_picture(str(tep[0]), width=Cm(rong))
    else:
        for k, t in enumerate(tep):
            if k:
                p.add_run("  ")
            p.add_run().add_picture(str(t), width=Cm(RONG_CHU / len(tep) - 0.3))
    c = doc.add_paragraph(style=KIEU_HINH)
    them_chu(c, f"**Hình {so}.** " + chu_thich, co=12)


# ---------- chuyển một tệp markdown ----------

def chen_nguon(chu):
    """{{NGUỒN: ...}} trong phu_luc.md -> khối mã chép từ nguồn."""
    return re.sub(r"^\{\{NGUỒN: (.+?)\}\}$", lambda m: "```\n" + khoi_nguon(m.group(1)) + "\n```", chu, flags=re.M)


def cat_ghi_chu(chu):
    return re.split(r"\n## Ghi chú cho người duyệt", chu)[0]


def chuyen(doc, chu, la_tom_tat=False):
    dong = chu.splitlines()
    i = 0
    while i < len(dong):
        d = dong[i]
        s = d.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            khoi = []
            i += 1
            while i < len(dong) and not dong[i].strip().startswith("```"):
                khoi.append(dong[i])
                i += 1
            i += 1
            for k in khoi:
                p = doc.add_paragraph(style="Mã")
                r = p.add_run(k if k else " ")
                r.font.name = FONT_MA
                dat_font(r._r, FONT_MA)
            doc.add_paragraph(style="Ghi nguồn").paragraph_format.space_after = Pt(6)
            continue
        if s.startswith("|"):
            khoi = []
            while i < len(dong) and dong[i].strip().startswith("|"):
                khoi.append(dong[i])
                i += 1
            ve_bang(doc, khoi)
            sau = next((x.strip() for x in dong[i:] if x.strip()), "")
            if not sau.startswith(("*Nguồn", "*Ghi chú")):
                doc.add_paragraph(style="Cách bảng")
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            muc = len(m.group(1))
            ten = m.group(2).strip()
            if muc == 1:
                ten = ten.upper()
            p = doc.add_paragraph(style=f"Heading {muc}")
            if muc == 1 and la_tom_tat:
                p.paragraph_format.page_break_before = False
            them_chu(p, ten)
            i += 1
            continue
        m = MAU_HINH.match(s)
        if m:
            ve_hinh(doc, m.group(1), m.group(2))
            i += 1
            continue
        if re.match(r"^\*\*Bảng [\dA-D]+\.\d+\.\*\*", s):
            p = doc.add_paragraph(style=KIEU_BANG)
            them_chu(p, s, co=12)
            i += 1
            continue
        if re.match(r"^\*\*Thuật toán \d+\.\d+\.\*\*", s):
            p = doc.add_paragraph(style="Chú thích khác")
            them_chu(p, s, co=12)
            i += 1
            continue
        if re.match(r"^\*[^*].*\*$", s) and (s.startswith("*Nguồn") or s.startswith("*Ghi chú")):
            p = doc.add_paragraph(style="Ghi nguồn")
            them_chu(p, s[1:-1], nghieng=True, co=11)
            i += 1
            continue
        m = re.match(r"^(\s*)([-+*]|\d+\.)\s+(.*)$", d)
        if m:
            cap = 1 if len(m.group(1)) >= 2 else 0
            dau = m.group(2)
            ky = "-" if dau in "-*" and cap == 0 else ("+" if dau in "-+*" else dau)
            p = doc.add_paragraph(style="Danh sách")
            pf = p.paragraph_format
            trai = 1.0 + 0.75 * cap
            pf.left_indent = Cm(trai)
            pf.first_line_indent = Cm(-0.6)
            pf.tab_stops.add_tab_stop(Cm(trai))
            p.add_run(ky + "\t")
            them_chu(p, m.group(3))
            i += 1
            continue
        p = doc.add_paragraph(style="Normal")
        them_chu(p, s)
        i += 1


# ---------- phần đầu ----------

def doan_bia(doc, chu, co, truoc=0, sau=0):
    p = doc.add_paragraph(style="Bìa")
    r = p.add_run(chu)
    r.font.size = Pt(co)
    r.bold = True
    p.paragraph_format.space_before = Pt(truoc)
    p.paragraph_format.space_after = Pt(sau)
    return p


def ngat_trang(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def bia(doc, phu=False):
    tt = THONG_TIN
    doan_bia(doc, "ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH", 14)
    doan_bia(doc, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN", 16)
    doan_bia(doc, tt["khoa"], 16)
    ten = tt["sinh_vien"] + (f" – {tt['mssv']}" if phu else "")
    doan_bia(doc, ten, 14, truoc=72 if not phu else 54)
    doan_bia(doc, "KHÓA LUẬN TỐT NGHIỆP", 16, truoc=54 if not phu else 40)
    doan_bia(doc, tt["ten_viet"].upper(), 20, truoc=18)
    doan_bia(doc, tt["ten_anh"].upper(), 16, truoc=18)
    doan_bia(doc, tt["nganh"], 14, truoc=54 if not phu else 36)
    if phu:
        doan_bia(doc, "GIẢNG VIÊN HƯỚNG DẪN", 14, truoc=48)
        doan_bia(doc, tt["gvhd"], 14, truoc=6)
    doan_bia(doc, f"TP. HỒ CHÍ MINH, {tt['nam']}", 13, truoc=120 if not phu else 72)
    ngat_trang(doc)


def tieu_de_phan(doc, chu):
    p = doc.add_paragraph(style="Tiêu đề phần")
    p.add_run(chu)
    return p


def phan_dau(doc):
    bia(doc)
    bia(doc, phu=True)

    tieu_de_phan(doc, "THÔNG TIN HỘI ĐỒNG CHẤM KHÓA LUẬN TỐT NGHIỆP")
    p = doc.add_paragraph(style="Normal")
    p.add_run("Hội đồng chấm khóa luận tốt nghiệp, thành lập theo Quyết định số ………………… ngày ………………… "
              "của Hiệu trưởng Trường Đại học Công nghệ Thông tin.")
    for k, vai in enumerate(("Chủ tịch", "Thư ký", "Ủy viên"), 1):
        q = doc.add_paragraph(style="Normal")
        q.add_run(f"{k}. ………………………………………… – {vai}")
    ngat_trang(doc)

    tieu_de_phan(doc, "LỜI CẢM ƠN")
    p = doc.add_paragraph(style="Normal")
    r = p.add_run("[Sinh viên tự viết lời cảm ơn.]")
    r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    ngat_trang(doc)

    tieu_de_phan(doc, "MỤC LỤC")
    truong(doc.add_paragraph(style="Normal"), r'TOC \o "1-3" \h \z \u', "Mở bằng Word rồi bấm F9 để cập nhật mục lục.")
    ngat_trang(doc)
    tieu_de_phan(doc, "DANH MỤC HÌNH")
    truong(doc.add_paragraph(style="Normal"), rf'TOC \h \z \t "{KIEU_HINH},1"', "Bấm F9 để cập nhật.")
    ngat_trang(doc)
    tieu_de_phan(doc, "DANH MỤC BẢNG")
    truong(doc.add_paragraph(style="Normal"), rf'TOC \h \z \t "{KIEU_BANG},1"', "Bấm F9 để cập nhật.")
    ngat_trang(doc)

    tieu_de_phan(doc, "DANH MỤC TỪ VIẾT TẮT")
    ve_bang(doc, ["| Từ viết tắt | Nghĩa |", "|---|---|"] + [f"| {a} | {b} |" for a, b in VIET_TAT])


TL_TIENG_VIET = {22, 23, 24}   # số trong tai_lieu_tham_khao.md của các tài liệu viết bằng tiếng Việt


def doc_tai_lieu():
    muc = re.findall(r"^\[(\d+)\]\s+(.*?)\s*$", (LV / "tai_lieu_tham_khao.md").read_text(encoding="utf-8"), re.M)
    return {int(a): b for a, b in muc}


def khoa_xep(chu):
    """Họ của tác giả đầu (bỏ chữ cái viết tắt tên), rồi tới cả mục."""
    ho = re.sub(r"^(?:[A-ZĐ]\.(?:-[A-ZĐ]\.)*\s*)+", "", chu)
    return re.split(r",| and ", ho)[0].casefold(), chu.casefold()


def xep_tai_lieu(muc):
    """[(tiêu đề nhóm, [số cũ theo thứ tự mới])] theo quy định của Khoa."""
    return [("Tiếng Việt", sorted((n for n in muc if n in TL_TIENG_VIET), key=lambda n: khoa_xep(muc[n]))),
            ("Tiếng Anh", sorted((n for n in muc if n not in TL_TIENG_VIET), key=lambda n: khoa_xep(muc[n])))]


def tai_lieu(doc, muc, nhom):
    p = doc.add_paragraph(style="Heading 1")
    p.add_run("TÀI LIỆU THAM KHẢO")
    for ten, ds in nhom:
        if ten:
            doc.add_paragraph(style="Tiêu đề tài liệu").add_run(ten)
        for n in ds:
            q = doc.add_paragraph(style="Tài liệu")
            q.paragraph_format.left_indent = Cm(1.0)
            q.paragraph_format.first_line_indent = Cm(-1.0)
            q.paragraph_format.tab_stops.add_tab_stop(Cm(1.0))
            q.add_run(f"[{SO_MOI.get(n, n)}]\t")
            them_chu(q, muc[n], goc=False)


def khoi_nguon(ten):
    """Khối chép thẳng từ nguồn cho phụ lục, để phụ lục không lệch với mã đã khóa."""
    if ten == "CAU_LENH_TRICH_XUAT":
        ma = (GOC / "src" / "kiemchung" / "trich_xuat.py").read_text(encoding="utf-8")
        return re.search(r'^CAU_LENH_TRICH_XUAT = """(.*?)"""', ma, re.S | re.M).group(1)
    tep, dau, cuoi = re.fullmatch(r"(\S+):(\d+)-(\d+)", ten).groups()
    dong = (GOC / tep).read_text(encoding="utf-8").splitlines()[int(dau) - 1:int(cuoi)]
    if tep.endswith(".yaml"):
        dong = [d for d in (re.sub(r"\s*#(?!\d).*$", "", x) for x in dong) if d.strip()]
    return "\n".join(dong)


def chan_trang_so(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    truong(p, "PAGE", "1")
    sp = section._sectPr
    pg = sp.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType")
        sp.append(pg)
    pg.set(qn("w:start"), "1")
    pg.set(qn("w:fmt"), "decimal")


def dat_trang(section):
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(3), Cm(3.5)
    section.left_margin, section.right_margin = Cm(3.5), Cm(2)
    section.header_distance, section.footer_distance = Cm(1.25), Cm(1.5)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ra", default=str(LV / "khoa_luan_ban_thao.docx"))
    ap.add_argument("--thu-tu-cu", action="store_true", help="giữ số tài liệu như trong markdown, không tách tiếng Việt và tiếng Anh")
    a = ap.parse_args()

    muc = doc_tai_lieu()
    nhom = [("", sorted(muc))] if a.thu_tu_cu else xep_tai_lieu(muc)
    if not a.thu_tu_cu:
        SO_MOI.update({cu: moi for moi, cu in enumerate((n for _, ds in nhom for n in ds), 1)})

    doc = Document()
    dung_kieu(doc)
    dat_trang(doc.sections[0])
    doc.core_properties.title = THONG_TIN["ten_viet"]
    doc.core_properties.author = "Bùi Lê Huy Phước"
    doc.core_properties.language = "vi-VN"

    phan_dau(doc)

    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    dat_trang(sec)
    chan_trang_so(sec)
    chuyen(doc, (LV / "tom_tat.md").read_text(encoding="utf-8"), la_tom_tat=True)
    for n in range(1, 7):
        chuyen(doc, cat_ghi_chu((LV / f"chuong_{n}.md").read_text(encoding="utf-8")))
    tai_lieu(doc, muc, nhom)
    chuyen(doc, chen_nguon(cat_ghi_chu((LV / "phu_luc.md").read_text(encoding="utf-8"))))

    doc.save(a.ra)
    print("Đã ghi", a.ra)


if __name__ == "__main__":
    main()
