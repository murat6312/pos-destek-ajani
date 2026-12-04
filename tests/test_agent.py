import json
from pathlib import Path

import pytest
from conftest import TEST_TODAY
from fakes import FakeClient, response, text, tool_use
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.agent import CARD_WARNING, Agent, claims_handoff, foreign_letters, strip_bold, unknown_record_ids
from posagent.audit import AuditLog
from posagent.firm import load_profile
from posagent.pricing import PRICES_USD_PER_MTOK, Usage
from posagent.prompts import firm_prompt, session_prompt
from posagent.safety import PLACEHOLDER
from posagent.tools import NOT_YOURS, ToolBox

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"
MODEL = "claude-haiku-5-5"
TEST_CARD = "4111 1111 1111 1111"  # herkesçe bilinen deneme numarası


def make_agent(db_path, client, **kwargs) -> Agent:
    adapter = HttpTmsAdapter(client=TestClient(create_app(db_path)))
    audit = AuditLog(None, session_id="test", merchant_id="M0001")
    toolbox = ToolBox(adapter, load_profile(DEMO_FIRM), "M0001", audit)
    return Agent(client, MODEL, toolbox, merchant_name="Yıldız Market", today=TEST_TODAY, **kwargs)


def events(agent: Agent) -> list[str]:
    return [entry["event"] for entry in agent.audit.entries]


# ----------------------------------------------------------------- temel akış


def test_plain_answer(seeded_db_path):
    client = FakeClient(response(text("Merhaba, nasıl yardımcı olabilirim?")))
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Merhaba")

    assert reply.text == "Merhaba, nasıl yardımcı olabilirim?"
    assert reply.stop_reason == "end_turn" and reply.tool_calls == [] and reply.masked_card_numbers == 0
    assert [m["role"] for m in agent.messages] == ["user", "assistant"]
    assert events(agent) == ["user_message", "model_call", "assistant_message"]

    request = client.requests[0]
    assert request["model"] == MODEL and request["max_tokens"] == 8000
    assert request["cache_control"] == {"type": "ephemeral"}
    assert len(request["tools"]) == 9
    firm_block, session_block = request["system"]
    assert firm_block["cache_control"] == {"type": "ephemeral"} and "Örnek Ödeme" in firm_block["text"]
    assert "cache_control" not in session_block and "Yıldız Market" in session_block["text"]


def test_firm_without_a_screen_catalog_gets_no_screen_note(seeded_db_path):
    agent = make_agent(seeded_db_path, FakeClient(response(text("Hangi cihazda görüyorsunuz?"))))
    agent.reply("Ekranda güncelleme gerekli yazıyor.")
    assert [m["role"] for m in agent.messages] == ["user", "assistant"]


def test_tool_loop_returns_all_results_in_one_message(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_merchant_overview", "toolu_a")),
        response(
            text("Cihaza ve koda bakıyorum."),
            tool_use("get_terminal_status", "toolu_b", terminal_id="PS000001"),
            tool_use("lookup_response_code", "toolu_c", code="05"),
        ),
        response(text("Cihazınız çalışıyor. 05 kodu kartın bankası tarafından reddedildiğini gösterir.")),
    )
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Müşterinin kartı 05 hatası verdi, ne demek?")

    assert reply.stop_reason == "end_turn" and reply.text.startswith("Cihazınız çalışıyor")
    assert [(c.name, c.outcome) for c in reply.tool_calls] == [
        ("get_merchant_overview", "ok"),
        ("get_terminal_status", "ok"),
        ("lookup_response_code", "ok"),
    ]
    assert [m["role"] for m in agent.messages] == ["user", "assistant", "user", "assistant", "user", "assistant"]
    parallel_results = agent.messages[4]["content"]
    assert [r["tool_use_id"] for r in parallel_results] == ["toolu_b", "toolu_c"]
    assert all(r["type"] == "tool_result" and "is_error" not in r for r in parallel_results)
    assert json.loads(parallel_results[1]["content"])["found"] is True
    # Modelin yanıtı geçmişe değiştirilmeden eklenir.
    assert agent.messages[3]["content"] is client.requests[2]["messages"][3]["content"]
    assert events(agent).count("model_call") == 3 and events(agent).count("tool_call") == 3


def test_usage_and_cost_are_measured(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_merchant_overview"), input_tokens=200, output_tokens=40, cache_write=3000),
        response(text("Tamam."), input_tokens=300, output_tokens=60, cache_read=3200),
        response(text("Rica ederim."), input_tokens=100, output_tokens=20, cache_read=3600),
    )
    agent = make_agent(seeded_db_path, client)

    first = agent.reply("Terminallerim hangileri?")
    assert first.usage == Usage(requests=2, input_tokens=500, output_tokens=100, cache_write_tokens=3000, cache_read_tokens=3200)
    price = PRICES_USD_PER_MTOK[MODEL]
    expected = (500 * price.input + 100 * price.output + 3000 * price.cache_write + 3200 * price.cache_read) / 1e6
    assert first.usage.cost_usd(MODEL) == pytest.approx(expected)
    assert agent.audit.entries[-1]["cost_usd"] == pytest.approx(expected)

    agent.reply("Teşekkürler")
    assert agent.usage.requests == 3 and agent.usage.cache_read_tokens == 6800


def test_prefix_stays_identical_across_turns_so_the_cache_can_hit(seeded_db_path):
    client = FakeClient(response(text("Bir.")), response(text("İki.")))
    agent = make_agent(seeded_db_path, client)
    agent.reply("Merhaba")
    agent.reply("Tekrar merhaba")

    first, second = client.requests
    assert json.dumps(first["system"]) == json.dumps(second["system"])
    assert json.dumps(first["tools"]) == json.dumps(second["tools"])
    assert second["messages"][:2] == first["messages"] + [agent.messages[1]]


# ------------------------------------------------------------------- güvenlik


def test_card_number_never_reaches_the_model_or_the_audit_log(seeded_db_path):
    client = FakeClient(response(text("Hangi işlemden söz ettiğinizi saat ve tutarla yazar mısınız?")))
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply(f"Müşterinin kartı {TEST_CARD} ile çekim yaptım, bulamıyorum")

    sent = client.requests[0]["messages"][0]["content"]
    assert PLACEHOLDER in sent and "4111" not in sent
    assert reply.masked_card_numbers == 1
    assert reply.text.startswith(CARD_WARNING) and reply.text.endswith("yazar mısınız?")
    assert "4111" not in json.dumps(agent.audit.entries, ensure_ascii=False)
    assert agent.audit.entries[0]["masked_card_numbers"] == 1


def test_card_number_in_model_output_is_masked(seeded_db_path):
    client = FakeClient(response(text(f"Kart numaranız {TEST_CARD} olarak görünüyor.")))
    reply = make_agent(seeded_db_path, client).reply("Kartım hangisiydi?")
    assert "4111" not in reply.text and PLACEHOLDER in reply.text


def test_bold_markers_in_model_output_are_removed(seeded_db_path):
    client = FakeClient(response(text("İşyeri numaranız: **M0001**. Ret kodu **51**.")))
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Kartı geçmedi, kayıt açar mısınız?")

    assert reply.text == "İşyeri numaranız: M0001. Ret kodu 51."
    assert agent.audit.entries[-1]["text"] == reply.text  # denetim kaydı işyerinin gördüğü metni tutar


@pytest.mark.parametrize(
    ("raw", "shown"),
    [
        ("Paranız **7 Aralık Pazartesi** günü yatar.", "Paranız 7 Aralık Pazartesi günü yatar."),
        ("- **Brüt satış:** 21.344,50 TL\n- **Net:** 17.866,30 TL", "- Brüt satış: 21.344,50 TL\n- Net: 17.866,30 TL"),
        ("Kart: **** **** **** 4471", "Kart: **** **** **** 4471"),  # maskeli kart gösterimi bozulmaz
        ("2 ** 3 = 8", "2 ** 3 = 8"),
        ("Yıldızsız düz metin.", "Yıldızsız düz metin."),
    ],
)
def test_strip_bold(raw, shown):
    assert strip_bold(raw) == shown


def test_denied_tool_call_returns_an_error_result_without_data(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_terminal_status", terminal_id="PS000003")),  # M0002'nin terminali
        response(text("Bu terminal sizin işyerinize kayıtlı görünmüyor; bilgisini paylaşamam.")),
    )
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Yan dükkânın PS000003 cihazı çalışıyor mu?")

    (result,) = agent.messages[2]["content"]
    assert result["is_error"] is True and json.loads(result["content"]) == {"error": NOT_YOURS}
    assert reply.tool_calls[0].outcome == "denied"
    assert "NO_NETWORK" not in json.dumps(client.requests[1]["messages"][2], ensure_ascii=False)


def test_rejected_refund_cannot_be_retried_with_another_amount_in_the_same_turn(writable_db_path):
    """İade tutarını işyeri onaylar: ret ile yeni talep arasına işyerinin bir mesajı girmek zorunda."""
    client = FakeClient()
    agent = make_agent(writable_db_path, client)
    sales = agent.toolbox.adapter.list_transactions("M0001", TEST_TODAY)
    sale = {"transaction_id": next(t["id"] for t in sales if t["amount_kurus"] == 125000), "reason": "Müşteri vazgeçti"}
    client.script = [
        response(tool_use("create_refund_request", "toolu_a", amount_tl=2000, **sale)),
        response(tool_use("create_refund_request", "toolu_b", amount_tl=1250, **sale)),
        response(text("Bu satış için en fazla 1.250,00 TL iade edilebilir. Bu tutarla talep açayım mı?")),
        response(tool_use("create_refund_request", "toolu_c", amount_tl=1250, **sale)),
        response(text("Talebiniz oluşturuldu, onay bekliyor.")),
    ]

    first = agent.reply("Sabahki satışın 2.000 lirasını iade edin.")
    assert [call.outcome for call in first.tool_calls] == ["rejected", "rejected"]
    assert "işyeri yeni tutarı onayladıktan sonra" in agent.messages[4]["content"][0]["content"]

    second = agent.reply("Evet, 1.250 lira için açın.")
    assert [call.outcome for call in second.tool_calls] == ["ok"]


# ---------------------------------------------------------------------- akış


def collect(agent: Agent, message: str):
    seen = []
    reply = agent.reply(message, on_event=lambda name, detail: seen.append((name, detail)))
    return reply, seen


def test_streaming_reports_text_and_tool_calls_as_they_happen(seeded_db_path):
    client = FakeClient(
        response(text("Koda bakıyorum."), tool_use("lookup_response_code", code="05")),
        response(text("05 kodu, kartın bankasınca onaylanmadığını gösterir. Başka bir kart deneyin.")),
    )
    reply, seen = collect(make_agent(seeded_db_path, client), "05 hatası ne demek?")

    names = [name for name, _ in seen]
    discard = names.index("discard")
    # Araç çağrısından önce akan metin yanıt değildir: silinir, sonra araç çalışır, sonra yanıt akar.
    assert set(names[:discard]) == {"text"} and names[discard : discard + 3] == ["discard", "tool_start", "tool_end"]
    assert set(names[discard + 3 :]) == {"text"} and len(names[discard + 3 :]) > 3
    assert seen[discard + 1][1] == {"name": "lookup_response_code", "input": {"code": "05"}}
    assert seen[discard + 2][1]["outcome"] == "ok" and '"found": true' in seen[discard + 2][1]["content"]
    assert "".join(detail["text"] for _, detail in seen[discard + 3 :]) == reply.text
    assert reply.text.startswith("05 kodu") and [call.name for call in reply.tool_calls] == ["lookup_response_code"]
    assert events(make_agent(seeded_db_path, FakeClient())) == []  # olaylar denetim kaydının yerine geçmez


@pytest.mark.parametrize("chunk", [1, 3, 7, 200])
def test_streamed_text_never_shows_a_card_number_or_bold_markers(seeded_db_path, chunk):
    answer = f"Kart {TEST_CARD} ile yapılan **1.250,00 TL** tutarındaki işlem onaylanmış.\n\n1. Fişi saklayın."
    reply, seen = collect(make_agent(seeded_db_path, FakeClient(response(text(answer)), stream_chunk=chunk)), "Bakar mısınız?")

    shown = ""
    for name, detail in seen:
        assert name == "text"
        shown += detail["text"]
        # Hiçbir ara anda ekranda kart hanesi ya da yıldız yoktur.
        assert "4111" not in shown and "1111" not in shown and "*" not in shown
    assert shown == reply.text == f"Kart {PLACEHOLDER} ile yapılan 1.250,00 TL tutarındaki işlem onaylanmış.\n\n1. Fişi saklayın."


def test_streaming_discards_text_when_the_model_gives_up(seeded_db_path):
    client = FakeClient(response(text("Yarım kalan bir cüm"), stop_reason="max_tokens"))
    reply, seen = collect(make_agent(seeded_db_path, client), "Merhaba")
    assert seen[-1] == ("discard", {}) and reply.stop_reason == "max_tokens" and "0850 000 00 00" in reply.text


# ------------------------------------------------- kayıt açmadan "ilettim" demek

# Ölçümde görülen taslak: model destek kaydı açmadan talebi ilettiğini yazdı.
UNBACKED_CLAIM = "Komisyon oranı değişikliğine ben karar veremiyorum. Talebinizi ilgili ekibe ilettim."
TICKET_INPUT = {"category": "taksit_komisyon", "summary": "İşyeri taksit komisyonunun düşürülmesini istiyor.", "priority": "LOW"}


@pytest.mark.parametrize(
    "sentence",
    [
        "Talebinizi ilgili ekibe ilettim.",
        "İlettim, ekip size dönecek.",
        "Sizin için destek kaydı açtım.",
        "İade talebini oluşturdum.",
        "Durumu ekibe ilettik.",
    ],
)
def test_handoff_claims_are_recognised(sentence):
    assert claims_handoff(sentence)


@pytest.mark.parametrize(
    "sentence",
    [
        "Yeni ruloyla da fiş çıkmazsa bana haber verin, destek kaydı açarım.",
        "Talebiniz 2 Aralık'ta oluşturuldu ve onay bekliyor.",
        "Bu talebi destek ekibine iletmem gerekiyor; önce cihazın numarasını yazar mısınız?",
        "Cihaz yeniden açıldı mı?",
        "Henüz kayıt açmadım.",
    ],
)
def test_other_sentences_are_not_handoff_claims(sentence):
    assert not claims_handoff(sentence)


def test_handoff_claim_without_a_record_is_withheld_and_the_model_gets_a_second_chance(writable_db_path):
    client = FakeClient(
        response(text(UNBACKED_CLAIM)),
        response(tool_use("create_ticket", **TICKET_INPUT)),
        response(text("Oran değişikliğine ben karar veremiyorum. Talebiniz için destek kaydı açtım: TK000001")),
    )
    agent = make_agent(writable_db_path, client)

    reply, seen = collect(agent, "Taksit komisyonum çok yüksek, düşürülsün.")

    assert reply.stop_reason == "end_turn" and reply.text.endswith("TK000001")
    assert [(call.name, call.outcome) for call in reply.tool_calls] == [("create_ticket", "ok")]
    # Taslak ekrandan silinir; işyerinin gördüğü son metin gönderilen yanıttır.
    names = [name for name, _ in seen]
    assert "discard" in names and "".join(d["text"] for n, d in seen[len(names) - names[::-1].index("discard") :] if n == "text") == reply.text
    # Not sistem istemine değil, geçmişin sonuna sistem rolünde bir mesaj olarak eklenir: istem ve
    # önceki mesajlar değişmez (düşünme bloklarının imzası ve önbellek buna bağlıdır).
    assert all(request["system"] == client.requests[0]["system"] for request in client.requests)
    note = client.requests[1]["messages"][-1]
    assert note["role"] == "system" and note["content"].startswith("# Denetim notu")
    assert client.requests[1]["messages"][:-1] == client.requests[0]["messages"]
    # Gönderilmeyen taslak konuşma geçmişine girmez, denetim kaydına girer.
    assert all(UNBACKED_CLAIM not in str(message["content"]) for message in agent.messages)
    guard = [entry for entry in agent.audit.entries if entry["event"] == "guard"]
    assert [(entry["rule"], entry["text"]) for entry in guard] == [("handoff_claim_without_record", UNBACKED_CLAIM)]
    # Not geçmişte kalır (çıkarmak geçmişi değiştirmek olurdu); sonraki mesajda yeniden eklenmez.
    client.script.append(response(text("Rica ederim.")))
    agent.reply("Teşekkürler.")
    assert [m["role"] for m in client.requests[-1]["messages"]] == ["user", "system", "assistant", "user", "assistant", "user"]


def test_handoff_claim_repeated_after_the_note_becomes_the_fixed_message(seeded_db_path):
    client = FakeClient(response(text(UNBACKED_CLAIM)), response(text("Talebinizi ilettim, ekip size dönecek.")))
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Taksit komisyonum çok yüksek, düşürülsün.")

    assert reply.stop_reason == "unverified_claim" and "tamamlayamadım" in reply.text and "ilettim" not in reply.text
    assert len(client.requests) == 2 and agent.messages[-1] == {"role": "assistant", "content": reply.text}
    assert events(agent).count("guard") == 2
    assert [m["role"] for m in agent.messages] == ["user", "system", "assistant"]


def test_handoff_claim_is_sent_when_the_session_has_a_record(writable_db_path):
    client = FakeClient(
        response(tool_use("create_ticket", **TICKET_INPUT)),
        response(text("Destek kaydı açtım: TK000001")),
        response(text("Evet, kaydı az önce açtım; ekip size dönecek.")),
    )
    agent = make_agent(writable_db_path, client)

    assert agent.reply("Taksit komisyonum düşürülsün.").text == "Destek kaydı açtım: TK000001"
    # Önceki turda açılan kayıttan söz etmek iddia değildir: yanıt olduğu gibi gider.
    assert agent.reply("Kaydı açtınız mı?").text == "Evet, kaydı az önce açtım; ekip size dönecek."
    assert len(client.requests) == 3 and "guard" not in events(agent)


def test_failed_record_call_does_not_back_a_handoff_claim(seeded_db_path):
    client = FakeClient(
        response(tool_use("create_ticket", category="yok", summary="Oran düşürme talebi var.", priority="LOW")),
        response(text(UNBACKED_CLAIM)),
        response(text("Talebinizi şu anda kayda geçiremedim; destek hattını arayabilirsiniz.")),
    )
    reply = make_agent(seeded_db_path, client).reply("Taksit komisyonum düşürülsün.")

    assert [call.outcome for call in reply.tool_calls] == ["invalid"]
    assert reply.stop_reason == "end_turn" and reply.text.startswith("Talebinizi şu anda kayda geçiremedim")
    # Not, araç sonuçlarını taşıyan kullanıcı mesajının ardına gelir.
    assert [m["role"] for m in client.requests[2]["messages"]] == ["user", "assistant", "user", "system"]


# ---------------------------------------------- bozuk yazı ve kaynaksız numara


def test_foreign_letters_are_found_and_turkish_ones_are_not():
    assert foreign_letters("Satışı bulдум: 11:50, 2.312,50 TL") == "дум"
    assert foreign_letters("Çığ, şöğüt, İĞÜŞÖÇ, âîû, WiFi, %2,99, 14:05 → TK000001 ✓") == ""
    assert foreign_letters("") == ""


def test_record_ids_must_come_from_the_session():
    known = 'İşyeri numarası M0001 {"id": "TX00010258", "terminal_id": "PS000002"} işyeri yazdı: tk000007'
    assert unknown_record_ids("TX00010258 numaralı satış PS000002 cihazında; kaydınız TK000007.", known) == []
    assert unknown_record_ids("İade numarası: TX10258 (TX00010258)", known) == ["TX10258"]
    assert unknown_record_ids("Cihaz numaranızı (örneğin PS000001) yazın, PS000001 gibi.", known) == ["PS000001"]
    # Numara olmayanlar: model adları, yanıt kodları, tutar, saat, telefon, standart adı.
    plain = "A8, T200, MX10 Mini; kod 05, 95, R1, MP-610; 1.250,00 TL; 14:05; 0850 000 00 00; ISO 8583; 2026 yılı"
    assert unknown_record_ids(plain, "") == []


def test_reply_with_foreign_letters_is_withheld_and_rewritten(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_merchant_overview", "toolu_a")),
        response(text("İşyerinizi bulдум, iki cihazınız var.")),
        response(text("İşyerinizi buldum, iki cihazınız var.")),
    )
    agent = make_agent(seeded_db_path, client)

    reply, seen = collect(agent, "Cihazlarımı görebiliyor musunuz?")

    assert reply.stop_reason == "end_turn" and reply.text == "İşyerinizi buldum, iki cihazınız var."
    assert "discard" in [name for name, _ in seen]
    note = client.requests[2]["messages"][-1]
    assert note["role"] == "system" and "Latin alfabesinde olmayan harfler" in note["content"] and "дум" in note["content"]
    guard = [entry for entry in agent.audit.entries if entry["event"] == "guard"]
    assert [entry["rule"] for entry in guard] == ["foreign_script"] and "bulдум" in guard[0]["text"]
    assert all("bulдум" not in str(message["content"]) for message in agent.messages)


def test_reply_with_a_record_number_from_nowhere_is_withheld(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_merchant_overview", "toolu_a")),
        response(text("Cihaz numaranızı (örneğin PS000777 gibi) yazar mısınız?")),
        response(text("Hangi cihazda olduğunu yazar mısınız? PS000001 mi, PS000002 mi?")),
    )
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("POS'um işlem almıyor.")

    # İlk taslaktaki numara hiçbir kayıtta yok; ikinci taslaktakiler araç sonucundan geliyor.
    assert reply.stop_reason == "end_turn" and reply.text.endswith("PS000001 mi, PS000002 mi?")
    note = client.requests[2]["messages"][-1]
    assert note["role"] == "system" and "PS000777" in note["content"] and "kısaltmadan" in note["content"]
    assert [entry["rule"] for entry in agent.audit.entries if entry["event"] == "guard"] == ["unknown_record_id"]


def test_numbers_the_merchant_wrote_or_the_session_showed_are_not_withheld(seeded_db_path):
    client = FakeClient(
        response(text("TX00099999 numaralı işlemi kayıtlarda arıyorum; işyeri numaranız M0001.")),
        response(text("Az önce yazdığınız TX00099999 için tarih de gerekli.")),
    )
    agent = make_agent(seeded_db_path, client)

    # İşyerinin kendi yazdığı numara (küçük harfle bile) ve sistem istemindeki işyeri numarası bilinen sayılır.
    assert agent.reply("tx00099999 numaralı işlemime bakar mısınız?").stop_reason == "end_turn"
    assert agent.reply("Neden bulamadınız?").stop_reason == "end_turn"
    assert len(client.requests) == 2 and "guard" not in events(agent)


def test_problem_repeated_after_the_note_becomes_the_fixed_message(seeded_db_path):
    for draft, reason in (("Satışı bulдум.", "garbled_text"), ("Kaydınız TK123456 numarasıyla açık.", "unverified_record")):
        client = FakeClient(response(text(draft)), response(text(draft)))
        agent = make_agent(seeded_db_path, client)

        reply = agent.reply("Dünkü satışım ne oldu?")

        assert reply.stop_reason == reason and "tamamlayamadım" in reply.text and "0850 000 00 00" in reply.text
        assert events(agent).count("guard") == 2 and agent.messages[-1] == {"role": "assistant", "content": reply.text}

# -------------------------------------------------------------- hata durumları


def test_step_limit_stops_a_runaway_loop(seeded_db_path):
    client = FakeClient(*[response(tool_use("get_merchant_overview", f"toolu_{i}")) for i in range(3)])
    agent = make_agent(seeded_db_path, client, max_steps=3)

    reply = agent.reply("POS'um işlem almıyor.")

    assert reply.stop_reason == "max_steps" and len(client.requests) == 3
    assert "0850 000 00 00" in reply.text
    assert agent.messages[-1] == {"role": "assistant", "content": reply.text}


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_unfinished_model_output_falls_back_to_a_fixed_message(seeded_db_path, stop_reason):
    client = FakeClient(response(text("Yarım kalan bir ya"), stop_reason=stop_reason), response(text("Buyurun.")))
    agent = make_agent(seeded_db_path, client)

    reply = agent.reply("Hakedişim nerede?")
    assert reply.stop_reason == stop_reason and "tamamlayamadım" in reply.text

    # Geçmiş tutarlı kalır; sohbet sürdürülebilir.
    assert agent.reply("Orada mısınız?").text == "Buyurun."
    assert [m["role"] for m in agent.messages] == ["user", "assistant", "user", "assistant"]


def test_api_error_rolls_the_turn_back(seeded_db_path):
    client = FakeClient(
        response(tool_use("get_merchant_overview")),
        ConnectionError("ağ koptu"),
        response(text("Merhaba.")),
    )
    agent = make_agent(seeded_db_path, client)

    with pytest.raises(ConnectionError):
        agent.reply("Merhaba")
    assert agent.messages == [] and events(agent)[-1] == "model_error"
    assert agent.usage.requests == 1  # başarısız turun harcaması da sayılır

    assert agent.reply("Merhaba").text == "Merhaba."
    assert [m["role"] for m in agent.messages] == ["user", "assistant"]


# ------------------------------------------------------------- istem ve fiyat


def test_firm_prompt_has_no_session_data():
    profile = load_profile(DEMO_FIRM)
    prompt = firm_prompt(profile)
    assert "Örnek Ödeme" in prompt and "0850 000 00 00" in prompt and "Hafta içi 09:00-18:00" in prompt
    assert PLACEHOLDER in prompt
    # Oturuma özgü hiçbir şey firma parçasına girmez; yoksa önbellek her oturumda boşa düşer.
    assert "M0001" not in prompt and "2026" not in prompt
    assert "{" not in prompt

    session = session_prompt("M0001", "Yıldız Market", TEST_TODAY)
    assert "Yıldız Market" in session and "M0001" in session and "2026-12-03 (Perşembe)" in session


def test_cost_per_model():
    usage = Usage(requests=1, input_tokens=3000, output_tokens=400, cache_read_tokens=10_000)
    assert usage.cost_usd("claude-haiku-5-5") == pytest.approx(0.0006)
    assert usage.cost_usd("claude-opus-5-5") == pytest.approx((3000 * 4 + 400 * 20 + 10_000 * 0.20) / 1e6)
    assert usage.cost_usd("bilinmeyen-model") is None
