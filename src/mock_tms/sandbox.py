"""Ölçüm için yalıtılmış sahte API.

Veri bir kez üretilir; her `fresh_client()` çağrısı verinin temiz bir kopyasına
bağlı, süreç içinde çalışan bir API döndürür. Ağ ve port gerekmez.

`scenarios` verilirse firmaya özel veri kalıpları üretilen verinin üzerine uygulanır
(bkz. scenarios.py).
"""

import shutil
import tempfile
from datetime import date
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

from .app import create_app
from . import scenarios as firm_scenarios
from .db import connect
from .seed import generate


class Sandbox:
    def __init__(self, *, today: date, seed: int = 42, scenarios: dict | None = None):
        self._dir = Path(tempfile.mkdtemp(prefix="mock-tms-"))
        self._template = self._dir / "template.db"
        conn = connect(self._template)
        try:
            generate(conn, today=today, seed=seed)
            if scenarios:
                firm_scenarios.apply(conn, scenarios, today=today)
        except Exception:
            conn.close()
            self.close()
            raise
        conn.close()
        self._copies = 0

    def fresh_client(self) -> httpx.Client:
        self._copies += 1
        copy = self._dir / f"case-{self._copies}.db"
        shutil.copy(self._template, copy)
        return TestClient(create_app(copy))

    def close(self) -> None:
        shutil.rmtree(self._dir, ignore_errors=True)
