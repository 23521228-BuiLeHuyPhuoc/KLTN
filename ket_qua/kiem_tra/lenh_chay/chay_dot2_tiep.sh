cd /e/baitap/KLTN/KLTN || exit 1
export PYTHONUTF8=1 PYTHONPATH=src
PY=.venv/Scripts/python.exe; KT=ket_qua/kiem_tra; TX=$KT/trich_xuat
MAU="dt-oppo-findx8 dt-samsung-galaxys25ultra dt-xiaomi-redminote14proplus5g tn-apple-airpodspro3 tn-apple-airpods4 tn-xiaomi-redmibuds6pro dh-samsung-galaxywatch8 dh-xiaomi-watchs4"
MAUC=$(echo $MAU | tr ' ' ',')
CHUNG="--mo-hinh gpt-oss:120b --nghi-giay 2 --cho-phep-tap-kiem-tra"
# Chạy tiếp đợt 2 từ bước tách tự động (lần đầu dừng lúc 11:46 17/12 vì network_or_timeout). Bộ nhớ đệm giữ các lượt đã xong.
echo "== Tach tu dong"; date
$PY scripts/chay_tach_tu_dong.py --tuyen-bo data/tuyen_bo/chinh.jsonl --ma-mau $MAUC $CHUNG --thu-muc-ra $KT/tach_tu_dong || exit 1
echo "== Dau-cuoi: dat ma"; date
mkdir -p $KT/dau_cuoi
$PY - <<'PYEOF' || exit 1
import json
from pathlib import Path
vao = Path("ket_qua/kiem_tra/tach_tu_dong/tach_chinh_gpt-oss_120b.jsonl")
ds = [json.loads(l) for l in vao.read_text(encoding="utf-8").splitlines() if l.strip()]
ra = Path("ket_qua/kiem_tra/dau_cuoi/tuyen_bo_tu_dong.jsonl")
ra.write_text("".join(json.dumps({"id": f"td-{i:05d}", **d}, ensure_ascii=False, sort_keys=True) + "\n"
                      for i, d in enumerate(ds, 1)), encoding="utf-8", newline="\n")
print(f"{len(ds)} tuyên bố tách tự động -> {ra}")
PYEOF
echo "== Dau-cuoi: P trich xuat"; date
$PY scripts/chay_trich_xuat.py --tuyen-bo $KT/dau_cuoi/tuyen_bo_tu_dong.jsonl --k 5 --cach-tach am_tiet $CHUNG --thu-muc-ra $KT/dau_cuoi/trich_xuat || exit 1
$PY scripts/chay_p.py --trich-xuat $KT/dau_cuoi/trich_xuat/tuyen_bo_tu_dong_gpt-oss_120b_k5_am_tiet.jsonl --thu-muc-ra $KT/dau_cuoi/p --cho-phep-tap-kiem-tra || exit 1
echo "== XONG"; date
