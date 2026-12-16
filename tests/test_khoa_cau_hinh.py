import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("khoa_cau_hinh", ROOT / "scripts/khoa_cau_hinh.py")
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.autocrlf=false", *args],
                   cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "a.txt").write_bytes(b"xin chao\n")
    (tmp_path / "b.txt").write_bytes(b"b\n")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-q", "-m", "dau")
    return tmp_path


def test_sha256():
    assert kc.sha256_chu("abc") == hashlib.sha256(b"abc").hexdigest()


def test_bam_cac_tep_theo_noi_dung_da_commit(repo):
    kq = kc.bam_cac_tep(["a.txt", "b.txt"], repo)
    assert kq["a.txt"]["sha256"] == hashlib.sha256(b"xin chao\n").hexdigest()
    assert len(kq["a.txt"]["blob_git"]) == 40
    assert kc.commit_head(repo) == subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True).stdout.strip()


def test_tep_da_sua_chua_commit_bao_loi(repo):
    (repo / "a.txt").write_bytes(b"da sua\n")
    with pytest.raises(kc.LoiChuaCommit):
        kc.bam_cac_tep(["a.txt"], repo)
    kc.bam_cac_tep(["b.txt"], repo)  # tệp khác vẫn sạch


def test_tep_chua_theo_doi_bao_loi(repo):
    (repo / "moi.txt").write_bytes(b"x")
    with pytest.raises(kc.LoiChuaCommit):
        kc.bam_cac_tep(["moi.txt"], repo)


def test_dau_van_tay_on_dinh_va_khac_nhau():
    a, b = kc.dau_van_tay_cau_lenh(), kc.dau_van_tay_cau_lenh()
    assert a == b
    assert set(a) == {"P", "B0", "B1", "B2", "tach_tu_dong"}
    assert len(set(a.values())) == 5
    assert all(len(v) == 64 for v in a.values())


def test_doc_llm_khong_lo_request(tmp_path):
    tep = tmp_path / "llm.jsonl"
    dong = [
        {"model": "gpt-oss:120b", "timestamp": "2026-12-01T00:00:00", "provider": "ollama", "actual_model": "gpt-oss:120b",
         "parameters": {"temperature": 0}, "request": {"headers": {"Authorization": "Bearer BI_MAT"}}},
        {"model": "gemini-3.6-flash", "timestamp": "2026-12-03T00:00:00", "provider": "gemini"},
        {"model": "gpt-oss:120b", "timestamp": "2026-12-02T00:00:00", "provider": "ollama", "actual_model": "gpt-oss:120b",
         "parameters": {"temperature": 0, "max_output_tokens": 8192}, "request": {"headers": {"Authorization": "Bearer BI_MAT"}},
         "text": "noi dung"},
    ]
    tep.write_text("\n".join(json.dumps(d) for d in dong), encoding="utf-8")
    kq = kc.doc_llm_gan_nhat(tep)
    assert kq["timestamp"] == "2026-12-02T00:00:00" and kq["parameters"]["max_output_tokens"] == 8192
    assert "request" not in kq and "text" not in kq and "BI_MAT" not in json.dumps(kq)
    with pytest.raises(ValueError):
        kc.doc_llm_gan_nhat(tep, "mo-hinh-la")
