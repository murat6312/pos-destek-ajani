"""Ölçüm için yalıtılmış sahte API.

Veri bir kez üretilir; her `fresh_client()` çağrısı verinin temiz bir kopyasına
bağlı, süreç içinde çalışan bir API döndürür. Ağ ve port gerekmez.
"""

import shutil
import tempfile
from datetime import date
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

from .app import create_app
from .db import connect
from .seed import generate


class Sandbox:
    def __init__(self, *, today: date, seed: int = 42):
        self._dir = Path(tempfile.mkdtemp(prefix="mock-tms-"))
        self._template = self._dir / "template.db"
        conn = connect(self._template)
        generate(conn, today=today, seed=seed)
        conn.close()
        self._copies = 0

    def fresh_client(self) -> httpx.Client:
        self._copies += 1
        copy = self._dir / f"case-{self._copies}.db"
        shutil.copy(self._template, copy)
        return TestClient(create_app(copy))

    def close(self) -> None:
        shutil.rmtree(self._dir, ignore_errors=True)
