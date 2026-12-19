"""Vẽ Hình 5.1 (kiến trúc tính năng "Kiểm chứng thông số") cho Chương 5: luan_van/hinh/hinh_5_1.{png,svg}.

Cùng kiểu với Hình 3.1 (scripts/ve_hinh_3_1.py): khối viền xám, khối tô màu là phần đề tài thêm vào, mũi tên thẳng.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

matplotlib.rcParams["font.family"] = ["Arial", "DejaVu Sans"]
matplotlib.rcParams["svg.fonttype"] = "none"

RA = Path(__file__).resolve().parent.parent / "luan_van" / "hinh"
RA.mkdir(parents=True, exist_ok=True)

W, H = 6.6, 3.5                 # inch, rộng ~16,8 cm
VIEN, NEN_MOI, VIEN_MOI = "#6b6b6b", "#dbe8f7", "#1f4e8c"
BW, BH = 1.6, 0.95

fig, ax = plt.subplots(figsize=(W, H))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


def khoi(xc, yc, w, h, chu, moi=False, co=9):
    ax.add_patch(FancyBboxPatch((xc - w / 2, yc - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.06",
                                fc=NEN_MOI if moi else "white",
                                ec=VIEN_MOI if moi else VIEN,
                                lw=1.8 if moi else 1.1))
    ax.text(xc, yc, chu, ha="center", va="center", fontsize=co, linespacing=1.35)


def mui_ten(x0, y0, x1, y1, chu=None, lech=(0, 0), ha="center"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color="#333333", lw=1.2,
                                shrinkA=0, shrinkB=0, mutation_scale=11))
    if chu:
        ax.text((x0 + x1) / 2 + lech[0], (y0 + y1) / 2 + lech[1], chu,
                ha=ha, va="center", fontsize=8, linespacing=1.25)


yc = 2.45
x_td, x_be, x_dv = 0.85, 3.3, 5.6
BW_DV = 1.85   # khối dịch vụ rộng hơn cho dòng chữ thứ ba
khoi(x_td, yc, BW, BH, "Trình duyệt\n(giao diện Next.js)")
khoi(x_be, yc, BW, BH, "Backend CopyPro\n(Express, Node.js)")
khoi(x_dv, yc, BW_DV, BH, "Dịch vụ kiểm chứng\n(FastAPI, Python)\nchạy phương pháp P", moi=True)
khoi(x_be, 0.6, BW, 0.7, "MongoDB\n(lưu bài và kết quả)")

d = 0.2   # khoảng cách giữa hai mũi tên đi và về
# 1, 5: trình duyệt và backend
mui_ten(x_td + BW / 2, yc + d, x_be - BW / 2, yc + d, "1. Bấm kiểm chứng\n(mã bài, mã mẫu)", lech=(0, BH / 2 - d + 0.28))
mui_ten(x_be - BW / 2, yc - d, x_td + BW / 2, yc - d, "5. Bảng kết quả", lech=(0, -(BH / 2 - d + 0.2)))
# 2, 3: backend và dịch vụ
mui_ten(x_be + BW / 2, yc + d, x_dv - BW_DV / 2, yc + d, "2. POST /kiem-chung\n(văn bản, mã mẫu)", lech=(0, BH / 2 - d + 0.28))
mui_ten(x_dv - BW_DV / 2, yc - d, x_be + BW / 2, yc - d, "3. Nhãn, đoạn nguồn, lý do", lech=(0, -(BH / 2 - d + 0.2)))
# 4: backend và MongoDB
mui_ten(x_be, yc - BH / 2, x_be, 0.6 + 0.35, "4. Lưu kết quả\nvào bài", lech=(-0.1, -0.12), ha="right")

# Chú thích
ax.add_patch(FancyBboxPatch((4.75, 0.5), 0.28, 0.18, boxstyle="round,pad=0,rounding_size=0.03",
                            fc=NEN_MOI, ec=VIEN_MOI, lw=1.5))
ax.text(5.1, 0.59, "Khối tô màu:\nphần đề tài thêm vào", fontsize=8, va="center", linespacing=1.3)

for dinh_dang in ("png", "svg"):
    fig.savefig(RA / f"hinh_5_1.{dinh_dang}", dpi=300, facecolor="white",
                bbox_inches="tight", pad_inches=0.1)
print("Đã xuất", RA / "hinh_5_1.png")
