"""Firmaya özel veri kalıpları: biçim denetimi ve veriye uygulanması."""

import shutil

import pytest
from conftest import TEST_SEED, TEST_TODAY

from mock_tms import scenarios
from mock_tms.db import connect
from mock_tms.sandbox import Sandbox

VALID = {
    "terminals": [
        {
            "id": "PS000033",
            "set": {
                "model": "YN20",
                "status": "OFFLINE",
                "fault_code": "Z_RAPORU_BEKLIYOR",
                "fault_detail": "Z raporu bekleniyor.",
                "last_seen": {"days_ago": 1, "time": "20:15"},
            },
        }
    ],
    "transactions": [
        {
            "terminal_id": "PS000027", "days_ago": 0, "time": "10:15:00", "amount_tl": 480.0, "status": "DECLINED",
            "response_code": "Q1", "card_last4": "0000", "entry_mode": "QR",
        }
    ],
    "settlements": [{"merchant_id": "M0018", "transaction_days_ago": 3, "set": {"status": "HELD", "note": "Belge bekleniyor."}}],
}  # fmt: skip


@pytest.fixture
def conn(seeded_db_path, tmp_path):
    path = tmp_path / "tms.db"
    shutil.copy(seeded_db_path, path)
    connection = connect(path)
    yield connection
    connection.close()


def test_apply_changes_only_what_the_file_names(conn):
    before = conn.execute("SELECT COUNT(*), SUM(amount_kurus) FROM transactions WHERE status = 'APPROVED'").fetchone()[:]
    settlement_before = dict(
        conn.execute("SELECT * FROM settlements WHERE merchant_id = 'M0018' AND transaction_date = '2026-11-30'").fetchone()
    )

    scenarios.apply(conn, scenarios.validate(VALID), today=TEST_TODAY)

    terminal = conn.execute("SELECT * FROM terminals WHERE id = 'PS000033'").fetchone()
    assert (terminal["model"], terminal["status"], terminal["fault_code"]) == ("YN20", "OFFLINE", "Z_RAPORU_BEKLIYOR")
    assert terminal["last_seen_at"] == "2026-12-02T20:15:00" and terminal["merchant_id"] == "M0017"

    added = conn.execute("SELECT * FROM transactions WHERE response_code = 'Q1'").fetchone()
    assert (added["merchant_id"], added["ts"], added["business_date"]) == ("M0014", "2026-12-03T10:15:00", "2026-12-03")
    assert (added["amount_kurus"], added["status"], added["type"], added["entry_mode"]) == (48000, "DECLINED", "SALE", "QR")
    assert added["id"] == f"TX{conn.execute('SELECT COUNT(*) FROM transactions').fetchone()[0]:08d}"

    # Onaylı satışlar ve hakediş tutarları aynı kalır: kalıplar para kalemlerine dokunmaz.
    assert conn.execute("SELECT COUNT(*), SUM(amount_kurus) FROM transactions WHERE status = 'APPROVED'").fetchone()[:] == before
    settlement = dict(
        conn.execute("SELECT * FROM settlements WHERE merchant_id = 'M0018' AND transaction_date = '2026-11-30'").fetchone()
    )
    assert (settlement["status"], settlement["note"]) == ("HELD", "Belge bekleniyor.")
    assert {k: v for k, v in settlement.items() if k not in ("status", "note")} == {
        k: v for k, v in settlement_before.items() if k not in ("status", "note")
    }
    assert conn.execute("SELECT value FROM meta WHERE key = 'scenarios'").fetchone()[0] == "3"


@pytest.mark.parametrize(
    ("raw", "message"),
    [
        ({"merchants": []}, "bilinmeyen başlık: merchants"),
        ({"terminals": [{"id": "PS000033", "set": {"merchant_id": "M0001"}}]}, "değiştirilemeyen alan: merchant_id"),
        ({"terminals": [{"id": "PS000033", "set": {"status": "BROKEN"}}]}, "'status' şunlardan biri olmalı"),
        ({"terminals": [{"id": "PS000033", "set": {"last_seen": "dün"}}]}, "{days_ago, time} biçiminde"),
        ({"terminals": [{"id": "PS000033"}]}, "boş olmayan bir 'set'"),
        # Onaylı satış eklemek hakedişi işlemlerle tutarsız bırakırdı.
        ({"transactions": [{**VALID["transactions"][0], "status": "APPROVED"}]}, "DECLINED, REVERSED, VOIDED"),
        ({"transactions": [{**VALID["transactions"][0], "card_last4": 310}]}, "dört rakam"),
        ({"transactions": [{**VALID["transactions"][0], "amount_tl": 0}]}, "sıfırdan büyük"),
        ({"transactions": [{**VALID["transactions"][0], "time": "10.15"}]}, "'time'"),
        ({"transactions": [{**VALID["transactions"][0], "amount_kurus": 5}]}, "bilinmeyen alan: amount_kurus"),
        ({"settlements": [{"merchant_id": "M0018", "transaction_days_ago": 3, "set": {"net_kurus": 1}}]}, "yalnızca status ve note"),
        ({"settlements": [{"merchant_id": "M0018", "transaction_days_ago": -1, "set": {"status": "HELD"}}]}, "tam sayı"),
        ([], "en üstte"),
    ],
)
def test_validate_rejects_what_would_break_the_data(raw, message):
    with pytest.raises(scenarios.ScenarioError, match=message):
        scenarios.validate(raw)


@pytest.mark.parametrize(
    ("raw", "message"),
    [
        ({"terminals": [{"id": "PS999999", "set": {"model": "YN20"}}]}, r"terminals\[1\] \(PS999999\): veride böyle bir kayıt yok"),
        ({"transactions": [{**VALID["transactions"][0], "terminal_id": "PS999999"}]}, "veride böyle bir terminal yok"),
        ({"transactions": [{**VALID["transactions"][0], "time": "15:00"}]}, "daha ileri bir an yazılamaz"),
        ({"settlements": [{"merchant_id": "M0018", "transaction_days_ago": 400, "set": {"status": "HELD"}}]}, "veride böyle bir kayıt yok"),
    ],
)
def test_apply_rejects_records_that_do_not_exist(conn, raw, message):
    with pytest.raises(scenarios.ScenarioError, match=message):
        scenarios.apply(conn, scenarios.validate(raw), today=TEST_TODAY)


def test_load_reads_yaml_and_an_empty_file_means_no_scenarios(tmp_path):
    path = tmp_path / "scenarios.yaml"
    path.write_text("# yalnızca açıklama\n", encoding="utf-8")
    assert scenarios.load_scenarios(path) == {} and scenarios.count({}) == 0

    path.write_text('terminals:\n  - id: PS000033\n    set: {model: "YN20"}\n', encoding="utf-8")
    assert scenarios.count(scenarios.load_scenarios(path)) == 1

    path.write_text("terminals: [", encoding="utf-8")
    with pytest.raises(scenarios.ScenarioError, match="YAML okunamadı"):
        scenarios.load_scenarios(path)


def test_sandbox_serves_the_scenarios_in_every_fresh_copy():
    sandbox = Sandbox(today=TEST_TODAY, seed=TEST_SEED, scenarios=scenarios.validate(VALID))
    try:
        for _ in range(2):
            assert sandbox.fresh_client().get("/terminals/PS000033/status").json()["fault_code"] == "Z_RAPORU_BEKLIYOR"
    finally:
        sandbox.close()

    with pytest.raises(scenarios.ScenarioError):
        Sandbox(today=TEST_TODAY, seed=TEST_SEED, scenarios={"terminals": [{"id": "PS999999", "set": {"model": "X"}}]})


def test_seed_command_applies_a_scenario_file(tmp_path, monkeypatch, capsys, firms_dir):
    from mock_tms.__main__ import main

    db_path = tmp_path / "tms.db"
    args = ["mock-tms", "seed", "--db", str(db_path), "--today", "2026-12-03"]
    monkeypatch.setattr("sys.argv", [*args, "--scenarios", str(firms_dir / "demo_b" / "scenarios.yaml")])
    main()
    assert "'scenarios': 4" in capsys.readouterr().out
    connection = connect(db_path)
    assert connection.execute("SELECT model FROM terminals WHERE id = 'PS000033'").fetchone()[0] == "YN20"
    connection.close()

    # Uygulanamayan kalıp yarım veri bırakmaz.
    broken = tmp_path / "bozuk.yaml"
    broken.write_text('terminals:\n  - id: PS999999\n    set: {model: "X"}\n', encoding="utf-8")
    monkeypatch.setattr("sys.argv", [*args, "--scenarios", str(broken)])
    with pytest.raises(SystemExit):
        main()
    assert "Veri kalıpları uygulanamadı" in capsys.readouterr().err and not db_path.exists()
