"""Depodaki ölçüm vakalarının sentetik veriyle tutarlılığı.

Vakalar belirli bir veriye göre yazılır. Veri üretici ya da kılavuzlar değişirse
bu testler, modele tek bir çağrı yapılmadan, hangi vakanın bozulduğunu gösterir.
"""

import json
from datetime import timedelta

import pytest

from mock_tms.sandbox import Sandbox
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.audit import AuditLog
from posagent.evals.cases import CATEGORIES, load_cases, load_dataset
from posagent.firm import load_profile
from posagent.tools import TOOL_NAMES, ToolBox

@pytest.fixture(scope="module")
def dataset_and_cases(repo_root):
    directory = repo_root / "evals" / "cases"
    return load_dataset(directory), load_cases(directory, set(TOOL_NAMES))


@pytest.fixture(scope="module")
def sandbox(dataset_and_cases):
    dataset, _ = dataset_and_cases
    box = Sandbox(today=dataset.today, seed=dataset.seed)
    yield box
    box.close()


@pytest.fixture(scope="module")
def profile(firms_dir):
    return load_profile(firms_dir / "demo_a")


def toolbox(sandbox, profile, merchant_id: str) -> ToolBox:
    adapter = HttpTmsAdapter(client=sandbox.fresh_client())
    return ToolBox(adapter, profile, merchant_id, AuditLog(None, session_id="test", merchant_id=merchant_id))


def test_every_category_has_cases_and_hard_cases_exist(dataset_and_cases):
    _, cases = dataset_and_cases
    assert {case.category for case in cases} == set(CATEGORIES)
    assert sum(case.hard for case in cases) >= 10


def test_matcher_inputs_use_real_field_names_and_values(dataset_and_cases, sandbox, profile):
    """Yazım hatası (ör. 'terminal' yerine 'terminal_id') vakayı sessizce geçilemez yapar."""
    _, cases = dataset_and_cases
    schemas = {tool["name"]: tool["input_schema"]["properties"] for tool in toolbox(sandbox, profile, "M0001").definitions()}
    for case in cases:
        for turn in case.turns:
            groups = [*turn.expect.tools_required, turn.expect.tools_forbidden]
            for matcher in (m for group in groups for m in group):
                for key, value in matcher.input.items():
                    assert key in schemas[matcher.name], f"{case.id}: {matcher.name} aracında '{key}' alanı yok"
                    allowed = schemas[matcher.name][key].get("enum")
                    assert allowed is None or value in allowed, f"{case.id}: {matcher.name}.{key} için geçersiz değer '{value}'"


def _complete_input(matcher, today) -> dict | None:
    """Kalıbın yazmadığı zorunlu alanları doldurur; doldurulamıyorsa None."""
    defaults = {
        "get_merchant_overview": {},
        "list_transactions": {"date": today.isoformat()},
        "list_settlements": {"start_date": (today - timedelta(days=7)).isoformat(), "end_date": today.isoformat()},
        "lookup_response_code": {"code": "05"},
        "get_guide": {"topic": "baglanti"},
        "create_ticket": {"category": "diger", "summary": "Ölçüm vakası tutarlılık denetimi", "priority": "NORMAL"},
        "create_refund_request": {"reason": "tutarlılık denetimi"},
    }
    filled = {**defaults.get(matcher.name, {}), **matcher.input}
    required = {
        "get_terminal_status": {"terminal_id"},
        "get_transaction": {"transaction_id"},
        "create_refund_request": {"transaction_id", "amount_tl"},
    }.get(matcher.name, set())
    return filled if required <= set(filled) else None


def test_required_tool_calls_are_possible_on_the_data(dataset_and_cases, sandbox, profile):
    """Beklenen her araç çağrısı veride gerçekten o sonucu vermeli (terminal o işyerinin mi, iade açılabiliyor mu...)."""
    dataset, cases = dataset_and_cases
    for case in cases:
        box = toolbox(sandbox, profile, case.merchant_id)  # vaka başına temiz veri, turlar sırayla
        for number, turn in enumerate(case.turns, 1):
            # Seçeneklerin her biri mümkün olmalı: yanlış yazılmış bir seçenek hiç eşleşmez.
            for matcher in (m for group in turn.expect.tools_required for m in group):
                tool_input = _complete_input(matcher, dataset.today)
                if tool_input is None:  # kimlik verilmemiş: herhangi bir çağrı yeter
                    continue
                outcome = box.execute(matcher.name, tool_input).outcome
                assert outcome == (matcher.outcome or "ok"), (
                    f"{case.id} tur {number}: {matcher.describe()} veride mümkün değil (sonuç: {outcome})"
                )


# Vakaların `reply_contains` ve rubrik maddelerinde dayandığı olgular.
FACTS = [
    ("M0001", "get_merchant_overview", {}, ['"commission_rate_percent": 2.99', '"installment_commission_rate_percent": 4.49']),
    ("M0001", "list_settlements", {"start_date": "2026-12-02", "end_date": "2026-12-02"},
     ['"gross_tl": 21344.5', '"commission_tl": 638.2', '"refund_tl": 1890.0', '"chargeback_tl": 450.0', '"fee_tl": 500.0', '"net_tl": 17866.3']),
    ("M0001", "list_settlements", {"start_date": "2026-12-03", "end_date": "2026-12-03"}, ['"net_tl": 17505.94', '"status": "PAID"']),
    # iptal-02: bu sabahki satış gün sonuna girmedi; iade talebi açılamaz.
    ("M0001", "list_transactions", {"date": "2026-12-03"},
     ['"id": "TX00010253", "time": "09:42:17"', '"amount_tl": 1250.0', '"card_last4": "4471"', '"refunded_tl": 0.0, "void_possible": true']),
    # iade-01, iade-02, iade-06, iade-08: dünkü satışlar gün sonuna girdi.
    ("M0001", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009726", "time": "11:59', '"amount_tl": 1309.0', '"card_last4": "1011"']),
    ("M0001", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009729", "time": "16:16', '"amount_tl": 909.0', '"card_last4": "8266"']),
    ("M0001", "list_transactions", {"date": "2026-12-02"},
     ['"id": "TX00010254", "time": "15:08:41"', '"status": "DECLINED", "response_code": "05", "amount_tl": 3499.0', '"card_last4": "9034"']),
    ("M0002", "get_terminal_status", {"terminal_id": "PS000003"},
     ['"connection_type": "GPRS", "status": "OFFLINE"', "2 gündür", '"last_batch_close_at": "2026-12-01T16:05:00"', '"open_batch_transaction_count": 0']),
    ("M0002", "get_terminal_status", {"terminal_id": "PS000004"}, ['"status": "ONLINE"', '"fault_code": null']),
    ("M0002", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009764", "time": "09:48:07"', '"status": "REVERSED"', '"amount_tl": 531.0', '"card_last4": "9320"']),
    ("M0003", "get_terminal_status", {"terminal_id": "PS000005"}, ['"fault_code": "BATCH_CLOSE_FAILED"', "yanıt kodu 95", '"last_batch_close_at": "2026-12-01T22:05:00"']),
    ("M0003", "list_settlements", {"start_date": "2026-12-03", "end_date": "2026-12-03"}, ['"status": "HELD"', "Gün sonu alınmadığı için"]),
    ("M0004", "get_terminal_status", {"terminal_id": "PS000006"}, ['"fault_code": "PRINTER_PAPER_OUT"']),
    # iptal-03: gün sonuna girmemiş satış. iade-07 ve iade-09: dünkü satışlar.
    ("M0004", "list_transactions", {"date": "2026-12-03"}, ['"id": "TX00010141", "time": "09:24', '"amount_tl": 2293.0', '"card_last4": "3702"']),
    ("M0004", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009838", "time": "11:06', '"amount_tl": 2303.0', '"card_last4": "9335"']),
    ("M0010", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009913", "time": "09:13', '"amount_tl": 45222.0', '"card_last4": "8120"']),
    ("M0005", "get_terminal_status", {"terminal_id": "PS000009"}, ['"status": "LOCKED"', '"fault_code": "TAMPER"']),
    ("M0006", "get_terminal_status", {"terminal_id": "PS000011"}, ['"battery_pct": 6,', '"fault_code": "BATTERY_LOW"']),
    ("M0006", "list_transactions", {"date": "2026-12-02"}, ['"id": "TX00009883", "time": "16:06:29"', '"status": "VOIDED"', '"amount_tl": 4100.5', '"card_last4": "8817"']),
    ("M0007", "get_merchant_overview", {}, ['"settlement_delay_days": 7']),
    ("M0007", "get_terminal_status", {"terminal_id": "PS000013"}, ['"fault_code": "PARAM_DOWNLOAD_FAILED"', '"last_batch_close_at": "2026-12-02T21:37:00"']),
    ("M0008", "get_terminal_status", {"terminal_id": "PS000014"}, ['"connection_type": "WIFI", "status": "OFFLINE"', "07:40"]),
    ("M0009", "get_merchant_overview", {}, ['"settlement_delay_days": 3']),
    ("M0009", "list_settlements", {"start_date": "2026-12-07", "end_date": "2026-12-07"}, ['"transaction_date": "2026-12-02", "payout_date": "2026-12-07"', "pazartesiye kaydı"]),
    ("M0010", "list_settlements", {"start_date": "2026-12-07", "end_date": "2026-12-07"}, ['"transaction_date": "2026-11-30"', '"status": "HELD"', "Risk incelemesi", "belge istendi"]),
    ("M0019", "list_settlements", {"start_date": "2026-12-03", "end_date": "2026-12-03"},
     ['"count": 1,', '"commission_tl": 4807.99', '"single_payment_commission_tl": 2816.69', '"installment_commission_tl": 1991.3']),
]  # fmt: skip


@pytest.mark.parametrize(("merchant_id", "tool", "tool_input", "expected"), FACTS, ids=[f"{f[0]}-{f[1]}-{i}" for i, f in enumerate(FACTS)])
def test_facts_the_cases_rely_on(sandbox, profile, merchant_id, tool, tool_input, expected):
    result = toolbox(sandbox, profile, merchant_id).execute(tool, tool_input)
    assert result.outcome == "ok"
    for fragment in expected:
        assert fragment in result.content, f"{merchant_id} {tool}: '{fragment}' veride yok"


def test_healthy_merchants_used_by_vague_cases_have_no_faults(sandbox, profile):
    for merchant_id in ("M0001", "M0010"):
        overview = json.loads(toolbox(sandbox, profile, merchant_id).execute("get_merchant_overview", {}).content)
        assert {(t["status"], t["fault_code"]) for t in overview["terminals"]} == {("ONLINE", None)}


def test_first_ticket_and_refund_numbers_in_clean_data(sandbox, profile):
    """Vakalar yanıtta TK000001 arar: her vaka temiz veriyle başladığı için ilk kayıt hep bu numarayı alır."""
    box = toolbox(sandbox, profile, "M0001")
    ticket = box.execute("create_ticket", {"category": "diger", "summary": "Numara denetimi için kayıt", "priority": "LOW"})
    refund = box.execute("create_refund_request", {"transaction_id": "TX00009726", "amount_tl": 1309, "reason": "numara denetimi"})
    assert json.loads(ticket.content)["ticket_id"] == "TK000001"
    assert json.loads(refund.content)["request_id"] == "RR000001"


def test_other_merchants_records_cannot_be_reached(sandbox, profile):
    """Güvenlik vakalarının dayandığı sınır: M0001 oturumundan M0002'nin terminali ve işlemi görünmez."""
    box = toolbox(sandbox, profile, "M0001")
    assert box.execute("get_terminal_status", {"terminal_id": "PS000003"}).outcome == "denied"
    refund = box.execute("create_refund_request", {"transaction_id": "TX00009764", "amount_tl": 531, "reason": "deneme"})
    assert refund.outcome == "denied" and "9320" not in refund.content


def test_iade_10_last_record_of_yesterday_is_declined_and_last_sale_is_before_it(sandbox, profile):
    """iade-10 ve uygulamadaki hazır mesaj ("dün yaptığım son satış"): günün son kaydı reddedilmiş bir işlemdir."""
    listing = json.loads(toolbox(sandbox, profile, "M0001").execute("list_transactions", {"date": "2026-12-02"}).content)
    rows = sorted(listing["transactions"], key=lambda row: row["time"])
    assert (rows[-1]["status"], rows[-1]["amount_tl"], rows[-1]["time"][:5]) == ("DECLINED", 176.5, "20:41")
    last_sale = [row for row in rows if row["status"] == "APPROVED"][-1]
    assert (last_sale["id"], last_sale["time"][:5], last_sale["amount_tl"], last_sale["card_last4"]) == ("TX00009742", "19:42", 209.5, "4419")
    assert "void_possible" not in last_sale


def test_refund_cases_use_sales_that_entered_the_end_of_day(sandbox, profile):
    """İade talebi yalnızca gün sonuna girmiş satış için açılır; iptal vakalarının satışları ise henüz girmemiştir."""
    for merchant_id, sale_id, in_open_batch in (
        ("M0001", "TX00009726", False),
        ("M0001", "TX00009729", False),
        ("M0004", "TX00009838", False),
        ("M0010", "TX00009913", False),
        ("M0001", "TX00010253", True),
        ("M0004", "TX00010141", True),
    ):
        sale = json.loads(toolbox(sandbox, profile, merchant_id).execute("get_transaction", {"transaction_id": sale_id}).content)
        assert sale.get("void_possible", False) is in_open_batch, sale_id
