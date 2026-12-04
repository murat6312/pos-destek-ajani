"""SQLite şeması ve bağlantı yardımcısı.

Tasarım notları:
- Tutarlar kuruş cinsinden tam sayı tutulur (kayan nokta yuvarlama hatası olmasın).
- Komisyon oranları baz puan (bps) olarak tutulur: 189 bps = %1,89.
- Tarih ve saatler ISO biçiminde metin olarak tutulur; SQLite'ta sıralama ve
  karşılaştırma bu biçimde doğru çalışır.
"""

import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE merchants (
    id                              TEXT PRIMARY KEY,
    name                            TEXT NOT NULL,
    sector                          TEXT NOT NULL,
    city                            TEXT NOT NULL,
    commission_rate_bps             INTEGER NOT NULL,
    installment_commission_rate_bps INTEGER NOT NULL,
    settlement_delay_days           INTEGER NOT NULL,
    monthly_terminal_fee_kurus      INTEGER NOT NULL
);

CREATE TABLE terminals (
    id                  TEXT PRIMARY KEY,
    merchant_id         TEXT NOT NULL REFERENCES merchants(id),
    model               TEXT NOT NULL,
    connection_type     TEXT NOT NULL,   -- GPRS | WIFI | ETHERNET
    status              TEXT NOT NULL,   -- ONLINE | OFFLINE | LOCKED
    last_seen_at        TEXT NOT NULL,
    signal_strength_pct INTEGER,         -- kablolu bağlantıda NULL
    battery_pct         INTEGER,         -- masaüstü cihazda NULL
    software_version    TEXT NOT NULL,
    last_batch_close_at TEXT NOT NULL,
    fault_code          TEXT,            -- arıza yoksa NULL
    fault_detail        TEXT,
    fault_response_code TEXT             -- cihazın ekranda gösterdiği yanıt kodu; yoksa NULL
);

CREATE TABLE transactions (
    id                      TEXT PRIMARY KEY,
    merchant_id             TEXT NOT NULL REFERENCES merchants(id),
    terminal_id             TEXT NOT NULL REFERENCES terminals(id),
    ts                      TEXT NOT NULL,
    business_date           TEXT NOT NULL,
    type                    TEXT NOT NULL,   -- SALE | REFUND
    amount_kurus            INTEGER NOT NULL,
    installments            INTEGER NOT NULL,
    card_last4              TEXT NOT NULL,
    card_scheme             TEXT NOT NULL,
    entry_mode              TEXT NOT NULL,   -- CHIP | CONTACTLESS
    response_code           TEXT,            -- yanıt gelmeden ters işlem olduysa NULL
    status                  TEXT NOT NULL,   -- APPROVED | DECLINED | REVERSED | VOIDED
    auth_code               TEXT,
    original_transaction_id TEXT
);
CREATE INDEX idx_txn_merchant_date ON transactions(merchant_id, business_date);

CREATE TABLE settlements (
    id               TEXT PRIMARY KEY,
    merchant_id      TEXT NOT NULL REFERENCES merchants(id),
    transaction_date TEXT NOT NULL,   -- hakedişin kapsadığı işlem günü
    payout_date      TEXT NOT NULL,   -- ödemenin hesaba geçtiği / geçeceği gün
    sale_count       INTEGER NOT NULL,
    gross_kurus      INTEGER NOT NULL,
    single_payment_gross_kurus      INTEGER NOT NULL,   -- brütün tek çekim payı
    installment_gross_kurus         INTEGER NOT NULL,   -- brütün taksitli payı
    commission_kurus INTEGER NOT NULL,
    single_payment_commission_kurus INTEGER NOT NULL,   -- tek çekim payından kesilen komisyon
    installment_commission_kurus    INTEGER NOT NULL,   -- taksitli paydan kesilen komisyon
    refund_kurus     INTEGER NOT NULL,
    chargeback_kurus INTEGER NOT NULL,
    fee_kurus        INTEGER NOT NULL,
    net_kurus        INTEGER NOT NULL,
    status           TEXT NOT NULL,   -- PAID | PENDING | HELD
    note             TEXT
);
CREATE INDEX idx_settlement_merchant_payout ON settlements(merchant_id, payout_date);

CREATE TABLE tickets (
    seq         INTEGER PRIMARY KEY AUTOINCREMENT,
    merchant_id TEXT NOT NULL REFERENCES merchants(id),
    terminal_id TEXT,
    category    TEXT NOT NULL,
    summary     TEXT NOT NULL,
    priority    TEXT NOT NULL,
    status      TEXT NOT NULL,
    created_at  TEXT NOT NULL
);

CREATE TABLE refund_requests (
    seq            INTEGER PRIMARY KEY AUTOINCREMENT,
    merchant_id    TEXT NOT NULL REFERENCES merchants(id),
    transaction_id TEXT NOT NULL REFERENCES transactions(id),
    amount_kurus   INTEGER NOT NULL,
    reason         TEXT NOT NULL,
    status         TEXT NOT NULL,   -- PENDING_APPROVAL | APPROVED | REJECTED
    created_at     TEXT NOT NULL,
    decided_at     TEXT             -- yetkili karar verene kadar NULL
);
"""


def connect(db_path: str | Path) -> sqlite3.Connection:
    # Her istek kendi bağlantısını açar; FastAPI bağımlılığı ve uç noktayı farklı
    # iş parçacıklarında çalıştırabildiği için aynı-iş-parçacığı denetimi kapatılır.
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
