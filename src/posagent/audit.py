"""Denetim kaydı (audit log).

Her kullanıcı mesajı, model çağrısı, araç çağrısı ve reddedilen erişim denemesi
tek satırlık bir JSON kaydı olarak dosyaya eklenir (JSONL). Dosya yalnızca
sonuna eklenerek yazılır; kayıtlar değiştirilmez.

Kayda giren metinler önceden kart numarası süzgecinden geçmiş olmalıdır; bu
modül metne dokunmaz.
"""

import json
from collections.abc import Callable
from datetime import datetime
from pathlib import Path


class AuditLog:
    def __init__(
        self,
        path: Path | None,
        *,
        session_id: str,
        merchant_id: str,
        clock: Callable[[], datetime] = datetime.now,
        firm: str | None = None,
    ):
        self.path = path
        self.session_id = session_id
        self.merchant_id = merchant_id
        self.firm = firm  # firma klasörünün adı; eksik raporu kayıtları buna göre ayırır
        self._clock = clock
        self.entries: list[dict] = []  # bellekteki kopya: testler ve ölçüm izleri için
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)

    def record(self, event: str, **details) -> None:
        entry = {
            "ts": self._clock().isoformat(timespec="milliseconds"),
            "session_id": self.session_id,
            "merchant_id": self.merchant_id,
            **({"firm": self.firm} if self.firm else {}),
            "event": event,
            **details,
        }
        self.entries.append(entry)
        if self.path is not None:
            with self.path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
