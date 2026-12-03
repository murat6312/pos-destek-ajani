import json
from datetime import datetime

from posagent.audit import AuditLog


def test_records_are_appended_as_json_lines(tmp_path):
    path = tmp_path / "logs" / "audit.jsonl"
    clock = lambda: datetime(2026, 12, 3, 10, 0, 0)
    log = AuditLog(path, session_id="s1", merchant_id="M0001", clock=clock)
    log.record("user_message", text="Gün sonu alamıyorum")
    log.record("tool_call", tool="get_terminal_status", outcome="ok")

    # İkinci bir oturum aynı dosyaya ekler, öncekileri silmez.
    AuditLog(path, session_id="s2", merchant_id="M0002", clock=clock).record("user_message", text="Merhaba")

    lines = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert [line["event"] for line in lines] == ["user_message", "tool_call", "user_message"]
    assert lines[0] == {
        "ts": "2026-12-03T10:00:00.000",
        "session_id": "s1",
        "merchant_id": "M0001",
        "event": "user_message",
        "text": "Gün sonu alamıyorum",
    }
    assert lines[2]["merchant_id"] == "M0002"
    assert "Gün sonu alamıyorum" in path.read_text(encoding="utf-8")  # Türkçe karakterler okunur kalır


def test_memory_only_log_keeps_entries(tmp_path):
    log = AuditLog(None, session_id="s1", merchant_id="M0001")
    log.record("tool_denied", tool="get_terminal_status", reason="not_owner")
    assert log.entries[0]["event"] == "tool_denied"
    assert list(tmp_path.iterdir()) == []
