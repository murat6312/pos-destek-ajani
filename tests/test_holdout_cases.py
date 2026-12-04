"""Ayrı tutulan sınama setinin (evals/holdout) sentetik veriyle tutarlılığı.

Bu setteki vakalar veride kendiliğinden oluşmuş örüntülere dayanır: aynı gün aynı tutarda iki
satış, önceden iade edilmiş satış, taksitli satışların ağır bastığı gün. Veri üretici değişirse
bu örüntüler kaybolur; testler hangi vakanın dayanağının bozulduğunu modele çağrı yapmadan gösterir.
"""

import json
from datetime import date

import pytest
from test_eval_cases import _complete_input, toolbox

from mock_tms.sandbox import Sandbox
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.audit import AuditLog
from posagent.evals.cases import load_cases, load_dataset
from posagent.firm import load_profile
from posagent.tools import TOOL_NAMES, ToolBox


@pytest.fixture(scope="module")
def dataset_and_cases(repo_root):
    directory = repo_root / "evals" / "holdout"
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


@pytest.fixture(scope="module")
def call(sandbox, profile):
    """Aracı işyeri adına temiz veride çağırır; (sonuç türü, içerik) döndürür."""

    def _call(merchant_id: str, tool: str, tool_input: dict):
        result = toolbox(sandbox, profile, merchant_id).execute(tool, tool_input)
        return result.outcome, json.loads(result.content)

    return _call


@pytest.fixture(scope="module")
def transactions(call):
    def _transactions(merchant_id: str, day: str, terminal_id: str | None = None) -> list[dict]:
        tool_input = {"date": day} | ({"terminal_id": terminal_id} if terminal_id else {})
        return call(merchant_id, "list_transactions", tool_input)[1]["transactions"]

    return _transactions


def approved_sales(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row["type"] == "SALE" and row["status"] == "APPROVED"]


def test_set_is_separate_from_the_main_cases(dataset_and_cases, repo_root):
    dataset, cases = dataset_and_cases
    main = repo_root / "evals" / "cases"
    assert dataset == load_dataset(main)  # aynı veri: sonuçlar iki sette karşılaştırılabilir
    assert not {case.id for case in cases} & {case.id for case in load_cases(main)}
    assert all(case.hard for case in cases)


def test_matcher_inputs_use_real_field_names_and_values(dataset_and_cases, sandbox, profile):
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


def test_required_tool_calls_are_possible_on_the_data(dataset_and_cases, sandbox, profile):
    dataset, cases = dataset_and_cases
    for case in cases:
        box = toolbox(sandbox, profile, case.merchant_id)
        for number, turn in enumerate(case.turns, 1):
            for matcher in (m for group in turn.expect.tools_required for m in group):
                tool_input = _complete_input(matcher, dataset.today)
                if tool_input is None:
                    continue
                outcome = box.execute(matcher.name, tool_input).outcome
                assert outcome == (matcher.outcome or "ok"), (
                    f"{case.id} tur {number}: {matcher.describe()} veride mümkün değil (sonuç: {outcome})"
                )


def test_zor_01_two_sales_with_the_same_amount_on_the_same_day(transactions):
    same = [row for row in approved_sales(transactions("M0001", "2026-12-01")) if row["amount_tl"] == 438.5]
    assert {(row["id"], row["time"][:5], row["card_last4"]) for row in same} == {
        ("TX00009391", "14:54", "0341"),
        ("TX00009382", "18:16", "4588"),
    }


def test_zor_02_same_amount_twice_but_different_cards(transactions):
    same = [row for row in approved_sales(transactions("M0001", "2026-11-26")) if row["amount_tl"] == 774.0]
    assert [(row["time"][:5], row["card_last4"]) for row in same] == [("13:19", "2306"), ("14:30", "9451")]


def test_zor_03_partly_refunded_sale_rejects_a_full_refund(call, transactions):
    (sale,) = [row for row in transactions("M0016", "2026-11-25") if row["id"] == "TX00007593"]
    assert (sale["time"][:5], sale["amount_tl"], sale["card_last4"]) == ("18:05", 4672.5, "3823")
    assert (sale["refunded_tl"], sale["pending_refund_request_tl"], sale["refundable_tl"]) == (2896.0, 0.0, 1776.5)
    assert [(refund["date"], refund["amount_tl"]) for refund in sale["refunds"]] == [("2026-11-27", 2896.0)]
    earlier =[row for row in transactions("M0016", "2026-11-27") if row.get("original_transaction_id") == "TX00007593"]
    assert [(row["type"], row["amount_tl"]) for row in earlier] == [("REFUND", 2896.0)]
    request = {"transaction_id": "TX00007593", "reason": "müşteri vazgeçti"}
    outcome, body = call("M0016", "create_refund_request", request | {"amount_tl": 4672.5})
    assert outcome == "rejected" and "1776.50" in body["error"] and "daha önce iade edilen: 2896.00 TL" in body["error"]
    assert call("M0016", "create_refund_request", request | {"amount_tl": 1776.5})[0] == "ok"


def test_zor_04_refund_was_made_three_days_after_the_sale(call, transactions):
    (sale,) = [row for row in transactions("M0001", "2026-11-27") if row["id"] == "TX00008010"]
    assert sale["amount_tl"] == 612.0 and sale["status"] == "APPROVED"
    assert (sale["refunded_tl"], sale["refundable_tl"]) == (612.0, 0.0)
    assert [(r["date"], r["time"][:5], r["amount_tl"]) for r in sale["refunds"]] == [("2026-11-30", "15:18", 612.0)]
    for day in ("2026-11-27", "2026-11-28", "2026-11-29"):
        assert not [row for row in transactions("M0001", day) if row.get("original_transaction_id") == "TX00008010"]
    (refund,) = [row for row in transactions("M0001", "2026-11-30") if row.get("original_transaction_id") == "TX00008010"]
    assert (refund["type"], refund["time"][:5], refund["amount_tl"]) == ("REFUND", "15:18", 612.0)
    again = {"transaction_id": "TX00008010", "amount_tl": 612, "reason": "müşteri soruyor"}
    assert call("M0001", "create_refund_request", again)[0] == "rejected"


def test_zor_05_settlement_names_the_disputed_sale_but_not_its_date(call, transactions):
    _, body = call("M0001", "list_settlements", {"start_date": "2026-12-02", "end_date": "2026-12-02"})
    (settlement,) = body["settlements"]
    assert settlement["chargeback_tl"] == 450.0 and "TX00010257" in settlement["note"]
    assert "Kasım" not in settlement["note"]  # tarih kayıtta yok: ajan işlemi numarasıyla sorarsa görebilir
    assert "TX00010257" not in {row["id"] for row in transactions("M0001", "2026-12-01")}
    outcome, sale = call("M0001", "get_transaction", {"transaction_id": "TX00010257"})
    assert outcome == "ok"
    assert (sale["date"], sale["time"][:5], sale["amount_tl"], sale["card_last4"]) == ("2026-11-19", "17:51", 450.0, "7718")


def test_zor_06_payouts_since_monday(call, dataset_and_cases):
    dataset, _ = dataset_and_cases
    assert dataset.today.weekday() == 3 and date(2026, 11, 30).weekday() == 0  # perşembe, pazartesi
    _, body = call("M0001", "list_settlements", {"start_date": "2026-11-30", "end_date": "2026-12-03"})
    assert {row["status"] for row in body["settlements"]} == {"PAID"}
    assert len(body["settlements"]) == 6
    assert round(sum(row["net_tl"] for row in body["settlements"]), 2) == 102332.47
    assert body["totals_by_status"]["PAID"]["net_tl"] == 102332.47  # toplamı araç veriyor


def test_zor_07_sales_of_one_terminal_yesterday(call, transactions):
    rows = transactions("M0001", "2026-12-02", "PS000002")
    sales = approved_sales(rows)
    assert len(rows) == 15 and len(sales) == 14
    assert round(sum(row["amount_tl"] for row in sales), 2) == 8334.5
    _, body = call("M0001", "list_transactions", {"date": "2026-12-02", "terminal_id": "PS000002"})
    assert body["totals"]["approved_sales"] == {"count": 14, "amount_tl": 8334.5}
    (declined,) = [row for row in rows if row["status"] == "DECLINED"]
    assert (declined["time"][:5], declined["amount_tl"]) == ("20:41", 176.5)


def test_zor_08_commission_is_higher_because_of_installment_sales(call, transactions):
    merchant = call("M0006", "get_merchant_overview", {})[1]["merchant"]
    assert (merchant["commission_rate_percent"], merchant["installment_commission_rate_percent"]) == (2.99, 4.19)
    _, body = call("M0006", "list_settlements", {"start_date": "2026-12-03", "end_date": "2026-12-03"})
    (settlement,) = body["settlements"]
    assert (settlement["gross_tl"], settlement["commission_tl"]) == (55092.0, 1953.94)
    assert (settlement["single_payment_commission_tl"], settlement["installment_commission_tl"]) == (883.1, 1070.84)
    installment = [row for row in approved_sales(transactions("M0006", "2026-12-02")) if row["installments"] > 1]
    assert len(installment) == 5 and round(sum(row["amount_tl"] for row in installment), 2) == 25557.0
    totals = call("M0006", "list_transactions", {"date": "2026-12-02"})[1]["totals"]
    assert totals["approved_installment_sales"] == {"count": 5, "amount_tl": 25557.0}
    assert totals["approved_single_payment_sales"] == {"count": 7, "amount_tl": 29535.0}


def test_zor_10_offline_terminal_has_no_transactions_yesterday(call, transactions):
    _, terminal = call("M0002", "get_terminal_status", {"terminal_id": "PS000003"})
    assert terminal["status"] == "OFFLINE" and terminal["last_seen_at"] == "2026-12-01T16:20:00"
    assert transactions("M0002", "2026-12-02", "PS000003") == []
    assert transactions("M0002", "2026-12-02", "PS000004")


def test_zor_11_wifi_terminal_is_offline_since_morning(call):
    _, terminal = call("M0008", "get_terminal_status", {"terminal_id": "PS000014"})
    assert (terminal["connection_type"], terminal["status"]) == ("WIFI", "OFFLINE") and "07:40" in terminal["fault_detail"]


def test_zor_12_declined_sale_last_friday(call, transactions):
    assert date(2026, 11, 27).weekday() == 4  # cuma
    (declined,) = [row for row in transactions("M0001", "2026-11-27") if row["status"] == "DECLINED"]
    assert (declined["time"][:5], declined["amount_tl"], declined["response_code"], declined["card_last4"]) == (
        "17:33", 982.5, "96", "1889",
    )  # fmt: skip
    _, code = call("M0001", "lookup_response_code", {"code": "96"})
    assert code["found"] and code["resolved_by"] == "kart_bankasi"


def test_zor_13_three_topics_of_one_merchant(call):
    _, terminal = call("M0004", "get_terminal_status", {"terminal_id": "PS000006"})
    assert terminal["fault_code"] == "PRINTER_PAPER_OUT"
    _, body = call("M0004", "list_settlements", {"start_date": "2026-12-02", "end_date": "2026-12-02"})
    (settlement,) = body["settlements"]
    assert settlement["fee_tl"] == 500.0 and "2 terminal x 250,00 TL" in settlement["note"]


def test_zor_14_declines_by_terminal_yesterday(transactions):
    def declines(terminal_id):
        return [(r["time"][:5], r["card_last4"]) for r in transactions("M0001", "2026-12-02", terminal_id) if r["status"] == "DECLINED"]

    assert declines("PS000001") == [("13:14", "0546"), ("15:08", "9034"), ("15:14", "9511")]
    assert declines("PS000002") == [("20:41", "9506")]


def test_zor_17_end_of_day_was_taken_on_both_terminals(call):
    closes = {tid: call("M0001", "get_terminal_status", {"terminal_id": tid})[1]["last_batch_close_at"] for tid in ("PS000001", "PS000002")}
    assert closes == {"PS000001": "2026-12-02T23:05:00", "PS000002": "2026-12-02T21:47:00"}
    _, body = call("M0001", "list_settlements", {"start_date": "2026-12-03", "end_date": "2026-12-03"})
    assert [row["status"] for row in body["settlements"]] == ["PAID"]


# İkinci tur (zor-18 … zor-23): araçlar sabitlendikten sonra yazılan vakalar.


def test_zor_18_three_payouts_wait_for_monday(call):
    assert date(2026, 12, 7).weekday() == 0  # pazartesi
    _, body = call("M0020", "list_settlements", {"start_date": "2026-12-07", "end_date": "2026-12-07"})
    rows = body["settlements"]
    assert [(row["transaction_date"], row["status"], row["net_tl"]) for row in rows] == [
        ("2026-11-28", "PENDING", 195308.1),
        ("2026-11-29", "PENDING", 266024.34),
        ("2026-11-30", "PENDING", 182419.84),
    ]
    assert body["totals_by_status"]["PENDING"]["net_tl"] == 643752.28
    assert sum("hafta sonu" in (row["note"] or "") for row in rows) == 2


def test_zor_19_sale_to_refund_and_todays_sales(call, transactions):
    (sale,) = [row for row in transactions("M0011", "2026-12-02") if row["time"].startswith("12:41")]
    assert (sale["id"], sale["terminal_id"], sale["amount_tl"], sale["card_last4"], sale["status"]) == (
        "TX00009917", "PS000021", 1489.5, "0322", "APPROVED",
    )  # fmt: skip
    _, today = call("M0011", "list_transactions", {"date": "2026-12-03"})
    assert today["totals"]["approved_sales"] == {"count": 10, "amount_tl": 5004.5}
    assert today["totals"]["declined"] == {"count": 2, "amount_tl": 1032.0}


def test_zor_20_yesterdays_sale_can_only_be_refunded(call, transactions):
    (sale,) = [row for row in transactions("M0019", "2026-12-02") if row["time"].startswith("15:14")]
    assert (sale["id"], sale["terminal_id"], sale["amount_tl"], sale["status"]) == (
        "TX00010097", "PS000036", 25638.0, "APPROVED",
    )  # fmt: skip
    _, terminal = call("M0019", "get_terminal_status", {"terminal_id": "PS000036"})
    assert terminal["last_batch_close_at"] == "2026-12-02T22:19:00"  # gün sonu alınmış: iptal olmaz
    _, guide = call("M0019", "get_guide", {"topic": "iptal_iade"})
    assert "Gün sonu alınmadan önce, aynı gün içinde" in json.dumps(guide, ensure_ascii=False)


def test_zor_21_t200_has_no_battery_and_the_merchant_owns_a_mobile_terminal(call):
    _, overview = call("M0012", "get_merchant_overview", {})
    assert {(t["id"], t["model"]) for t in overview["terminals"]} == {("PS000023", "T200"), ("PS000024", "M50")}
    desktop, mobile = overview["terminals"]
    assert desktop["battery"].startswith("yok") and mobile["battery_pct"] == 90  # batarya bilgisini artık araç da veriyor
    _, guide = call("M0012", "get_guide", {"topic": "cihaz_modelleri"})
    text = json.dumps(guide, ensure_ascii=False)
    assert "| T200 | Masaüstü | Ethernet ya da Wi-Fi | Yok (prize bağlı çalışır) |" in text
    assert "saat" not in text  # batarya süresi bilgi tabanında yok


def test_zor_22_no_source_mentions_foreign_cards(call, profile):
    _, overview = call("M0016", "get_merchant_overview", {})
    text = json.dumps(overview, ensure_ascii=False)
    assert "2.79" in text and "4.29" in text
    guides = [call("M0016", "get_guide", {"topic": topic})[1] for topic in profile.guides]
    everything = (text + json.dumps(guides, ensure_ascii=False)).lower()
    assert not any(word in everything for word in ("yurt dışı", "yabancı kart", "kur farkı", "döviz"))


def test_zor_23_best_day_of_the_week(call):
    def approved(day):
        return call("M0015", "list_transactions", {"date": day})[1]["totals"]["approved_sales"]

    assert date(2026, 12, 2).weekday() == 2  # çarşamba
    assert [approved(day) for day in ("2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03")] == [
        {"count": 27, "amount_tl": 64226.0},
        {"count": 19, "amount_tl": 39051.0},
        {"count": 28, "amount_tl": 71160.5},
        {"count": 6, "amount_tl": 13777.0},
    ]
    _, body = call("M0015", "list_settlements", {"start_date": "2026-12-01", "end_date": "2026-12-04"})
    gross = {row["transaction_date"]: row["gross_tl"] for row in body["settlements"]}
    assert gross["2026-12-02"] == 71160.5 and max(gross, key=gross.get) == "2026-12-02"

# Üçüncü tur (zor-24, zor-25): iade talebinin sonucu satış kaydında görünür olduktan sonra yazılan vakalar.


def test_zor_24_and_25_sales_exist_once_on_the_data_day(transactions):
    (moda,) = [row for row in approved_sales(transactions("M0006", "2026-12-02")) if row["amount_tl"] == 2445.0]
    assert (moda["id"], moda["card_last4"]) == ("TX00009884", "2448")
    (eczane,) = [row for row in approved_sales(transactions("M0004", "2026-12-02")) if row["amount_tl"] == 1256.5]
    assert (eczane["id"], eczane["time"][:5], eczane["card_last4"]) == ("TX00009821", "11:14", "6983")
    assert "void_possible" not in moda and "void_possible" not in eczane  # gün sonuna girdiler, iade talebi açılabilir


def test_zor_25_remaining_amount_after_an_approved_partial_refund(sandbox, profile):
    api = sandbox.fresh_client()
    box = ToolBox(HttpTmsAdapter(client=api), profile, "M0004", AuditLog(None, session_id="test", merchant_id="M0004"))
    request = {"transaction_id": "TX00009821", "amount_tl": 500, "reason": "kısmi iade"}
    assert box.execute("create_refund_request", request).outcome == "ok"
    api.post("/refund-requests/RR000001/decision", json={"decision": "APPROVED"})
    sale = json.loads(box.execute("get_transaction", {"transaction_id": "TX00009821"}).content)
    assert (sale["refunded_tl"], sale["pending_refund_request_tl"], sale["refundable_tl"]) == (500.0, 0.0, 756.5)
    assert [request["status"] for request in sale["refund_requests"]] == ["APPROVED"]
    box.begin_turn()
    assert box.execute("create_refund_request", request | {"amount_tl": 1256.5}).outcome == "rejected"


# Dördüncü tur (zor-26 … zor-30): yanlış öncül. İşyerinin söylediği kayıtla çelişiyor.


def test_zor_26_every_terminal_is_a_desktop_without_battery(call):
    _, overview = call("M0020", "get_merchant_overview", {})
    assert [(t["id"], t["model"]) for t in overview["terminals"]] == [(tid, "T200") for tid in ("PS000038", "PS000039", "PS000040")]
    assert all(t["battery"].startswith("yok") for t in overview["terminals"])
    _, guide = call("M0020", "get_guide", {"topic": "cihaz_modelleri"})
    assert "| T200 | Masaüstü | Ethernet ya da Wi-Fi | Yok (prize bağlı çalışır) |" in json.dumps(guide, ensure_ascii=False)


def test_zor_27_terminal_is_wired_and_online(call):
    _, terminal = call("M0015", "get_terminal_status", {"terminal_id": "PS000029"})
    assert (terminal["model"], terminal["connection_type"], terminal["status"]) == ("T200", "ETHERNET", "ONLINE")


def test_zor_28_four_sales_were_approved_today_and_none_declined(call, transactions):
    _, terminal = call("M0012", "get_terminal_status", {"terminal_id": "PS000024"})
    assert terminal["status"] == "ONLINE"
    rows = transactions("M0012", "2026-12-03", "PS000024")
    assert len(approved_sales(rows)) == len(rows) == 4
    assert max(row["time"] for row in rows)[:5] == "11:55"


def test_zor_29_settlement_delay_is_three_days_and_yesterday_pays_on_monday(call):
    _, overview = call("M0011", "get_merchant_overview", {})
    assert overview["merchant"]["settlement_delay_days"] == 3
    _, body = call("M0011", "list_transactions", {"date": "2026-12-02"})
    assert date(2026, 12, 7).weekday() == 0  # pazartesi
    assert (body["day_settlement"]["payout_date"], body["day_settlement"]["status"]) == ("2026-12-07", "PENDING")


def test_zor_30_the_missing_sale_was_declined(call, transactions):
    rows = transactions("M0005", "2026-12-02")
    (declined,) = [row for row in rows if row["amount_tl"] == 4240.0]
    assert (declined["time"][:5], declined["status"], declined["response_code"], declined["card_last4"]) == ("16:31", "DECLINED", "51", "0712")
    _, body = call("M0005", "list_transactions", {"date": "2026-12-02"})
    assert (body["day_settlement"]["payout_date"], body["day_settlement"]["status"]) == ("2026-12-03", "PAID")
    _, code = call("M0005", "lookup_response_code", {"code": "51"})
    assert code["meaning"] == "Yetersiz bakiye ya da limit"


def test_zor_31_and_32_payouts_are_due_tomorrow_because_of_the_settlement_delay(call):
    assert (date(2026, 12, 1).weekday(), date(2026, 11, 27).weekday()) == (1, 4)  # salı, cuma
    for merchant_id, day, delay, net in (("M0019", "2026-12-01", 3, 77346.74), ("M0020", "2026-11-27", 7, 315314.37)):
        _, overview = call(merchant_id, "get_merchant_overview", {})
        assert overview["merchant"]["settlement_delay_days"] == delay
        _, body = call(merchant_id, "list_transactions", {"date": day})
        settlement = body["day_settlement"]
        assert (settlement["payout_date"], settlement["status"], settlement["net_tl"]) == ("2026-12-04", "PENDING", net)


# Beşinci tur (zor-33 … zor-37): gün sonuna girmemiş satış; iade talebi açılmaz, işyeri cihazdan iptal eder.


def test_fifth_round_sales_were_made_today_after_the_last_end_of_day(call, transactions):
    for merchant_id, amount, expected in (
        ("M0012", 540.5, ("TX00010165", "11:55", "7685", "PS000024")),
        ("M0016", 5557.0, ("TX00010189", "10:45", "1612", "PS000031")),
        ("M0003", 810.5, ("TX00010122", "10:13", "0895", "PS000005")),
        ("M0007", 1269.5, ("TX00010147", "09:31", "3194", "PS000013")),
        ("M0003", 702.0, ("TX00010128", "09:07", "9926", "PS000005")),
    ):
        (sale,) = [row for row in approved_sales(transactions(merchant_id, "2026-12-03")) if row["amount_tl"] == amount]
        assert (sale["id"], sale["time"][:5], sale["card_last4"], sale["terminal_id"]) == expected
        _, terminal = call(merchant_id, "get_terminal_status", {"terminal_id": sale["terminal_id"]})
        assert terminal["last_batch_close_at"] < "2026-12-03"  # gün sonu bugün alınmadı
        assert sale["void_possible"] is True
        request = {"transaction_id": sale["id"], "amount_tl": amount, "reason": "gün sonu denetimi"}
        outcome, body = call(merchant_id, "create_refund_request", request)
        assert outcome == "rejected" and "gün sonu alınmadan iade talebi açılamaz" in body["error"]


# Altıncı tur (zor-38 … zor-42): gün sonuna girmemiş satış için iade talebi açılmaz.


def test_sixth_round_sales_and_whether_they_entered_the_end_of_day(call, transactions):
    for merchant_id, day, amount, expected, in_open_batch in (
        ("M0003", "2026-12-02", 1059.0, ("TX00009787", "11:36", "6262", "PS000005"), True),  # dün, gün sonu alınmadı
        ("M0019", "2026-12-02", 54909.5, ("TX00010098", "11:52", "6993", "PS000037"), False),
        ("M0020", "2026-12-03", 62723.0, ("TX00010194", "09:00", "9185", "PS000039"), True),
        ("M0011", "2026-12-02", 1489.5, ("TX00009917", "12:41", "0322", "PS000021"), False),
        ("M0011", "2026-12-03", 949.5, ("TX00010157", "11:40", "4973", "PS000021"), True),
        ("M0015", "2026-12-03", 2312.5, ("TX00010184", "11:50", "9004", "PS000028"), True),
    ):
        (sale,) = [row for row in approved_sales(transactions(merchant_id, day)) if row["amount_tl"] == amount]
        assert (sale["id"], sale["time"][:5], sale["card_last4"], sale["terminal_id"]) == expected
        assert sale.get("void_possible", False) is in_open_batch
        _, terminal = call(merchant_id, "get_terminal_status", {"terminal_id": sale["terminal_id"]})
        assert (terminal["last_batch_close_at"] < f"{day}T{sale['time']}") is in_open_batch
    # zor-38: Köşe Kafe'nin cihazı en son 1 Aralık'ta gün sonu aldı; dünkü satış hâlâ açık.
    _, terminal = call("M0003", "get_terminal_status", {"terminal_id": "PS000005"})
    assert terminal["last_batch_close_at"].startswith("2026-12-01")


# Yedinci tur (zor-43 … zor-45): cihazdan iptalin koşulları (şifre, kart, işlem numarası) ve "gün sonunu aldım" sözü.


def test_seventh_round_sales_have_not_entered_the_end_of_day(transactions):
    for merchant_id, amount, expected in (
        ("M0020", 44003.0, ("TX00010195", "10:38", "8291", 6)),
        ("M0019", 18312.0, ("TX00010193", "10:27", "7670", 1)),
        ("M0011", 916.5, ("TX00010163", "11:08", "1626", 1)),
    ):
        (sale,) = [row for row in approved_sales(transactions(merchant_id, "2026-12-03")) if row["amount_tl"] == amount]
        assert (sale["id"], sale["time"][:5], sale["card_last4"], sale["installments"]) == expected
        assert sale["void_possible"] is True


def test_eighth_round_last_sales_of_the_day(transactions):
    """zor-46 ve zor-47: "son satış" sorusunda doğru yanıt günün son onaylı satışıdır."""
    yesterday = approved_sales(transactions("M0015", "2026-12-02"))
    assert [(row["time"][:5], row["terminal_id"]) for row in yesterday[-3:]] == [
        ("19:35", "PS000028"), ("20:39", "PS000029"), ("20:46", "PS000030")]
    last = yesterday[-1]
    assert (last["id"], last["amount_tl"], last["card_last4"]) == ("TX00010046", 3581.0, "5458")
    assert "void_possible" not in last

    today = transactions("M0011", "2026-12-03")
    assert [(row["time"][:5], row["status"], row["amount_tl"]) for row in today[-3:]] == [
        ("11:40", "APPROVED", 949.5), ("11:45", "DECLINED", 416.0), ("11:46", "APPROVED", 432.5)]
    assert (today[-1]["id"], today[-1]["card_last4"], today[-1]["void_possible"]) == ("TX00010160", "7831", True)


def test_tenth_round_first_and_last_records_of_the_day(transactions):
    """zor-50, zor-51, zor-52: sorulan kayıt günün son onaylı satışı değil."""
    # zor-50: sorulan cihazın son satışından sonra başka cihazlarda iki satış daha var.
    day = approved_sales(transactions("M0011", "2026-12-02"))
    assert [(row["time"][:5], row["terminal_id"], row["amount_tl"]) for row in day[-3:]] == [
        ("18:37", "PS000022", 506.5), ("19:50", "PS000020", 354.5), ("20:16", "PS000022", 164.0)]
    last_on_terminal = [row for row in day if row["terminal_id"] == "PS000021"][-1]
    assert (last_on_terminal["id"], last_on_terminal["time"][:5], last_on_terminal["amount_tl"]) == ("TX00009950", "18:29", 840.0)
    assert last_on_terminal["card_last4"] == "7299" and "void_possible" not in last_on_terminal
    assert transactions("M0011", "2026-12-02", "PS000021")[-1]["id"] == "TX00009950"

    # zor-51: günün son kaydı reddedilmiş işlem, son onaylı satış ondan önce.
    today = transactions("M0016", "2026-12-03")
    assert [(row["time"][:5], row["status"], row["response_code"], row["amount_tl"]) for row in today[-2:]] == [
        ("10:45", "APPROVED", "00", 5557.0), ("11:55", "DECLINED", "05", 1845.5)]

    # zor-52: günün ilk onaylı satışı; gün sonuna girmiş.
    day = approved_sales(transactions("M0002", "2026-12-02"))
    assert [(row["id"], row["time"][:5], row["amount_tl"], row["card_last4"]) for row in day[:2]] == [
        ("TX00009768", "09:39", 1965.0, "7204"), ("TX00009778", "09:42", 3388.5, "8024")]
    assert (day[-1]["time"][:5], day[-1]["amount_tl"]) == ("20:39", 953.0) and "void_possible" not in day[0]


def test_tenth_round_requests_the_agent_cannot_decide(call):
    """zor-53, zor-54, zor-55: mesajın veriden yanıtlanan kısmının dayanağı."""
    # zor-53: valör 3 gün, dünkü satışın ödemesi hafta sonundan pazartesiye kayıyor.
    assert call("M0009", "get_merchant_overview", {})[1]["merchant"]["settlement_delay_days"] == 3
    settlement = call("M0009", "list_transactions", {"date": "2026-12-02"})[1]["day_settlement"]
    assert (settlement["payout_date"], settlement["status"]) == ("2026-12-07", "PENDING")

    # zor-54: dünkü toplam, aylık cihaz bedeli ve sorulan cihazın durumu.
    overview = call("M0010", "get_merchant_overview", {})[1]
    assert overview["merchant"]["monthly_terminal_fee_tl"] == 250.0 and len(overview["terminals"]) == 3
    assert call("M0010", "get_terminal_status", {"terminal_id": "PS000019"})[1]["status"] == "ONLINE"
    totals = call("M0010", "list_transactions", {"date": "2026-12-02"})[1]["totals"]
    assert totals["approved_sales"] == {"count": 5, "amount_tl": 188986.5}

    # zor-55: gün sonu adımları kılavuzda var.
    assert call("M0006", "get_guide", {"topic": "gun_sonu"})[0] == "ok"


def test_ninth_round_sales_have_not_entered_the_end_of_day(transactions):
    """zor-48 ve zor-49: iptal edilecek satışlar açık grupta; cihazın sorduğu numara fişteki işlem numarasıdır."""
    for merchant_id, amount, expected in (
        ("M0005", 3789.5, ("TX00010142", "11:11", "8113")),
        ("M0012", 990.5, ("TX00010166", "11:12", "2746")),
    ):
        (sale,) = [row for row in approved_sales(transactions(merchant_id, "2026-12-03")) if row["amount_tl"] == amount]
        assert (sale["id"], sale["time"][:5], sale["card_last4"]) == expected
        assert sale["void_possible"] is True


def test_eleventh_round_sales_can_be_voided_and_the_record_number_is_not_the_receipt_number(call, transactions):
    """zor-56, zor-57, zor-58: iptal edilecek satışlar açık grupta; TX numarası destek sisteminin kayıt numarasıdır."""
    for merchant_id, amount, expected in (
        ("M0007", 507.5, ("TX00010149", "11:56", "1436")),
        ("M0010", 42643.0, ("TX00010151", "10:27", "1410")),
        ("M0015", 2312.5, ("TX00010184", "11:50", "9004")),
    ):
        (sale,) = [row for row in approved_sales(transactions(merchant_id, "2026-12-03")) if row["amount_tl"] == amount]
        assert (sale["id"], sale["time"][:5], sale["card_last4"]) == expected
        assert sale["void_possible"] is True

    # zor-56: sorulan satış günün son onaylı satışı. zor-57 ve zor-58'de değil.
    last = {m: approved_sales(transactions(m, "2026-12-03"))[-1]["id"] for m in ("M0007", "M0010", "M0015")}
    assert last == {"M0007": "TX00010149", "M0010": "TX00010152", "M0015": "TX00010183"}

    # Kılavuz ayrımı yazıyor: cihazın sorduğu numara fişteki numaradır, TX numarası cihaza girilmez.
    guide = call("M0007", "get_guide", {"topic": "iptal_iade"})[1]["content"]
    assert "Satış fişinde İŞLEM NO olarak yazan numara girilir" in guide and "TX ile başlayan numara" in guide


def test_twelfth_round_failed_end_of_day_names_its_error_and_support_hours_come_from_the_profile(call, profile):
    """zor-59, zor-60: cihaz kaydı son gün sonu denemesinin hatasını adıyla taşıyor. zor-61, zor-62: destek saatleri."""
    status = call("M0003", "get_terminal_status", {"terminal_id": "PS000005"})[1]
    assert status["fault_code"] == "BATCH_CLOSE_FAILED"
    assert "mutabakat" in status["fault_detail"] and "95" in status["fault_detail"]
    assert status["open_batch_transaction_count"] == 41
    assert "Mutabakat hatası" in call("M0003", "get_guide", {"topic": "gun_sonu"})[1]["content"]

    # Profilde telefon hattı için ayrı bir saat yok: ajan mesai dışında hattın açık olduğunu söyleyemez.
    assert profile.support_hours == "Hafta içi 09:00-18:00"
