"""Farklı biçimli sahte API: bir firmanın sistemi başvuru API'sine benzemediğinde ne olur.

Gerçek bir kurulumda firmanın sistemi ajanın beklediği biçimde konuşmaz: alan adları Türkçedir,
tutarlar "1.250,00" gibi metindir, tarihler GG.AA.YYYY yazılır, durum sözcükleri firmaya özgüdür,
iade bilgisi ayrı bir uçtan gelir ve bazı veriler (burada hakediş) hiç sunulmaz. Bu modül aynı
sentetik veriyi öyle bir API olarak sunar; `firms/demo_c/adapter.py` onu ajanın beklediği
arayüze geri çevirir. Çekirdek ajan iki durumda da aynıdır.

    uv run mock-tms serve --shape legacy --port 8101

Uçlar (hepsi /api/v2 altında):
    GET  /uye-isyeri/{no}                      işyeri
    GET  /uye-isyeri/{no}/cihazlar             cihaz listesi
    GET  /cihaz/{seriNo}                       cihaz durumu
    GET  /uye-isyeri/{no}/islemler?tarih=      günün işlemleri (iade bilgisi olmadan)
    GET  /uye-isyeri/{no}/iade-hareketleri?tarih=   o günün satışlarına bağlı iadeler ve iade talepleri
    GET  /islem/{islemNo}                      tek işlem
    GET  /islem/{islemNo}/iade-hareketleri     tek işlemin iadeleri ve iade talepleri
    POST /destek-talebi                        destek kaydı
    POST /iade-talebi                          iade talebi
    GET  /iade-talebi/{talepNo}                iade talebinin durumu
Hata gövdesi: {"hata": {"kod": "BULUNAMADI" | "KURAL" | "GECERSIZ", "mesaj": "...", ...}}
"""

from datetime import date, datetime
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

from .app import create_app

PREFIX = "/api/v2"
CONNECTIONS = {"GPRS": "GSM", "WIFI": "WIFI", "ETHERNET": "KABLO"}
TERMINAL_STATES = {"ONLINE": "AKTIF", "OFFLINE": "KAPALI", "LOCKED": "KILITLI"}
TRANSACTION_TYPES = {"SALE": "SATIS", "REFUND": "IADE"}
TRANSACTION_STATES = {"APPROVED": "ONAY", "DECLINED": "RED", "REVERSED": "GERI_ALINDI", "VOIDED": "IPTAL"}
ENTRY_MODES = {"CHIP": "CIP", "CONTACTLESS": "TEMASSIZ"}
REQUEST_STATES = {"PENDING_APPROVAL": "BEKLIYOR", "APPROVED": "ONAYLANDI", "REJECTED": "REDDEDILDI"}
PRIORITIES = {"LOW": "DUSUK", "NORMAL": "NORMAL", "HIGH": "YUKSEK"}


def money(kurus: int) -> str:
    """125000 -> "1.250,00"."""
    whole, cents = divmod(abs(kurus), 100)
    return f"{'-' if kurus < 0 else ''}{whole:,}".replace(",", ".") + f",{cents:02d}"


def parse_money(text: str) -> int:
    """ "1.250,00" -> 125000. Biçim tutmuyorsa ValueError."""
    whole, _, cents = text.strip().partition(",")
    if not whole.replace(".", "").isdigit() or not (cents.isdigit() and len(cents) == 2):
        raise ValueError(f"tutar biçimi hatalı: {text!r}")
    return int(whole.replace(".", "")) * 100 + int(cents)


def rate(bps: int) -> str:
    """189 -> "1,89" (yüzde)."""
    return f"{bps // 100},{bps % 100:02d}"


def stamp(iso: str | None) -> str | None:
    """ "2026-12-03T09:42:10" -> "03.12.2026 09:42:10"; yalnızca tarihse "03.12.2026"."""
    if iso is None:
        return None
    if len(iso) == 10:
        return date.fromisoformat(iso).strftime("%d.%m.%Y")
    return datetime.fromisoformat(iso).strftime("%d.%m.%Y %H:%M:%S")


def parse_day(text: str) -> date:
    return datetime.strptime(text, "%d.%m.%Y").date()


class DestekTalebi(BaseModel):
    uyeIsyeriNo: str
    cihazSeriNo: str | None = None
    konu: str
    aciklama: str
    oncelik: str = "NORMAL"


class IadeTalebi(BaseModel):
    uyeIsyeriNo: str
    islemNo: str
    tutar: str
    neden: str


def _terminal_row(row: dict) -> dict:
    return {
        "seriNo": row["id"],
        "model": row["model"],
        "baglanti": CONNECTIONS[row["connection_type"]],
        "durum": TERMINAL_STATES[row["status"]],
        "pil": row["battery_pct"],
        "arizaKodu": row["fault_code"],
    }


def _transaction(row: dict) -> dict:
    return {
        "islemNo": row["id"],
        "uyeIsyeriNo": row["merchant_id"],
        "cihazSeriNo": row["terminal_id"],
        "zaman": stamp(row["ts"]),
        "isGunu": stamp(row["business_date"]),
        "tur": TRANSACTION_TYPES[row["type"]],
        "tutar": money(row["amount_kurus"]),
        "taksit": row["installments"],
        "kartSon4": row["card_last4"],
        "kartTipi": row["card_scheme"],
        "okuma": ENTRY_MODES[row["entry_mode"]],
        "yanitKodu": row["response_code"],
        "durum": TRANSACTION_STATES[row["status"]],
        "onayKodu": row["auth_code"],
        "asilIslemNo": row["original_transaction_id"],
        "gunSonuBekliyor": "E" if row["in_open_batch"] else "H",
    }


def _refund_moves(rows: list[dict]) -> dict:
    refunds, requests = [], []
    for row in rows:
        refunds += [
            {
                "asilIslemNo": row["id"],
                "islemNo": refund["id"],
                "isGunu": stamp(refund["business_date"]),
                "zaman": stamp(refund["ts"]),
                "tutar": money(refund["amount_kurus"]),
            }
            for refund in row["refunds"]
        ]
        requests += [
            {
                "asilIslemNo": row["id"],
                "talepNo": request["id"],
                "tutar": money(request["amount_kurus"]),
                "durum": REQUEST_STATES[request["status"]],
                "acilis": stamp(request["created_at"]),
                "karar": stamp(request["decided_at"]),
            }
            for request in row["refund_requests"]
        ]
    return {"iadeler": refunds, "talepler": requests}


def _request_view(request: dict) -> dict:
    return {
        "talepNo": request["id"],
        "uyeIsyeriNo": request["merchant_id"],
        "islemNo": request["transaction_id"],
        "tutar": money(request["amount_kurus"]),
        "durum": REQUEST_STATES[request["status"]],
        "acilis": stamp(request["created_at"]),
        "karar": stamp(request.get("decided_at")),
    }


def create_legacy_app(db_path: str | Path) -> FastAPI:
    """Aynı veritabanını farklı biçimde sunan uygulama. İş kuralları başvuru uygulamasından gelir."""
    inner = TestClient(create_app(db_path))
    app = FastAPI(title="Sahte Terminal Yönetim API'si (farklı biçim)", version="2.0")

    def failed(response) -> JSONResponse:
        detail = response.json().get("detail")
        kind = {404: "BULUNAMADI", 409: "KURAL"}.get(response.status_code, "GECERSIZ")
        body = {"kod": kind, "mesaj": detail}
        if isinstance(detail, dict):  # tutar sınırı: sayılar da firma biçiminde döner
            body = {
                "kod": kind,
                "mesaj": detail["message"],
                "iadeEdilebilir": money(detail["refundable_kurus"]),
                "iadeEdilen": money(detail["already_refunded_kurus"]),
                "bekleyenTalep": money(detail["pending_request_kurus"]),
            }
        return JSONResponse({"hata": body}, status_code=response.status_code)

    def bad_request(message: str) -> JSONResponse:
        return JSONResponse({"hata": {"kod": "GECERSIZ", "mesaj": message}}, status_code=422)

    @app.get(f"{PREFIX}/uye-isyeri/{{no}}")
    def uye_isyeri(no: str):
        response = inner.get(f"/merchants/{no}")
        if response.status_code >= 400:
            return failed(response)
        merchant = response.json()
        return {
            "uyeIsyeriNo": merchant["id"],
            "unvan": merchant["name"],
            "sektor": merchant["sector"],
            "il": merchant["city"],
            "komisyonOrani": rate(merchant["commission_rate_bps"]),
            "taksitKomisyonOrani": rate(merchant["installment_commission_rate_bps"]),
            "valorGun": merchant["settlement_delay_days"],
            "aylikCihazUcreti": money(merchant["monthly_terminal_fee_kurus"]),
        }

    @app.get(f"{PREFIX}/uye-isyeri/{{no}}/cihazlar")
    def cihazlar(no: str):
        response = inner.get(f"/merchants/{no}/terminals")
        return failed(response) if response.status_code >= 400 else [_terminal_row(row) for row in response.json()]

    @app.get(f"{PREFIX}/cihaz/{{seri_no}}")
    def cihaz(seri_no: str):
        response = inner.get(f"/terminals/{seri_no}/status")
        if response.status_code >= 400:
            return failed(response)
        row = response.json()
        return {
            **_terminal_row(row),
            "uyeIsyeriNo": row["merchant_id"],
            "sonGorulme": stamp(row["last_seen_at"]),
            "sinyal": row["signal_strength_pct"],
            "yazilim": row["software_version"],
            "sonGunSonu": stamp(row["last_batch_close_at"]),
            "arizaAciklama": row["fault_detail"],
            "ekranKodu": row.get("fault_response_code"),  # eski tohumlanmış veritabanında bu sütun yoktur
            "acikIslemAdedi": row["open_batch_transaction_count"],
        }

    def day_rows(no: str, tarih: str, cihaz: str | None):
        try:
            day = parse_day(tarih)
        except ValueError:
            return None, bad_request("'tarih' GG.AA.YYYY biçiminde olmalı")
        params = {"date": day.isoformat(), **({"terminal_id": cihaz} if cihaz else {})}
        response = inner.get(f"/merchants/{no}/transactions", params=params)
        return (None, failed(response)) if response.status_code >= 400 else (response.json(), None)

    @app.get(f"{PREFIX}/uye-isyeri/{{no}}/islemler")
    def islemler(no: str, tarih: str = Query(...), cihaz: str | None = None):
        rows, error = day_rows(no, tarih, cihaz)
        return error or [_transaction(row) for row in rows]

    @app.get(f"{PREFIX}/uye-isyeri/{{no}}/iade-hareketleri")
    def gunun_iade_hareketleri(no: str, tarih: str = Query(...), cihaz: str | None = None):
        rows, error = day_rows(no, tarih, cihaz)
        return error or _refund_moves(rows)

    @app.get(f"{PREFIX}/islem/{{islem_no}}")
    def islem(islem_no: str):
        response = inner.get(f"/transactions/{islem_no}")
        return failed(response) if response.status_code >= 400 else _transaction(response.json())

    @app.get(f"{PREFIX}/islem/{{islem_no}}/iade-hareketleri")
    def islemin_iade_hareketleri(islem_no: str):
        response = inner.get(f"/transactions/{islem_no}")
        return failed(response) if response.status_code >= 400 else _refund_moves([response.json()])

    @app.post(f"{PREFIX}/destek-talebi", status_code=201)
    def destek_talebi(body: DestekTalebi):
        priority = {value: key for key, value in PRIORITIES.items()}.get(body.oncelik)
        if priority is None:
            return bad_request("'oncelik' DUSUK, NORMAL ya da YUKSEK olmalı")
        response = inner.post(
            "/tickets",
            json={
                "merchant_id": body.uyeIsyeriNo,
                "terminal_id": body.cihazSeriNo,
                "category": body.konu,
                "summary": body.aciklama,
                "priority": priority,
            },
        )
        if response.status_code >= 400:
            return failed(response)
        ticket = response.json()
        return {"talepNo": ticket["id"], "durum": "ACIK", "oncelik": PRIORITIES[ticket["priority"]]}

    @app.post(f"{PREFIX}/iade-talebi", status_code=201)
    def iade_talebi(body: IadeTalebi):
        try:
            amount = parse_money(body.tutar)
        except ValueError:
            return bad_request("'tutar' 1.250,00 biçiminde olmalı")
        response = inner.post(
            "/refund-requests",
            json={
                "merchant_id": body.uyeIsyeriNo,
                "transaction_id": body.islemNo,
                "amount_kurus": amount,
                "reason": body.neden,
            },
        )
        return failed(response) if response.status_code >= 400 else _request_view(response.json())

    @app.get(f"{PREFIX}/iade-talebi/{{talep_no}}")
    def iade_talebi_durumu(talep_no: str):
        response = inner.get(f"/refund-requests/{talep_no}")
        return failed(response) if response.status_code >= 400 else _request_view(response.json())

    return app
