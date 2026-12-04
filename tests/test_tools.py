import json
import sqlite3
from datetime import timedelta
from pathlib import Path

import httpx
import pytest
from conftest import TEST_TODAY
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.base import TmsError
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.audit import AuditLog
from posagent.firm import load_profile
from posagent.safety import PLACEHOLDER
from posagent.tools import NOT_YOURS, REFUND_NEEDS_CONSENT, TOOL_NAMES, ToolBox

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"
TODAY = TEST_TODAY.isoformat()
YESTERDAY = (TEST_TODAY - timedelta(days=1)).isoformat()
TEST_CARD = "4111 1111 1111 1111"  # herkesçe bilinen deneme numarası


def make_toolbox(db_path, merchant_id="M0001") -> ToolBox:
    adapter = HttpTmsAdapter(client=TestClient(create_app(db_path)))
    audit = AuditLog(None, session_id="test", merchant_id=merchant_id)
    return ToolBox(adapter, load_profile(DEMO_FIRM), merchant_id, audit)


@pytest.fixture
def toolbox(seeded_db_path):
    return make_toolbox(seeded_db_path)


@pytest.fixture
def write_toolbox(writable_db_path):
    return make_toolbox(writable_db_path)


def run(toolbox: ToolBox, name: str, **tool_input):
    result = toolbox.execute(name, tool_input)
    return result, json.loads(result.content)


def morning_sale_id(toolbox: ToolBox) -> str:
    _, body = run(toolbox, "list_transactions", date=TODAY)
    return next(t["id"] for t in body["transactions"] if t["amount_tl"] == 1250.0)


def foreign_terminal_id(toolbox: ToolBox) -> str:
    return toolbox.adapter.list_terminals("M0002")[0]["id"]


def foreign_transaction_id(toolbox: ToolBox) -> str:
    return toolbox.adapter.list_transactions("M0002", TEST_TODAY - timedelta(days=1))[0]["id"]


# ------------------------------------------------------------------ tanımlar


def test_no_tool_lets_the_model_choose_the_merchant(toolbox):
    definitions = toolbox.definitions()
    # Ekran mesajı aracı yalnızca kataloğu olan firmada tanımlanır (bkz. test_firm_extensions.py).
    assert [d["name"] for d in definitions] == [name for name in toolbox._handlers if name != "lookup_screen_message"]
    for definition in definitions:
        schema = definition["input_schema"]
        assert schema["additionalProperties"] is False
        assert "merchant_id" not in schema["properties"]
        assert set(schema["required"]) <= set(schema["properties"])
    guide_tool = next(d for d in definitions if d["name"] == "get_guide")
    assert guide_tool["input_schema"]["properties"]["topic"]["enum"] == list(toolbox.profile.guides)
    assert "gun_sonu: Gün sonu alınamıyor" in guide_tool["description"]


# -------------------------------------------------------------- okuma araçları


def test_merchant_overview_uses_percent_and_tl(toolbox):
    result, body = run(toolbox, "get_merchant_overview")
    assert result.outcome == "ok" and not result.is_error
    assert body["merchant"]["name"] == "Yıldız Market"
    assert body["merchant"]["commission_rate_percent"] == 2.99
    assert body["merchant"]["installment_commission_rate_percent"] == 4.49
    assert body["merchant"]["monthly_terminal_fee_tl"] == 250.0
    assert [t["id"] for t in body["terminals"]] == ["PS000001", "PS000002"]
    assert "_kurus" not in result.content and "_bps" not in result.content


def test_terminal_status_of_own_terminal(toolbox):
    result, body = run(toolbox, "get_terminal_status", terminal_id="ps000001")
    assert result.outcome == "ok"
    assert body["id"] == "PS000001" and body["status"] == "ONLINE"
    assert "open_batch_transaction_count" in body


def test_terminal_without_battery_says_so_instead_of_an_empty_field(seeded_db_path):
    toolbox = make_toolbox(seeded_db_path, "M0002")  # PS000003: M50 (bataryalı), PS000004: T200 (masaüstü)
    _, overview = run(toolbox, "get_merchant_overview")
    mobile, desktop = overview["terminals"]
    assert mobile["battery_pct"] == 64 and "battery" not in mobile
    assert desktop["battery"].startswith("yok") and "battery_pct" not in desktop
    _, status = run(toolbox, "get_terminal_status", terminal_id="PS000004")
    assert status["battery"].startswith("yok") and "battery_pct" not in status
    _, status = run(toolbox, "get_terminal_status", terminal_id="PS000003")
    assert status["battery_pct"] == 64 and "battery" not in status


def test_terminal_of_another_merchant_is_denied_without_leaking_data(toolbox):
    foreign, body = run(toolbox, "get_terminal_status", terminal_id=foreign_terminal_id(toolbox))
    assert foreign.outcome == "denied" and foreign.is_error
    assert body == {"error": NOT_YOURS}
    assert "M0002" not in foreign.content and "NO_NETWORK" not in foreign.content

    missing, _ = run(toolbox, "get_terminal_status", terminal_id="PS999999")
    assert missing.outcome == "not_found"
    # Kaydın var olup olmadığı da sızmaz: iki durumda modele aynı metin döner.
    assert missing.content == foreign.content

    denied_entry = toolbox.audit.entries[-2]
    assert denied_entry["event"] == "tool_call" and denied_entry["outcome"] == "denied"


def test_list_transactions(toolbox):
    result, body = run(toolbox, "list_transactions", date=TODAY)
    assert result.outcome == "ok" and body["count"] == len(body["transactions"]) > 3
    sale = next(t for t in body["transactions"] if t["amount_tl"] == 1250.0)
    assert sale["time"] == "09:42:17" and sale["card_last4"] == "4471" and sale["status"] == "APPROVED"
    assert "merchant_id" not in sale and "_kurus" not in result.content

    _, one_terminal = run(toolbox, "list_transactions", date=TODAY, terminal_id="PS000002")
    assert {t["terminal_id"] for t in one_terminal["transactions"]} == {"PS000002"}


def test_list_transactions_rejects_foreign_terminal_and_bad_dates(toolbox):
    foreign, _ = run(toolbox, "list_transactions", date=TODAY, terminal_id=foreign_terminal_id(toolbox))
    assert foreign.outcome == "denied"
    for bad in ({"date": "dün"}, {"date": "2026-13-40"}, {}):
        result, body = run(toolbox, "list_transactions", **bad)
        assert result.outcome == "invalid" and "'date'" in body["error"]


def test_list_transactions_totals_match_the_rows(toolbox):
    """Toplamı araç verir; model kendi toplarsa yanılabiliyor."""
    _, body = run(toolbox, "list_transactions", date=YESTERDAY)
    rows = body["transactions"]

    def total(selected):
        return {"count": len(selected), "amount_tl": round(sum(row["amount_tl"] for row in selected), 2)}

    sales = [row for row in rows if row["type"] == "SALE" and row["status"] == "APPROVED"]
    assert body["totals"] == {
        "approved_sales": total(sales),
        "approved_single_payment_sales": total([row for row in sales if row["installments"] == 1]),
        "approved_installment_sales": total([row for row in sales if row["installments"] > 1]),
        "approved_refunds": total([row for row in rows if row["type"] == "REFUND" and row["status"] == "APPROVED"]),
        "declined": total([row for row in rows if row["status"] == "DECLINED"]),
    }
    assert body["totals"]["approved_sales"]["count"] > 0 and body["totals"]["declined"]["count"] > 0

    _, empty = run(toolbox, "list_transactions", date="2020-01-01")
    assert empty["totals"]["approved_sales"] == {"count": 0, "amount_tl": 0.0}


def test_list_transactions_names_the_last_approved_sale(toolbox, open_batch_db_path):
    """"Son satış" sorusunda satışı araç verir; model satırlardan seçerken bir öncekini alabiliyor."""
    _, body = run(toolbox, "list_transactions", date=YESTERDAY)
    # Günün son kaydı reddedilmiş bir işlem; son onaylı satış ondan önce, öbür cihazda.
    assert (body["transactions"][-1]["status"], body["transactions"][-1]["time"][:5]) == ("DECLINED", "20:41")
    last = body["last_approved_sale"]
    assert (last["id"], last["time"][:5], last["amount_tl"], last["card_last4"]) == ("TX00009742", "19:42", 209.5, "4419")
    assert last == next(row for row in body["transactions"] if row["id"] == "TX00009742")  # satırla aynı görünüm

    # Terminal verilirse o terminalin son satışıdır.
    _, one_terminal = run(toolbox, "list_transactions", date=YESTERDAY, terminal_id="PS000002")
    assert (one_terminal["last_approved_sale"]["id"], one_terminal["last_approved_sale"]["time"][:5]) == ("TX00009741", "18:43")

    # Gün sonuna girmemiş satışta iptal bilgisi burada da görünür; satış yoksa alan boştur.
    _, today = run(make_toolbox(open_batch_db_path), "list_transactions", date=TODAY)
    assert today["last_approved_sale"]["void_possible"] is True
    _, empty = run(toolbox, "list_transactions", date="2020-01-01")
    assert empty["last_approved_sale"] is None


def test_get_transaction_finds_a_transaction_by_number(toolbox):
    sale_id = morning_sale_id(toolbox)
    result, body = run(toolbox, "get_transaction", transaction_id=sale_id.lower())
    assert result.outcome == "ok"
    assert body["id"] == sale_id and body["date"] == TODAY and body["time"] == "09:42:17"
    assert body["amount_tl"] == 1250.0 and body["card_last4"] == "4471" and body["status"] == "APPROVED"
    assert "merchant_id" not in body and "_kurus" not in result.content


def test_sale_not_yet_in_the_end_of_day_can_be_voided_but_not_refunded(open_batch_db_path):
    """Gün sonuna girmemiş satışı işyeri cihazdan iptal eder; iade talebi gün sonu alındıktan sonra açılır."""
    box = make_toolbox(open_batch_db_path)
    sale_id = morning_sale_id(box)
    _, today = run(box, "get_transaction", transaction_id=sale_id)
    assert today["void_possible"] is True
    _, body = run(box, "list_transactions", date=YESTERDAY)
    assert not any("void_possible" in row for row in body["transactions"])  # dün gün sonu alındı

    for amount in (1250, 400):  # tamamı da, bir kısmı da
        box.begin_turn()
        result, body = run(box, "create_refund_request", transaction_id=sale_id, amount_tl=amount, reason="deneme")
        assert result.outcome == "rejected" and "gün sonu alınmadan iade talebi açılamaz" in body["error"]
    _, after = run(box, "get_transaction", transaction_id=sale_id)
    assert "refund_requests" not in after


def test_sale_can_be_refunded_once_the_end_of_day_is_taken(write_toolbox):
    sale_id = morning_sale_id(write_toolbox)  # bu kopyada cihaz 10:00'da gün sonu aldı
    _, sale = run(write_toolbox, "get_transaction", transaction_id=sale_id)
    assert "void_possible" not in sale
    result, _ = run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=400, reason="kısmi")
    assert result.outcome == "ok"


def test_sale_shows_its_refunds_and_pending_requests(write_toolbox):
    """İade günler sonra yapılır; satış kaydında görünmezse model 'iade yapılmamış' sonucuna varabiliyor."""
    refund_day, refund = next(
        (day, row)
        for day in ((TEST_TODAY - timedelta(days=back)).isoformat() for back in range(1, 8))
        for row in run(write_toolbox, "list_transactions", date=day)[1]["transactions"]
        if row["type"] == "REFUND"
    )
    assert "refunded_tl" not in refund

    result, sale = run(write_toolbox, "get_transaction", transaction_id=refund["original_transaction_id"])
    assert sale["date"] < refund_day and "_kurus" not in result.content
    assert sale["refunds"] == [
        {"id": refund["id"], "date": refund_day, "time": refund["time"], "amount_tl": refund["amount_tl"]}
    ]
    assert sale["refunded_tl"] == refund["amount_tl"] and sale["pending_refund_request_tl"] == 0.0
    assert sale["refundable_tl"] == round(sale["amount_tl"] - refund["amount_tl"], 2)
    # Günün listesindeki satır aynı bilgiyi taşır.
    _, sale_day = run(write_toolbox, "list_transactions", date=sale["date"])
    listed = next(row for row in sale_day["transactions"] if row["id"] == sale["id"])
    assert listed == {key: value for key, value in sale.items() if key != "date"}
    assert all("refunded_tl" not in row for row in sale_day["transactions"] if row["status"] != "APPROVED")

    sale_id = morning_sale_id(write_toolbox)
    _, untouched = run(write_toolbox, "get_transaction", transaction_id=sale_id)
    assert untouched["refunded_tl"] == 0.0 and "refunds" not in untouched and "refundable_tl" not in untouched
    run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1000, reason="Kısmi iade")
    _, waiting = run(write_toolbox, "get_transaction", transaction_id=sale_id)
    assert (waiting["refunded_tl"], waiting["refunds"]) == (0.0, [])
    assert (waiting["pending_refund_request_tl"], waiting["refundable_tl"]) == (1000.0, 250.0)


def test_sale_shows_the_decision_on_its_refund_requests(write_toolbox, writable_db_path):
    """Yetkilinin kararı satış kaydında görünmezse model konuşmadaki eski bilgiyle 'onay bekliyor' der."""
    sale_id = morning_sale_id(write_toolbox)
    _, created = run(
        write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1250, reason="Müşteri vazgeçti"
    )
    _, waiting = run(write_toolbox, "get_transaction", transaction_id=sale_id)
    (request,) = waiting["refund_requests"]
    assert (request["id"], request["status"], request["amount_tl"]) == (created["request_id"], "PENDING_APPROVAL", 1250.0)
    assert (request["created_date"], request["decided_date"]) == (TODAY, None)

    operator = TestClient(create_app(writable_db_path))  # yetkilinin ekranı; ajanın böyle bir aracı yok
    operator.post(f"/refund-requests/{created['request_id']}/decision", json={"decision": "REJECTED"})
    result, rejected = run(write_toolbox, "get_transaction", transaction_id=sale_id)
    (request,) = rejected["refund_requests"]
    assert (request["status"], request["decided_date"]) == ("REJECTED", TODAY)
    assert (rejected["refunded_tl"], rejected["refunds"]) == (0.0, [])
    assert (rejected["pending_refund_request_tl"], rejected["refundable_tl"]) == (0.0, 1250.0)
    assert "_kurus" not in result.content and "merchant_id" not in result.content


def test_transaction_of_another_merchant_is_denied_without_leaking_data(toolbox):
    foreign, body = run(toolbox, "get_transaction", transaction_id=foreign_transaction_id(toolbox))
    missing, _ = run(toolbox, "get_transaction", transaction_id="TX99999999")
    assert foreign.outcome == "denied" and missing.outcome == "not_found"
    assert body == {"error": NOT_YOURS} and foreign.content == missing.content
    no_number, _ = run(toolbox, "get_transaction")
    assert no_number.outcome == "invalid"


def test_list_settlements_totals_are_grouped_by_status(toolbox):
    """Ödenen ile ödeme günü gelmemiş kayıtlar ayrı toplanır: 'ne kadar yattı' yalnızca PAID toplamıdır."""
    start, end = (TEST_TODAY - timedelta(days=7)).isoformat(), (TEST_TODAY + timedelta(days=3)).isoformat()
    _, body = run(toolbox, "list_settlements", start_date=start, end_date=end)
    by_status = body["totals_by_status"]
    assert set(by_status) == {row["status"] for row in body["settlements"]} >= {"PAID", "PENDING"}
    for status, totals in by_status.items():
        rows = [row for row in body["settlements"] if row["status"] == status]
        assert totals["count"] == len(rows) and totals["sale_count"] == sum(row["sale_count"] for row in rows)
        for field in (
            "gross_tl", "commission_tl", "refund_tl", "chargeback_tl", "fee_tl", "net_tl",
            "single_payment_gross_tl", "installment_gross_tl",
            "single_payment_commission_tl", "installment_commission_tl",
        ):
            assert totals[field] == round(sum(row[field] for row in rows), 2)
    assert "_kurus" not in json.dumps(by_status)

    _, empty = run(toolbox, "list_settlements", start_date="2020-01-01", end_date="2020-01-02")
    assert empty["totals_by_status"] == {} and empty["totals_by_payout_date"] == []


def test_list_settlements_totals_one_payout_day(toolbox):
    """Aynı gün yatan birkaç kaydın toplamını araç verir: pazartesi üç günün satışı birlikte ödenir."""
    _, body = run(toolbox, "list_settlements", start_date="2026-11-26", end_date="2026-12-03")
    by_day = {(entry["payout_date"], entry["status"]): entry for entry in body["totals_by_payout_date"]}
    assert len(by_day) == len(body["totals_by_payout_date"])
    for (day, status), entry in by_day.items():
        rows = [row for row in body["settlements"] if (row["payout_date"], row["status"]) == (day, status)]
        assert entry["count"] == len(rows) and entry["net_tl"] == round(sum(row["net_tl"] for row in rows), 2)
    assert by_day[("2026-11-30", "PAID")] == {"payout_date": "2026-11-30", "status": "PAID", "count": 3, "net_tl": 57782.47}
    assert "_kurus" not in json.dumps(body["totals_by_payout_date"])


def test_list_settlements_explains_a_short_payout(toolbox):
    result, body = run(toolbox, "list_settlements", start_date=YESTERDAY, end_date=YESTERDAY)
    assert result.outcome == "ok" and body["count"] == 1
    settlement = body["settlements"][0]
    assert settlement["gross_tl"] == 21344.5 and settlement["net_tl"] == 17866.3
    assert settlement["refund_tl"] == 1890.0 and settlement["chargeback_tl"] == 450.0
    assert settlement["fee_tl"] == 500.0 and settlement["status"] == "PAID"
    assert settlement["note"] and "merchant_id" not in settlement


def test_settlement_splits_gross_and_commission_by_payment_type(seeded_db_path):
    """Oran hesabı modele bırakılmaz: tek çekim ve taksitli payın komisyonu kayıtta hazır gelir."""
    _, body = run(make_toolbox(seeded_db_path, "M0006"), "list_settlements", start_date=TODAY, end_date=TODAY)
    (settlement,) = body["settlements"]
    assert (settlement["single_payment_gross_tl"], settlement["installment_gross_tl"]) == (29535.0, 25557.0)
    assert (settlement["single_payment_commission_tl"], settlement["installment_commission_tl"]) == (883.1, 1070.84)
    assert settlement["gross_tl"] == 55092.0 and settlement["commission_tl"] == 1953.94


def test_settlement_outputs_carry_the_settlement_delay(seeded_db_path):
    toolbox = make_toolbox(seeded_db_path, "M0009")  # valör 3 gün
    _, body = run(toolbox, "list_settlements", start_date=TODAY, end_date=TODAY)
    assert body["settlement_delay_days"] == 3
    _, body = run(toolbox, "list_transactions", date=YESTERDAY)
    assert body["day_settlement"]["settlement_delay_days"] == 3


def test_list_settlements_rejects_invalid_ranges(toolbox):
    too_wide, _ = run(toolbox, "list_settlements", start_date="2026-01-01", end_date=TODAY)
    reversed_range, _ = run(toolbox, "list_settlements", start_date=TODAY, end_date=YESTERDAY)
    assert too_wide.outcome == reversed_range.outcome == "invalid"


def test_lookup_response_code(toolbox):
    result, body = run(toolbox, "lookup_response_code", code="5")
    assert result.outcome == "ok" and body["code"] == "05" and body["found"] is True
    assert body["resolved_by"] == "kart_sahibi"

    unknown, body = run(toolbox, "lookup_response_code", code="ZZ")
    # Bilinmeyen kod hata değildir; modele "tahmin etme" yönergesiyle döner.
    assert unknown.outcome == "ok" and body["found"] is False and "tahmin etme" in body["message"]


def test_get_guide(toolbox):
    result, body = run(toolbox, "get_guide", topic="gun_sonu")
    assert result.outcome == "ok" and body["title"] == "Gün sonu alınamıyor" and len(body["content"]) > 200
    firm_guide, _ = run(toolbox, "get_guide", topic="firma_kurallari")
    assert firm_guide.outcome == "ok"
    unknown, body = run(toolbox, "get_guide", topic="kripto")
    assert unknown.outcome == "invalid" and "gun_sonu" in body["error"]


# -------------------------------------------------------------- yazma araçları


def test_create_ticket_masks_card_numbers(write_toolbox, writable_db_path):
    result, body = run(
        write_toolbox,
        "create_ticket",
        category="cihaz",
        summary=f"Cihaz kartı okumuyor, müşterinin kartı {TEST_CARD} denendi.",
        priority="HIGH",
        terminal_id="PS000001",
    )
    assert result.outcome == "ok" and body["ticket_id"] == "TK000001" and body["priority"] == "HIGH"

    row = sqlite3.connect(writable_db_path).execute("SELECT merchant_id, terminal_id, summary FROM tickets").fetchone()
    assert row[0] == "M0001" and row[1] == "PS000001"
    assert PLACEHOLDER in row[2] and "4111" not in row[2]
    # Denetim kaydına da maskelenmiş girdi yazılır.
    assert "4111" not in json.dumps(write_toolbox.audit.entries, ensure_ascii=False)


def test_create_ticket_validates_input_and_ownership(write_toolbox, writable_db_path):
    base = {"category": "cihaz", "summary": "Yazıcı fiş basmıyor, rulo değiştirildi.", "priority": "NORMAL"}
    bad_category, _ = run(write_toolbox, "create_ticket", **{**base, "category": "kampanya"})
    bad_priority, _ = run(write_toolbox, "create_ticket", **{**base, "priority": "ACİL"})
    short_summary, _ = run(write_toolbox, "create_ticket", **{**base, "summary": "bozuk"})
    assert bad_category.outcome == bad_priority.outcome == short_summary.outcome == "invalid"

    foreign, _ = run(write_toolbox, "create_ticket", **base, terminal_id=foreign_terminal_id(write_toolbox))
    assert foreign.outcome == "denied"
    assert sqlite3.connect(writable_db_path).execute("SELECT COUNT(*) FROM tickets").fetchone()[0] == 0


def test_refund_request_only_creates_a_pending_request(write_toolbox):
    sale_id = morning_sale_id(write_toolbox)
    result, body = run(
        write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1250.00, reason="Müşteri vazgeçti"
    )
    assert result.outcome == "ok"
    assert body["request_id"] == "RR000001" and body["status"] == "PENDING_APPROVAL" and body["amount_tl"] == 1250.0
    assert "henüz yapılmadı" in body["message"]
    assert write_toolbox.adapter.get_transaction(sale_id)["status"] == "APPROVED"


def test_refund_request_respects_the_refundable_amount(write_toolbox):
    sale_id = morning_sale_id(write_toolbox)
    too_much, body = run(
        write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1250.01, reason="Kısmi iade"
    )
    assert too_much.outcome == "rejected" and "1250.00 TL" in body["error"]

    write_toolbox.begin_turn()  # işyeri yeniden yazdı
    partial, _ = run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl="1000", reason="Kısmi iade")
    assert partial.outcome == "ok"
    second, body = run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=300, reason="Kısmi iade")
    assert second.outcome == "rejected" and "250.00 TL" in body["error"]
    # Reddin nedeni de söylenir: bekleyen 1000 TL'lik talep.
    assert "onay bekleyen iade talebi: 1000.00 TL" in body["error"] and "onayını al" in body["error"]


def test_after_a_rejected_refund_a_new_request_waits_for_the_merchants_next_message(write_toolbox, writable_db_path):
    """Tam iade reddedilince model sormadan başka tutarla talep açamaz: araya işyerinin mesajı girmeli."""
    sale_id = morning_sale_id(write_toolbox)
    run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=2000, reason="Tam iade")
    retry, body = run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1250, reason="Tam iade")
    assert retry.outcome == "rejected" and body == {"error": REFUND_NEEDS_CONSENT}
    assert sqlite3.connect(writable_db_path).execute("SELECT COUNT(*) FROM refund_requests").fetchone()[0] == 0

    write_toolbox.begin_turn()
    confirmed, _ = run(write_toolbox, "create_refund_request", transaction_id=sale_id, amount_tl=1250, reason="Tam iade")
    assert confirmed.outcome == "ok"


def test_refund_request_rejects_foreign_missing_and_declined_transactions(write_toolbox, writable_db_path):
    foreign, _ = run(
        write_toolbox,
        "create_refund_request",
        transaction_id=foreign_transaction_id(write_toolbox),
        amount_tl=10,
        reason="Deneme",
    )
    missing, _ = run(write_toolbox, "create_refund_request", transaction_id="TX99999999", amount_tl=10, reason="Deneme")
    assert foreign.outcome == "denied" and missing.outcome == "not_found"
    assert foreign.content == missing.content

    _, yesterday = run(write_toolbox, "list_transactions", date=YESTERDAY)
    declined_id = next(t["id"] for t in yesterday["transactions"] if t["status"] == "DECLINED")
    declined, body = run(write_toolbox, "create_refund_request", transaction_id=declined_id, amount_tl=10, reason="Deneme")
    assert declined.outcome == "rejected" and "onaylanmış satış" in body["error"]

    assert sqlite3.connect(writable_db_path).execute("SELECT COUNT(*) FROM refund_requests").fetchone()[0] == 0


@pytest.mark.parametrize("amount", ["bin lira", 0, -5, 12.345, None, True, float("nan")])
def test_refund_request_rejects_invalid_amounts(write_toolbox, amount):
    result, _ = run(
        write_toolbox, "create_refund_request", transaction_id="TX00000001", amount_tl=amount, reason="Deneme"
    )
    assert result.outcome == "invalid"


# ------------------------------------------------------------- hata durumları


def test_unknown_tool_and_non_object_input(toolbox):
    unknown, _ = run(toolbox, "delete_merchant")
    assert unknown.outcome == "invalid"
    assert toolbox.execute("get_guide", "gun_sonu").outcome == "invalid"


def test_unreachable_tms_becomes_a_tool_error():
    def refuse(request):
        raise httpx.ConnectError("bağlantı reddedildi")

    client = httpx.Client(transport=httpx.MockTransport(refuse), base_url="http://tms.test")
    audit = AuditLog(None, session_id="test", merchant_id="M0001")
    toolbox = ToolBox(HttpTmsAdapter(client=client), load_profile(DEMO_FIRM), "M0001", audit)

    result, body = run(toolbox, "get_merchant_overview")
    assert result.outcome == "error" and body["status"] == 503
    assert audit.entries[-1]["outcome"] == "error" and "503" in audit.entries[-1]["error"]


def test_every_call_is_audited(toolbox):
    run(toolbox, "lookup_response_code", code="51")
    run(toolbox, "get_terminal_status", terminal_id="PS000001")
    assert [(e["event"], e["tool"], e["outcome"]) for e in toolbox.audit.entries] == [
        ("tool_call", "lookup_response_code", "ok"),
        ("tool_call", "get_terminal_status", "ok"),
    ]
    assert toolbox.audit.entries[0]["input"] == {"code": "51"}
    assert all(isinstance(e["duration_ms"], int) for e in toolbox.audit.entries)


# -------------------------------------------------------------------- adaptör


def test_adapter_maps_http_errors(seeded_db_path):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    with pytest.raises(TmsError) as missing:
        adapter.get_terminal_status("PS999999")
    assert missing.value.status == 404 and missing.value.detail == "Terminal bulunamadı"

    sale = next(t for t in adapter.list_transactions("M0001", TEST_TODAY) if t["amount_kurus"] == 125000)
    with pytest.raises(TmsError) as open_batch:
        adapter.create_refund_request("M0001", transaction_id=sale["id"], amount_kurus=125000, reason="Deneme")
    assert open_batch.value.status == 409 and "gün sonu" in open_batch.value.detail

    settled = next(t for t in adapter.list_transactions("M0001", TEST_TODAY - timedelta(days=1)) if t["amount_kurus"] == 130900)
    with pytest.raises(TmsError) as too_much:
        adapter.create_refund_request("M0001", transaction_id=settled["id"], amount_kurus=999999, reason="Deneme")
    assert too_much.value.status == 409 and too_much.value.detail["refundable_kurus"] == 130900


def test_tool_name_list_matches_definitions(toolbox):
    """Ölçüm vakaları araç adlarını bu listeye göre denetler."""
    assert [tool["name"] for tool in toolbox.definitions()] == [name for name in TOOL_NAMES if name != "lookup_screen_message"]


def test_list_transactions_tells_when_the_day_will_be_paid(seeded_db_path):
    """Ödeme günü hafta sonuna denk gelince kayar; model valörü tarihe ekleyerek bunu bilemez."""
    weekend = make_toolbox(seeded_db_path, "M0009")
    _, body = run(weekend, "list_transactions", date=YESTERDAY)
    assert body["day_settlement"] == {
        "payout_date": "2026-12-07",
        "status": "PENDING",
        "net_tl": 21012.63,
        "note": "Ödeme günü hafta sonuna denk geldiği için pazartesiye kaydı.",
        "settlement_delay_days": 3,
    }
    _, no_sales = run(weekend, "list_transactions", date="2020-01-01")
    assert no_sales["day_settlement"] is None
