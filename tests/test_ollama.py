"""Kiểm nhà cung cấp ollama (Ollama Cloud) bằng httpx.MockTransport, không gọi mạng."""
import importlib.util
import json
from pathlib import Path
import socket

import httpx
import pytest

from kiemchung import llm
from kiemchung.llm import LLMClient, LLMError, build_request, request_hash

ROOT = Path(__file__).resolve().parents[1]
KHOA = "khoa-gia-cho-test-ollama"
CLIENT_THAT = httpx.Client
MESSAGES = [{"role": "user", "content": "Pin 6 giờ"}]
THAM_SO = {"temperature": 0, "max_output_tokens": 100, "reasoning_effort": "medium"}


@pytest.fixture(autouse=True)
def cach_ly(monkeypatch):
    monkeypatch.setenv("OLLAMA_API_KEY", KHOA)
    def chan(*args, **kwargs):
        raise AssertionError("không được gọi mạng")
    monkeypatch.setattr(socket.socket, "connect", chan)


def gia_httpx(monkeypatch, tra_loi):
    """Thay httpx.Client bằng bản dùng MockTransport(tra_loi); trả danh sách request đã thấy."""
    thay, da_thay = CLIENT_THAT, []
    def xu_ly(request):
        da_thay.append(request)
        return tra_loi(request)
    monkeypatch.setattr(httpx, "Client", lambda **kw: thay(transport=httpx.MockTransport(xu_ly), **kw))
    return da_thay


def ok(request):
    return httpx.Response(200, json={
        "model": "gpt-oss:120b",
        "choices": [{"message": {"content": '{"nhan":"Đúng"}', "reasoning": "nghĩ thầm"}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 11, "completion_tokens": 7, "total_tokens": 18,
                  "completion_tokens_details": {"reasoning_tokens": 3}}})


def client(tmp_path, **kw):
    return LLMClient(tmp_path / "cache", tmp_path / "calls.jsonl", **kw)


def test_dung_yeu_cau_va_doc_phan_hoi(tmp_path, monkeypatch):
    thay = gia_httpx(monkeypatch, ok)
    r = client(tmp_path).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO, json_output=True)
    assert len(thay) == 1
    req = thay[0]
    assert str(req.url) == "https://ollama.com/v1/chat/completions" and req.method == "POST"
    assert req.headers["authorization"] == f"Bearer {KHOA}"
    assert json.loads(req.content) == {
        "model": "gpt-oss:120b", "messages": MESSAGES, "temperature": 0, "max_tokens": 100,
        "reasoning_effort": "medium", "response_format": {"type": "json_object"}}
    assert r.text == '{"nhan":"Đúng"}' and r.provider == "ollama" and r.actual_model == "gpt-oss:120b"
    assert r.finish_reason == "stop"
    assert r.usage == {"input_tokens": 11, "output_tokens": 7, "total_tokens": 18, "reasoning_tokens": 3}
    assert "nghĩ thầm" not in json.dumps(r.__dict__, ensure_ascii=False)
    assert KHOA not in (tmp_path / "calls.jsonl").read_text(encoding="utf-8")


def test_output_schema_thanh_json_schema(tmp_path, monkeypatch):
    thay = gia_httpx(monkeypatch, ok)
    client(tmp_path).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO, output_schema={"type": "object"})
    assert json.loads(thay[0].content)["response_format"] == {"type": "json_schema", "json_schema": {
        "name": "extraction", "schema": {"type": "object"}, "strict": False}}


def test_loi_413_va_429_retry_after(tmp_path, monkeypatch):
    gia_httpx(monkeypatch, lambda r: httpx.Response(413, json={"error": "too large"}))
    with pytest.raises(LLMError) as e:
        client(tmp_path, max_retries=0).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO)
    assert (e.value.code, e.value.status_code, e.value.retryable) == ("temporary_api_error", 413, True)
    gia_httpx(monkeypatch, lambda r: httpx.Response(429, headers={"retry-after": "7"}, json={"error": "slow down"}))
    with pytest.raises(LLMError) as e:
        client(tmp_path, max_retries=0).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO)
    assert (e.value.status_code, e.value.retryable, e.value.retry_after) == (429, True, 7.0)
    assert llm.retry_delay(e.value, 1) == 7.0
    assert KHOA not in str(e.value)


@pytest.mark.parametrize("ma,code,thu_lai", [(401, "authentication_or_permission_denied", False),
                                              (503, "temporary_api_error", True),
                                              (400, "invalid_request_check_api_key_model_parameters", False)])
def test_loi_http_khac(tmp_path, monkeypatch, ma, code, thu_lai):
    gia_httpx(monkeypatch, lambda r: httpx.Response(ma, text="không phải json"))
    with pytest.raises(LLMError) as e:
        client(tmp_path, max_retries=0).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO)
    assert (e.value.code, e.value.retryable) == (code, thu_lai)


def test_loi_mang_la_network_or_timeout(tmp_path, monkeypatch):
    def hong(request):
        raise httpx.ConnectError("khong ket noi duoc", request=request)
    gia_httpx(monkeypatch, hong)
    with pytest.raises(LLMError) as e:
        client(tmp_path, max_retries=0).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO)
    assert (e.value.code, e.value.retryable) == ("network_or_timeout", True)


def test_thieu_khoa(tmp_path, monkeypatch):
    monkeypatch.delenv("OLLAMA_API_KEY")
    with pytest.raises(LLMError) as e:
        client(tmp_path).call("ollama", "gpt-oss:120b", MESSAGES, THAM_SO)
    assert e.value.code == "missing_api_key:OLLAMA_API_KEY"


def test_yeu_cau_groq_va_gemini_khong_doi_ma_bam():
    """Mã băm cố định tính trước khi thêm ollama; đổi là bộ nhớ đệm cũ không còn khớp."""
    groq = build_request("groq", "openai/gpt-oss-120b", MESSAGES,
                         {"temperature": 0, "max_output_tokens": 8192}, json_output=True)
    gemini = build_request("gemini", "gemini-3.6-flash", MESSAGES,
                           {"temperature": 0, "max_output_tokens": 8192}, json_output=True)
    assert request_hash(groq) == "8990655fbb684963e33c9ba6d135a9ef81ccfe03a91fdf26ee03a6a7fac96b8c"
    assert request_hash(gemini) == "33279153fe656139b116add9e02c0b317d9974d96ebba69f4605206c3f3d7fdd"


def test_tham_so_goi_chi_them_cho_ollama():
    from kiemchung.doi_chung.b0 import tham_so_goi
    assert tham_so_goi("groq", 0, 5) == tham_so_goi("gemini", 0, 5) == {"temperature": 0, "max_output_tokens": 5}
    assert tham_so_goi("ollama", 0, 5) == {"temperature": 0, "max_output_tokens": 5, "reasoning_effort": "medium"}


def nap_script(ten):
    spec = importlib.util.spec_from_file_location(ten, ROOT / "scripts" / f"{ten}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("he", ["b0", "b1", "b2"])
def test_script_gia_gpt_oss_ollama_ten_tep_hop_le(tmp_path, monkeypatch, he):
    script = nap_script("chay_doi_chung")
    monkeypatch.setattr(script.b0, "lay_doan", lambda *a: [("dt-a#001", "pin 6 giờ")])
    monkeypatch.setattr(script.b2.th, "lay_doan", lambda *a: [("dt-a#001", "pin 6 giờ")])
    tep = tmp_path / "thu.jsonl"
    d = {"id": "tb-1", "ma_mau": "dt-a", "tuyen_bo": None if he == "b1" else "pin 6 giờ", "bang_chung": []}
    tep.write_text(json.dumps(d) + "\n", encoding="utf-8")
    ra = tmp_path / "ra"
    args = ["--he", he, "--trich-xuat" if he == "b1" else "--tuyen-bo", str(tep), "--gia",
            "--mo-hinh", "gpt-oss:120b", "--thu-muc-ra", str(ra)]
    assert script.main(args) == 0
    ten = sorted(p.name for p in ra.iterdir() if p.is_file())
    assert ten == [f"{he}_thu_gpt-oss_120b_gia.jsonl", f"{he}_thu_gpt-oss_120b_gia.md"]
    assert all(":" not in t for t in ten)
    nhat_ky = (ra / "gia/llm_calls.jsonl").read_text(encoding="utf-8")
    assert '"reasoning_effort":"medium"' in nhat_ky and '"provider":"ollama"' in nhat_ky
