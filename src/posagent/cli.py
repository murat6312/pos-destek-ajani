"""Komut satırı sohbeti.

    uv run posagent chat --firm demo_a --merchant M0001
    uv run posagent chat --firm demo_a --merchant M0001 -m "POS'um işlem almıyor."

Önce sahte API çalışıyor olmalı: `uv run mock-tms seed` ve `uv run mock-tms serve`.
"""

import argparse
import sys
from datetime import date, datetime
from pathlib import Path

from .adapters.base import TmsError
from .adapters.tms_http import HttpTmsAdapter
from .agent import Agent, Reply
from .audit import AuditLog
from .config import load_settings
from .firm import load_profile
from .tools import ToolBox

EXIT_WORDS = {"", "çıkış", "cikis", "exit", "quit", "q"}


def _usd(cost: float | None) -> str:
    return "fiyatı bilinmiyor" if cost is None else f"${cost:.5f}"


def _turn_summary(reply: Reply, model: str) -> str:
    usage = reply.usage
    tools = ", ".join(call.name for call in reply.tool_calls) or "araç yok"
    return (
        f"  [{usage.requests} model çağrısı · {tools} · "
        f"girdi {usage.input_tokens + usage.cache_write_tokens + usage.cache_read_tokens} "
        f"(önbellekten {usage.cache_read_tokens}) / çıktı {usage.output_tokens} token · "
        f"{_usd(usage.cost_usd(model))} · {reply.duration_ms / 1000:.1f} sn]"
    )


def chat(args, *, client=None, adapter=None) -> int:
    settings = load_settings()
    try:
        profile = load_profile(Path(args.firms_dir) / args.firm)
    except ValueError as exc:
        print(f"Firma profili okunamadı: {exc}", file=sys.stderr)
        return 1

    adapter = adapter or HttpTmsAdapter(settings.tms_base_url or profile.tms_base_url)
    try:
        merchant = adapter.get_merchant(args.merchant)
    except TmsError as exc:
        if exc.status == 404:
            print(f"{args.merchant} numaralı işyeri bulunamadı.", file=sys.stderr)
        else:
            print(
                f"Terminal yönetim sistemine ulaşılamadı ({exc}).\n"
                "Sahte API'yi başka bir pencerede çalıştırın: uv run mock-tms seed  ve  uv run mock-tms serve",
                file=sys.stderr,
            )
        return 1

    if client is None:
        if not settings.api_key:
            print(
                "ANTHROPIC_API_KEY bulunamadı. .env.example dosyasını .env adıyla kopyalayıp anahtarınızı yazın.",
                file=sys.stderr,
            )
            return 1
        import anthropic

        client = anthropic.Anthropic(api_key=settings.api_key)

    session_id = f"{datetime.now():%Y%m%d-%H%M%S}-{args.merchant}"
    audit_path = Path(args.audit_dir) / f"{session_id}.jsonl"
    audit = AuditLog(audit_path, session_id=session_id, merchant_id=args.merchant)
    toolbox = ToolBox(adapter, profile, args.merchant, audit)
    agent = Agent(client, settings.model, toolbox, merchant_name=merchant["name"], today=args.today or date.today())

    print(f"{profile.name} destek asistanı · {merchant['name']} ({args.merchant}) · model {settings.model}")
    interactive = not args.message
    if interactive:
        print('Çıkmak için boş satır bırakın ya da "çıkış" yazın.')
    scripted = iter(args.message or [])
    failed = False

    while True:
        if interactive:
            try:
                user_text = input("\nSiz: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if user_text.lower() in EXIT_WORDS:
                break
        else:
            user_text = next(scripted, None)
            if user_text is None:
                break
            print(f"\nSiz: {user_text}")

        try:
            reply = agent.reply(user_text)
        except Exception as exc:  # ağ ya da API hatası: oturum sürer, mesaj yeniden gönderilebilir
            print(f"\nModel çağrısı başarısız oldu: {type(exc).__name__}: {exc}", file=sys.stderr)
            if not interactive:
                failed = True
                break
            continue
        print(f"\nAsistan: {reply.text}")
        print(_turn_summary(reply, settings.model))

    total = agent.usage
    print(
        f"\nOturum toplamı: {total.requests} model çağrısı, {_usd(total.cost_usd(settings.model))}. "
        f"Denetim kaydı: {audit_path}"
    )
    return 1 if failed else 0


def main(argv: list[str] | None = None, *, client=None, adapter=None) -> int:
    """`client` ve `adapter` testlerin sahte nesne verebilmesi içindir."""
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="posagent", description="Üye işyeri destek ajanı")
    commands = parser.add_subparsers(dest="command", required=True)

    chat_parser = commands.add_parser("chat", help="Bir işyeri adına ajanla sohbet eder")
    chat_parser.add_argument("--firm", required=True, help="Firma klasörünün adı (örn. demo_a)")
    chat_parser.add_argument("--merchant", required=True, help="Oturumdaki işyeri numarası (örn. M0001)")
    chat_parser.add_argument("-m", "--message", action="append", help="Etkileşimsiz kullanım; birden çok kez verilebilir")
    chat_parser.add_argument(
        "--today", type=date.fromisoformat, default=None,
        help="Ajanın 'bugünü' (YYYY-AA-GG). Veri başka bir günle üretildiyse aynı değeri verin.",
    )
    chat_parser.add_argument("--firms-dir", default="firms")
    chat_parser.add_argument("--audit-dir", default="data/audit")

    args = parser.parse_args(argv)
    return chat(args, client=client, adapter=adapter)
