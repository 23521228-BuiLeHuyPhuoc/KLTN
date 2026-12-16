"""Bước 16 tiêu chí 3: đo lại tự động độ bao phủ trên 168 cụm của 3 sản phẩm ngoài 12 mẫu (ket_qua/bao_phu/cum_3_san_pham.json).
Chạy hieu_dieu_kien (phía tài liệu) trên từng cụm; in từng cụm (kết luận của Carbon, kết quả máy) và bảng đếm; offline, không gọi LLM.
Chạy: PYTHONUTF8=1 PYTHONPATH=src python scripts/do_bao_phu_3_san_pham.py > ket_qua/bao_phu/do_lai_sau.txt"""
import collections
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
from kiemchung.trich_xuat import lay_cau_hinh, hieu_dieu_kien

d = json.load(open("ket_qua/bao_phu/cum_3_san_pham.json", encoding="utf-8"))
ch = {n: lay_cau_hinh(n) for n in {x["nhom"] for x in d}}
dem = collections.Counter()
chi_tiet = "--khong-chi-tiet" not in sys.argv   # mặc định in từng cụm
for x in d:
    r = hieu_dieu_kien([{"i": 0, "loai": x["loai_du_kien"] or "khac", "cum": x["cum_dieu_kien"], "trich": x["trich"]}],
                       x["thuoc_tinh"], "tai_lieu", ch[x["nhom"]])
    dk = {**r["dieu_kien"], **r["dieu_kien_phu"]}
    if r["xung_dot"]:
        may = "xung_dot"
    elif dk:
        may = "dk:" + ",".join(f"{k}={v}" for k, v in dk.items())
    elif r["cum_kieu"]:
        may = "kieu"
    elif r["ngu_canh"] or r["bo_qua"]:
        may = "ngu_canh"
    elif r["dieu_kien_khac"]:
        may = "khac"
    else:
        may = "khong_gi"
    nhom_may = may.split(":")[0]
    dem[(x["ket_luan"], nhom_may)] += 1
    if chi_tiet:
        print(f"{x['san_pham'][:12]:12} | {x['thuoc_tinh']:14} | {x['ket_luan']:13} | {may:45} | {x['cum_dieu_kien']}")
print()
for k, v in sorted(dem.items()):
    print(k, v)
nhan = sum(v for (kl, m), v in dem.items() if m in ("dk", "kieu", "ngu_canh"))
print(f"Máy coi là nhận ra (dk/kieu/ngu_canh): {nhan}/{len(d)}")
