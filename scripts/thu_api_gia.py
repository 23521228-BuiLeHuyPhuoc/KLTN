"""Khởi động uvicorn với LLM giả cho scripts/thu_api.py --gia (uvicorn thu_api_gia:tao --factory); không sửa api.py.

LLM giả chỉ để thử phần nối dây, không phải LLM và không là kết quả thực nghiệm. Cấu hình lấy từ biến môi trường KIEMCHUNG_* như api.py."""
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from kiemchung import api, tach_tuyen_bo as tach, trich_xuat as tx
from kiemchung.llm import LLMClient


def gia_trich_hop_le(request, timeout_s):
    """tx.gia_transport có nhánh trả không phải JSON (nhãn LOI, API trả 503): thêm khoảng trắng cuối câu lệnh cho tới khi ra JSON."""
    goc = request["messages"][-1]
    for i in range(32):
        kq = tx.gia_transport({**request, "messages": [{**goc, "content": goc["content"] + " " * i}]}, timeout_s)
        if not kq.text.startswith("Đây là LLM giả"):
            return kq
    raise AssertionError("LLM giả luôn trả không phải JSON")


def transport_gia(request, timeout_s):
    """Câu lệnh tách thì dùng LLM giả của bước tách; còn lại là LLM giả của trích xuất."""
    if request["messages"][-1]["content"].startswith("Tách bài quảng cáo"):
        return tach.gia_transport(request, timeout_s)
    return gia_trich_hop_le(request, timeout_s)


def tao_client(thu_muc_cache, nhat_ky):
    return LLMClient(thu_muc_cache, nhat_ky, timeout_s=api.TIMEOUT_MAC_DINH, max_retries=api.SO_LAN_THU_LAI, transport=transport_gia)


def tao():
    return api.tao_app(client=tao_client(api._duong("KIEMCHUNG_CACHE_DIR", "ket_qua/llm_cache_api"),
                                         api._duong("KIEMCHUNG_NHAT_KY", "ket_qua/llm_calls_api.jsonl")))
