"""Firmaya özel veri kalıpları.

Temel sentetik veri her firmada aynıdır. Bir firmanın kendi cihaz modelleri, arıza kodları ve ret
kodlarıyla ilgili durumlar, firma klasöründeki `scenarios.yaml` dosyasıyla bu verinin üzerine
uygulanır; kod yazmak gerekmez.

    terminals:
      - id: PS000021
        set:
          model: YN20
          fault_code: Z_RAPORU_BEKLIYOR
          fault_detail: "Son Z raporunun üzerinden 24 saat geçti."
          last_batch_close: {days_ago: 2, time: "22:10"}
    transactions:
      - terminal_id: PS000027
        days_ago: 0
        time: "10:15:00"
        amount_tl: 480.00
        status: DECLINED
        response_code: Q1
        card_last4: "7310"
    settlements:
      - merchant_id: M0017
        transaction_days_ago: 1
        set: {status: HELD, note: "Belge bekleniyor."}

Sınırlar bilerek dardır. Yalnızca hakedişe girmeyen işlemler eklenebilir (reddedilen, ters işlem
yapılan, iptal edilen) ve hakedişte yalnızca durum ile not değişir; böylece işlemlerle hakediş
kalemleri tutarlı kalır. Günler "bugünden kaç gün önce" olarak yazılır: dosya hangi veri günüyle
üretilirse üretilsin aynı durumu kurar.
"""

import re
import sqlite3
from datetime import date, datetime, time, timedelta
from pathlib import Path

import yaml

SCENARIOS_FILE = "scenarios.yaml"

_TERMINAL_FIELDS = {
    "model", "connection_type", "status", "signal_strength_pct", "battery_pct", "software_version",
    "fault_code", "fault_detail", "fault_response_code",
}  # fmt: skip
_TERMINAL_MOMENTS = {"last_seen": "last_seen_at", "last_batch_close": "last_batch_close_at"}
_TERMINAL_STATUSES = ("ONLINE", "OFFLINE", "LOCKED")
_CONNECTION_TYPES = ("GPRS", "WIFI", "ETHERNET")
_UNSETTLED_STATUSES = ("DECLINED", "REVERSED", "VOIDED")
_SETTLEMENT_FIELDS = {"status", "note"}
_SETTLEMENT_STATUSES = ("PAID", "PENDING", "HELD")
_TRANSACTION_FIELDS = {
    "terminal_id", "days_ago", "time", "amount_tl", "status", "response_code", "card_last4", "card_scheme",
    "entry_mode", "installments",
}  # fmt: skip


class ScenarioError(ValueError):
    pass


def _fail(where: str, message: str) -> None:
    raise ScenarioError(f"{where}: {message}")


def _days_ago(entry: dict, key: str, where: str) -> int:
    value = entry.get(key)
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        _fail(where, f"'{key}' sıfır ya da daha büyük bir tam sayı olmalı (bugünden kaç gün önce)")
    return value


def _time(entry: dict, where: str) -> time:
    value = str(entry.get("time"))
    try:
        if not re.fullmatch(r"\d{2}:\d{2}(:\d{2})?", value):
            raise ValueError
        return time.fromisoformat(value)
    except ValueError:
        _fail(where, "'time' SS:DD ya da SS:DD:SN biçiminde ve tırnak içinde olmalı")


def _one_of(value, allowed: tuple[str, ...], where: str, key: str) -> None:
    if value not in allowed:
        _fail(where, f"'{key}' şunlardan biri olmalı: {', '.join(allowed)}")


def _entries(raw: dict, key: str) -> list[dict]:
    entries = raw.get(key) or []
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        _fail(key, "kayıt listesi olmalı")
    return entries


def validate(raw) -> dict:
    """Dosyanın biçimini denetler. Kayıtların veride var olup olmadığına `apply` bakar."""
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        _fail(SCENARIOS_FILE, "en üstte terminals, transactions, settlements başlıkları olmalı")
    unknown = set(raw) - {"terminals", "transactions", "settlements"}
    if unknown:
        _fail(SCENARIOS_FILE, f"bilinmeyen başlık: {', '.join(sorted(unknown))}")

    for number, entry in enumerate(_entries(raw, "terminals"), 1):
        where = f"terminals[{number}]"
        changes = entry.get("set")
        if not isinstance(entry.get("id"), str) or not isinstance(changes, dict) or not changes:
            _fail(where, "'id' ve boş olmayan bir 'set' gerekli")
        unknown = set(changes) - _TERMINAL_FIELDS - set(_TERMINAL_MOMENTS)
        if unknown:
            _fail(where, f"değiştirilemeyen alan: {', '.join(sorted(unknown))}")
        if "status" in changes:
            _one_of(changes["status"], _TERMINAL_STATUSES, where, "status")
        if "connection_type" in changes:
            _one_of(changes["connection_type"], _CONNECTION_TYPES, where, "connection_type")
        for key in _TERMINAL_MOMENTS:
            if key in changes:
                if not isinstance(changes[key], dict):
                    _fail(where, f"'{key}' {{days_ago, time}} biçiminde olmalı")
                _days_ago(changes[key], "days_ago", f"{where}.{key}")
                _time(changes[key], f"{where}.{key}")

    for number, entry in enumerate(_entries(raw, "transactions"), 1):
        where = f"transactions[{number}]"
        unknown = set(entry) - _TRANSACTION_FIELDS
        if unknown:
            _fail(where, f"bilinmeyen alan: {', '.join(sorted(unknown))}")
        if not isinstance(entry.get("terminal_id"), str):
            _fail(where, "'terminal_id' gerekli")
        _days_ago(entry, "days_ago", where)
        _time(entry, where)
        # Onaylanmış satış hakedişe girer; onu eklemek hakediş kalemlerini işlemlerle tutarsız bırakır.
        _one_of(entry.get("status"), _UNSETTLED_STATUSES, where, "status")
        amount = entry.get("amount_tl")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            _fail(where, "'amount_tl' sıfırdan büyük bir sayı olmalı")
        last4 = entry.get("card_last4")
        if not isinstance(last4, str) or len(last4) != 4 or not last4.isdigit():
            _fail(where, "'card_last4' tırnak içinde dört rakam olmalı")
        if entry.get("response_code") is not None and not isinstance(entry["response_code"], str):
            _fail(where, "'response_code' tırnak içinde yazılmalı")

    for number, entry in enumerate(_entries(raw, "settlements"), 1):
        where = f"settlements[{number}]"
        changes = entry.get("set")
        if not isinstance(entry.get("merchant_id"), str) or not isinstance(changes, dict) or not changes:
            _fail(where, "'merchant_id' ve boş olmayan bir 'set' gerekli")
        _days_ago(entry, "transaction_days_ago", where)
        unknown = set(changes) - _SETTLEMENT_FIELDS
        if unknown:
            _fail(where, f"değiştirilemeyen alan: {', '.join(sorted(unknown))} (yalnızca status ve note)")
        if "status" in changes:
            _one_of(changes["status"], _SETTLEMENT_STATUSES, where, "status")
    return raw


def load_scenarios(path: Path) -> dict:
    try:
        return validate(yaml.safe_load(path.read_text(encoding="utf-8")))
    except yaml.YAMLError as exc:
        raise ScenarioError(f"{path}: YAML okunamadı: {exc}") from None


def count(scenarios: dict) -> int:
    return sum(len(entries or []) for entries in scenarios.values())


def apply(conn: sqlite3.Connection, scenarios: dict, *, today: date) -> None:
    """Kalıpları üretilmiş veriye uygular. Veride olmayan bir kayda atıf `ScenarioError` verir."""
    data_until = datetime.fromisoformat(conn.execute("SELECT value FROM meta WHERE key = 'data_until'").fetchone()[0])

    def moment(entry: dict, where: str, days_key: str = "days_ago") -> datetime:
        at = datetime.combine(today - timedelta(days=entry[days_key]), _time(entry, where))
        if at > data_until:
            _fail(where, f"veri {data_until:%d.%m.%Y %H:%M} anına kadar; daha ileri bir an yazılamaz")
        return at

    def update(table: str, changes: dict, condition: str, keys: list, where: str) -> None:
        # Sütun adları yukarıdaki sabit kümelerden gelir; dosyadaki metin SQL'e yalnızca değer olarak girer.
        assignments = ", ".join(f"{column} = ?" for column in changes)
        updated = conn.execute(f"UPDATE {table} SET {assignments} WHERE {condition}", [*changes.values(), *keys])
        if updated.rowcount == 0:
            _fail(where, "veride böyle bir kayıt yok")

    for number, entry in enumerate(scenarios.get("terminals") or [], 1):
        where = f"terminals[{number}] ({entry['id']})"
        changes = {}
        for key, value in entry["set"].items():
            if key in _TERMINAL_MOMENTS:
                changes[_TERMINAL_MOMENTS[key]] = moment(value, f"{where}.{key}").isoformat()
            else:
                changes[key] = value
        update("terminals", changes, "id = ?", [entry["id"]], where)

    for number, entry in enumerate(scenarios.get("transactions") or [], 1):
        where = f"transactions[{number}] ({entry['terminal_id']})"
        terminal = conn.execute("SELECT merchant_id FROM terminals WHERE id = ?", (entry["terminal_id"],)).fetchone()
        if terminal is None:
            _fail(where, "veride böyle bir terminal yok")
        at = moment(entry, where)
        status = entry["status"]
        sequence = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0] + 1
        conn.execute(
            "INSERT INTO transactions (id, merchant_id, terminal_id, ts, business_date, type, amount_kurus, "
            "installments, card_last4, card_scheme, entry_mode, response_code, status, auth_code, "
            "original_transaction_id) VALUES (?, ?, ?, ?, ?, 'SALE', ?, ?, ?, ?, ?, ?, ?, NULL, NULL)",
            (
                f"TX{sequence:08d}", terminal["merchant_id"], entry["terminal_id"], at.isoformat(),
                at.date().isoformat(), round(entry["amount_tl"] * 100), entry.get("installments", 1),
                entry["card_last4"], entry.get("card_scheme", "TROY"), entry.get("entry_mode", "CHIP"),
                # Ters işlemde bankadan yanıt gelmemiştir; yanıt kodu olmaz.
                None if status == "REVERSED" else entry.get("response_code"), status,
            ),
        )  # fmt: skip

    for number, entry in enumerate(scenarios.get("settlements") or [], 1):
        where = f"settlements[{number}] ({entry['merchant_id']})"
        day = (today - timedelta(days=entry["transaction_days_ago"])).isoformat()
        update("settlements", entry["set"], "merchant_id = ? AND transaction_date = ?", [entry["merchant_id"], day], where)

    conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('scenarios', ?)", (str(count(scenarios)),))
    conn.commit()
