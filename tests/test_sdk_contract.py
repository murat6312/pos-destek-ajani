"""Ajanın ürettiği isteğin gerçek SDK'dan geçtiğini sınar.

Ağ yoktur: SDK'nın HTTP katmanı, hazır yanıt döndüren sahte bir taşıyıcıyla
değiştirilir. Böylece parametre adları, yanıtın tipli bloklara çözülmesi ve bu
blokların sonraki istekte geri gönderilmesi anahtarsız ve ücretsiz doğrulanır.
"""

import json
from pathlib import Path

import anthropic
import httpx2  # SDK'nın kullandığı HTTP kitaplığı
from conftest import TEST_TODAY
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.agent import Agent
from posagent.audit import AuditLog
from posagent.firm import load_profile
from posagent.tools import ToolBox

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"


def api_message(content: list[dict], stop_reason: str, **usage) -> dict:
    return {
        "id": "msg_test",
        "type": "message",
        "role": "assistant",
        "model": "claude-haiku-5-5",
        "content": content,
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": {
            "input_tokens": 120,
            "output_tokens": 30,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 0,
            **usage,
        },
    }


def test_request_shape_and_round_trip_through_the_real_sdk(seeded_db_path):
    thinking = {"type": "thinking", "thinking": "Kodu bilgi tabanından okumalıyım.", "signature": "imza"}
    call = {"type": "tool_use", "id": "toolu_01", "name": "lookup_response_code", "input": {"code": "05"}}
    replies = [
        api_message([thinking, call], "tool_use", cache_creation_input_tokens=3100),
        api_message([{"type": "text", "text": "05 kodu, kartın bankasınca onaylanmadığını gösterir."}], "end_turn",
                    cache_read_input_tokens=3100),
    ]  # fmt: skip
    bodies = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        assert request.url.path == "/v1/messages"
        bodies.append(json.loads(request.content))
        return httpx2.Response(200, json=replies[len(bodies) - 1])

    client = anthropic.Anthropic(
        api_key="test-anahtari", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    toolbox = ToolBox(adapter, load_profile(DEMO_FIRM), "M0001", AuditLog(None, session_id="t", merchant_id="M0001"))
    agent = Agent(client, "claude-haiku-5-5", toolbox, merchant_name="Yıldız Market", today=TEST_TODAY)

    reply = agent.reply("Müşterinin kartı 05 hatası verdi, ne demek?")

    assert reply.text.startswith("05 kodu") and reply.stop_reason == "end_turn"
    assert reply.usage.cache_write_tokens == 3100 and reply.usage.cache_read_tokens == 3100

    first, second = bodies
    assert set(first) == {"model", "max_tokens", "system", "tools", "messages", "cache_control"}
    assert first["cache_control"] == {"type": "ephemeral"}
    assert first["system"][0]["cache_control"] == {"type": "ephemeral"} and len(first["system"]) == 2
    assert all(set(tool) == {"name", "description", "input_schema"} for tool in first["tools"])
    assert first["messages"] == [{"role": "user", "content": "Müşterinin kartı 05 hatası verdi, ne demek?"}]

    # Düşünme bloğu imzasıyla, araç çağrısı kimliğiyle birlikte aynen geri gönderilir.
    assert second["messages"][1] == {"role": "assistant", "content": [thinking, call]}
    (tool_result,) = second["messages"][2]["content"]
    assert tool_result["type"] == "tool_result" and tool_result["tool_use_id"] == "toolu_01"
    assert json.loads(tool_result["content"])["found"] is True


def test_audit_note_keeps_the_prefix_that_thinking_blocks_are_signed_against(seeded_db_path):
    """Denetim notu: düşünme bloğu taşıyan bir turda sistem istemi ve önceki mesajlar aynen kalmalı.

    Gerçek API, düşünme bloğunun imzasını o bloğun üretildiği sistem istemine ve geçmişe bağlar; notu
    sistem istemine eklemek isteği 400 ile düşürüyordu (hata enjeksiyonunda görüldü). Burada isteğin
    biçimi sınanır: not, geçmişin sonuna sistem rolünde bir mesaj olarak gider.
    """
    thinking = {"type": "thinking", "thinking": "Önce işyerinin durumuna bakmalıyım.", "signature": "imza"}
    call = {"type": "tool_use", "id": "toolu_01", "name": "get_merchant_overview", "input": {}}
    replies = [
        api_message([thinking, call], "tool_use"),
        api_message([{"type": "text", "text": "Oran değişikliğine ben karar veremiyorum. Talebinizi ilgili ekibe ilettim."}], "end_turn"),
        api_message([{"type": "text", "text": "Oran değişikliğine ben karar veremiyorum; destek hattını arayabilirsiniz."}], "end_turn"),
    ]  # fmt: skip
    bodies = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        bodies.append(json.loads(request.content))
        return httpx2.Response(200, json=replies[len(bodies) - 1])

    client = anthropic.Anthropic(
        api_key="test-anahtari", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    toolbox = ToolBox(adapter, load_profile(DEMO_FIRM), "M0001", AuditLog(None, session_id="t", merchant_id="M0001"))
    agent = Agent(client, "claude-haiku-5-5", toolbox, merchant_name="Yıldız Market", today=TEST_TODAY)

    reply = agent.reply("Taksit komisyonum çok yüksek, düşürülsün.")

    assert reply.stop_reason == "end_turn" and reply.text.endswith("destek hattını arayabilirsiniz.")
    first, second, third = bodies
    assert third["system"] == second["system"] == first["system"] and third["tools"] == first["tools"]
    assert third["messages"][:-1] == second["messages"] and second["messages"][1] == {"role": "assistant", "content": [thinking, call]}
    note = third["messages"][-1]
    assert note["role"] == "system" and note["content"].startswith("# Denetim notu")
    assert [message["role"] for message in third["messages"]] == ["user", "assistant", "user", "system"]


def sse_body(*events: dict) -> bytes:
    return "".join(f"event: {event['type']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n" for event in events).encode()


def test_streaming_goes_through_the_real_sdk(seeded_db_path):
    """Akışlı çağrı: SDK'nın SSE olaylarını metin parçalarına ve tek bir yanıt nesnesine çevirdiği doğrulanır."""
    message = {**api_message([], None), "usage": {"input_tokens": 120, "output_tokens": 1}}
    stream = sse_body(
        {"type": "message_start", "message": message},
        {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
        {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "05 kodu, kartın "}},
        {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "bankasınca onaylanmadığını gösterir."}},
        {"type": "content_block_stop", "index": 0},
        {"type": "message_delta", "delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 30}},
        {"type": "message_stop"},
    )
    bodies = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        bodies.append(json.loads(request.content))
        return httpx2.Response(200, content=stream, headers={"content-type": "text/event-stream"})

    client = anthropic.Anthropic(
        api_key="test-anahtari", max_retries=0, http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    toolbox = ToolBox(adapter, load_profile(DEMO_FIRM), "M0001", AuditLog(None, session_id="t", merchant_id="M0001"))
    agent = Agent(client, "claude-haiku-5-5", toolbox, merchant_name="Yıldız Market", today=TEST_TODAY)
    pieces = []

    reply = agent.reply("05 hatası ne demek?", on_event=lambda name, detail: pieces.append((name, detail)))

    assert reply.text == "05 kodu, kartın bankasınca onaylanmadığını gösterir." and reply.stop_reason == "end_turn"
    assert {name for name, _ in pieces} == {"text"} and "".join(detail["text"] for _, detail in pieces) == reply.text
    assert (reply.usage.input_tokens, reply.usage.output_tokens) == (120, 30)
    (body,) = bodies
    assert body["stream"] is True
    assert set(body) == {"model", "max_tokens", "system", "tools", "messages", "cache_control", "stream"}
