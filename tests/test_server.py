"""Ajanın HTTP servisi: oturum, akan yanıt, insan onayı bekleyen iade ve erişim anahtarı."""

import json
from pathlib import Path

import pytest
from conftest import TEST_TODAY
from fakes import FakeClient, response, text, tool_use
from fastapi.testclient import TestClient

from mock_tms.app import create_app as create_tms
from posagent import server
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.agent import CARD_WARNING
from posagent.firm import load_profile

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"
SALE_ID = "TX00010253"  # M0001'in bu sabahki 1.250,00 TL'lik satışı
TEST_CARD = "4111 1111 1111 1111"  # herkesçe bilinen deneme numarası


@pytest.fixture
def tms(writable_db_path):
    """Firma sistemi: ajan adaptörle, 'yetkili' doğrudan bu istemciyle erişir."""
    return TestClient(create_tms(writable_db_path))


def make_api(tms, model_client, tmp_path, **kwargs) -> TestClient:
    app = server.create_app(
        client=model_client,
        model="claude-haiku-5-5",
        profile=load_profile(DEMO_FIRM),
        adapter=HttpTmsAdapter(client=tms),
        audit_dir=tmp_path / "audit",
        today=TEST_TODAY,
        **kwargs,
    )
    return TestClient(app)


def open_session(api: TestClient, merchant_id: str = "M0001", **kwargs) -> str:
    created = api.post("/api/sessions", json={"merchant_id": merchant_id}, **kwargs)
    assert created.status_code == 201, created.text
    return created.json()["session_id"]


def send(api: TestClient, session_id: str, message: str) -> list[tuple[str, dict]]:
    """Mesajı gönderir, SSE gövdesini (olay adı, veri) çiftlerine çevirir."""
    replied = api.post(f"/api/sessions/{session_id}/messages", json={"text": message})
    assert replied.status_code == 200, replied.text
    assert replied.headers["content-type"].startswith("text/event-stream")
    events = []
    for block in replied.text.strip().split("\n\n"):
        name, data = block.split("\n")
        events.append((name.removeprefix("event: "), json.loads(data.removeprefix("data: "))))
    return events


def test_session_starts_for_a_known_merchant(tms, tmp_path):
    api = make_api(tms, FakeClient(), tmp_path)

    assert api.get("/health").json() == {"status": "ok", "firm": "Örnek Ödeme", "model": "claude-haiku-5-5"}
    merchants = api.get("/api/merchants").json()
    assert merchants[0] == {"id": "M0001", "name": "Yıldız Market", "sector": "market", "city": "İzmir"}
    assert len(merchants) == 9

    created = api.post("/api/sessions", json={"merchant_id": " m0001 "}).json()
    assert created["merchant"] == {"id": "M0001", "name": "Yıldız Market"}
    assert created["firm"]["support_phone"] == "0850 000 00 00"
    assert api.post("/api/sessions", json={"merchant_id": "M9999"}).status_code == 404
    assert api.post("/api/sessions/yok/messages", json={"text": "Merhaba"}).status_code == 404


def test_reply_streams_tool_activity_text_and_a_final_message(tms, tmp_path):
    model = FakeClient(
        response(text("Bakıyorum."), tool_use("lookup_response_code", code="05")),
        response(text("05 kodu, kartın bankasınca onaylanmadığını gösterir.")),
    )
    api = make_api(tms, model, tmp_path)
    session_id = open_session(api)

    events = send(api, session_id, "05 hatası ne demek?")

    names = [name for name, _ in events]
    assert names[-1] == "final" and names.count("final") == 1
    tool = names.index("tool")
    assert names[tool - 1] == "reset" and set(names[: tool - 1]) == {"delta"}
    assert events[tool][1] == {"name": "lookup_response_code", "label": "Yanıt kodunun anlamına bakılıyor"}
    final = events[-1][1]
    assert final["text"] == "05 kodu, kartın bankasınca onaylanmadığını gösterir."
    assert "".join(data["text"] for name, data in events[tool + 1 :] if name == "delta") == final["text"]
    assert final["stop_reason"] == "end_turn" and final["tools"] == ["lookup_response_code"]
    assert final["cost_usd"] > 0 and final["duration_ms"] >= 0

    # Oturum, komut satırındaki sohbetle aynı denetim kaydını yazar.
    (audit_file,) = (tmp_path / "audit").glob("*.jsonl")
    recorded = [json.loads(line)["event"] for line in audit_file.read_text(encoding="utf-8").splitlines()]
    assert recorded == ["user_message", "model_call", "tool_call", "model_call", "assistant_message"]


def test_refund_request_waits_for_a_human_and_the_client_can_follow_its_status(tms, tmp_path):
    model = FakeClient(
        response(tool_use("create_refund_request", transaction_id=SALE_ID, amount_tl=1250, reason="Müşteri vazgeçti")),
        response(text("RR000001 numaralı iade talebiniz oluşturuldu, yetkili ekibin onayını bekliyor.")),
    )
    api = make_api(tms, model, tmp_path)
    session_id = open_session(api)
    assert api.get(f"/api/sessions/{session_id}/approvals").json() == []

    events = send(api, session_id, "Evet, tamamını iade edin.")

    pending = {"request_id": "RR000001", "transaction_id": SALE_ID, "amount_tl": 1250.0, "status": "PENDING_APPROVAL"}
    assert ("approval", pending) in events
    assert api.get(f"/api/sessions/{session_id}/approvals").json() == [{**pending, "decided_at": None}]

    # Yetkili onaylar: ajan değil, firma sistemindeki insan.
    assert tms.post("/refund-requests/RR000001/decision", json={"decision": "APPROVED"}).status_code == 200
    (approved,) = api.get(f"/api/sessions/{session_id}/approvals").json()
    assert approved["status"] == "APPROVED" and approved["decided_at"]

    # Başka bir oturum bu talebi görmez.
    assert api.get(f"/api/sessions/{open_session(api, 'M0002')}/approvals").json() == []


def test_ticket_is_reported_to_the_client(tms, tmp_path):
    model = FakeClient(
        response(tool_use("create_ticket", category="cihaz", summary="Cihaz güvenlik kilidine girdi", priority="HIGH")),
        response(text("TK000001 numaralı destek kaydınız açıldı.")),
    )
    api = make_api(tms, model, tmp_path)
    events = send(api, open_session(api), "Cihazım kilitlendi.")
    assert ("ticket", {"ticket_id": "TK000001", "priority": "HIGH"}) in events


def test_card_number_is_announced_and_never_reaches_the_model(tms, tmp_path):
    model = FakeClient(response(text("İşlemi bulmak için saat ve tutar yeterli.")))
    api = make_api(tms, model, tmp_path)

    events = send(api, open_session(api), f"Kart numarası {TEST_CARD}, bu işlemi bulun.")

    assert events[0] == ("notice", {"text": CARD_WARNING})
    assert events[-1][1]["text"].startswith(CARD_WARNING)
    assert "4111" not in json.dumps(model.requests[0]["messages"], ensure_ascii=False)


def test_failed_reply_is_reported_and_the_session_stays_usable(tms, tmp_path):
    model = FakeClient(RuntimeError("bağlantı koptu"), response(text("Merhaba, nasıl yardımcı olabilirim?")))
    api = make_api(tms, model, tmp_path)
    session_id = open_session(api)

    assert send(api, session_id, "Merhaba") == [("error", {"message": server.REPLY_FAILED})]
    assert send(api, session_id, "Merhaba")[-1][1]["text"] == "Merhaba, nasıl yardımcı olabilirim?"


def test_message_limits(tms, tmp_path, monkeypatch):
    monkeypatch.setattr(server, "MAX_MESSAGES_PER_SESSION", 1)
    api = make_api(tms, FakeClient(response(text("Merhaba."))), tmp_path)
    session_id = open_session(api)

    too_long = api.post(f"/api/sessions/{session_id}/messages", json={"text": "a" * (server.MAX_MESSAGE_CHARS + 1)})
    assert too_long.status_code == 422
    send(api, session_id, "Merhaba")
    assert api.post(f"/api/sessions/{session_id}/messages", json={"text": "Bir daha"}).status_code == 429


def test_oldest_session_is_dropped_when_the_server_is_full(tms, tmp_path, monkeypatch):
    monkeypatch.setattr(server, "MAX_SESSIONS", 2)
    api = make_api(tms, FakeClient(), tmp_path)
    first, _, third = (open_session(api) for _ in range(3))
    assert api.get(f"/api/sessions/{first}/approvals").status_code == 404
    assert api.get(f"/api/sessions/{third}/approvals").status_code == 200


def test_access_token_protects_the_api_but_not_the_health_check(tms, tmp_path):
    api = make_api(tms, FakeClient(), tmp_path, api_token="gizli-deger-123")

    assert api.get("/health").status_code == 200
    assert api.get("/api/merchants").status_code == 401
    assert api.post("/api/sessions", json={"merchant_id": "M0001"}).status_code == 401
    wrong = {"Authorization": "Bearer baska-deger-456"}
    assert api.get("/api/merchants", headers=wrong).status_code == 401
    right = {"Authorization": "Bearer gizli-deger-123"}
    assert api.get("/api/merchants", headers=right).status_code == 200
    open_session(api, headers=right)
