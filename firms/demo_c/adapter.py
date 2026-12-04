"""Misal Ödeme adaptörü: firmanın API'sini ajanın beklediği arayüze çevirir.

Firmanın sistemi başvuru API'sine benzemez (bkz. src/mock_tms/legacy.py):
- alan adları Türkçe ve farklı (seriNo, tutar, durum),
- tutarlar "1.250,00" biçiminde metin, oranlar "1,89" biçiminde yüzde,
- tarihler GG.AA.YYYY, zamanlar GG.AA.YYYY SS:DD:SS,
- durum sözcükleri firmaya özgü (AKTIF, ONAY, BEKLIYOR),
- iade bilgisi işlem kaydında değil, ayrı bir uçta,
- hakediş kayıtları hiç sunulmuyor (profilde list_settlements kapalı).

Bu dosya, yeni bir firmaya kurulumda yazılan tek koddur. Doğruluğu şöyle denetlenir:

    uv run posagent firm check demo_c --live --merchant M0001 --date 2026-12-03

Erişim anahtarı gerekiyorsa ortam değişkeninden okunur (örnek: MISAL_API_KEY); profile yazılmaz.
"""

import os
from datetime import date, datetime

import httpx

from posagent.adapters.base import TmsError

CONNECTIONS = {"GSM": "GPRS", "WIFI": "WIFI", "KABLO": "ETHERNET"}
TERMINAL_STATES = {"AKTIF": "ONLINE", "KAPALI": "OFFLINE", "KILITLI": "LOCKED"}
TRANSACTION_TYPES = {"SATIS": "SALE", "IADE": "REFUND"}
TRANSACTION_STATES = {"ONAY": "APPROVED", "RED": "DECLINED", "GERI_ALINDI": "REVERSED", "IPTAL": "VOIDED"}
ENTRY_MODES = {"CIP": "CHIP", "TEMASSIZ": "CONTACTLESS"}
REQUEST_STATES = {"BEKLIYOR": "PENDING_APPROVAL", "ONAYLANDI": "APPROVED", "REDDEDILDI": "REJECTED"}
PRIORITIES = {"LOW": "DUSUK", "NORMAL": "NORMAL", "HIGH": "YUKSEK"}


def kurus(text: str) -> int:
    """ "1.250,00" -> 125000."""
    whole, _, cents = text.partition(",")
    return int(whole.replace(".", "")) * 100 + int(cents or 0)


def tutar(amount_kurus: int) -> str:
    """125000 -> "1.250,00"."""
    return f"{amount_kurus // 100:,}".replace(",", ".") + f",{amount_kurus % 100:02d}"


def bps(text: str) -> int:
    """ "1,89" -> 189."""
    whole, _, fraction = text.partition(",")
    return int(whole) * 100 + int((fraction + "00")[:2])


def iso_day(text: str) -> str:
    return datetime.strptime(text, "%d.%m.%Y").date().isoformat()


def iso_time(text: str | None) -> str | None:
    return None if text is None else datetime.strptime(text, "%d.%m.%Y %H:%M:%S").isoformat()


def firm_day(day: date) -> str:
    return day.strftime("%d.%m.%Y")


class MisalAdapter:
    def __init__(self, base_url: str, *, client: httpx.Client | None = None, timeout: float = 10.0):
        headers = {}
        if os.environ.get("MISAL_API_KEY"):
            headers["Authorization"] = f"Bearer {os.environ['MISAL_API_KEY']}"
        self._client = client or httpx.Client(base_url=base_url, timeout=timeout, headers=headers)
        # Testte verilen istemcinin adresi kök dizindir; uçların ön eki burada eklenir.
        self._prefix = "" if client is None else "/api/v2"

    def _request(self, method: str, path: str, **kwargs):
        try:
            response = self._client.request(method, self._prefix + path, **kwargs)
        except httpx.HTTPError as exc:
            raise TmsError(503, f"Terminal yönetim sistemine ulaşılamadı ({type(exc).__name__})") from exc
        if response.status_code >= 400:
            raise TmsError(response.status_code, self._error_detail(response))
        return response.json()

    @staticmethod
    def _error_detail(response: httpx.Response):
        try:
            error = response.json().get("hata") or {}
        except ValueError:
            return response.text
        if "iadeEdilebilir" in error:  # tutar sınırı: araç katmanı sayıları kuruş olarak bekler
            return {
                "message": error.get("mesaj"),
                "refundable_kurus": kurus(error["iadeEdilebilir"]),
                "already_refunded_kurus": kurus(error["iadeEdilen"]),
                "pending_request_kurus": kurus(error["bekleyenTalep"]),
            }
        return error.get("mesaj")

    # -------------------------------------------------------------- çeviriler

    @staticmethod
    def _terminal_row(row: dict) -> dict:
        return {
            "id": row["seriNo"],
            "model": row["model"],
            "connection_type": CONNECTIONS[row["baglanti"]],
            "status": TERMINAL_STATES[row["durum"]],
            "battery_pct": row["pil"],
            "fault_code": row["arizaKodu"],
        }

    @staticmethod
    def _transaction(row: dict, moves: dict) -> dict:
        refunds = [
            {
                "id": refund["islemNo"],
                "business_date": iso_day(refund["isGunu"]),
                "ts": iso_time(refund["zaman"]),
                "amount_kurus": kurus(refund["tutar"]),
            }
            for refund in moves["iadeler"]
            if refund["asilIslemNo"] == row["islemNo"]
        ]
        requests = [
            {
                "id": request["talepNo"],
                "amount_kurus": kurus(request["tutar"]),
                "status": REQUEST_STATES[request["durum"]],
                "created_at": iso_time(request["acilis"]),
                "decided_at": iso_time(request["karar"]),
            }
            for request in moves["talepler"]
            if request["asilIslemNo"] == row["islemNo"]
        ]
        return {
            "id": row["islemNo"],
            "merchant_id": row["uyeIsyeriNo"],
            "terminal_id": row["cihazSeriNo"],
            "ts": iso_time(row["zaman"]),
            "business_date": iso_day(row["isGunu"]),
            "type": TRANSACTION_TYPES[row["tur"]],
            "amount_kurus": kurus(row["tutar"]),
            "installments": row["taksit"],
            "card_last4": row["kartSon4"],
            "card_scheme": row["kartTipi"],
            "entry_mode": ENTRY_MODES[row["okuma"]],
            "response_code": row["yanitKodu"],
            "status": TRANSACTION_STATES[row["durum"]],
            "auth_code": row["onayKodu"],
            "original_transaction_id": row["asilIslemNo"],
            "in_open_batch": row["gunSonuBekliyor"] == "E",
            "refunds": refunds,
            "refund_requests": requests,
            # Firmanın API'si bu toplamı vermez; taleplerden hesaplanır.
            "pending_refund_kurus": sum(r["amount_kurus"] for r in requests if r["status"] == "PENDING_APPROVAL"),
        }

    # ----------------------------------------------------------------- arayüz

    def get_merchant(self, merchant_id: str) -> dict:
        row = self._request("GET", f"/uye-isyeri/{merchant_id}")
        return {
            "id": row["uyeIsyeriNo"],
            "name": row["unvan"],
            "sector": row["sektor"],
            "city": row["il"],
            "commission_rate_bps": bps(row["komisyonOrani"]),
            "installment_commission_rate_bps": bps(row["taksitKomisyonOrani"]),
            "settlement_delay_days": row["valorGun"],
            "monthly_terminal_fee_kurus": kurus(row["aylikCihazUcreti"]),
        }

    def list_terminals(self, merchant_id: str) -> list[dict]:
        return [self._terminal_row(row) for row in self._request("GET", f"/uye-isyeri/{merchant_id}/cihazlar")]

    def get_terminal_status(self, terminal_id: str) -> dict:
        row = self._request("GET", f"/cihaz/{terminal_id}")
        return {
            **self._terminal_row(row),
            "merchant_id": row["uyeIsyeriNo"],
            "last_seen_at": iso_time(row["sonGorulme"]),
            "signal_strength_pct": row["sinyal"],
            "software_version": row["yazilim"],
            "last_batch_close_at": iso_time(row["sonGunSonu"]),
            "fault_detail": row["arizaAciklama"],
            "fault_response_code": row["ekranKodu"],
            "open_batch_transaction_count": row["acikIslemAdedi"],
        }

    def list_transactions(self, merchant_id: str, on: date, terminal_id: str | None = None) -> list[dict]:
        params = {"tarih": firm_day(on), **({"cihaz": terminal_id} if terminal_id else {})}
        rows = self._request("GET", f"/uye-isyeri/{merchant_id}/islemler", params=params)
        # İade bilgisi ayrı uçtan gelir; gün için tek istekle alınıp işlemlere dağıtılır.
        moves = self._request("GET", f"/uye-isyeri/{merchant_id}/iade-hareketleri", params=params)
        return [self._transaction(row, moves) for row in rows]

    def get_transaction(self, transaction_id: str) -> dict:
        row = self._request("GET", f"/islem/{transaction_id}")
        return self._transaction(row, self._request("GET", f"/islem/{transaction_id}/iade-hareketleri"))

    def list_settlements(self, merchant_id: str, date_from: date, date_to: date) -> list[dict]:
        # Firmanın sistemi hakediş kayıtlarını sunmuyor; profilde araç kapalı olduğu için buraya gelinmez.
        raise TmsError(501, "Bu firmada hakediş kayıtları sunulmuyor")

    def create_ticket(
        self, merchant_id: str, *, category: str, summary: str, priority: str, terminal_id: str | None
    ) -> dict:
        body = {
            "uyeIsyeriNo": merchant_id,
            "cihazSeriNo": terminal_id,
            "konu": category,
            "aciklama": summary,
            "oncelik": PRIORITIES[priority],
        }
        created = self._request("POST", "/destek-talebi", json=body)
        back = {value: key for key, value in PRIORITIES.items()}
        return {"id": created["talepNo"], "status": "OPEN", "priority": back[created["oncelik"]]}

    def _refund_request(self, row: dict) -> dict:
        return {
            "id": row["talepNo"],
            "merchant_id": row["uyeIsyeriNo"],
            "transaction_id": row["islemNo"],
            "amount_kurus": kurus(row["tutar"]),
            "status": REQUEST_STATES[row["durum"]],
            "created_at": iso_time(row["acilis"]),
            "decided_at": iso_time(row["karar"]),
        }

    def create_refund_request(
        self, merchant_id: str, *, transaction_id: str, amount_kurus: int, reason: str
    ) -> dict:
        body = {"uyeIsyeriNo": merchant_id, "islemNo": transaction_id, "tutar": tutar(amount_kurus), "neden": reason}
        return self._refund_request(self._request("POST", "/iade-talebi", json=body))

    def get_refund_request(self, request_id: str) -> dict:
        return self._refund_request(self._request("GET", f"/iade-talebi/{request_id}"))


def create_adapter(base_url: str, *, client=None) -> MisalAdapter:
    return MisalAdapter(base_url, client=client)
