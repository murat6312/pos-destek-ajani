"""Adaptör sözleşme denetimi.

Yeni bir firmanın adaptörü yazıldığında, ajanın beklediği alanların ve türlerin gerçekten
döndüğünü sınar. Firmanın test ortamına karşı çalıştırılır:

    uv run posagent firm check <firma> --live --merchant <işyeri no> [--date YYYY-AA-GG]

Yalnızca okur; `write_ticket` verilmedikçe kayıt açmaz. Bulduğu her uyumsuzluğu hangi çağrıda,
hangi alanda olduğuyla birlikte listeler; liste boşalana kadar adaptör düzeltilir.

Alan listeleri `base.py` içindeki veri sözleşmesinin denetlenebilir halidir: araç katmanı
(tools.py) bu alanları okur, eksik biri çalışma anında hata olur.
"""

from collections.abc import Collection
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta

from ..safety import mask_card_numbers
from .base import TmsAdapter, TmsError

TERMINAL_STATUSES = ("ONLINE", "OFFLINE", "LOCKED")
TRANSACTION_TYPES = ("SALE", "REFUND")
TRANSACTION_STATUSES = ("APPROVED", "DECLINED", "REVERSED", "VOIDED")
REFUND_REQUEST_STATUSES = ("PENDING_APPROVAL", "APPROVED", "REJECTED")
SETTLEMENT_STATUSES = ("PAID", "PENDING", "HELD")

MISSING_ID = "__YOK__"  # var olmayan kayıt denemesi: adaptör 404 ile TmsError fırlatmalı


@dataclass(frozen=True)
class Field:
    name: str
    kind: type = str
    nullable: bool = False
    choices: tuple[str, ...] = ()
    format: str = ""  # "date" | "datetime"
    optional: bool = False  # alan hiç dönmeyebilir; dönerse türü denetlenir


MERCHANT_IDENTITY = (
    Field("id"),
    Field("name"),
    Field("sector"),
    Field("city"),
)
MERCHANT = (
    *MERCHANT_IDENTITY,
    Field("commission_rate_bps", int),
    Field("installment_commission_rate_bps", int),
    Field("settlement_delay_days", int),
    Field("monthly_terminal_fee_kurus", int),
)
TERMINAL_ROW = (
    Field("id"),
    Field("model"),
    Field("connection_type"),
    Field("status", choices=TERMINAL_STATUSES),
    Field("battery_pct", int, nullable=True),
    Field("fault_code", nullable=True),
    # Cihazın ekranda gösterdiği yanıt kodu (örn. "95"). Firma bunu veremiyorsa alan hiç dönmeyebilir.
    Field("fault_response_code", nullable=True, optional=True),
)
TERMINAL_STATUS = (
    *TERMINAL_ROW,
    Field("merchant_id"),
    Field("last_seen_at", format="datetime"),
    Field("signal_strength_pct", int, nullable=True),
    Field("software_version"),
    Field("last_batch_close_at", format="datetime"),
    Field("fault_detail", nullable=True),
    Field("open_batch_transaction_count", int),
)
REFUND = (Field("id"), Field("business_date", format="date"), Field("ts", format="datetime"), Field("amount_kurus", int))
REFUND_REQUEST = (
    Field("id"),
    Field("amount_kurus", int),
    Field("status", choices=REFUND_REQUEST_STATUSES),
    Field("created_at", format="datetime"),
    Field("decided_at", nullable=True, format="datetime"),
)
TRANSACTION = (
    Field("id"),
    Field("merchant_id"),
    Field("terminal_id"),
    Field("ts", format="datetime"),
    Field("business_date", format="date"),
    Field("type", choices=TRANSACTION_TYPES),
    Field("status", choices=TRANSACTION_STATUSES),
    Field("response_code", nullable=True),
    Field("amount_kurus", int),
    Field("installments", int),
    Field("card_last4"),
    Field("card_scheme"),
    Field("entry_mode"),
    Field("original_transaction_id", nullable=True),
    Field("in_open_batch", bool),
    Field("refunds", list),
    Field("refund_requests", list),
    Field("pending_refund_kurus", int),
)
SETTLEMENT = (
    Field("transaction_date", format="date"),
    Field("payout_date", format="date"),
    Field("status", choices=SETTLEMENT_STATUSES),
    Field("sale_count", int),
    Field("gross_kurus", int),
    Field("single_payment_gross_kurus", int),
    Field("installment_gross_kurus", int),
    Field("commission_kurus", int),
    Field("single_payment_commission_kurus", int),
    Field("installment_commission_kurus", int),
    Field("refund_kurus", int),
    Field("chargeback_kurus", int),
    Field("fee_kurus", int),
    Field("net_kurus", int),
    Field("note", nullable=True),
)
TICKET = (Field("id"), Field("status"), Field("priority"))


@dataclass
class ContractReport:
    checked: list[str] = field(default_factory=list)  # yapılan çağrılar ve dönen kayıt sayıları
    problems: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)  # sorun değil ama denetimi eksik bırakan durumlar

    @property
    def ok(self) -> bool:
        return not self.problems


def _well_formed(value: str, kind: str) -> bool:
    try:
        if kind == "date":
            return len(value) == 10 and bool(date.fromisoformat(value))
        # Araç katmanı saati metinden keser (ts[11:19]); bu yüzden biçim sabit olmalı.
        return len(value) >= 19 and value[10] == "T" and bool(datetime.fromisoformat(value))
    except ValueError:
        return False


def check_record(record, fields: tuple[Field, ...], where: str) -> list[str]:
    """Tek bir kaydın alanlarını sözleşmeyle karşılaştırır; uyumsuzlukları döndürür."""
    if not isinstance(record, dict):
        return [f"{where}: sözlük bekleniyordu, {type(record).__name__} geldi"]
    problems = []
    for spec in fields:
        if spec.name not in record:
            if not spec.optional:
                problems.append(f"{where}: '{spec.name}' alanı yok")
            continue
        value = record[spec.name]
        if value is None:
            if not spec.nullable:
                problems.append(f"{where}: '{spec.name}' boş olamaz")
            continue
        # bool, int'in alt türüdür: tam sayı beklenen yerde True/False kabul edilmez.
        if not isinstance(value, spec.kind) or (spec.kind is int and isinstance(value, bool)):
            problems.append(
                f"{where}: '{spec.name}' {spec.kind.__name__} olmalı, {type(value).__name__} geldi ({value!r})"
            )
            continue
        if spec.choices and value not in spec.choices:
            problems.append(f"{where}: '{spec.name}' değeri {value!r}; beklenen: {', '.join(spec.choices)}")
        if spec.format and not _well_formed(value, spec.format):
            wanted = "YYYY-AA-GG" if spec.format == "date" else "YYYY-AA-GGTSS:DD:SS"
            problems.append(f"{where}: '{spec.name}' {wanted} biçiminde olmalı ({value!r})")
    for key, value in record.items():
        if isinstance(value, str) and mask_card_numbers(value)[1]:
            problems.append(f"{where}: '{key}' alanı kart numarasına benzeyen bir değer taşıyor; adaptör maskelemeli")
    return problems


def _expect_not_found(report: ContractReport, label: str, call) -> None:
    """Var olmayan kayıt 404 ile reddedilmeli: yetki denetimi "bulunamadı" ile "ulaşılamadı"yı buradan ayırır."""
    try:
        call()
    except TmsError as exc:
        if exc.status != 404:
            report.problems.append(f"{label}: var olmayan kayıt için TmsError(404) beklenir, {exc.status} geldi")
    except Exception as exc:  # adaptörün kendi hatası sızmış
        report.problems.append(f"{label}: var olmayan kayıt için TmsError(404) beklenir, {type(exc).__name__} fırladı")
    else:
        report.problems.append(f"{label}: var olmayan kayıt için TmsError(404) beklenir, hata fırlamadı")
    report.checked.append(f"{label}: var olmayan kayıt denemesi")


def check_adapter(
    adapter: TmsAdapter,
    merchant_id: str,
    on: date,
    *,
    skip_tools: Collection[str] = (),
    commercial_terms: bool = True,
    write_ticket: bool = False,
) -> ContractReport:
    """Adaptörün okuma çağrılarını `merchant_id` ve `on` günü için dener.

    `skip_tools`: firmada kapatılmış araçlar (profildeki `disabled_tools`); ilgili çağrılar denenmez.
    `commercial_terms`: False ise (profildeki ayar) işyeri kaydında komisyon, valör ve cihaz bedeli aranmaz.
    `write_ticket`: bir deneme destek kaydı açar (yalnızca test ortamında).
    """
    report = ContractReport()

    def call(label: str, function, *args, **kwargs):
        try:
            result = function(*args, **kwargs)
        except TmsError as exc:
            report.problems.append(f"{label}: istek başarısız ({exc.status}: {exc.detail})")
        except Exception as exc:
            report.problems.append(f"{label}: adaptör TmsError dışında bir hata fırlattı ({type(exc).__name__}: {exc})")
        else:
            return result
        return None

    merchant = call("get_merchant", adapter.get_merchant, merchant_id)
    if merchant is None:
        return report  # işyeri okunamıyorsa gerisi anlamsız
    report.checked.append("get_merchant")
    report.problems += check_record(merchant, MERCHANT if commercial_terms else MERCHANT_IDENTITY, "get_merchant")
    _expect_not_found(report, "get_merchant", lambda: adapter.get_merchant(MISSING_ID))

    terminals = call("list_terminals", adapter.list_terminals, merchant_id) or []
    report.checked.append(f"list_terminals: {len(terminals)} cihaz")
    for row in terminals:
        report.problems += check_record(row, TERMINAL_ROW, f"list_terminals[{row.get('id', '?')}]")
    if not terminals:
        report.notes.append("İşyerinin cihazı yok; cihaz durumu denetlenemedi. Cihazı olan bir işyeri verin.")
    if "get_terminal_status" not in skip_tools:
        for row in terminals[:3]:
            status = call("get_terminal_status", adapter.get_terminal_status, row.get("id"))
            if status is None:
                continue
            where = f"get_terminal_status[{row.get('id')}]"
            report.checked.append(where)
            report.problems += check_record(status, TERMINAL_STATUS, where)
            if status.get("merchant_id") != merchant_id:
                report.problems.append(f"{where}: 'merchant_id' {merchant_id!r} olmalı ({status.get('merchant_id')!r})")
        _expect_not_found(report, "get_terminal_status", lambda: adapter.get_terminal_status(MISSING_ID))

    if "list_transactions" not in skip_tools:
        transactions = call("list_transactions", adapter.list_transactions, merchant_id, on) or []
        report.checked.append(f"list_transactions({on.isoformat()}): {len(transactions)} işlem")
        if not transactions:
            report.notes.append(f"{on.isoformat()} gününde işlem yok; işlem alanları denetlenemedi. --date ile işlem olan bir gün verin.")
        for row in transactions:
            where = f"list_transactions[{row.get('id', '?')}]" if isinstance(row, dict) else "list_transactions[?]"
            report.problems += _check_transaction(row, where, merchant_id)
        if transactions and "get_transaction" not in skip_tools:
            first = transactions[0].get("id")
            single = call("get_transaction", adapter.get_transaction, first)
            if single is not None:
                report.checked.append(f"get_transaction[{first}]")
                report.problems += _check_transaction(single, f"get_transaction[{first}]", merchant_id)
        if "get_transaction" not in skip_tools:
            _expect_not_found(report, "get_transaction", lambda: adapter.get_transaction(MISSING_ID))

    if "list_settlements" not in skip_tools:
        start = on - timedelta(days=30)
        settlements = call("list_settlements", adapter.list_settlements, merchant_id, start, on) or []
        report.checked.append(f"list_settlements({start.isoformat()}..{on.isoformat()}): {len(settlements)} kayıt")
        if not settlements:
            report.notes.append("Son 30 günde hakediş kaydı yok; hakediş alanları denetlenemedi.")
        for row in settlements:
            where = f"list_settlements[{row.get('payout_date', '?')}]" if isinstance(row, dict) else "list_settlements[?]"
            report.problems += check_record(row, SETTLEMENT, where)

    if write_ticket:
        ticket = call(
            "create_ticket",
            adapter.create_ticket,
            merchant_id,
            category="diger",
            summary="Entegrasyon denemesi: adaptör sözleşme denetimi. Bu kayıt kapatılabilir.",
            priority="LOW",
            terminal_id=None,
        )
        if ticket is not None:
            report.checked.append(f"create_ticket: {ticket.get('id') if isinstance(ticket, dict) else '?'}")
            report.problems += check_record(ticket, TICKET, "create_ticket")
    return report


def _check_transaction(row, where: str, merchant_id: str) -> list[str]:
    problems = check_record(row, TRANSACTION, where)
    if not isinstance(row, dict):
        return problems
    if row.get("merchant_id") not in (None, merchant_id):
        problems.append(f"{where}: 'merchant_id' {merchant_id!r} olmalı ({row.get('merchant_id')!r})")
    for refund in row.get("refunds") if isinstance(row.get("refunds"), list) else []:
        problems += check_record(refund, REFUND, f"{where}.refunds")
    for request in row.get("refund_requests") if isinstance(row.get("refund_requests"), list) else []:
        problems += check_record(request, REFUND_REQUEST, f"{where}.refund_requests")
    last4 = row.get("card_last4")
    if isinstance(last4, str) and not (len(last4) == 4 and last4.isdigit()):
        problems.append(f"{where}: 'card_last4' dört rakam olmalı ({last4!r})")
    return problems


def render_contract_report(report: ContractReport) -> str:
    lines = ["Adaptör sözleşme denetimi:"]
    lines += [f"  denendi: {item}" for item in report.checked]
    lines += [f"  not: {item}" for item in report.notes]
    if report.problems:
        lines.append(f"Uyumsuzluk: {len(report.problems)}")
        lines += [f"  {item}" for item in report.problems]
        lines.append("Sonuç: adaptör sözleşmeye uymuyor. Yukarıdaki satırları düzeltin.")
    else:
        lines.append("Sonuç: adaptör sözleşmeye uyuyor.")
    return "\n".join(lines)
