import json
from pathlib import Path

import httpx
import pytest
from fakes import FakeClient, response, text, tool_use
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.cli import main

FIRMS_DIR = Path(__file__).parent.parent / "firms"


@pytest.fixture(autouse=True)
def clean_environment(tmp_path, monkeypatch):
    """Testler geliştiricinin .env dosyasını ve anahtarını görmez."""
    monkeypatch.chdir(tmp_path)
    for name in ("ANTHROPIC_API_KEY", "POSAGENT_MODEL", "TMS_BASE_URL"):
        monkeypatch.delenv(name, raising=False)


def chat_args(tmp_path, *extra, merchant="M0001") -> list[str]:
    return [
        "chat", "--firm", "demo_a", "--merchant", merchant, "--today", "2026-12-03",
        "--firms-dir", str(FIRMS_DIR), "--audit-dir", str(tmp_path / "audit"), *extra,
    ]  # fmt: skip


def test_scripted_chat_prints_reply_cost_and_writes_audit(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    client = FakeClient(
        response(tool_use("lookup_response_code", code="05"), cache_write=3000),
        response(text("05 kodu, kartın bankası tarafından onaylanmadığını gösterir."), cache_read=3000),
    )

    exit_code = main(chat_args(tmp_path, "-m", "05 hatası ne demek?"), client=client, adapter=adapter)

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "Örnek Ödeme destek asistanı · Yıldız Market (M0001) · model claude-haiku-5-5" in out
    assert "Siz: 05 hatası ne demek?" in out
    assert "Asistan: 05 kodu, kartın bankası tarafından onaylanmadığını gösterir." in out
    assert "2 model çağrısı · lookup_response_code" in out and "önbellekten 3000" in out
    assert "Oturum toplamı: 2 model çağrısı, $0.00" in out

    (audit_file,) = (tmp_path / "audit").glob("*-M0001.jsonl")
    entries = [json.loads(line) for line in audit_file.read_text(encoding="utf-8").splitlines()]
    assert [e["event"] for e in entries] == ["user_message", "model_call", "tool_call", "model_call", "assistant_message"]
    assert {e["merchant_id"] for e in entries} == {"M0001"}


def test_missing_api_key_is_explained(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), adapter=adapter) == 1
    assert "ANTHROPIC_API_KEY bulunamadı" in capsys.readouterr().err


def test_unknown_merchant_and_unreachable_tms(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    assert main(chat_args(tmp_path, "-m", "Merhaba", merchant="M9999"), client=FakeClient(), adapter=adapter) == 1
    assert "M9999 numaralı işyeri bulunamadı" in capsys.readouterr().err

    def refuse(request):
        raise httpx.ConnectError("bağlantı reddedildi")

    offline = HttpTmsAdapter(client=httpx.Client(transport=httpx.MockTransport(refuse), base_url="http://tms.test"))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), client=FakeClient(), adapter=offline) == 1
    assert "mock-tms serve" in capsys.readouterr().err


def test_unknown_firm_is_explained(tmp_path, capsys):
    args = chat_args(tmp_path, "-m", "Merhaba")
    args[args.index("demo_a")] = "olmayan_firma"
    assert main(args, client=FakeClient()) == 1
    assert "Firma profili okunamadı" in capsys.readouterr().err


def test_model_failure_in_scripted_mode_exits_with_error(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    client = FakeClient(ConnectionError("ağ koptu"))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), client=client, adapter=adapter) == 1
    assert "Model çağrısı başarısız oldu: ConnectionError" in capsys.readouterr().err
