"""Bước 28, việc 28.3: dựng đầu vào cho bản nháp trích xuất tay 50 câu (data/nhan/mau_trich_xuat_tay.json).

Mỗi câu: chữ tuyên bố, mã mẫu, bằng chứng của nhãn (mã đoạn, câu trích, văn bản đoạn; nhãn lấy từ data/nhan/thu_luot2.jsonl và
data/nhan/chinh.jsonl), từ vựng điều kiện theo nhóm và thuộc tính, các kiểu giá trị. Không đọc kết quả trích xuất của P.

Dùng: python scripts/dung_dau_vao_trich_xuat_tay.py data/nhan/dau_vao_trich_xuat_tay.json
Bước 38 (30 câu tập kiểm tra): thêm --kiem-tra; mẫu đọc ở data/nhan/mau_trich_xuat_tay_kiem_tra.json, bằng chứng lấy theo nhãn ở
data/nhan/chinh_kiem_tra.jsonl. Đầu vào chỉ chứa mã đoạn, câu trích và văn bản đoạn, không chứa nhãn hay lý do nhãn.
    python scripts/dung_dau_vao_trich_xuat_tay.py data/nhan/dau_vao_trich_xuat_tay_kiem_tra.json --kiem-tra
"""
from pathlib import Path
import difflib, json, re, sys, unicodedata
GOC = str(Path(__file__).resolve().parents[1]) + '/'
sys.path.insert(0, GOC + 'src')
from kiemchung import trich_xuat as tx, truy_hoi
KIEM_TRA = '--kiem-tra' in sys.argv[2:]
mau = json.load(open(GOC + ('data/nhan/mau_trich_xuat_tay_kiem_tra.json' if KIEM_TRA else 'data/nhan/mau_trich_xuat_tay.json'),
                     encoding='utf-8'))['ma_tuyen_bo']
tb = {}
for f in ('data/tuyen_bo/thu.jsonl', 'data/tuyen_bo/chinh.jsonl'):
    for l in open(GOC + f, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); tb[r['id']] = r
nhan = {}
for f in (('data/nhan/chinh_kiem_tra.jsonl',) if KIEM_TRA else ('data/nhan/thu_luot2.jsonl', 'data/nhan/chinh.jsonl')):
    for l in open(GOC + f, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); nhan[r['id']] = r
doan_cache = {}
def danh_so(r):
    """(văn bản đoạn, dau): như truy_hoi.doc_doan (noi_dung rồi các chu_thich, nối bằng xuống dòng), nhưng chú thích có ký hiệu
    ("14. ...", "** ...") và dau = [[vị trí trong noi_dung, "14"], ...] là chỗ ký hiệu chú thích (số, "*", "†") đã bị bỏ khỏi noi_dung
    so với noi_dung_goc. Ghép được ký hiệu với chú thích khi số ký hiệu khác nhau bằng số chú thích; không thì chú thích giữ nguyên."""
    nd, goc, ct = r['noi_dung'], r.get('noi_dung_goc') or r['noi_dung'], r.get('chu_thich') or []
    dau = []
    for op, a1, b1, c1, d1 in difflib.SequenceMatcher(None, goc, nd, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        bo, them = goc[a1:b1], nd[c1:d1]
        if op == 'insert' or them.strip() or not re.fullmatch(r'[\d*†‡,\s]+', bo):
            return '\n'.join([nd, *ct]), []
        dau += [[c1, k] for k in re.findall(r'\d+|\*+|†|‡', bo)]
    so = sorted({k for _, k in dau if k.isdigit()}, key=int)
    ky = list(dict.fromkeys(k for _, k in dau if not k.isdigit()))
    nhan = so if so and len(so) == len(ct) else ky if not so and len(ky) == len(ct) else None
    if nhan:
        ct = [f'{s}. {c}' if s.isdigit() else f'{s} {c}' for s, c in zip(nhan, ct)]
    gop = {}   # nhiều ký hiệu cùng một chỗ ("33, 34, 35") hiện thành một dấu
    for vt, k in dau:
        gop.setdefault(vt, []).append(k)
    return '\n'.join([nd, *ct]), [[vt, ', '.join(ks)] for vt, ks in gop.items()]
def doan(mm):
    if mm not in doan_cache:
        doan_cache[mm] = {}
        for l in open(GOC + f'data/nguon/{mm}/doan.jsonl', encoding='utf-8'):
            if l.strip():
                r = json.loads(l); doan_cache[mm][r['id']] = danh_so(r)
        assert set(doan_cache[mm]) == {m for m, _ in truy_hoi.doc_doan(mm)}
    return doan_cache[mm]
nfc = lambda s: ' '.join(unicodedata.normalize('NFC', s or '').split())
# Câu người thực hiện chọn dòng trích khác câu trích đầu của nhãn (mã đoạn phải nằm trong bằng chứng của nhãn).
# tb-00047: bảng thông số #044 có dòng ghi nhầm "bật ANC … 30" ngay cạnh dòng 26 giờ, nên trích ở bảng so sánh #042 (14/12/2026).
# tb-00112 (tập kiểm tra): dòng "5ATM + IP68 / MIL-STD-810H" không ghi ISO 22810 hay 50 m như tuyên bố; người thực hiện chọn câu có
# nguyên văn "ISO 22810:2010" ở #595 (17/12/2026).
CHON_DOAN = {'tb-00047': ('tn-samsung-buds3pro#042', 'Đến 6,0/26 giờ (Tính năng ANC Bật)'),
             'tb-00112': ('dh-samsung-galaxywatch8#595', 'Chứng nhận cấp độ kháng nước 5ATM: Đã được thử nghiệm bằng cách thả chìm thiết bị '
                          'ở độ sâu 50 m trong nước thường trong 10 phút, để yên và không có bất kỳ chuyển động nào để đáp ứng các '
                          'yêu cầu của ISO 22810:2010.')}
ra, tu_vung = [], {}
for i in mau:
    t = tb[i]; n = nhan[i]; nhom = tx.nhom_cua_mau(t['ma_mau'])
    bc = None
    trich = n.get('trich') or ''
    if i in CHON_DOAN:
        ma, cau = CHON_DOAN[i]
        vb, so_ct = doan(t['ma_mau'])[ma]
        assert ma in (n.get('bang_chung') or []) and nfc(cau) in nfc(vb), i
        bc = {'ma_doan': ma, 'cau_trich_cua_nhan': cau, 'van_ban_doan': vb, 'dau': so_ct}
    for ma in ([] if bc else n.get('bang_chung') or []):
        vb, so_ct = doan(t['ma_mau']).get(ma) or (None, [])
        # câu trích của nhãn có thể nối nhiều câu bằng " | "; lấy đoạn đầu tiên chứa phần đầu
        dau = nfc(trich.split(' | ')[0])
        if vb and dau and dau[:40] in nfc(vb):
            bc = {'ma_doan': ma, 'cau_trich_cua_nhan': trich.split(' | ')[0], 'van_ban_doan': vb, 'dau': so_ct}
            break
    ra.append({'id': i, 'ma_mau': t['ma_mau'], 'nhom': nhom, 'tuyen_bo': t['tuyen_bo'], 'thuoc_tinh_tach_tay': t['thuoc_tinh'],
               'bang_chung': bc})
    k = f"{nhom}/{t['thuoc_tinh']}"
    if k not in tu_vung:
        ch = tx.lay_cau_hinh(nhom)
        tt = ch['thuoc_tinh'][t['thuoc_tinh']]
        cach = ch.get('cach_dien_dat') or {}
        dk = {}
        for ten, loai in (tt.get('dieu_kien_bat_buoc') or {}).items():
            gts = {gt: [*(m or {}).get('tu_tai_lieu', []), *(m or {}).get('hieu_biet_chung', [])] for gt, m in (cach.get(ten) or {}).items()}
            dk[ten] = {'loai': loai, 'gia_tri': gts, 'dang_so': (tt.get('dieu_kien_so') or {}).get(ten)}
        tu_vung[k] = {'don_vi': tt.get('don_vi'), 'dieu_kien': dk}
chung = tx.lay_cau_hinh('dien_thoai')['chung']
kieu = {k: [*(v or {}).get('tu_tai_lieu', []), *(v or {}).get('hieu_biet_chung', [])] if isinstance(v, dict) else v for k, v in chung['kieu_gia_tri'].items()}
json.dump({'tuyen_bo': ra, 'tu_vung': tu_vung, 'kieu_gia_tri': {'khang_dinh': chung['tu_khang_dinh'].get('tu'), **kieu, 'khong_neu': 'không ghi cụm kiểu nào'}},
          open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(ra), 'tuyên bố;', sum(1 for r in ra if r['bang_chung']), 'có bằng chứng;', 'không thấy:', [r['id'] for r in ra if not r['bang_chung']])
print('tu_vung:', list(tu_vung))
