# Bước 37: tính chỉ số trên đầu ra tập kiểm tra (không gọi LLM). Chạy từ gốc repo: bash ket_qua/kiem_tra/lenh_chay/danh_gia.sh
cd /e/baitap/KLTN/KLTN || exit 1
export PYTHONUTF8=1 PYTHONPATH=src
PY=.venv/Scripts/python.exe; KT=ket_qua/kiem_tra; M=gpt-oss_120b_k5_am_tiet
GIA=$KT/lenh_chay/gia_token.json
TB="data/tuyen_bo/chinh.jsonl data/tuyen_bo/thu.jsonl"

# Tách tay chỉ gồm 216 tuyên bố của 8 mẫu kiểm tra (danh_gia_he.py không lọc --tach-tay theo --tap).
TACH_TAY=$KT/tach_tu_dong/tach_tay_kiem_tra.jsonl
$PY - <<'PYEOF' || exit 1
import json
from pathlib import Path
mau = set(json.load(open("data/chia_tap.json", encoding="utf-8-sig"))["kiem_tra"]["mau"])
dong = [l for l in open("data/tuyen_bo/chinh.jsonl", encoding="utf-8") if l.strip() and json.loads(l)["ma_mau"] in mau]
Path("ket_qua/kiem_tra/tach_tu_dong/tach_tay_kiem_tra.jsonl").write_text("".join(dong), encoding="utf-8", newline="\n")
print(f"{len(dong)} tuyên bố tách tay của tập kiểm tra")
PYEOF

echo "== Tuyen bo thuong"
$PY scripts/danh_gia_he.py --tap kiem_tra --ra $KT/bang/chinh \
  --nhan data/nhan/chinh_kiem_tra.jsonl --tuyen-bo data/tuyen_bo/chinh.jsonl \
  --he P=$KT/p/P_chinh_$M.jsonl --he B0=$KT/b0/b0_chinh_gpt-oss_120b.jsonl \
  --he B1=$KT/b1/b1_chinh_${M}_gpt-oss_120b.jsonl --he B2=$KT/b2/b2_chinh_gpt-oss_120b.jsonl \
  --he B3=$KT/b3/b3_tc-infoxlm-viwikifc_ghep_kiem_tra_chinh.jsonl \
  --he P-DK=$KT/p_dk/P-DK_chinh_$M.jsonl --he P-NN=$KT/p_nn/P-NN_chinh_${M}_p_nn.jsonl \
  --recall-k \
  --tach-tu-dong $KT/tach_tu_dong/tach_chinh_gpt-oss_120b.jsonl --tach-tay $TACH_TAY \
  --chi-phi P=$KT/trich_xuat/chinh_$M.jsonl --chi-phi B0=$KT/b0/b0_chinh_gpt-oss_120b.jsonl \
  --chi-phi B1=$KT/b1/b1_chinh_${M}_gpt-oss_120b.jsonl --chi-phi B2=$KT/b2/b2_chinh_gpt-oss_120b.jsonl \
  --gia-token $GIA \
  --ty-le-che-do --bao-phu --trich-xuat $KT/trich_xuat/chinh_$M.jsonl --bang-bo-nhom || exit 1

echo "== Cap toi thieu"
$PY scripts/danh_gia_he.py --tap kiem_tra --cap-toi-thieu --ra $KT/bang/cap_toi_thieu \
  --nhan data/nhan/cap_toi_thieu_nhan.jsonl --tuyen-bo $TB data/cap_toi_thieu.jsonl \
  --he P=$KT/p/P_cap_toi_thieu_$M.jsonl --he B0=$KT/b0/b0_cap_toi_thieu_gpt-oss_120b.jsonl \
  --he B1=$KT/b1/b1_cap_toi_thieu_${M}_gpt-oss_120b.jsonl --he B2=$KT/b2/b2_cap_toi_thieu_gpt-oss_120b.jsonl \
  --he B3=$KT/b3/b3_tc-infoxlm-viwikifc_ghep_kiem_tra_cap_toi_thieu.jsonl \
  --he P-DK=$KT/p_dk/P-DK_cap_toi_thieu_$M.jsonl --he P-NN=$KT/p_nn/P-NN_cap_toi_thieu_${M}_p_nn.jsonl \
  --f1-lech-theo-loai --bang-bo-nhom || exit 1

echo "== Dau-cuoi"
$PY scripts/danh_gia_dau_cuoi.py --tu-dong $KT/dau_cuoi/tuyen_bo_tu_dong.jsonl --tach-tay $TACH_TAY \
  --nhan data/nhan/chinh_kiem_tra.jsonl --p-dau-cuoi $KT/dau_cuoi/p/P_tuyen_bo_tu_dong_$M.jsonl \
  --p-tach-tay $KT/p/P_chinh_$M.jsonl --ra $KT/bang/dau_cuoi || exit 1

echo "== Thong ke du lieu (bang 1 cua T6.9)"
$PY scripts/thong_ke_du_lieu.py --ra $KT/bang/thong_ke_du_lieu.csv > /dev/null || exit 1

echo "== Hinh"
$PY scripts/ve_hinh_ket_qua.py --vao $KT/bang/chinh --ra $KT/hinh/chinh || exit 1
$PY scripts/ve_hinh_ket_qua.py --vao $KT/bang/cap_toi_thieu --ra $KT/hinh/cap_toi_thieu || exit 1
echo "== XONG"
