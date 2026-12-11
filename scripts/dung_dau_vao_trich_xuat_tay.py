"""Bước 28, việc 28.3: dựng đầu vào cho bản nháp trích xuất tay 50 câu (data/nhan/mau_trich_xuat_tay.json).

Mỗi câu: chữ tuyên bố, mã mẫu, bằng chứng của nhãn (mã đoạn, câu trích, văn bản đoạn; nhãn lấy từ data/nhan/thu_luot2.jsonl và
data/nhan/chinh.jsonl), từ vựng điều kiện theo nhóm và thuộc tính, các kiểu giá trị. Không đọc kết quả trích xuất của P.

Dùng: python scripts/dung_dau_vao_trich_xuat_tay.py data/nhan/dau_vao_trich_xuat_tay.json
"""
from pathlib import Path
import json, sys, unicodedata
GOC = str(Path(__file__).resolve().parents[1]) + '/'
sys.path.insert(0, GOC + 'src')
from kiemchung import trich_xuat as tx, truy_hoi
mau = json.load(open(GOC + 'data/nhan/mau_trich_xuat_tay.json', encoding='utf-8'))['ma_tuyen_bo']
tb = {}
for f in ('data/tuyen_bo/thu.jsonl', 'data/tuyen_bo/chinh.jsonl'):
    for l in open(GOC + f, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); tb[r['id']] = r
nhan = {}
for f in ('data/nhan/thu_luot2.jsonl', 'data/nhan/chinh.jsonl'):
    for l in open(GOC + f, encoding='utf-8'):
        if l.strip():
            r = json.loads(l); nhan[r['id']] = r
doan_cache = {}
def doan(mm):
    if mm not in doan_cache:
        doan_cache[mm] = dict(truy_hoi.doc_doan(mm))
    return doan_cache[mm]
nfc = lambda s: ' '.join(unicodedata.normalize('NFC', s or '').split())
ra, tu_vung = [], {}
for i in mau:
    t = tb[i]; n = nhan[i]; nhom = tx.nhom_cua_mau(t['ma_mau'])
    bc = None
    trich = n.get('trich') or ''
    for ma in n.get('bang_chung') or []:
        vb = doan(t['ma_mau']).get(ma)
        # câu trích của nhãn có thể nối nhiều câu bằng " | "; lấy đoạn đầu tiên chứa phần đầu
        dau = nfc(trich.split(' | ')[0])
        if vb and dau and dau[:40] in nfc(vb):
            bc = {'ma_doan': ma, 'cau_trich_cua_nhan': trich.split(' | ')[0], 'van_ban_doan': vb}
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
