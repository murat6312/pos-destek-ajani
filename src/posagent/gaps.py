"""Eksik raporu: denetim kayıtlarından firmanın bilgi tabanında neyin eksik olduğunu çıkarır.

    uv run posagent firm gaps <firma> [--audit-dir data/audit] [--since YYYY-AA-GG]

Kurulum bir kez yapılıp bırakılmaz. Ajan sahada çalışırken işyerlerinin sorduğu ama bilgi tabanında
karşılığı olmayan kodlar ve ekran yazıları, en çok destek kaydına dönen konular ve yanıt üretilemeyen
turlar denetim kaydında birikir. Bu rapor onları sayar; firma en çok tekrar edenleri kataloğuna ekler,
kılavuzunu düzeltir ve yeni vaka yazar.

Rapor yalnızca denetim kayıtlarını okur; model çağrısı yapmaz.
"""

import json
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .firm import FirmProfile
from .screen import normalize

TOP = 15  # her başlıkta en çok tekrar eden bu kadar satır gösterilir


@dataclass
class GapReport:
    sessions: int = 0
    untagged_sessions: int = 0  # firma etiketi taşımayan (eski) oturumlar; sayıma katılır
    messages: int = 0
    cost_usd: float = 0.0
    first_day: str = ""
    last_day: str = ""
    unknown_codes: Counter = field(default_factory=Counter)
    unknown_screen_texts: Counter = field(default_factory=Counter)  # sadeleştirilmiş yazı -> sayı
    screen_text_examples: dict[str, str] = field(default_factory=dict)  # sadeleştirilmiş -> işyerinin yazdığı hal
    tickets: Counter = field(default_factory=Counter)  # kategori -> sayı
    sessions_with_ticket: int = 0
    fallbacks: Counter = field(default_factory=Counter)  # neden -> sayı
    model_errors: int = 0
    guards: Counter = field(default_factory=Counter)  # kural -> sayı
    tool_failures: Counter = field(default_factory=Counter)  # (araç, sonuç) -> sayı
    guide_use: Counter = field(default_factory=Counter)
    unused_guides: list[str] = field(default_factory=list)


def _read(path: Path) -> list[dict]:
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue  # yarım yazılmış satır
        if isinstance(entry, dict):
            entries.append(entry)
    return entries


def collect(audit_dir: Path, profile: FirmProfile, *, since: date | None = None) -> GapReport:
    """`audit_dir` altındaki (alt klasörler dahil) oturum kayıtlarını `profile` firması için özetler."""
    report = GapReport()
    # Oturumlar zaman sırasıyla işlenir: örnek olarak gösterilen yazı ilk görülen haldir.
    sessions = [entries for entries in map(_read, sorted(audit_dir.rglob("*.jsonl"))) if entries]
    for entries in sorted(sessions, key=lambda entries: str(entries[0].get("ts", ""))):
        firm = entries[0].get("firm")
        if firm is not None and firm != profile.key:
            continue
        day = str(entries[0].get("ts", ""))[:10]
        if since is not None and day < since.isoformat():
            continue
        report.sessions += 1
        report.untagged_sessions += firm is None
        report.first_day = min(filter(None, (report.first_day, day)), default="")
        report.last_day = max(report.last_day, day)
        ticket_opened = False
        for entry in entries:
            event = entry.get("event")
            if event == "user_message":
                report.messages += 1
            elif event == "assistant_message":
                report.cost_usd += entry.get("cost_usd") or 0.0
                if entry.get("stop_reason") != "end_turn":
                    report.fallbacks[str(entry.get("stop_reason"))] += 1
            elif event == "model_error":
                report.model_errors += 1
            elif event == "guard":
                report.guards[str(entry.get("rule"))] += 1
            elif event == "tool_call":
                tool, tool_input = entry.get("tool"), entry.get("input") or {}
                outcome = entry.get("outcome")
                if not isinstance(tool_input, dict):
                    tool_input = {}
                if outcome != "ok":
                    report.tool_failures[(str(tool), str(outcome))] += 1
                elif entry.get("missed") and tool == "lookup_response_code":
                    report.unknown_codes[str(tool_input.get("code", "")).upper()] += 1
                elif entry.get("missed") and tool == "lookup_screen_message":
                    text = str(tool_input.get("text", ""))
                    key = normalize(text)
                    report.unknown_screen_texts[key] += 1
                    report.screen_text_examples.setdefault(key, text)
                elif tool == "get_guide":
                    report.guide_use[str(tool_input.get("topic"))] += 1
                elif tool == "create_ticket":
                    report.tickets[str(tool_input.get("category"))] += 1
                    ticket_opened = True
        report.sessions_with_ticket += ticket_opened
    report.unused_guides = sorted(set(profile.guides) - set(report.guide_use))
    return report


def render_gaps(report: GapReport, profile: FirmProfile) -> str:
    if not report.sessions:
        return "Bu firma için denetim kaydı bulunamadı. Ajan çalıştıkça kayıtlar --audit-dir klasöründe birikir."

    def table(counter: Counter, label=str) -> list[str]:
        lines = [f"  {count:>4} x  {label(key)}" for key, count in counter.most_common(TOP)]
        if len(counter) > TOP:
            lines.append(f"  ... ve {len(counter) - TOP} satır daha")
        return lines or ["  yok"]

    share = round(100 * report.sessions_with_ticket / report.sessions)
    lines = [
        f"Eksik raporu: {profile.name} ({profile.key})",
        f"Dönem: {report.first_day} - {report.last_day} · {report.sessions} oturum · {report.messages} mesaj · "
        f"model maliyeti ${report.cost_usd:.2f}",
    ]
    if report.untagged_sessions:
        lines.append(f"Not: {report.untagged_sessions} oturum firma etiketi taşımıyor (eski kayıt); sayıma katıldı.")
    lines += [
        "",
        "1. Bilgi tabanında olmayan yanıt kodları (response_codes.yaml dosyasına eklenecek adaylar):",
        *table(report.unknown_codes),
        "",
        "2. Katalogda olmayan ekran yazıları (screen_messages.yaml dosyasına eklenecek adaylar):",
        *table(report.unknown_screen_texts, lambda key: report.screen_text_examples[key]),
        "",
        f"3. Destek kaydına dönen konular ({report.sessions_with_ticket} oturum, oturumların %{share}'i):",
        *table(report.tickets),
        "   Çok tekrar eden konu ya kılavuzda çözümü olmayan ya da ajanın çözemeyeceği bir iştir; ikisini ayırın.",
        "",
        "4. Yanıt üretilemeyen turlar (hazır metin döndü):",
        *table(report.fallbacks),
        f"  model hatası (ağ, sınır): {report.model_errors}",
        "",
        "5. Gönderilmeden durdurulan taslaklar (koruma kuralları):",
        *table(report.guards),
        "",
        "6. Başarısız araç çağrıları (araç, sonuç):",
        *table(report.tool_failures, lambda key: f"{key[0]} · {key[1]}"),
        "   'error' firma sistemine ulaşılamadığını, 'denied' başka işyerinin kaydının istendiğini gösterir.",
        "",
        "7. Kılavuz kullanımı:",
        *table(report.guide_use),
        f"  hiç açılmayan: {', '.join(report.unused_guides) or 'yok'}",
    ]
    return "\n".join(lines)
