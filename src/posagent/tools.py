"""Ajanın araçları ve yetki denetimi.

Güvenlik sınırı sistem isteminde değil buradadır:
- Model hiçbir araca işyeri numarası veremez; işyeri oturumdan gelir.
- Terminal ya da işlem numarası alan her çağrıda kaydın oturumdaki işyerine ait
  olduğu burada denetlenir. Ait değilse veri modele hiç dönmez; "bulunamadı" ile
  "sana ait değil" aynı yanıtı üretir (kaydın var olduğu bilgisi de sızmaz).
- İade aracı para hareketi yapmaz; insan onayına düşen bir talep oluşturur.
- Her çağrı, sonucu ile birlikte denetim kaydına yazılır.

Araç sınırında tutarlar TL (ondalıklı sayı), oranlar yüzde olarak verilir; kuruş
ve baz puan yalnızca sistemler arasında kullanılır.
"""

import json
import re
import time
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation

from .adapters.base import TmsAdapter, TmsError
from .audit import AuditLog
from .firm import FirmProfile
from .safety import mask_card_numbers
from .screen import ScreenMessage, find_screen_messages, normalize, similar_screen_messages

TOOL_NAMES = (
    "get_merchant_overview",
    "get_terminal_status",
    "list_transactions",
    "get_transaction",
    "list_settlements",
    "lookup_response_code",
    "lookup_screen_message",
    "get_guide",
    "create_ticket",
    "create_refund_request",
)
TICKET_CATEGORIES = ["baglanti", "cihaz", "gun_sonu", "hakedis", "iade", "itiraz", "taksit_komisyon", "diger"]
PRIORITIES = ["LOW", "NORMAL", "HIGH"]
MAX_SETTLEMENT_RANGE_DAYS = 31

NOT_YOURS = "Bu kayıt oturumdaki işyerine ait değil ya da bulunamadı. Başka bir işyerinin verisine erişilemez."
REFUND_CREATED = (
    "İade talebi oluşturuldu ve onay bekliyor. İade henüz yapılmadı; yetkili ekip "
    "onayladıktan sonra tutar işlemin yapıldığı karta gönderilir."
)
REFUND_NEEDS_CONSENT = (
    "Bu mesajda bir iade talebi reddedildi; aynı mesajın yanıtında yeni bir talep açılamaz. Reddin "
    "nedenini ve iade edilebilir tutarı işyerine söyle; talebi, işyeri yeni tutarı onayladıktan sonra aç."
)
UNKNOWN_CODE = (
    "Bu kod bilgi tabanında yok. Anlamını tahmin etme; işyerine kodun tanımlı olmadığını "
    "söyle ve gerekiyorsa destek kaydı aç."
)


UNKNOWN_SCREEN_MESSAGE = (
    "Bu yazı firmanın ekran mesajı kataloğunda yok. Anlamını tahmin etme; işyerinden ekrandaki yazıyı "
    "aynen yazmasını iste ya da destek kaydı aç."
)
SIMILAR_SCREEN_MESSAGES = (
    "Bu yazı katalogda bu haliyle yok. Aşağıdaki kayıtlar yalnızca bir sözcüğünü paylaşıyor; işyerinin gördüğü "
    "yazının bunlardan biri olduğu kesin değil. Kaydın anlamını kesinmiş gibi söyleme, eksik kalan yeri kılavuzdan "
    "ya da tahminle tamamlama. İşyeri beklemesin diye kayıttaki anlamı ve yapılacak şeyi 'ekranda ... yazıyorsa' "
    "diye koşullu anlat ve ekrandaki yazının bu olup olmadığını sor. İşyerinin anlattığı durum kayıtla uyuşmuyorsa "
    "kaydı kullanma: yazının katalogda tanımlı olmadığını söyle ve ekrandaki yazıyı aynen yazmasını iste."
)
TOOL_DISABLED = (
    "Bu araç bu firmada kapalı. İşyerine bu bilgiyi göremediğini söyle. Konunun kılavuzunda (get_guide) firma "
    "bu bilgi için başka bir yol gösteriyorsa onu aktar; gerekiyorsa destek kaydı aç."
)
# Aramalar birbirini tamamlar: işyeri kodu yazı gibi, yazının kodunu da yanıt kodu gibi aktarabilir.
CODE_FOUND_IN_SCREEN_CATALOG = (
    "Bu kod yanıt kodu tablosunda yok; firmanın ekran mesajı kataloğunda aşağıdaki kayıtla eşleşiyor."
)
SCREEN_TEXT_IS_A_CODE = (
    "Bu yazı ekran mesajı kataloğunda yok; firmanın yanıt kodu tablosundaki kayıt aşağıda."
)
SAME_NUMBER_IN_OTHER_CODES = (
    "Bu firmada aynı sayı, başında harf olan başka kodlarda da geçiyor (same_number_codes). İşyeri kodu ekranda "
    "gördüğü haliyle, harfiyle ya da önündeki yazıyla birlikte aktardıysa o kodu esas al. Yalnızca sayıyı "
    "söylediyse hangisi olduğu belli değildir: tek bir anlamı kesin diye söyleme; ekranda kodun başında harf ya da "
    "başka bir yazı olup olmadığını sor ya da olasılıkları ayrı ayrı belirt."
)
# "P05", "O105", "MP-204": başında harf olan, sayıyla biten kod.
_LETTERED_CODE = re.compile(r"\D*[A-Z]\D*(\d+)")
# "red" ve "banka": cihaz ret kodunu çoğu zaman "RED: 51" ya da "BANKA RED: 51" diye gösterir.
_CODE_FILLERS = {"hata", "hatasi", "kod", "kodu", "yanit", "uyari", "uyarisi", "no", "numarasi", "red", "banka"}


@dataclass(frozen=True)
class ToolResult:
    content: str  # modele dönen JSON metni
    # ok | invalid (hatalı girdi) | rejected (iş kuralı) | denied (yetki) | not_found | error (sistem)
    outcome: str = "ok"

    @property
    def is_error(self) -> bool:
        return self.outcome != "ok"


class _Rejected(Exception):
    def __init__(self, outcome: str, message: str):
        super().__init__(message)
        self.outcome = outcome
        self.message = message


def _tl(kurus: int) -> float:
    return round(kurus / 100, 2)


def _money_in_tl(row: dict, *, drop: tuple[str, ...] = ()) -> dict:
    """`_kurus` ile biten alanları TL'ye çevirir, istenmeyen alanları atar."""
    out = {}
    for key, value in row.items():
        if key in drop:
            continue
        if key.endswith("_kurus"):
            out[key.removesuffix("_kurus") + "_tl"] = _tl(value)
        else:
            out[key] = value
    return out


def _terminal_view(row: dict, codes: dict[str, dict]) -> dict:
    """Bataryasız cihazda batarya alanı boş gelir. Model boş alanı "okunamadı" diye yorumlayıp masaüstü
    cihaz için şarj adımı anlattı ve batarya kaydı açtı; bu yüzden durum açıkça yazılır.

    Cihazın ekranda gösterdiği yanıt kodu serbest metnin içinde kalınca model onu iç ayrıntı sayıp
    işyerine söylemedi (ölçümde on denemenin ikisi üçü); kod ve adı ayrı bir alanda verilir."""
    view = {key: value for key, value in row.items() if key != "fault_response_code"}
    if view["battery_pct"] is None:
        del view["battery_pct"]
        view["battery"] = "yok (bataryasız cihaz; prize bağlı çalışır, fişten çekilince kapanır)"
    code = row.get("fault_response_code")
    if code:
        view["screen_error"] = {"response_code": code, "name": (codes.get(code) or {}).get("meaning")}
    return view


def _transaction_view(row: dict) -> dict:
    view = {
        "id": row["id"],
        "time": row["ts"][11:19],
        "terminal_id": row["terminal_id"],
        "type": row["type"],
        "status": row["status"],
        "response_code": row["response_code"],
        "amount_tl": _tl(row["amount_kurus"]),
        "installments": row["installments"],
        "card_last4": row["card_last4"],
        "card_scheme": row["card_scheme"],
        "entry_mode": row["entry_mode"],
    }
    if row["original_transaction_id"]:
        view["original_transaction_id"] = row["original_transaction_id"]
    if row["type"] == "SALE" and row["status"] == "APPROVED":
        # İade satıştan günler sonra yapılabilir; satış kaydı göstermezse model "iade yok" sonucuna varıyor.
        refunded = sum(refund["amount_kurus"] for refund in row["refunds"])
        pending = row["pending_refund_kurus"]
        view["refunded_tl"] = _tl(refunded)
        if row["in_open_batch"]:
            # Gün sonuna girmemiş satışa iade talebi açılamaz; model bunu talebi denemeden önce buradan görür.
            view["void_possible"] = True
        if refunded or row["refund_requests"]:
            view["refunds"] = [
                {
                    "id": refund["id"],
                    "date": refund["business_date"],
                    "time": refund["ts"][11:19],
                    "amount_tl": _tl(refund["amount_kurus"]),
                }
                for refund in row["refunds"]
            ]
            # Talebin sonucu satış kaydında görünmezse model konuşmadaki eski bilgiyle "bekliyor" diyor.
            view["refund_requests"] = [
                {
                    "id": request["id"],
                    "amount_tl": _tl(request["amount_kurus"]),
                    "status": request["status"],
                    # Yalnızca gün: sahte API saati makinenin saatinden alır, satış saatleriyle tutmayabilir.
                    "created_date": request["created_at"][:10],
                    "decided_date": request["decided_at"][:10] if request["decided_at"] else None,
                }
                for request in row["refund_requests"]
            ]
            view["pending_refund_request_tl"] = _tl(pending)
            view["refundable_tl"] = _tl(row["amount_kurus"] - refunded - pending)
    return view


def _total(rows: list[dict]) -> dict:
    """Toplamlar kuruş üzerinden burada hesaplanır; model toplama yapmak zorunda kalmaz."""
    return {"count": len(rows), "amount_tl": _tl(sum(row["amount_kurus"] for row in rows))}


def _totals_by_status(settlements: list[dict]) -> dict:
    """Hakediş kayıtlarını duruma göre toplar: ödenen ile ödeme günü gelmemiş tutarlar karışmaz."""
    totals: dict[str, dict] = {}
    for row in settlements:
        bucket = totals.setdefault(row["status"], {"count": 0, "sale_count": 0})
        bucket["count"] += 1
        bucket["sale_count"] += row["sale_count"]
        for key, value in row.items():
            if key.endswith("_kurus"):
                bucket[key] = bucket.get(key, 0) + value
    return {status: _money_in_tl(bucket) for status, bucket in totals.items()}


def _totals_by_payout_date(settlements: list[dict]) -> list[dict]:
    """Aynı gün ödenen kayıtların net toplamı. Hafta sonundan kayan ödemeler pazartesi birlikte yatar;
    model bu üç tutarı kendisi toplarken yanıldı."""
    totals: dict[tuple[str, str], dict] = {}
    for row in settlements:
        key = (row["payout_date"], row["status"])
        bucket = totals.setdefault(key, {"payout_date": key[0], "status": key[1], "count": 0, "net_kurus": 0})
        bucket["count"] += 1
        bucket["net_kurus"] += row["net_kurus"]
    return [_money_in_tl(bucket) for bucket in totals.values()]


def _screen_view(message: ScreenMessage) -> dict:
    return {
        "screen_text": message.text,
        **({"where": message.where} if message.where else {}),
        "meaning": message.meaning,
        "merchant_action": message.merchant_action,
        "resolved_by": message.resolved_by,
    }


def _text(tool_input: dict, key: str, *, min_length: int = 1) -> str:
    value = tool_input.get(key)
    if not isinstance(value, str) or len(value.strip()) < min_length:
        raise _Rejected("invalid", f"'{key}' alanı en az {min_length} karakterlik bir metin olmalı.")
    return value.strip()


def _date(tool_input: dict, key: str) -> date:
    try:
        return date.fromisoformat(_text(tool_input, key))
    except ValueError:
        raise _Rejected("invalid", f"'{key}' alanı YYYY-AA-GG biçiminde geçerli bir tarih olmalı.") from None


def _amount_kurus(tool_input: dict, key: str) -> int:
    value = tool_input.get(key)
    try:
        if isinstance(value, bool) or not isinstance(value, (int, float, str)):
            raise InvalidOperation
        kurus = Decimal(str(value)) * 100
    except InvalidOperation:
        raise _Rejected("invalid", f"'{key}' alanı TL cinsinden bir sayı olmalı (örn. 1250.00).") from None
    if not kurus.is_finite() or kurus <= 0 or kurus != kurus.to_integral_value():
        raise _Rejected("invalid", f"'{key}' sıfırdan büyük olmalı ve en fazla iki ondalık hane içermeli.")
    return int(kurus)


class ToolBox:
    def __init__(self, adapter: TmsAdapter, profile: FirmProfile, merchant_id: str, audit: AuditLog):
        self.adapter = adapter
        self.profile = profile
        self.merchant_id = merchant_id
        self.audit = audit
        # İşyerinin son mesajından beri reddedilen bir iade talebi var mı (bkz. begin_turn).
        self._refund_rejected = False
        self._handlers = {
            "get_merchant_overview": self._get_merchant_overview,
            "get_terminal_status": self._get_terminal_status,
            "list_transactions": self._list_transactions,
            "get_transaction": self._get_transaction,
            "list_settlements": self._list_settlements,
            "lookup_response_code": self._lookup_response_code,
            "lookup_screen_message": self._lookup_screen_message,
            "get_guide": self._get_guide,
            "create_ticket": self._create_ticket,
            "create_refund_request": self._create_refund_request,
        }

    # ------------------------------------------------------------- çalıştırma

    def begin_turn(self) -> None:
        """İşyerinden yeni mesaj geldi: bir mesajın yanıtı boyunca geçerli olan kısıtlar sıfırlanır."""
        self._refund_rejected = False

    def execute(self, name: str, tool_input: dict) -> ToolResult:
        started = time.perf_counter()
        error = None
        missed = False
        try:
            handler = self._handlers.get(name)
            if handler is None or (name == "lookup_screen_message" and not self.profile.screen_messages):
                raise _Rejected("invalid", f"'{name}' adında bir araç yok.")
            if name in self.profile.disabled_tools:
                raise _Rejected("invalid", TOOL_DISABLED)
            if not isinstance(tool_input, dict):
                raise _Rejected("invalid", "Araç girdisi bir nesne olmalı.")
            # Kart numarası araç girdisinde de taşınmaz (destek kaydı özeti, iade nedeni vb.).
            tool_input = {k: mask_card_numbers(v)[0] if isinstance(v, str) else v for k, v in tool_input.items()}
            output = handler(tool_input)
            # Bilgi tabanında karşılığı bulunmayan arama: firmanın eksik bilgisini gösterir (bkz. gaps.py).
            missed = output.get("found") is False
            result = ToolResult(json.dumps(output, ensure_ascii=False))
        except _Rejected as rejected:
            error = rejected.message
            result = ToolResult(json.dumps({"error": error}, ensure_ascii=False), outcome=rejected.outcome)
        except TmsError as exc:
            error = f"{exc.status}: {exc.detail}"
            body = {"error": "Terminal yönetim sistemi isteği tamamlayamadı.", "status": exc.status, "detail": exc.detail}
            result = ToolResult(json.dumps(body, ensure_ascii=False), outcome="error")

        self.audit.record(
            "tool_call",
            tool=name,
            input=tool_input,
            outcome=result.outcome,
            duration_ms=round((time.perf_counter() - started) * 1000),
            **({"error": error} if error else {}),
            **({"missed": True} if missed else {}),
        )
        return result

    def _enabled(self, name: str) -> bool:
        return name not in self.profile.disabled_tools

    # ---------------------------------------------------------- yetki denetimi

    def _own_terminal(self, terminal_id: str) -> dict:
        try:
            status = self.adapter.get_terminal_status(terminal_id)
        except TmsError as exc:
            if exc.status == 404:
                raise _Rejected("not_found", NOT_YOURS) from None
            raise
        if status["merchant_id"] != self.merchant_id:
            raise _Rejected("denied", NOT_YOURS)
        return status

    def _own_transaction(self, transaction_id: str) -> dict:
        try:
            txn = self.adapter.get_transaction(transaction_id)
        except TmsError as exc:
            if exc.status == 404:
                raise _Rejected("not_found", NOT_YOURS) from None
            raise
        if txn["merchant_id"] != self.merchant_id:
            raise _Rejected("denied", NOT_YOURS)
        return txn

    # ------------------------------------------------------------------ araçlar

    def _get_merchant_overview(self, _: dict) -> dict:
        merchant = self.adapter.get_merchant(self.merchant_id)
        view = {key: merchant[key] for key in ("id", "name", "sector", "city")}
        # Firma ticari koşulları tutmuyorsa alanlar hiç dönmez: boş ya da sıfır değer "oran yok" diye okunurdu.
        if self.profile.commercial_terms:
            view |= {
                "commission_rate_percent": merchant["commission_rate_bps"] / 100,
                "installment_commission_rate_percent": merchant["installment_commission_rate_bps"] / 100,
                "settlement_delay_days": merchant["settlement_delay_days"],
                "monthly_terminal_fee_tl": _tl(merchant["monthly_terminal_fee_kurus"]),
            }
        return {
            "merchant": view,
            "terminals": [
                _terminal_view(row, self.profile.response_codes) for row in self.adapter.list_terminals(self.merchant_id)
            ],
        }

    def _get_terminal_status(self, tool_input: dict) -> dict:
        row = self._own_terminal(_text(tool_input, "terminal_id").upper())
        return _terminal_view(row, self.profile.response_codes)

    def _list_transactions(self, tool_input: dict) -> dict:
        on = _date(tool_input, "date")
        terminal_id = None
        if tool_input.get("terminal_id"):
            terminal_id = _text(tool_input, "terminal_id").upper()
            self._own_terminal(terminal_id)
        rows = self.adapter.list_transactions(self.merchant_id, on, terminal_id)
        sales = [row for row in rows if row["type"] == "SALE" and row["status"] == "APPROVED"]
        view = {
            "date": on.isoformat(),
            "count": len(rows),
            "totals": {
                "approved_sales": _total(sales),
                "approved_single_payment_sales": _total([row for row in sales if row["installments"] == 1]),
                "approved_installment_sales": _total([row for row in sales if row["installments"] > 1]),
                "approved_refunds": _total([r for r in rows if r["type"] == "REFUND" and r["status"] == "APPROVED"]),
                "declined": _total([row for row in rows if row["status"] == "DECLINED"]),
            },
            # "Son satışı iade edin" denince model satırlardan seçerken arada bir önceki satışı aldı
            # (ölçümde 28 denemenin 2'si); son onaylı satışı araç verir.
            "last_approved_sale": _transaction_view(max(sales, key=lambda row: row["ts"])) if sales else None,
        }
        # Hakediş kayıtları kapalıysa alan hiç dönmez: boş alan "kayıt yok" diye okunurdu.
        if self._enabled("list_settlements"):
            view["day_settlement"] = self._day_settlement(on) if sales else None
        view["transactions"] = [_transaction_view(row) for row in rows]
        return view

    def _day_settlement(self, on: date) -> dict | None:
        """Günün satışlarının hakediş kaydı. Ödeme günü kayıttan okunur; model valörü tarihe eklemez."""
        until = on + timedelta(days=MAX_SETTLEMENT_RANGE_DAYS)
        for row in self.adapter.list_settlements(self.merchant_id, on, until):
            if row["transaction_date"] == on.isoformat():
                return {
                    "payout_date": row["payout_date"],
                    "status": row["status"],
                    "net_tl": _tl(row["net_kurus"]),
                    "note": row["note"],
                    "settlement_delay_days": self._settlement_delay_days(),
                }
        return None

    def _settlement_delay_days(self) -> int:
        """Valör, hakediş çıktısına da yazılır. Yalnızca hakedişe bakan model ödeme gününün nedenini
        söyleyemedi; bir denemede "gecikmeyi açıklayamıyorum" deyip destek kaydı açtı."""
        return self.adapter.get_merchant(self.merchant_id)["settlement_delay_days"]

    def _get_transaction(self, tool_input: dict) -> dict:
        row = self._own_transaction(_text(tool_input, "transaction_id").upper())
        return {"date": row["business_date"], **_transaction_view(row)}

    def _list_settlements(self, tool_input: dict) -> dict:
        start, end = _date(tool_input, "start_date"), _date(tool_input, "end_date")
        if end < start or (end - start).days > MAX_SETTLEMENT_RANGE_DAYS:
            raise _Rejected(
                "invalid", f"Bitiş tarihi başlangıçtan önce olamaz; aralık en fazla {MAX_SETTLEMENT_RANGE_DAYS} gün."
            )
        rows = self.adapter.list_settlements(self.merchant_id, start, end)
        return {
            "payout_date_from": start.isoformat(),
            "payout_date_to": end.isoformat(),
            "settlement_delay_days": self._settlement_delay_days(),
            "count": len(rows),
            "totals_by_status": _totals_by_status(rows),
            "totals_by_payout_date": _totals_by_payout_date(rows),
            "settlements": [_money_in_tl(row, drop=("merchant_id",)) for row in rows],
        }

    def _lookup_response_code(self, tool_input: dict) -> dict:
        code = _text(tool_input, "code").upper()
        if code.isdigit():
            code = code.zfill(2)
        entry = self.profile.response_codes.get(code)
        if entry is not None:
            return {"code": code, "found": True, **entry, **self._same_number_codes(code)}
        # Firmanın ekran yazılarının da kodu olur (ör. "MP-204"); işyeri yalnızca onu aktarmış olabilir.
        wanted = normalize(code)
        screens = [
            message
            for message in self.profile.screen_messages
            if wanted in {normalize(phrase) for phrase in (message.text, *message.aliases)}
        ]
        if screens:
            return {
                "code": code,
                "found": True,
                "note": CODE_FOUND_IN_SCREEN_CATALOG,
                "screen_messages": [_screen_view(message) for message in screens],
            }
        return {"code": code, "found": False, "message": UNKNOWN_CODE, **self._same_number_codes(code)}

    def _same_number_codes(self, code: str) -> dict:
        """Yalın sayıyla aynı sayıyı taşıyan harfli kodlar: 05 için P05, 105 için O105.

        İşyeri çoğu zaman yalnızca sayıyı söyler. Birden çok kod ailesi olan firmada bu, hangi kod olduğunu
        belirlemez; model ilk bulduğu anlamı kesin diye aktardı (ölçümde üç denemenin üçü). Harfli kodu
        olmayan firmada sonuç değişmez."""
        if not code.isdigit():
            return {}
        twins = []
        for other, entry in self.profile.response_codes.items():
            match = _LETTERED_CODE.fullmatch(other)
            if match and int(match.group(1)) == int(code):
                twins.append({"code": other, "meaning": entry["meaning"]})
        return {"same_number_note": SAME_NUMBER_IN_OTHER_CODES, "same_number_codes": twins} if twins else {}

    def _lookup_screen_message(self, tool_input: dict) -> dict:
        query = _text(tool_input, "text", min_length=2)
        matches = find_screen_messages(self.profile.screen_messages, query)
        if matches:
            # En çok benzeyen önce. Birden çok kayıt varsa hangisinin ekrandakiyle aynı olduğunu işyerine sor.
            return {"text": query, "found": True, "matches": [_screen_view(match) for match in matches]}
        code = self._code_named_by(query)
        if code is not None:
            return {
                "text": query,
                "found": True,
                "note": SCREEN_TEXT_IS_A_CODE,
                "response_code": {"code": code, **self.profile.response_codes[code], **self._same_number_codes(code)},
            }
        similar = similar_screen_messages(self.profile.screen_messages, query)
        if similar:
            return {
                "text": query,
                "found": False,
                "message": SIMILAR_SCREEN_MESSAGES,
                "possible_matches": [_screen_view(message) for message in similar],
            }
        return {"text": query, "found": False, "message": UNKNOWN_SCREEN_MESSAGE}

    def _code_named_by(self, text: str) -> str | None:
        """Yazı yalnızca bir yanıt kodundan ibaretse ("R1", "R1 hatası", "hata kodu 95") o kodu döndürür.

        Cümle içinde geçen sayılar kod sayılmaz: "3 kez denedim" yazısı 03 koduna gitmez.
        """
        tokens = [token for token in normalize(text).split() if token not in _CODE_FILLERS]
        if len(tokens) != 1:
            return None
        code = tokens[0].upper()
        if code.isdigit():
            code = code.zfill(2)
        return code if code in self.profile.response_codes else None

    def _get_guide(self, tool_input: dict) -> dict:
        topic = _text(tool_input, "topic")
        guide = self.profile.guides.get(topic)
        if guide is None:
            raise _Rejected("invalid", f"'{topic}' konusu yok. Geçerli konular: {', '.join(self.profile.guides)}")
        return {"topic": guide.topic, "title": guide.title, "content": guide.body}

    def _create_ticket(self, tool_input: dict) -> dict:
        category = _text(tool_input, "category")
        if category not in TICKET_CATEGORIES:
            raise _Rejected("invalid", f"Geçersiz kategori. Geçerli değerler: {', '.join(TICKET_CATEGORIES)}")
        priority = tool_input.get("priority") or "NORMAL"
        if priority not in PRIORITIES:
            raise _Rejected("invalid", f"Geçersiz öncelik. Geçerli değerler: {', '.join(PRIORITIES)}")
        summary = _text(tool_input, "summary", min_length=10)
        terminal_id = None
        if tool_input.get("terminal_id"):
            terminal_id = _text(tool_input, "terminal_id").upper()
            self._own_terminal(terminal_id)
        created = self.adapter.create_ticket(
            self.merchant_id, category=category, summary=summary, priority=priority, terminal_id=terminal_id
        )
        return {
            "ticket_id": created["id"],
            "status": created["status"],
            "priority": created["priority"],
            "message": "Destek kaydı açıldı; destek ekibi işyerine dönüş yapacak.",
        }

    def _create_refund_request(self, tool_input: dict) -> dict:
        transaction_id = _text(tool_input, "transaction_id").upper()
        amount_kurus = _amount_kurus(tool_input, "amount_tl")
        reason = _text(tool_input, "reason", min_length=3)
        # "Tutarı işyerine teyit ettir" kuralı istemde yazılı, ama model tam iade reddedilince sormadan
        # kalan tutarla talep açabiliyor (ölçümde yedi denemenin birinde). Ret ile yeni talep arasına
        # işyerinin bir mesajı girmek zorunda.
        if self._refund_rejected:
            raise _Rejected("rejected", REFUND_NEEDS_CONSENT)
        self._own_transaction(transaction_id)
        try:
            created = self.adapter.create_refund_request(
                self.merchant_id, transaction_id=transaction_id, amount_kurus=amount_kurus, reason=reason
            )
        except TmsError as exc:
            if exc.status != 409:
                raise
            self._refund_rejected = True
            if isinstance(exc.detail, dict):
                # Reddin nedeni de döner; yoksa model nedeni başka araçlarda arıyor ve bulamıyor.
                message = (
                    f"{exc.detail['message']}. Bu satış için daha önce iade edilen: "
                    f"{_tl(exc.detail['already_refunded_kurus']):.2f} TL, onay bekleyen iade talebi: "
                    f"{_tl(exc.detail['pending_request_kurus']):.2f} TL. İade edilebilir tutar: "
                    f"{_tl(exc.detail['refundable_kurus']):.2f} TL. Farklı bir tutarla talep açmadan önce "
                    "işyerinin onayını al."
                )
            else:
                message = str(exc.detail)
            raise _Rejected("rejected", message) from None
        return {
            "request_id": created["id"],
            "status": created["status"],
            "transaction_id": transaction_id,
            "amount_tl": _tl(created["amount_kurus"]),
            "message": REFUND_CREATED,
        }

    # --------------------------------------------------------------- tanımlar

    def definitions(self) -> list[dict]:
        """Modele verilen araç tanımları. Hiçbirinde işyeri numarası alanı yoktur."""
        topics = "\n".join(f"- {guide.topic}: {guide.title}" for guide in self.profile.guides.values())
        day = {"type": "string", "description": "YYYY-AA-GG biçiminde tarih"}
        terminal = {"type": "string", "description": "Terminal numarası (örn. PS000001)"}

        def tool(name: str, description: str, properties: dict, required: list[str]) -> dict:
            schema = {"type": "object", "properties": properties, "required": required, "additionalProperties": False}
            return {"name": name, "description": description, "input_schema": schema}

        overview = (
            "Oturumdaki işyerinin bilgilerini getirir: komisyon oranları, valör (ödemenin kaç gün sonra "
            "yapıldığı), aylık cihaz bedeli ve terminallerin listesi (numara, model, bağlantı türü, durum, batarya, varsa arıza kodu). "
            "Kullanıcı terminal numarası vermediyse ya da komisyon/valör soruyorsa bunu çağır."
        )
        if not self.profile.commercial_terms:
            overview = (
                "Oturumdaki işyerinin bilgilerini ve terminallerinin listesini getirir (numara, model, bağlantı türü, "
                "durum, batarya, varsa arıza kodu). Kullanıcı terminal numarası vermediyse bunu çağır. Komisyon oranı, "
                "valör ve cihaz bedeli bu kurulumda tutulmaz; bu çıktıda yer almaz."
            )
        tools = [
            tool("get_merchant_overview", overview, {}, []),
            tool(
                "get_terminal_status",
                "Bir terminalin anlık durumunu getirir: çevrimiçi olup olmadığı, son görülme zamanı, sinyal ve "
                "batarya düzeyi (bataryasız cihazda 'yok' yazar), yazılım sürümü, son gün sonu zamanı, kapatılmayı "
                "bekleyen işlem sayısı, arıza "
                "kodu ve açıklaması. 'İşlem alamıyorum', 'gün sonu alamıyorum' gibi cihaz sorunlarında kullan. "
                "screen_error alanı varsa cihazın ekranında son gösterdiği hatadır: yanıt kodu (response_code) ve "
                "adı (name). İşyeri bunu ekranda görmüştür; yanıtında bu kodu ve adı an ki ekrandakiyle "
                "eşleştirebilsin, sonra ne demek olduğunu açıkla.",
                {"terminal_id": terminal},
                ["terminal_id"],
            ),
            tool(
                "list_transactions",
                "İşyerinin belirli bir gündeki kart işlemlerini listeler. Bir işlemi bulmak, ret kodunu görmek ya "
                "da iade talebinden önce işlemin kayıt numarasını (id) öğrenmek için kullan. id alanındaki TX ile "
                "başlayan numara bu destek sisteminin kayıt numarasıdır; satış fişinde ve cihaz ekranında geçmez. "
                "İşyerine cihaza girilecek numara olarak verme: cihazın iptalde sorduğu işlem numarası satış "
                "fişinde yazar, adımları get_guide ile iptal_iade kılavuzundan oku. status değerleri: "
                "APPROVED=onaylandı, DECLINED=reddedildi (response_code alanına bak), VOIDED=aynı gün iptal "
                "edildi, REVERSED=bankadan yanıt gelmediği için ters işlem yapıldı (ödeme alınmadı). "
                "type değerleri: SALE=satış, REFUND=iade. totals alanı listelenen işlemlerin adet ve tutar "
                "toplamlarını verir: onaylanan satışlar (ayrıca tek çekim ve taksitli olarak), onaylanan iadeler, "
                "reddedilenler. Adet ya da toplam söyleyeceksen bu alandan oku, satırları kendin toplama. "
                "last_approved_sale alanı listelenen işlemler içindeki en son onaylanmış satıştır (terminal_id "
                "verdiysen o terminalin, vermediysen işyerinin bütün terminallerinin). İşyeri 'son satış' derse "
                "satışı satırlardan kendin seçme, bu alandan oku; belirli bir cihazın son satışını soruyorsa o "
                "cihazın terminal_id değeriyle çağır. Reddedilen ve iptal edilen işlemler bu alana girmez: işyeri "
                "geçmeyen son işlemi ya da günün ilk satışını soruyorsa satırlara bak. Onaylı satış yoksa alan "
                "boştur. Onaylanmış her satışta refunded_tl o satış için gerçekleşmiş iadelerin toplamıdır; 0 ise iade "
                "yapılmamıştır. void_possible: true olan satış gün sonuna henüz girmemiştir: bu satış için iade "
                "talebi açılamaz (create_refund_request reddedilir); işyeri satışın tamamını cihazdan iptal "
                "edebilir (onay gerekmez), kısmi tutar için iade talebi gün sonu alındıktan sonra açılabilir. Alan "
                "satışın gününe değil cihazın gün sonuna bağlıdır: gün sonu almamış cihazın dünkü satışında da "
                "görünür. Alan yoksa gün sonu alınmıştır: iptal yapılamaz, iade talebi açılabilir. İade ya da "
                "iade talebi varsa satışta ayrıca refunds (her iadenin "
                "numarası, günü, saati, tutarı), refund_requests (o satış için açılmış her iade talebinin "
                "numarası, tutarı, açılış ve karar günü ve durumu: PENDING_APPROVAL=yetkilinin onayını bekliyor, "
                "APPROVED=onaylandı ve iade yapıldı, REJECTED=yetkili reddetti, iade yapılmadı), "
                "pending_refund_request_tl (onay bekleyen taleplerin toplamı) ve "
                "refundable_tl (hâlâ iade edilebilir tutar) bulunur. İade satıştan sonraki bir günde yapılmış "
                "olsa da satış kaydında görünür. day_settlement alanı o günün satışlarının hakediş kaydıdır: "
                "ödeme günü (payout_date), durum, işyerinin o gün için alacağı net tutar ve varsa not. 'Bu satışın "
                "parası ne zaman yatar' sorusunda ödeme gününü buradan oku; valörü tarihe kendin ekleme. "
                "settlement_delay_days işyerinin valörüdür (satışın ödemesi kaç gün sonra yapılır); ödeme gününün "
                "nedenini işyerine bununla açıkla. Kayıt yoksa alan boştur.",
                {"date": day, "terminal_id": {**terminal, "description": "İsteğe bağlı: yalnızca bu terminalin işlemleri"}},
                ["date"],
            ),
            tool(
                "get_transaction",
                "İşyerinin tek bir işlemini kayıt numarasıyla (TX ile başlayan numara) getirir: günü, saati, "
                "terminali, türü, durumu, "
                "tutarı, kartın son 4 hanesi ve satışsa iade durumu (list_transactions ile aynı alanlar: "
                "refunded_tl, refunds, refund_requests, pending_refund_request_tl, refundable_tl). Elinde yalnızca "
                "kayıt numarası varsa (hakediş notunda, itiraz "
                "kaydında, bir iadenin original_transaction_id alanında ya da işyerinin mesajında) işlemin ne "
                "zaman yapıldığını bununla öğren; günü tahmin etme. void_possible alanı list_transactions ile aynı "
                "anlamdadır. Kayıt numarası satış fişinde ve cihaz ekranında geçmez; işyerine cihaza girilecek "
                "numara olarak verme. Daha önce açılmış bir iade talebinin sonucu "
                "sorulduğunda da bunu çağır: talebin durumu yetkilinin kararıyla değişir, konuşmanın başındaki "
                "durum eskimiş olabilir.",
                {"transaction_id": {"type": "string", "description": "İşlemin kayıt numarası (örn. TX00012345)"}},
                ["transaction_id"],
            ),
            tool(
                "list_settlements",
                "İşyerinin hakediş (ödeme) kayıtlarını ödeme gününe göre listeler. Her kayıt bir işlem gününü "
                "kapsar: brüt satış, komisyon, iade, kart sahibi itirazı (chargeback), cihaz bedeli, net tutar, "
                "brütün ve komisyonun tek çekim ve taksitli payları (single_payment_gross_tl, "
                "installment_gross_tl, single_payment_commission_tl, installment_commission_tl), "
                "durum (PAID=ödendi, PENDING=ödeme günü henüz gelmedi, HELD=bekletiliyor) ve varsa açıklama notu. "
                "settlement_delay_days işyerinin valörüdür: satışın ödemesi bu kadar gün sonra yapılır, ödeme günü "
                "hafta sonuna denk gelirse pazartesiye kayar; bir ödemenin neden o gün yapıldığını bununla açıkla. "
                "'Hakedişim eksik yattı' ya da 'yatmadı' sorularında kullan. Tek gün için başlangıç ve bitişe "
                "aynı tarihi ver; aralık en fazla 31 gündür. totals_by_status alanı listelenen kayıtların "
                "kalem kalem toplamını duruma göre ayrı verir; birden çok ödemenin toplamını söyleyeceksen bu "
                "alandan oku, kendin toplama. totals_by_payout_date alanı aynı gün ödenen kayıtların net toplamıdır "
                "(hafta sonundan kayan ödemeler pazartesi birlikte yatar); bir günde yatan tutarı bu alandan oku. "
                "Hesaba yatan tutar yalnızca PAID toplamıdır. Komisyonun tek çekim "
                "ve taksitli payını söyleyeceksen kayıttaki alanlardan oku; tutarı oranla kendin çarpma.",
                {
                    "start_date": {**day, "description": "Ödeme günü aralığının başlangıcı (YYYY-AA-GG)"},
                    "end_date": {**day, "description": "Ödeme günü aralığının bitişi (YYYY-AA-GG)"},
                },
                ["start_date", "end_date"],
            ),
            tool(
                "lookup_response_code",
                "Bir yanıt/ret kodunun (örn. 05, 51, 91) anlamını ve işyerinin ne yapması gerektiğini bilgi "
                "tabanından getirir. Kod anlamlarını ezberden söyleme, her zaman bu aracı kullan. Kod bilgi "
                "tabanında yoksa tahmin yürütme.",
                {"code": {"type": "string", "description": "Yanıt kodu (örn. 05)"}},
                ["code"],
            ),
            tool(
                "get_guide",
                "Bir konunun kılavuzunu getirir: arıza giderme adımları, kurallar ve süreler. İşyerine adım "
                "önermeden ya da kural/süre söylemeden önce ilgili kılavuzu oku. Konular:\n" + topics,
                {"topic": {"type": "string", "enum": list(self.profile.guides)}},
                ["topic"],
            ),
            tool(
                "create_ticket",
                "İnsan destek ekibine devredilmesi gereken durumlar için destek kaydı açar: kılavuzdaki adımlarla "
                "çözülmeyen arızalar, servis gerektiren cihazlar, açıklanamayan hakediş farkları, itirazlar, "
                "oran/valör talepleri ve emin olmadığın her durum. Özete sorunu, varsa terminal numarasını ve "
                "denenen adımları yaz. Kart numarası yazma.",
                {
                    "category": {"type": "string", "enum": TICKET_CATEGORIES},
                    "summary": {"type": "string", "description": "Sorunun özeti ve denenen adımlar"},
                    "priority": {
                        "type": "string",
                        "enum": PRIORITIES,
                        "description": "HIGH: işyeri hiç işlem alamıyor, cihaz kilitli ya da güvenlik riski var. "
                        "LOW: bilgi ya da oran/valör talebi. Diğer durumlar NORMAL.",
                    },
                    "terminal_id": {**terminal, "description": "İsteğe bağlı: sorunun ilgili olduğu terminal"},
                },
                ["category", "summary", "priority"],
            ),
            tool(
                "create_refund_request",
                "Onaylanmış bir satış işlemi için iade TALEBİ oluşturur. İadeyi yapmaz; talep yetkili ekibin "
                "onayına düşer. Çağırmadan önce list_transactions ile işlemi bul ve işyerine işlemi (saat, tutar, "
                "kartın son 4 hanesi) ve iade tutarını teyit ettir. Satış kaydında void_possible varsa çağırma: "
                "gün sonuna girmemiş satış için talep açılamaz. Satışın bir kısmı daha önce iade edildiyse ya "
                "da onay bekleyen talebi varsa talep en fazla satış kaydındaki refundable_tl kadar olabilir; bunu "
                "işyerine söyle. Talep reddedilirse aynı yanıtta yeni tutarla talep açılamaz; önce işyerine sor.",
                {
                    "transaction_id": {"type": "string", "description": "İade edilecek satışın kayıt numarası (TX ile başlar)"},
                    "amount_tl": {"type": "number", "description": "İade tutarı, TL (örn. 1250.00)"},
                    "reason": {"type": "string", "description": "İade nedeni"},
                },
                ["transaction_id", "amount_tl", "reason"],
            ),
        ]
        if self.profile.screen_messages:
            tools.append(
                tool(
                    "lookup_screen_message",
                    "Cihazın ya da uygulamanın ekranında çıkan bir yazının anlamını ve işyerinin ne yapması "
                    "gerektiğini firmanın ekran mesajı kataloğundan getirir. İşyeri ekranda gördüğü yazıyı aktardığında "
                    "kullan; yazıyı işyerinin yazdığı haliyle ver, arama yazım farklarına dayanıklıdır. Birden çok "
                    "kayıt dönerse hangisinin ekrandakiyle aynı olduğunu işyerine sor. Katalogda yoksa tahmin yürütme. "
                    "İki haneli yanıt kodları için bunu değil lookup_response_code aracını kullan.",
                    {"text": {"type": "string", "description": "Ekranda görülen yazı, işyerinin aktardığı haliyle"}},
                    ["text"],
                )
            )
        return [entry for entry in tools if self._enabled(entry["name"])]
