from datetime import date, timedelta

from conftest import TEST_SEED, TEST_TODAY

from mock_tms.db import connect
from mock_tms.seed import commission_for, format_tl, generate, payout_date_for


def dump(tmp_path, name, *, seed, today):
    conn = connect(tmp_path / name)
    generate(conn, today=today, seed=seed)
    text = "\n".join(conn.iterdump())
    conn.close()
    return text


def test_same_seed_and_day_give_identical_data(tmp_path):
    first = dump(tmp_path, "a.db", seed=TEST_SEED, today=TEST_TODAY)
    second = dump(tmp_path, "b.db", seed=TEST_SEED, today=TEST_TODAY)
    assert first == second


def test_different_seed_gives_different_data(tmp_path):
    first = dump(tmp_path, "a.db", seed=1, today=TEST_TODAY)
    second = dump(tmp_path, "b.db", seed=2, today=TEST_TODAY)
    assert first != second


def test_volume_matches_the_brief(db):
    count = lambda table: db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    assert count("merchants") == 20
    assert count("terminals") == 40
    assert 8000 < count("transactions") < 15000
    first_day, last_day = db.execute("SELECT MIN(business_date), MAX(business_date) FROM transactions").fetchone()
    assert last_day == TEST_TODAY.isoformat()
    assert first_day == (TEST_TODAY - timedelta(days=29)).isoformat()


def test_no_transaction_after_data_cutoff(db):
    cutoff = db.execute("SELECT value FROM meta WHERE key = 'data_until'").fetchone()[0]
    assert db.execute("SELECT COUNT(*) FROM transactions WHERE ts >= ?", (cutoff,)).fetchone()[0] == 0


def test_offline_and_locked_terminals_take_no_transactions_after_last_seen(db):
    down = db.execute("SELECT id, last_seen_at FROM terminals WHERE status != 'ONLINE'").fetchall()
    assert len(down) >= 3
    for terminal in down:
        late = db.execute(
            "SELECT COUNT(*) FROM transactions WHERE terminal_id = ? AND ts >= ?",
            (terminal["id"], terminal["last_seen_at"]),
        ).fetchone()[0]
        assert late == 0, terminal["id"]


def test_faulty_terminals_cover_several_fault_types(db):
    codes = {row[0] for row in db.execute("SELECT fault_code FROM terminals WHERE fault_code IS NOT NULL")}
    assert {"NO_NETWORK", "BATCH_CLOSE_FAILED", "PRINTER_PAPER_OUT", "TAMPER", "BATTERY_LOW"} <= codes


def test_decline_codes_are_realistic_mix(db):
    rows = db.execute(
        "SELECT response_code, COUNT(*) AS n FROM transactions WHERE status = 'DECLINED' GROUP BY response_code"
    ).fetchall()
    by_code = {row["response_code"]: row["n"] for row in rows}
    total = db.execute("SELECT COUNT(*) FROM transactions WHERE type = 'SALE'").fetchone()[0]
    assert 0.04 < sum(by_code.values()) / total < 0.10
    assert by_code["51"] > by_code["54"]  # bakiye yetersiz, süresi dolmuş karttan sık görülür
    assert "05" in by_code


def test_settlement_amounts_are_consistent_with_transactions(db):
    merchants = {row["id"]: row for row in db.execute("SELECT * FROM merchants")}
    settlements = db.execute("SELECT * FROM settlements").fetchall()
    assert len(settlements) > 400
    for s in settlements:
        m = merchants[s["merchant_id"]]
        sales = db.execute(
            "SELECT amount_kurus, installments FROM transactions "
            "WHERE merchant_id = ? AND business_date = ? AND type = 'SALE' AND status = 'APPROVED'",
            (s["merchant_id"], s["transaction_date"]),
        ).fetchall()
        refunds = db.execute(
            "SELECT COALESCE(SUM(amount_kurus), 0) FROM transactions "
            "WHERE merchant_id = ? AND business_date = ? AND type = 'REFUND'",
            (s["merchant_id"], s["transaction_date"]),
        ).fetchone()[0]
        single = sum(t["amount_kurus"] for t in sales if t["installments"] == 1)
        installment = sum(t["amount_kurus"] for t in sales if t["installments"] > 1)

        assert s["gross_kurus"] == single + installment
        assert (s["single_payment_gross_kurus"], s["installment_gross_kurus"]) == (single, installment)
        assert s["single_payment_commission_kurus"] == commission_for(single, m["commission_rate_bps"])
        assert s["commission_kurus"] == s["single_payment_commission_kurus"] + s["installment_commission_kurus"]
        assert s["sale_count"] == len(sales)
        assert s["refund_kurus"] == refunds
        assert s["commission_kurus"] == commission_for(single, m["commission_rate_bps"]) + commission_for(
            installment, m["installment_commission_rate_bps"]
        )
        assert s["net_kurus"] == (
            s["gross_kurus"] - s["commission_kurus"] - s["refund_kurus"] - s["chargeback_kurus"] - s["fee_kurus"]
        )
        payout = date.fromisoformat(s["payout_date"])
        assert payout == payout_date_for(date.fromisoformat(s["transaction_date"]), m["settlement_delay_days"])
        assert payout.weekday() < 5
        if s["status"] == "PENDING":
            assert payout > TEST_TODAY


def test_demo_merchant_has_the_planted_scenarios(db):
    today, yesterday = TEST_TODAY.isoformat(), (TEST_TODAY - timedelta(days=1)).isoformat()

    morning_sale = db.execute(
        "SELECT * FROM transactions WHERE merchant_id = 'M0001' AND business_date = ? AND amount_kurus = 125000",
        (today,),
    ).fetchall()
    assert len(morning_sale) == 1
    assert morning_sale[0]["status"] == "APPROVED" and morning_sale[0]["ts"] < f"{today}T12:00:00"

    declined = db.execute(
        "SELECT * FROM transactions WHERE merchant_id = 'M0001' AND business_date = ? "
        "AND response_code = '05' AND amount_kurus = 349900",
        (yesterday,),
    ).fetchall()
    assert len(declined) == 1 and declined[0]["status"] == "DECLINED"

    # Dün ödenen hakediş: iade + chargeback + aylık cihaz bedeli düşülmüş olmalı.
    paid_yesterday = db.execute(
        "SELECT * FROM settlements WHERE merchant_id = 'M0001' AND payout_date = ?", (yesterday,)
    ).fetchall()
    assert len(paid_yesterday) == 1
    s = paid_yesterday[0]
    assert s["status"] == "PAID"
    assert s["refund_kurus"] >= 189000
    assert s["chargeback_kurus"] == 45000
    assert s["fee_kurus"] == 50000  # 2 terminal x 250 TL, ayın ilk günü
    assert "chargeback" in s["note"] and "cihaz kullanım bedeli" in s["note"]


def test_held_settlements_exist(db):
    held = db.execute("SELECT merchant_id, note FROM settlements WHERE status = 'HELD'").fetchall()
    assert {row["merchant_id"] for row in held} == {"M0003", "M0010"}


def test_card_data_is_only_last_four_digits(db):
    lengths = {row[0] for row in db.execute("SELECT DISTINCT LENGTH(card_last4) FROM transactions")}
    assert lengths == {4}


def test_helpers():
    assert format_tl(125000) == "1.250,00 TL"
    assert format_tl(-5) == "-0,05 TL"
    assert commission_for(10000, 299) == 299
    assert commission_for(150, 299) == 4  # 4,485 kuruş -> 4
    assert commission_for(50, 299) == 1  # 1,495 kuruş -> 1
    # cuma + 1 gün = cumartesi -> pazartesi
    assert payout_date_for(date(2026, 12, 4), 1) == date(2026, 12, 7)


def test_no_terminal_closed_its_batch_after_it_was_last_seen(db):
    """Sunucuya bağlanamayan cihaz gün sonu da alamaz."""
    late = db.execute("SELECT id FROM terminals WHERE last_batch_close_at > last_seen_at").fetchall()
    assert late == []
