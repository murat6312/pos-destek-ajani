"""Firmanın adaptörünü kurar.

Firma klasöründe `adapter.py` yoksa firmanın sistemi başvuru API'siyle aynı biçimdedir ve
`HttpTmsAdapter` kullanılır. Varsa o dosya yüklenir ve içindeki şu işlev çağrılır:

    def create_adapter(base_url: str, *, client=None) -> TmsAdapter

`base_url` profildeki `tms_base_url` (ya da onu ezen TMS_BASE_URL) değeridir. `client` yalnızca
testlerde verilir: sunucu ayağa kaldırmadan uygulamaya bağlı bir `httpx.Client`.

Erişim anahtarı gibi gizli değerler profilde durmaz; adaptör bunları ortam değişkeninden okur.

`adapter.py` firma klasöründen çalıştırılan koddur: yalnızca kendi yazdığınız ya da incelediğiniz
firma klasörlerini kullanın.
"""

import importlib.util

from ..firm import ADAPTER_FILE, FirmProfile
from .base import TmsAdapter
from .tms_http import HttpTmsAdapter

FACTORY = "create_adapter"


def build_adapter(profile: FirmProfile, *, base_url: str | None = None, client=None) -> TmsAdapter:
    """Profildeki firmanın adaptörü. Hatalı `adapter.py` için ValueError fırlatır."""
    base_url = base_url or profile.tms_base_url
    if profile.adapter_path is None:
        return HttpTmsAdapter(base_url, client=client)
    spec = importlib.util.spec_from_file_location(f"posagent_firm_adapter_{profile.key}", profile.adapter_path)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:
        raise ValueError(f"{profile.adapter_path}: yüklenemedi ({type(exc).__name__}: {exc})") from exc
    factory = getattr(module, FACTORY, None)
    if not callable(factory):
        raise ValueError(f"{profile.adapter_path}: '{FACTORY}(base_url, *, client=None)' işlevi tanımlı olmalı")
    try:
        return factory(base_url, client=client)
    except Exception as exc:
        raise ValueError(f"{ADAPTER_FILE}: {FACTORY} çalışmadı ({type(exc).__name__}: {exc})") from exc
