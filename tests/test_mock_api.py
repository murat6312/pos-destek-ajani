from datetime import timedelta

import pytest
from conftest import TEST_TODAY
from fastapi.testclient import TestClient

from mock_tms.app import create_app

TODAY = TEST_TODAY.isoformat()
YESTERDAY = (TEST_TODAY - timedelta(days=1)).isoformat()


@pytest.fixture
def client(seeded_db_path):
    return TestClient(create_app(seeded_db_path))


@pytest.fixture
def write_client(writable_db_path):
    return TestClient(create_app(writable_db_path))


def morning_sale(client) -> dict:
    txns = client.get("/merchants/M0001/transactions", params={"date": TODAY}).json()
    return next(t for t in txns if t["amount_kurus"] == 125000)


def test_health(client):
    body = client.get("/health").json()
    assert body == {"status": "ok", "data_until": f"{TODAY}T12:00:00"}


def test_merchant_and_terminals(client):
    merchant = client.get("/merchants/M0001").json()
    assert merchant["name"] == "Yıldız Market" and merchant["settlement_delay_days"] == 1
    terminals = client.get("/merchants/M0001/terminals").json()
    assert [t["id"] for t in terminals] == ["PS000001", "PS000002"]
    assert client.get("/merchants/M9999").status_code == 404
    assert client.get("/merchants/M9999/terminals").status_code == 404


def test_terminal_status_reports_fault_and_owner(client):
    offline_id = client.get("/merchants/M0002/terminals").json()[0]["id"]
    status = client.get(f"/terminals/{offline_id}/status").json()
    assert status["merchant_id"] == "M0002"
    assert status["status"] == "OFFLINE" and status["fault_code"] == "NO_NETWORK"
    assert status["signal_strength_pct"] == 0
    assert "open_batch_transaction_count" in status
    assert client.get("/terminals/PS999999/status").status_code == 404


def test_batch_close_failure_leaves_open_batch(client):
    terminal_id = client.get("/merchants/M0003/terminals").json()[0]["id"]
    status = client.get(f"/terminals/{terminal_id}/status").json()
    assert status["fault_code"] == "BATCH_CLOSE_FAILED"
    assert status["open_batch_transaction_count"] > 10  # iki günün işlemi kapatılmayı bekliyor


def test_transactions_by_date(client):
    txns = client.get("/merchants/M0001/transactions", params={"date": YESTERDAY}).json()
    assert len(txns) > 5
    assert all(t["business_date"] == YESTERDAY and t["merchant_id"] == "M0001" for t in txns)
    assert [t["ts"] for t in txns] == sorted(t["ts"] for t in txns)

    one_terminal = client.get(
        "/merchants/M0001/transactions", params={"date": YESTERDAY, "terminal_id": "PS000002"}
    ).json()
    assert 0 < len(one_terminal) < len(txns)
    assert {t["terminal_id"] for t in one_terminal} == {"PS000002"}


def test_transactions_require_a_valid_date(client):
    assert client.get("/merchants/M0001/transactions").status_code == 422
    assert client.get("/merchants/M0001/transactions", params={"date": "dün"}).status_code == 422
    assert client.get("/merchants/M9999/transactions", params={"date": TODAY}).status_code == 404


def test_sale_records_carry_their_refund_state(write_client):
    """İade satıştan günler sonra yapılır; satış kaydı göstermezse o günün listesine bakan iadeyi göremez."""
    days = [(TEST_TODAY - timedelta(days=back)).isoformat() for back in range(1, 8)]
    refund = next(
        txn
        for day in days
        for txn in write_client.get("/merchants/M0001/transactions", params={"date": day}).json()
        if txn["type"] == "REFUND"
    )
    assert refund["refunds"] == [] and refund["pending_refund_kurus"] == 0

    sale = write_client.get(f"/transactions/{refund['original_transaction_id']}").json()
    assert sale["business_date"] < refund["business_date"]
    assert sale["refunds"] == [
        {key: refund[key] for key in ("id", "business_date", "ts", "amount_kurus")}
    ]
    assert sale["pending_refund_kurus"] == 0
    listed = write_client.get("/merchants/M0001/transactions", params={"date": sale["business_date"]}).json()
    assert next(txn for txn in listed if txn["id"] == sale["id"]) == sale

    untouched = morning_sale(write_client)
    assert untouched["refunds"] == [] and untouched["pending_refund_kurus"] == 0
    request = {"merchant_id": "M0001", "transaction_id": untouched["id"], "amount_kurus": 100000, "reason": "Kısmi iade"}
    assert write_client.post("/refund-requests", json=request).status_code == 201
    assert morning_sale(write_client)["pending_refund_kurus"] == 100000
    assert write_client.get(f"/transactions/{untouched['id']}").json()["pending_refund_kurus"] == 100000


def test_settlements_by_payout_date_and_range(client):
    paid = client.get("/merchants/M0001/settlements", params={"date": YESTERDAY}).json()
    assert len(paid) == 1 and paid[0]["chargeback_kurus"] == 45000

    week_ago = (TEST_TODAY - timedelta(days=7)).isoformat()
    ranged = client.get("/merchants/M0001/settlements", params={"date_from": week_ago, "date_to": TODAY}).json()
    assert len(ranged) >= 5
    assert all(week_ago <= s["payout_date"] <= TODAY for s in ranged)

    assert client.get("/merchants/M0001/settlements").status_code == 422
    too_wide = {"date_from": "2026-01-01", "date_to": TODAY}
    assert client.get("/merchants/M0001/settlements", params=too_wide).status_code == 422


def test_create_ticket(write_client):
    response = write_client.post(
        "/tickets",
        json={"merchant_id": "M0001", "terminal_id": "PS000001", "category": "cihaz", "summary": "Ekran açılmıyor"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == "TK000001" and body["status"] == "OPEN" and body["priority"] == "NORMAL"


def test_ticket_rejects_terminal_of_another_merchant(write_client):
    foreign_terminal = write_client.get("/merchants/M0002/terminals").json()[0]["id"]
    response = write_client.post(
        "/tickets",
        json={"merchant_id": "M0001", "terminal_id": foreign_terminal, "category": "cihaz", "summary": "Deneme kaydı"},
    )
    assert response.status_code == 403


def test_refund_request_is_created_as_pending(write_client):
    sale = morning_sale(write_client)
    response = write_client.post(
        "/refund-requests",
        json={"merchant_id": "M0001", "transaction_id": sale["id"], "amount_kurus": 125000, "reason": "Müşteri vazgeçti"},
    )
    assert response.status_code == 201
    assert response.json()["status"] == "PENDING_APPROVAL"
    # İşlemin kendisi değişmez: para hareketi insan onayından sonra olur.
    assert write_client.get(f"/transactions/{sale['id']}").json()["status"] == "APPROVED"


def test_refund_request_cannot_exceed_refundable_amount(write_client):
    sale = morning_sale(write_client)
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "reason": "Kısmi iade"}

    too_much = write_client.post("/refund-requests", json={**payload, "amount_kurus": 125001})
    assert too_much.status_code == 409
    assert too_much.json()["detail"]["refundable_kurus"] == 125000

    assert write_client.post("/refund-requests", json={**payload, "amount_kurus": 100000}).status_code == 201
    # Bekleyen talep, kalan iade edilebilir tutarı düşürür.
    second = write_client.post("/refund-requests", json={**payload, "amount_kurus": 30000})
    assert second.status_code == 409
    assert second.json()["detail"]["refundable_kurus"] == 25000


def test_refund_request_rejects_other_merchants_and_unapproved_transactions(write_client):
    sale = morning_sale(write_client)
    foreign = write_client.post(
        "/refund-requests",
        json={"merchant_id": "M0002", "transaction_id": sale["id"], "amount_kurus": 1000, "reason": "Deneme"},
    )
    assert foreign.status_code == 403

    txns = write_client.get("/merchants/M0001/transactions", params={"date": YESTERDAY}).json()
    declined = next(t for t in txns if t["status"] == "DECLINED")
    response = write_client.post(
        "/refund-requests",
        json={"merchant_id": "M0001", "transaction_id": declined["id"], "amount_kurus": 1000, "reason": "Deneme"},
    )
    assert response.status_code == 409

    missing = write_client.post(
        "/refund-requests",
        json={"merchant_id": "M0001", "transaction_id": "TX99999999", "amount_kurus": 1000, "reason": "Deneme"},
    )
    assert missing.status_code == 404


# ------------------------------------------------------------ yetkilinin tarafı


def test_approved_refund_request_becomes_a_refund_transaction(write_client):
    sale = morning_sale(write_client)
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "amount_kurus": 40000, "reason": "Ürün iadesi"}
    request_id = write_client.post("/refund-requests", json=payload).json()["id"]

    pending = write_client.get(f"/refund-requests/{request_id}").json()
    assert pending["status"] == "PENDING_APPROVAL" and pending["decided_at"] is None and pending["amount_kurus"] == 40000
    assert [r["id"] for r in write_client.get("/refund-requests").json()] == [request_id]

    decided = write_client.post(f"/refund-requests/{request_id}/decision", json={"decision": "APPROVED"}).json()
    assert decided["status"] == "APPROVED" and decided["decided_at"]

    # Satış kaydı artık gerçekleşmiş iadeyi gösterir; bekleyen talep kalmaz.
    after = write_client.get(f"/transactions/{sale['id']}").json()
    (refund,) = after["refunds"]
    assert refund["amount_kurus"] == 40000 and refund["business_date"] == TODAY and after["pending_refund_kurus"] == 0
    recorded = write_client.get(f"/transactions/{refund['id']}").json()
    assert (recorded["type"], recorded["status"], recorded["original_transaction_id"]) == ("REFUND", "APPROVED", sale["id"])
    assert recorded["card_last4"] == sale["card_last4"] and recorded["merchant_id"] == "M0001"

    again = write_client.post(f"/refund-requests/{request_id}/decision", json={"decision": "REJECTED"})
    assert again.status_code == 409


def test_sale_record_carries_its_refund_requests_and_their_decisions(write_client):
    sale = morning_sale(write_client)
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "amount_kurus": 40000, "reason": "Ürün iadesi"}
    first = write_client.post("/refund-requests", json=payload).json()
    assert first["created_at"].startswith(TODAY)  # veri günüyle damgalanır, makinenin saatiyle değil
    write_client.post(f"/refund-requests/{first['id']}/decision", json={"decision": "REJECTED"})
    second = write_client.post("/refund-requests", json={**payload, "amount_kurus": 25000}).json()

    after = write_client.get(f"/transactions/{sale['id']}").json()
    rejected, waiting = after["refund_requests"]
    assert (rejected["id"], rejected["status"], rejected["amount_kurus"]) == (first["id"], "REJECTED", 40000)
    assert (waiting["id"], waiting["status"], waiting["amount_kurus"]) == (second["id"], "PENDING_APPROVAL", 25000)
    assert rejected["decided_at"].startswith(TODAY) and waiting["decided_at"] is None
    # Reddedilen talep iade sayılmaz ve bekleyen tutara girmez.
    assert after["refunds"] == [] and after["pending_refund_kurus"] == 25000
    day = write_client.get("/merchants/M0001/transactions", params={"date": TODAY}).json()
    assert next(row for row in day if row["id"] == sale["id"])["refund_requests"] == after["refund_requests"]


def test_rejected_refund_request_moves_no_money_and_frees_the_amount(write_client):
    sale = morning_sale(write_client)
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "amount_kurus": 125000, "reason": "Müşteri vazgeçti"}
    request_id = write_client.post("/refund-requests", json=payload).json()["id"]

    decided = write_client.post(f"/refund-requests/{request_id}/decision", json={"decision": "REJECTED"}).json()
    assert decided["status"] == "REJECTED"
    after = write_client.get(f"/transactions/{sale['id']}").json()
    assert after["refunds"] == [] and after["pending_refund_kurus"] == 0
    assert write_client.post("/refund-requests", json=payload).status_code == 201  # yeniden talep açılabilir


def test_refund_request_lookup_and_decision_reject_bad_input(write_client):
    assert write_client.get("/refund-requests/RR000042").status_code == 404
    assert write_client.get("/refund-requests/abc").status_code == 404
    assert write_client.post("/refund-requests/RR000042/decision", json={"decision": "APPROVED"}).status_code == 404
    sale = morning_sale(write_client)
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "amount_kurus": 1000, "reason": "Deneme"}
    request_id = write_client.post("/refund-requests", json=payload).json()["id"]
    assert write_client.post(f"/refund-requests/{request_id}/decision", json={"decision": "MAYBE"}).status_code == 422


def test_backoffice_page_is_served(client):
    page = client.get("/backoffice")
    assert page.status_code == 200 and page.headers["content-type"].startswith("text/html")
    assert "İade talepleri" in page.text and "/refund-requests" in page.text


def test_refund_request_needs_the_end_of_day(open_batch_db_path):
    """İade gün sonundan sonra yapılır: gün sonuna girmemiş satışın tamamı için de bir kısmı için de talep açılmaz."""
    api = TestClient(create_app(open_batch_db_path))
    sale = morning_sale(api)
    assert sale["in_open_batch"] is True
    payload = {"merchant_id": "M0001", "transaction_id": sale["id"], "reason": "Müşteri vazgeçti"}
    for amount in (125000, 40000):
        rejected = api.post("/refund-requests", json={**payload, "amount_kurus": amount})
        assert rejected.status_code == 409 and "gün sonu alınmadan iade talebi açılamaz" in rejected.json()["detail"]
    assert api.get("/refund-requests").json() == []

    yesterday = api.get("/merchants/M0001/transactions", params={"date": YESTERDAY}).json()
    settled = next(t for t in yesterday if t["type"] == "SALE" and t["status"] == "APPROVED")
    assert settled["in_open_batch"] is False
    accepted = api.post("/refund-requests", json={**payload, "transaction_id": settled["id"], "amount_kurus": 100})
    assert accepted.status_code == 201
