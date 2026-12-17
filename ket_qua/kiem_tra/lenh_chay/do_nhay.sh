# Bước 37, phân tích độ nhạy theo cách hiểu của người đọc (không gọi LLM). Chạy từ gốc repo: bash ket_qua/kiem_tra/lenh_chay/do_nhay.sh
# 1. Chạy lại bộ quyết định của P, P-DK, P-NN với hai mặc định thay thế (scripts/do_nhay_mac_dinh.py).
# 2. Dựng nhãn thay thế theo ket_qua/kiem_tra/do_nhay_mac_dinh/nhan_thay_the.json (người thực hiện chọn 17/12/2026).
# 3. Chạy danh_gia_he.py cho từng biến thể, rồi gộp chỉ số chính vào ket_qua/kiem_tra/bang/do_nhay_nguoi_doc.csv.
cd /e/baitap/KLTN/KLTN || exit 1
export PYTHONUTF8=1 PYTHONPATH=src
PY=.venv/Scripts/python.exe; KT=ket_qua/kiem_tra; M=gpt-oss_120b_k5_am_tiet; DN=$KT/do_nhay_mac_dinh
TB="data/tuyen_bo/chinh.jsonl data/tuyen_bo/thu.jsonl"

$PY scripts/do_nhay_mac_dinh.py --ra $DN || exit 1

$PY - <<'PYEOF' || exit 1
import json
from pathlib import Path
DN = Path("ket_qua/kiem_tra/do_nhay_mac_dinh")
cau = json.load(open(DN / "nhan_thay_the.json", encoding="utf-8"))
for ten_bt, bt in cau["bien_the"].items():
    for nguon, dich in (("data/nhan/chinh_kiem_tra.jsonl", "chinh"), ("data/nhan/cap_toi_thieu_nhan.jsonl", "cap_toi_thieu")):
        dong, doi = [], 0
        for l in open(nguon, encoding="utf-8"):
            if not l.strip():
                continue
            r = json.loads(l)
            moi = bt["doi"].get(r["id"])
            if moi and moi != r["nhan"]:
                r.update(nhan=moi, dong_d={"DUNG": "D3", "CHUA_DU": "D1a"}.get(moi, r["dong_d"]),
                         loai=None if moi in ("DUNG", "CHUA_DU") else r.get("loai"),
                         ghi_chu=(r.get("ghi_chu") or "") + f"; do_nhay_buoc37={ten_bt}")
                doi += 1
            dong.append(json.dumps(r, ensure_ascii=False) + "\n")
        p = DN / ten_bt / f"nhan_{dich}.jsonl"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("".join(dong), encoding="utf-8", newline="\n")
        print(ten_bt, dich, "nhãn đổi:", doi)
    so = sum(1 for i in bt["doi"])
    print(ten_bt, "số id trong tệp quyết định:", so)
PYEOF

for BT in nguoi_doc nguoi_doc_dong_ho_lech nguoi_doc_dong_ho_chua_du ky_thuat_so nguon_thap; do
  if [ $BT = ky_thuat_so ] || [ $BT = nguon_thap ]; then HP=$DN/$BT; HDK=$DN/$BT; HNN=$DN/$BT; else HP=$KT/p; HDK=$KT/p_dk; HNN=$KT/p_nn; fi
  echo "== $BT"
  $PY scripts/danh_gia_he.py --tap kiem_tra --ra $DN/$BT/bang_chinh \
    --nhan $DN/$BT/nhan_chinh.jsonl --tuyen-bo data/tuyen_bo/chinh.jsonl \
    --he P=$HP/P_chinh_$M.jsonl --he B0=$KT/b0/b0_chinh_gpt-oss_120b.jsonl \
    --he B1=$KT/b1/b1_chinh_${M}_gpt-oss_120b.jsonl --he B2=$KT/b2/b2_chinh_gpt-oss_120b.jsonl \
    --he B3=$KT/b3/b3_tc-infoxlm-viwikifc_ghep_kiem_tra_chinh.jsonl \
    --he P-DK=$HDK/P-DK_chinh_$M.jsonl --he P-NN=$HNN/P-NN_chinh_${M}_p_nn.jsonl > /dev/null || exit 1
  $PY scripts/danh_gia_he.py --tap kiem_tra --cap-toi-thieu --ra $DN/$BT/bang_cap_toi_thieu \
    --nhan $DN/$BT/nhan_cap_toi_thieu.jsonl --tuyen-bo $TB data/cap_toi_thieu.jsonl \
    --he P=$HP/P_cap_toi_thieu_$M.jsonl --he B0=$KT/b0/b0_cap_toi_thieu_gpt-oss_120b.jsonl \
    --he B1=$KT/b1/b1_cap_toi_thieu_${M}_gpt-oss_120b.jsonl --he B2=$KT/b2/b2_cap_toi_thieu_gpt-oss_120b.jsonl \
    --he B3=$KT/b3/b3_tc-infoxlm-viwikifc_ghep_kiem_tra_cap_toi_thieu.jsonl \
    --he P-DK=$HDK/P-DK_cap_toi_thieu_$M.jsonl --he P-NN=$HNN/P-NN_cap_toi_thieu_${M}_p_nn.jsonl > /dev/null || exit 1
done

$PY - <<'PYEOF' || exit 1
import csv
from pathlib import Path
KT = Path("ket_qua/kiem_tra"); DN = KT / "do_nhay_mac_dinh"
COT = ["far_tu", "far_mau", "far_diem", "recall_dung_tu", "recall_dung_mau", "macro_f1_diem", "macro_f1_duoi", "macro_f1_tren", "f1_LECH"]
ra = []
for tap, thu_muc in (("chinh", "bang_chinh"), ("cap_toi_thieu", "bang_cap_toi_thieu")):
    nguon = [("chinh_thuc", KT / "bang" / tap)] + [(bt, DN / bt / thu_muc) for bt in
             ("nguoi_doc", "nguoi_doc_dong_ho_lech", "nguoi_doc_dong_ho_chua_du", "ky_thuat_so", "nguon_thap")]
    for bt, d in nguon:
        gt = {(r["gia_thuyet"], r["muc"]): r["dat"] for r in csv.DictReader(open(d / "gia_thuyet.csv", encoding="utf-8"))}
        for r in csv.DictReader(open(d / "bang_chinh.csv", encoding="utf-8")):
            ra.append({"tap": tap, "bien_the": bt, "he": r["he"], **{k: r[k] for k in COT},
                       **{f"{h}_{m}": gt.get((h, m), "") for h in ("H1", "H2", "H3") for m in ("theo_phat_bieu", "y_nghia_thong_ke")}})
p = KT / "bang/do_nhay_nguoi_doc.csv"
with open(p, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ra[0]), lineterminator="\n"); w.writeheader(); w.writerows(ra)
print("Đã ghi", p, len(ra), "dòng")
PYEOF
