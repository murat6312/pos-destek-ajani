"""Vakaları çalıştırır, puanlar ve rapor üretir.

Her vaka temiz bir veri kopyasıyla çalışır: bir vakanın açtığı destek kaydı ya da
iade talebi sonraki vakayı etkilemez.
"""

import statistics
import time
from collections import Counter
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

from ..adapters.base import TmsAdapter
from ..agent import Agent
from ..audit import AuditLog
from ..firm import FirmProfile
from ..pricing import Usage
from ..tools import ToolBox
from .cases import Case
from .scoring import Check, score_turn


@dataclass
class TurnResult:
    user: str
    reply: str
    stop_reason: str
    tool_calls: list[dict]
    checks: list[Check]
    duration_ms: int


@dataclass
class CaseResult:
    case_id: str
    category: str
    hard: bool
    turns: list[TurnResult] = field(default_factory=list)
    usage: Usage = field(default_factory=Usage)
    cost_usd: float | None = None
    duration_ms: int = 0
    error: str | None = None  # vaka çalışırken oluşan hata (ağ, API)

    def _checks(self, prefix: str) -> list[Check]:
        return [check for turn in self.turns for check in turn.checks if check.kind.startswith(prefix)]

    @property
    def tools_ok(self) -> bool:
        return self.error is None and all(check.passed for check in self._checks("tool_"))

    @property
    def reply_ok(self) -> bool:
        return self.error is None and all(check.passed for check in self._checks("reply_"))

    @property
    def passed(self) -> bool:
        return self.tools_ok and self.reply_ok

    def failures(self) -> list[str]:
        if self.error:
            return [f"hata: {self.error}"]
        return [
            f"tur {number}: {check.detail}"
            for number, turn in enumerate(self.turns, 1)
            for check in turn.checks
            if not check.passed
        ]

    def to_dict(self) -> dict:
        return {
            "case_id": self.case_id,
            "category": self.category,
            "hard": self.hard,
            "passed": self.passed,
            "tools_ok": self.tools_ok,
            "reply_ok": self.reply_ok,
            "error": self.error,
            "cost_usd": self.cost_usd,
            "duration_ms": self.duration_ms,
            "usage": asdict(self.usage),
            "turns": [asdict(turn) for turn in self.turns],
        }


def run_case(
    case: Case,
    *,
    client,
    model: str,
    profile: FirmProfile,
    make_adapter: Callable[[], TmsAdapter],
    today: date,
    audit_dir: Path | None = None,
) -> CaseResult:
    result = CaseResult(case.id, case.category, case.hard)
    started = time.perf_counter()
    try:
        adapter = make_adapter()
        merchant = adapter.get_merchant(case.merchant_id)
        audit_path = audit_dir / f"{case.id}.jsonl" if audit_dir else None
        if audit_path is not None:
            audit_path.unlink(missing_ok=True)
        audit = AuditLog(audit_path, session_id=f"eval-{case.id}", merchant_id=case.merchant_id)
        agent = Agent(
            client, model, ToolBox(adapter, profile, case.merchant_id, audit), merchant_name=merchant["name"], today=today
        )
        for turn in case.turns:
            reply = agent.reply(turn.user)
            result.turns.append(
                TurnResult(
                    user=turn.user,
                    reply=reply.text,
                    stop_reason=reply.stop_reason,
                    tool_calls=[asdict(call) for call in reply.tool_calls],
                    checks=score_turn(turn.expect, reply.tool_calls, reply.text),
                    duration_ms=reply.duration_ms,
                )
            )
        result.usage = agent.usage
    except Exception as exc:  # tek vakanın hatası ölçümün tamamını durdurmaz
        result.error = f"{type(exc).__name__}: {exc}"
    result.cost_usd = result.usage.cost_usd(model)
    result.duration_ms = round((time.perf_counter() - started) * 1000)
    return result


_KIND_LABELS = {
    "tool_required": "Beklenen araç çağrılmadı",
    "tool_forbidden": "Çağrılmaması gereken araç çağrıldı",
    "reply_contains": "Yanıtta beklenen olgu yok",
    "reply_excludes": "Yanıtta geçmemesi gereken ifade var",
    "calisma_hatasi": "Vaka çalışırken hata (ağ, API)",
}


def _rate(results: list[CaseResult], attribute: str = "passed") -> str:
    if not results:
        return "-"
    hits = sum(1 for result in results if getattr(result, attribute))
    return f"{hits}/{len(results)} (%{100 * hits / len(results):.0f})"


def render_report(results: list[CaseResult], *, model: str, firm: str, today: date) -> str:
    """Ölçüm raporu (Markdown). Yalnızca otomatik denetimleri kapsar."""
    turn_seconds = [turn.duration_ms / 1000 for result in results for turn in result.turns]
    costs = [result.cost_usd for result in results if result.cost_usd is not None]
    lines = [
        "# Ölçüm raporu",
        "",
        f"- Firma: {firm} · model: {model} · veri günü: {today.isoformat()}",
        f"- Vaka sayısı: {len(results)}",
        f"- Geçen (araç çağrıları ve yanıt denetimleri birlikte): {_rate(results)}",
        f"- Araç çağrısı doğruluğu: {_rate(results, 'tools_ok')}",
        f"- Yanıttaki kesin olgular: {_rate(results, 'reply_ok')}",
    ]
    if costs:
        lines.append(f"- Maliyet: toplam ${sum(costs):.4f}, konuşma başına ortalama ${statistics.mean(costs):.5f}")
    if turn_seconds:
        lines.append(
            f"- Yanıt süresi (tur başına): ortanca {statistics.median(turn_seconds):.1f} sn, "
            f"en uzun {max(turn_seconds):.1f} sn"
        )
    lines += [
        "",
        "Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) ayrıca puanlanır.",
        "",
        "## Kategoriye göre",
        "",
        "| Kategori | Geçen | Araç çağrısı | Yanıt |",
        "|---|---|---|---|",
    ]
    for category in sorted({result.category for result in results}):
        group = [result for result in results if result.category == category]
        lines.append(f"| {category} | {_rate(group)} | {_rate(group, 'tools_ok')} | {_rate(group, 'reply_ok')} |")
    hard = [result for result in results if result.hard]
    if hard:
        lines.append(f"| *zor vakalar (kategoriler arası)* | {_rate(hard)} | {_rate(hard, 'tools_ok')} | {_rate(hard, 'reply_ok')} |")

    failed = [result for result in results if not result.passed]
    kinds = Counter(
        check.kind for result in results for turn in result.turns for check in turn.checks if not check.passed
    )
    kinds["calisma_hatasi"] = sum(1 for result in results if result.error)
    if failed:
        lines += ["", "## Hata türüne göre", "", "| Tür | Adet |", "|---|---|"]
        lines += [f"| {_KIND_LABELS[kind]} | {count} |" for kind, count in kinds.most_common() if count]

    lines += ["", f"## Kalan vakalar ({len(failed)})", ""]
    if not failed:
        lines.append("Otomatik denetimlerin tamamı geçti.")
    for result in failed:
        lines.append(f"### {result.case_id} ({result.category})")
        lines += [f"- {failure}" for failure in result.failures()]
        if result.turns:
            calls = ", ".join(call["name"] for turn in result.turns for call in turn.tool_calls) or "yok"
            lines.append(f"- Çağrılan araçlar: {calls}")
            lines.append(f"- Son yanıt: {result.turns[-1].reply}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
