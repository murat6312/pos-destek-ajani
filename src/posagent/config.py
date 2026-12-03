"""Ortam ayarları. Gizli anahtar yalnızca `.env` dosyasından ya da ortam değişkeninden okunur."""

import os
from dataclasses import dataclass

from dotenv import find_dotenv, load_dotenv

DEFAULT_MODEL = "claude-haiku-5-5"


@dataclass(frozen=True)
class Settings:
    api_key: str | None
    model: str
    tms_base_url: str | None  # verilirse firma profilindeki adresi ezer
    grader_model: str | None = None  # ölçümde rubrik maddelerini puanlayan model
    api_token: str | None = None  # verilirse HTTP servisi her istekte bu değeri ister


def load_settings() -> Settings:
    # Çalışılan klasörden yukarı doğru .env aranır; var olan ortam değişkenleri ezilmez.
    load_dotenv(find_dotenv(usecwd=True))
    return Settings(
        api_key=os.environ.get("ANTHROPIC_API_KEY") or None,
        model=os.environ.get("POSAGENT_MODEL") or DEFAULT_MODEL,
        tms_base_url=os.environ.get("TMS_BASE_URL") or None,
        grader_model=os.environ.get("POSAGENT_GRADER_MODEL") or None,
        api_token=os.environ.get("POSAGENT_API_TOKEN") or None,
    )
