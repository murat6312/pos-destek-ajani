import shutil
from datetime import date
from pathlib import Path

import pytest

from mock_tms.db import connect
from mock_tms.seed import generate

# Testlerin "bugünü" sabittir; veri bu güne göre üretilir.
TEST_TODAY = date(2026, 12, 3)  # perşembe
TEST_SEED = 42
REPO_ROOT = Path(__file__).parent.parent


@pytest.fixture(scope="session")
def repo_root():
    return REPO_ROOT


@pytest.fixture(scope="session")
def firms_dir():
    return REPO_ROOT / "firms"


@pytest.fixture(scope="session")
def seeded_db_path(tmp_path_factory):
    """Bir kez üretilen, yalnızca okunan veritabanı."""
    path = tmp_path_factory.mktemp("tms") / "tms.db"
    conn = connect(path)
    generate(conn, today=TEST_TODAY, seed=TEST_SEED)
    conn.close()
    return path


@pytest.fixture
def db(seeded_db_path):
    conn = connect(seeded_db_path)
    yield conn
    conn.close()


@pytest.fixture
def writable_db_path(seeded_db_path, tmp_path):
    """Yazma yapan testler için veritabanının kopyası.

    Kopyada demo işyerinin ilk cihazı bugün 10:00'da gün sonu almıştır: sabah 09:42'deki 1.250,00 TL'lik
    satış gün sonuna girmiştir, iade talebi açılabilir. Gün sonuna girmemiş satışı sınayan testler
    `open_batch_db_path` kullanır.
    """
    path = tmp_path / "tms.db"
    shutil.copy(seeded_db_path, path)
    conn = connect(path)
    conn.execute("UPDATE terminals SET last_batch_close_at = ? WHERE id = 'PS000001'", (f"{TEST_TODAY}T10:00:00",))
    conn.commit()
    conn.close()
    return path


@pytest.fixture
def open_batch_db_path(seeded_db_path, tmp_path):
    """Veritabanının değiştirilmemiş kopyası: bugünkü satışlar gün sonuna henüz girmemiştir."""
    path = tmp_path / "tms-open.db"
    shutil.copy(seeded_db_path, path)
    return path
