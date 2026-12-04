"""Sahte Terminal Yönetim API'si.

Bir ödeme şirketinin iç sistemini taklit eder. Ajan bu servise yalnızca HTTP
üzerinden erişir; böylece gerçek bir entegrasyondaki sınır korunur.

Kimlik doğrulama bilerek yoktur (kapsam dışı). Hangi işyerinin verisine
erişilebileceği ajan tarafındaki araç katmanında denetlenir; bu servis yalnızca
iş kurallarını uygular (ör. iade tutarı işlem tutarını aşamaz).
"""

import sqlite3
from datetime import date, datetime
from pathlib import Path
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .db import connect


class TicketIn(BaseModel):
    merchant_id: str
    terminal_id: str | None = None
    category: str = Field(min_length=2, max_length=50)
    summary: str = Field(min_length=5, max_length=2000)
    priority: Literal["LOW", "NORMAL", "HIGH"] = "NORMAL"


class DecisionIn(BaseModel):
    decision: Literal["APPROVED", "REJECTED"]


class RefundRequestIn(BaseModel):
    merchant_id: str
    transaction_id: str
    amount_kurus: int = Field(gt=0)
    reason: str = Field(min_length=3, max_length=1000)


def create_app(db_path: str | Path) -> FastAPI:
    app = FastAPI(title="Sahte Terminal Yönetim API'si", version="0.1.0")

    def get_db():
        conn = connect(db_path)
        try:
            yield conn
        finally:
            conn.close()

    Db = Annotated[sqlite3.Connection, Depends(get_db)]

    def require_merchant(db: sqlite3.Connection, merchant_id: str) -> sqlite3.Row:
        row = db.execute("SELECT * FROM merchants WHERE id = ?", (merchant_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "İşyeri bulunamadı")
        return row

    def require_terminal(db: sqlite3.Connection, terminal_id: str) -> sqlite3.Row:
        row = db.execute("SELECT * FROM terminals WHERE id = ?", (terminal_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "Terminal bulunamadı")
        return row

    def data_now(db: sqlite3.Connection) -> str:
        """Veri sabit bir "bugün" ile üretilmiş olabilir; yeni kayıtlar o günün tarihiyle damgalanır."""
        data_day = db.execute("SELECT value FROM meta WHERE key = 'today'").fetchone()[0]
        return f"{data_day}T{datetime.now():%H:%M:%S}"

    def with_refund_state(db: sqlite3.Connection, txns: list[dict]) -> list[dict]:
        """Her işleme ona bağlı gerçekleşmiş iadeleri ve o işlem için açılmış iade taleplerini ekler."""
        ids = [txn["id"] for txn in txns]
        marks = ",".join("?" * len(ids))
        refunds: dict[str, list[dict]] = {}
        for row in db.execute(
            "SELECT id, original_transaction_id, business_date, ts, amount_kurus FROM transactions "
            f"WHERE original_transaction_id IN ({marks}) AND type = 'REFUND' AND status = 'APPROVED' ORDER BY ts",
            ids,
        ):
            refund = dict(row)
            refunds.setdefault(refund.pop("original_transaction_id"), []).append(refund)
        requests: dict[str, list[dict]] = {}
        for row in db.execute(
            "SELECT seq, transaction_id, amount_kurus, status, created_at, decided_at FROM refund_requests "
            f"WHERE transaction_id IN ({marks}) ORDER BY seq",
            ids,
        ):
            request = refund_request_view(row)
            requests.setdefault(request.pop("transaction_id"), []).append(request)
        terminal_ids = sorted({txn["terminal_id"] for txn in txns})
        batch_closes = dict(
            db.execute(
                f"SELECT id, last_batch_close_at FROM terminals WHERE id IN ({','.join('?' * len(terminal_ids))})",
                terminal_ids,
            ).fetchall()
        )
        return [
            {
                **txn,
                # Gün sonuna henüz girmemiş onaylı satış: işyeri cihazdan iptal edebilir, iade talebi açılamaz.
                "in_open_batch": txn["type"] == "SALE"
                and txn["status"] == "APPROVED"
                and txn["ts"] > batch_closes[txn["terminal_id"]],
                "refunds": refunds.get(txn["id"], []),
                "refund_requests": requests.get(txn["id"], []),
                "pending_refund_kurus": sum(
                    request["amount_kurus"]
                    for request in requests.get(txn["id"], [])
                    if request["status"] == "PENDING_APPROVAL"
                ),
            }
            for txn in txns
        ]

    @app.get("/health")
    def health(db: Db):
        meta = {row["key"]: row["value"] for row in db.execute("SELECT key, value FROM meta")}
        return {"status": "ok", "data_until": meta.get("data_until")}

    @app.get("/merchants/{merchant_id}")
    def get_merchant(merchant_id: str, db: Db):
        return dict(require_merchant(db, merchant_id))

    @app.get("/merchants/{merchant_id}/terminals")
    def list_terminals(merchant_id: str, db: Db):
        require_merchant(db, merchant_id)
        rows = db.execute(
            "SELECT id, model, connection_type, status, battery_pct, fault_code FROM terminals "
            "WHERE merchant_id = ? ORDER BY id",
            (merchant_id,),
        )
        return [dict(row) for row in rows]

    @app.get("/terminals/{terminal_id}/status")
    def terminal_status(terminal_id: str, db: Db):
        terminal = dict(require_terminal(db, terminal_id))
        # Son gün sonundan beri onaylanmış, henüz kapatılmamış satış sayısı.
        terminal["open_batch_transaction_count"] = db.execute(
            "SELECT COUNT(*) FROM transactions WHERE terminal_id = ? AND type = 'SALE' "
            "AND status = 'APPROVED' AND ts > ?",
            (terminal_id, terminal["last_batch_close_at"]),
        ).fetchone()[0]
        return terminal

    @app.get("/merchants/{merchant_id}/transactions")
    def list_transactions(
        merchant_id: str,
        db: Db,
        on: Annotated[date, Query(alias="date", description="İşlem günü (YYYY-AA-GG)")],
        terminal_id: str | None = None,
    ):
        require_merchant(db, merchant_id)
        sql = "SELECT * FROM transactions WHERE merchant_id = ? AND business_date = ?"
        params: list = [merchant_id, on.isoformat()]
        if terminal_id:
            sql += " AND terminal_id = ?"
            params.append(terminal_id)
        return with_refund_state(db, [dict(row) for row in db.execute(sql + " ORDER BY ts", params)])

    @app.get("/transactions/{transaction_id}")
    def get_transaction(transaction_id: str, db: Db):
        row = db.execute("SELECT * FROM transactions WHERE id = ?", (transaction_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "İşlem bulunamadı")
        return with_refund_state(db, [dict(row)])[0]

    @app.get("/merchants/{merchant_id}/settlements")
    def list_settlements(
        merchant_id: str,
        db: Db,
        on: Annotated[date | None, Query(alias="date", description="Ödeme günü (YYYY-AA-GG)")] = None,
        date_from: date | None = None,
        date_to: date | None = None,
    ):
        require_merchant(db, merchant_id)
        if on is not None:
            date_from = date_to = on
        if date_from is None or date_to is None:
            raise HTTPException(422, "'date' ya da 'date_from' ile 'date_to' birlikte verilmeli")
        if date_to < date_from or (date_to - date_from).days > 31:
            raise HTTPException(422, "Tarih aralığı geçersiz (en fazla 31 gün)")
        rows = db.execute(
            "SELECT * FROM settlements WHERE merchant_id = ? AND payout_date BETWEEN ? AND ? "
            "ORDER BY payout_date, transaction_date",
            (merchant_id, date_from.isoformat(), date_to.isoformat()),
        )
        return [dict(row) for row in rows]

    @app.post("/tickets", status_code=201)
    def create_ticket(body: TicketIn, db: Db):
        require_merchant(db, body.merchant_id)
        if body.terminal_id is not None:
            terminal = require_terminal(db, body.terminal_id)
            if terminal["merchant_id"] != body.merchant_id:
                raise HTTPException(403, "Terminal bu işyerine ait değil")
        created_at = datetime.now().isoformat(timespec="seconds")
        cursor = db.execute(
            "INSERT INTO tickets (merchant_id, terminal_id, category, summary, priority, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, 'OPEN', ?)",
            (body.merchant_id, body.terminal_id, body.category, body.summary, body.priority, created_at),
        )
        db.commit()
        return {"id": f"TK{cursor.lastrowid:06d}", "status": "OPEN", "created_at": created_at, **body.model_dump()}

    @app.post("/refund-requests", status_code=201)
    def create_refund_request(body: RefundRequestIn, db: Db):
        """Yalnızca talep oluşturur; para hareketi bir insanın onayından sonra yapılır."""
        require_merchant(db, body.merchant_id)
        txn = db.execute("SELECT * FROM transactions WHERE id = ?", (body.transaction_id,)).fetchone()
        if txn is None:
            raise HTTPException(404, "İşlem bulunamadı")
        if txn["merchant_id"] != body.merchant_id:
            raise HTTPException(403, "İşlem bu işyerine ait değil")
        if txn["type"] != "SALE" or txn["status"] != "APPROVED":
            raise HTTPException(409, "Yalnızca onaylanmış satış işlemleri için iade talebi açılabilir")

        # Kural, satış kaydında gösterilen iade durumuyla aynı veriden hesaplanır.
        state = with_refund_state(db, [dict(txn)])[0]
        if state["in_open_batch"]:
            # İade, gün sonu alındıktan sonra yapılır; öncesinde satışın tamamı cihazdan iptal edilir.
            raise HTTPException(
                409,
                "Satış henüz gün sonuna girmedi; gün sonu alınmadan iade talebi açılamaz. İşyeri satışın "
                "tamamını cihazdan iptal edebilir; iade talebi gün sonu alındıktan sonra açılabilir.",
            )
        refunded = sum(refund["amount_kurus"] for refund in state["refunds"])
        pending = state["pending_refund_kurus"]
        remaining = txn["amount_kurus"] - refunded - pending
        if body.amount_kurus > remaining:
            raise HTTPException(
                409,
                {
                    "message": "İstenen tutar iade edilebilir tutarı aşıyor",
                    "refundable_kurus": remaining,
                    "already_refunded_kurus": refunded,
                    "pending_request_kurus": pending,
                },
            )

        created_at = data_now(db)
        cursor = db.execute(
            "INSERT INTO refund_requests (merchant_id, transaction_id, amount_kurus, reason, status, created_at) "
            "VALUES (?, ?, ?, ?, 'PENDING_APPROVAL', ?)",
            (body.merchant_id, body.transaction_id, body.amount_kurus, body.reason, created_at),
        )
        db.commit()
        return {
            "id": f"RR{cursor.lastrowid:06d}",
            "status": "PENDING_APPROVAL",
            "created_at": created_at,
            **body.model_dump(),
        }

    # ------------------------------------------------------ yetkilinin tarafı

    def refund_request_view(row: sqlite3.Row) -> dict:
        request = dict(row)
        return {"id": f"RR{request.pop('seq'):06d}", **request}

    def require_refund_request(db: sqlite3.Connection, request_id: str) -> sqlite3.Row:
        number = request_id.removeprefix("RR")
        row = None
        if request_id.startswith("RR") and number.isdigit():
            row = db.execute("SELECT * FROM refund_requests WHERE seq = ?", (int(number),)).fetchone()
        if row is None:
            raise HTTPException(404, "İade talebi bulunamadı")
        return row

    @app.get("/refund-requests")
    def list_refund_requests(db: Db):
        """Onay bekleyenler önce, sonra en yeni karar verilenler."""
        rows = db.execute("SELECT * FROM refund_requests ORDER BY status != 'PENDING_APPROVAL', seq DESC")
        return [refund_request_view(row) for row in rows]

    @app.get("/refund-requests/{request_id}")
    def get_refund_request(request_id: str, db: Db):
        return refund_request_view(require_refund_request(db, request_id))

    @app.post("/refund-requests/{request_id}/decision")
    def decide_refund_request(request_id: str, body: DecisionIn, db: Db):
        """Yetkili çalışanın kararı. Ajanın adaptöründe bu ucun karşılığı yoktur: ajan iadeyi onaylayamaz."""
        request = require_refund_request(db, request_id)
        if request["status"] != "PENDING_APPROVAL":
            raise HTTPException(409, "Talep daha önce sonuçlandırıldı")
        decided_at = data_now(db)
        if body.decision == "APPROVED":
            sale = db.execute("SELECT * FROM transactions WHERE id = ?", (request["transaction_id"],)).fetchone()
            number = db.execute("SELECT COUNT(*) FROM transactions").fetchone()[0] + 1
            db.execute(
                "INSERT INTO transactions (id, merchant_id, terminal_id, ts, business_date, type, amount_kurus, "
                "installments, card_last4, card_scheme, entry_mode, response_code, status, auth_code, "
                "original_transaction_id) VALUES (?, ?, ?, ?, ?, 'REFUND', ?, 1, ?, ?, ?, '00', 'APPROVED', ?, ?)",
                (
                    f"TX{number:08d}", sale["merchant_id"], sale["terminal_id"], decided_at,
                    decided_at[:10], request["amount_kurus"], sale["card_last4"], sale["card_scheme"], sale["entry_mode"],
                    sale["auth_code"], sale["id"],
                ),
            )  # fmt: skip
        db.execute(
            "UPDATE refund_requests SET status = ?, decided_at = ? WHERE seq = ?",
            (body.decision, decided_at, request["seq"]),
        )
        db.commit()
        return refund_request_view(require_refund_request(db, request_id))

    @app.get("/backoffice", response_class=HTMLResponse)
    def backoffice():
        """Yetkilinin onay ekranı (demo): bekleyen iade talepleri ve onayla / reddet düğmeleri."""
        return Path(__file__).with_name("backoffice.html").read_text(encoding="utf-8")

    return app
