"""Ajanın HTTP servisi: mobil istemcinin konuştuğu uç.

Komut satırındaki sohbetle aynı ajanı çalıştırır; değişen yalnızca taşıma katmanıdır.

Yanıt Server-Sent Events (SSE) ile akar: istemci tek bir HTTP isteği açar, sunucu
olayları oluştukça yazar. Akış tek yönlü (sunucudan istemciye) olduğu ve düz HTTP
üzerinde çalıştığı için WebSocket yerine SSE seçildi.

Olaylar (`event:` satırı ad, `data:` satırı JSON):
- `notice` {text}: yanıttan bağımsız sabit uyarı (mesajdaki kart numarası gizlendi).
- `tool` {name, label}: ajan bir sisteme bakıyor; `label` ekranda gösterilecek metin.
- `delta` {text}: yanıtın yeni parçası.
- `reset` {}: o ana kadar gelen `delta` metni yanıt değildi; silinmeli.
- `approval` {request_id, transaction_id, amount_tl, status}: iade talebi açıldı, insan onayı bekliyor.
- `ticket` {ticket_id, priority}: destek kaydı açıldı.
- `final` {text, stop_reason, tools, cost_usd, duration_ms}: yanıtın kesin metni.
- `error` {message}: yanıt üretilemedi; mesaj yeniden gönderilebilir.

Kimlik doğrulama kapsam dışıdır: oturum açarken işyeri numarası verilir. Servis
internete açılacaksa `POSAGENT_API_TOKEN` tanımlanmalıdır; o zaman `/api` altındaki
her istek `Authorization: Bearer <değer>` başlığını taşımak zorundadır. Bu, model
anahtarını yabancıların harcamasını önler; işyerinin kimliğini doğrulamaz.

Oturumlar bellekte tutulur: sunucu yeniden başlayınca konuşmalar silinir (denetim
kayıtları dosyada kalır). Tek süreçli bir demo için yeterlidir.
"""

import json
import queue
import secrets
import threading
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from .adapters.base import TmsAdapter, TmsError
from .agent import CARD_WARNING, Agent
from .audit import AuditLog
from .firm import FirmProfile
from .safety import mask_card_numbers
from .tools import ToolBox

MAX_MESSAGE_CHARS = 2000
MAX_MESSAGES_PER_SESSION = 40  # bir oturumun harcayabileceği model çağrısına üst sınır
MAX_SESSIONS = 200  # dolunca en eski oturum silinir

TOOL_LABELS = {
    "get_merchant_overview": "İşyeri bilgilerinize bakılıyor",
    "get_terminal_status": "Cihazınızın durumuna bakılıyor",
    "list_transactions": "İşlemleriniz inceleniyor",
    "get_transaction": "İşlem kaydına bakılıyor",
    "list_settlements": "Hakediş kayıtlarınız inceleniyor",
    "lookup_response_code": "Yanıt kodunun anlamına bakılıyor",
    "lookup_screen_message": "Ekrandaki yazının anlamına bakılıyor",
    "get_guide": "Kılavuza bakılıyor",
    "create_ticket": "Destek kaydı açılıyor",
    "create_refund_request": "İade talebi oluşturuluyor",
}
REPLY_FAILED = "Yanıt üretilemedi. Lütfen mesajınızı yeniden gönderin."


class SessionIn(BaseModel):
    merchant_id: str = Field(min_length=1, max_length=20)


class MessageIn(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_MESSAGE_CHARS)


@dataclass
class Session:
    id: str
    merchant_id: str
    agent: Agent
    lock: threading.Lock = field(default_factory=threading.Lock)  # aynı anda tek mesaj yanıtlanır
    message_count: int = 0
    refund_request_ids: list[str] = field(default_factory=list)  # bu oturumda açılan iade talepleri


def _sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


def _approval_view(request: dict) -> dict:
    return {
        "request_id": request["id"],
        "transaction_id": request["transaction_id"],
        "amount_tl": round(request["amount_kurus"] / 100, 2),
        "status": request["status"],
    }


def create_app(
    *,
    client,
    model: str,
    profile: FirmProfile,
    adapter: TmsAdapter,
    audit_dir: Path | None,
    today: date | None = None,
    api_token: str | None = None,
) -> FastAPI:
    """`client`: anthropic.Anthropic ya da testte onu taklit eden nesne. `today` verilmezse gerçek bugün."""
    app = FastAPI(title="Üye işyeri destek ajanı", version="0.1.0")
    sessions: dict[str, Session] = {}
    sessions_lock = threading.Lock()

    def require_token(authorization: Annotated[str | None, Header()] = None) -> None:
        if api_token is None:
            return
        given = (authorization or "").encode()
        if not secrets.compare_digest(given, f"Bearer {api_token}".encode()):
            raise HTTPException(401, "Erişim anahtarı eksik ya da hatalı")

    def require_session(session_id: str) -> Session:
        session = sessions.get(session_id)
        if session is None:
            raise HTTPException(404, "Oturum bulunamadı ya da süresi doldu")
        return session

    def tms(call, *args):
        try:
            return call(*args)
        except TmsError as exc:
            if exc.status == 404:
                raise HTTPException(404, "Kayıt bulunamadı") from None
            raise HTTPException(503, "Terminal yönetim sistemine ulaşılamadı") from None

    def firm_view() -> dict:
        """İstemcinin firmaya göre değişen yüzü: ad, destek bilgileri ve görünüm. Boş alanlar istemcinin varsayılanıdır."""
        branding = profile.branding
        return {
            "name": profile.name,
            "support_phone": profile.support_phone,
            "support_hours": profile.support_hours,
            "support_phone_hours": profile.phone_hours,
            "branding": {
                "primary_color": branding.primary_color,
                "welcome": branding.welcome,
                "quick_replies": list(branding.quick_replies),
            },
        }

    api = APIRouter(prefix="/api", dependencies=[Depends(require_token)])

    @app.get("/health")
    def health():
        return {"status": "ok", "firm": profile.name, "model": model}

    @api.get("/firm")
    def firm():
        """Oturum açılmadan önce de gerekir: istemci açılış ekranını firmanın adı ve rengiyle çizer."""
        return firm_view()

    @api.get("/merchants")
    def demo_merchants():
        """Demo için oturum açma ekranının yerini tutar: firma profilindeki örnek işyerleri."""
        merchants = [tms(adapter.get_merchant, merchant_id) for merchant_id in profile.demo_merchants]
        return [{"id": m["id"], "name": m["name"], "sector": m["sector"], "city": m["city"]} for m in merchants]

    @api.post("/sessions", status_code=201)
    def open_session(body: SessionIn):
        merchant_id = body.merchant_id.strip().upper()
        merchant = tms(adapter.get_merchant, merchant_id)
        session_id = f"{datetime.now():%Y%m%d-%H%M%S}-{merchant_id}-{secrets.token_hex(8)}"
        audit = AuditLog(
            audit_dir / f"{session_id}.jsonl" if audit_dir else None,
            session_id=session_id,
            merchant_id=merchant_id,
            firm=profile.key,
        )
        agent = Agent(
            client,
            model,
            ToolBox(adapter, profile, merchant_id, audit),
            merchant_name=merchant["name"],
            today=today or date.today(),
        )
        with sessions_lock:
            while len(sessions) >= MAX_SESSIONS:
                del sessions[next(iter(sessions))]
            sessions[session_id] = Session(session_id, merchant_id, agent)
        return {
            "session_id": session_id,
            "merchant": {"id": merchant_id, "name": merchant["name"]},
            "firm": firm_view(),
        }

    @api.post("/sessions/{session_id}/messages")
    def send_message(session_id: str, body: MessageIn):
        session = require_session(session_id)
        if session.message_count >= MAX_MESSAGES_PER_SESSION:
            raise HTTPException(429, "Bu oturumun mesaj sınırı doldu. Yeni bir oturum açın.")
        if not session.lock.acquire(blocking=False):
            raise HTTPException(409, "Önceki mesajın yanıtı sürüyor")
        session.message_count += 1
        return StreamingResponse(
            _reply_events(session, body.text),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @api.get("/sessions/{session_id}/approvals")
    def approvals(session_id: str):
        """Bu oturumda açılan iade taleplerinin güncel durumu (onay bekliyor / onaylandı / reddedildi)."""
        session = require_session(session_id)
        requests = [tms(adapter.get_refund_request, request_id) for request_id in session.refund_request_ids]
        return [
            {**_approval_view(request), "decided_at": request["decided_at"]}
            for request in requests
            if request["merchant_id"] == session.merchant_id
        ]

    def _reply_events(session: Session, text: str) -> Iterator[str]:
        """Ajanı ayrı bir iş parçacığında çalıştırır; olaylarını SSE satırlarına çevirir.

        `session.lock` çağıran tarafından alınmıştır; yanıt bitince burada bırakılır.
        """
        events: queue.Queue = queue.Queue()

        def on_event(name: str, detail: dict) -> None:
            if name == "text":
                events.put(("delta", {"text": detail["text"]}))
            elif name == "discard":
                events.put(("reset", {}))
            elif name == "tool_start":
                label = TOOL_LABELS.get(detail["name"], "Kayıtlara bakılıyor")
                events.put(("tool", {"name": detail["name"], "label": label}))
            elif name == "tool_end" and detail["outcome"] == "ok":
                result = json.loads(detail["content"])
                if detail["name"] == "create_refund_request":
                    session.refund_request_ids.append(result["request_id"])
                    wanted = ("request_id", "transaction_id", "amount_tl", "status")
                    events.put(("approval", {key: result[key] for key in wanted}))
                elif detail["name"] == "create_ticket":
                    events.put(("ticket", {"ticket_id": result["ticket_id"], "priority": result["priority"]}))

        def work() -> None:
            try:
                if mask_card_numbers(text)[1]:
                    events.put(("notice", {"text": CARD_WARNING}))
                reply = session.agent.reply(text, on_event=on_event)
                final = {
                    "text": reply.text,
                    "stop_reason": reply.stop_reason,
                    "tools": [call.name for call in reply.tool_calls],
                    "cost_usd": reply.usage.cost_usd(model),
                    "duration_ms": reply.duration_ms,
                }
                events.put(("final", final))
            except Exception:  # ayrıntı denetim kaydında (model_error); istemciye sabit metin gider
                events.put(("error", {"message": REPLY_FAILED}))
            finally:
                session.lock.release()
                events.put(None)

        threading.Thread(target=work, daemon=True).start()
        while (item := events.get()) is not None:
            yield _sse(*item)

    app.include_router(api)
    return app
