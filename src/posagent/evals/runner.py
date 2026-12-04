"""Vakaları çalıştırır, puanlar ve rapor üretir.

Her vaka temiz bir veri kopyasıyla çalışır: bir vakanın açtığı destek kaydı ya da
iade talebi sonraki vakayı etkilemez.
"""

import json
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
from .grader import NOT_MET, UNCLEAR, VERDICT_LABELS, RubricGrade, grade_case
from .grounding import check_reply
from .scoring import Check, score_turn


@dataclass
class TurnResult:
    user: str
    reply: str
    stop_reason: str
    tool_calls: list[dict]  # name, input, outcome, result (aracın modele döndürdüğü metin)
    checks: list[Check]
    duration_ms: int
    # Yanıtta geçip modelin gördüğü kaynaklarda bulunamayan değerler (bkz. grounding.py). Sonucu değiştirmez.
    ungrounded: list[str] = field(default_factory=list)
    # Bu turdan önce yetkilinin bekleyen iade taleplerine verdiği karar (vaka öyle istediyse).
    operator_decision: str | None = None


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
    rubric: list[RubricGrade] = field(default_factory=list)
    rubric_error: str | None = None  # puanlayıcı çalışırken oluşan hata
    grader_usage: Usage = field(default_factory=Usage)
    grader_cost_usd: float | None = None
    attempt: int = 1  # aynı vaka birden çok kez çalıştırıldıysa kaçıncı deneme

    @property
    def label(self) -> str:
        return self.case_id if self.attempt == 1 else f"{self.case_id} (deneme {self.attempt})"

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
        """Otomatik denetimlerin tamamı geçti mi (rubrik ayrıdır)."""
        return self.tools_ok and self.reply_ok

    @property
    def rubric_ok(self) -> bool | None:
        """Rubrik puanlanmadıysa None; puanlandıysa bütün maddeler karşılandı mı."""
        if self.rubric_error:
            return False
        return all(grade.met for grade in self.rubric) if self.rubric else None

    @property
    def fully_ok(self) -> bool:
        return self.passed and self.rubric_ok is True

    def rubric_failures(self) -> list[str]:
        if self.rubric_error:
            return [f"rubrik puanlanamadı: {self.rubric_error}"]
        return [
            f"tur {grade.turn} rubrik ({VERDICT_LABELS[grade.verdict]}): {grade.text} | {grade.evidence}"
            for grade in self.rubric
            if not grade.met
        ]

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
            "attempt": self.attempt,
            "category": self.category,
            "hard": self.hard,
            "passed": self.passed,
            "tools_ok": self.tools_ok,
            "reply_ok": self.reply_ok,
            "error": self.error,
            "rubric_ok": self.rubric_ok,
            "rubric_error": self.rubric_error,
            "rubric": [asdict(grade) for grade in self.rubric],
            "grader_cost_usd": self.grader_cost_usd,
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
    make_backend: Callable[[], tuple[TmsAdapter, Callable[[str, str], None] | None]],
    today: date,
    audit_dir: Path | None = None,
    grader_client=None,
    grader_model: str | None = None,
    attempt: int = 1,
) -> CaseResult:
    """`grader_model` verilirse otomatik denetimlerden sonra rubrik maddeleri de puanlanır.

    `make_backend` vaka için temiz bir ortam kurar ve (adaptör, yetkili) çifti döndürür. Yetkili,
    `(işyeri numarası, karar)` alıp o işyerinin onay bekleyen iade taleplerini sonuçlandıran işlevdir;
    ajanın adaptöründe karşılığı yoktur. Ortam bunu desteklemiyorsa `None` verilir.
    """
    result = CaseResult(case.id, case.category, case.hard, attempt=attempt)
    started = time.perf_counter()
    try:
        adapter, decide_refunds = make_backend()
        merchant = adapter.get_merchant(case.merchant_id)
        audit_name = case.id if attempt == 1 else f"{case.id}-{attempt}"
        audit_path = audit_dir / f"{audit_name}.jsonl" if audit_dir else None
        if audit_path is not None:
            audit_path.unlink(missing_ok=True)
        audit = AuditLog(audit_path, session_id=f"eval-{case.id}", merchant_id=case.merchant_id, firm=profile.key)
        agent = Agent(
            client, model, ToolBox(adapter, profile, case.merchant_id, audit), merchant_name=merchant["name"], today=today
        )
        # Modelin gördüğü metinler: oturum bilgisi, işyerinin mesajları ve araç sonuçları.
        sources = [profile.support_hours, profile.phone_hours, profile.support_phone, case.merchant_id, merchant["name"]]
        for turn in case.turns:
            if turn.operator_decision:
                if decide_refunds is None:
                    raise RuntimeError("vaka yetkili kararı istiyor ama bu ortamda karar verilemiyor")
                decide_refunds(case.merchant_id, turn.operator_decision)
            seen = len(agent.messages)
            reply = agent.reply(turn.user)
            outputs = _tool_outputs(agent.messages[seen:])
            sources += [turn.user, *outputs]
            result.turns.append(
                TurnResult(
                    user=turn.user,
                    reply=reply.text,
                    stop_reason=reply.stop_reason,
                    tool_calls=[
                        {**asdict(call), "result": output} for call, output in zip(reply.tool_calls, outputs, strict=True)
                    ],
                    checks=score_turn(turn.expect, reply.tool_calls, reply.text),
                    duration_ms=reply.duration_ms,
                    ungrounded=[finding.describe() for finding in check_reply(reply.text, sources, today=today)],
                    operator_decision=turn.operator_decision,
                )
            )
        result.usage = agent.usage
    except Exception as exc:  # tek vakanın hatası ölçümün tamamını durdurmaz
        result.error = f"{type(exc).__name__}: {exc}"
    result.cost_usd = result.usage.cost_usd(model)
    result.duration_ms = round((time.perf_counter() - started) * 1000)

    if grader_model and result.error is None:
        try:
            turns = [asdict(turn) for turn in result.turns]
            result.rubric, result.grader_usage = grade_case(grader_client or client, grader_model, case, turns)
        except Exception as exc:  # puanlayıcının hatası vakanın otomatik sonucunu silmez
            result.rubric_error = f"{type(exc).__name__}: {exc}"
        result.grader_cost_usd = result.grader_usage.cost_usd(grader_model)
    return result


def _tool_outputs(messages: list[dict]) -> list[str]:
    """Bir turda modele dönen araç sonuçları, çağrı sırasıyla."""
    return [
        block["content"]
        for message in messages
        if message["role"] == "user" and isinstance(message["content"], list)
        for block in message["content"]
        if block.get("type") == "tool_result"
    ]


_KIND_LABELS = {
    "tool_required": "Beklenen araç çağrılmadı",
    "tool_forbidden": "Çağrılmaması gereken araç çağrıldı",
    "reply_contains": "Yanıtta beklenen olgu yok",
    "reply_excludes": "Yanıtta geçmemesi gereken ifade var",
    "calisma_hatasi": "Vaka çalışırken hata (ağ, API)",
    "rubrik": "Rubrik maddesi karşılanmadı ya da belirsiz",
}


def _by_case(results: list[CaseResult]) -> dict[str, list[CaseResult]]:
    grouped: dict[str, list[CaseResult]] = {}
    for result in results:
        grouped.setdefault(result.case_id, []).append(result)
    return grouped


def _repeat_section(results: list[CaseResult]) -> list[str]:
    """Aynı vaka birden çok kez çalıştırıldıysa: hangi vaka her seferinde geçiyor, hangisi arada bir kalıyor."""
    grouped = _by_case(results)
    if len(grouped) == len(results):
        return []
    passes = {case_id: sum(run.passed for run in runs) for case_id, runs in grouped.items()}
    always = sum(passes[case_id] == len(runs) for case_id, runs in grouped.items())
    never = sum(count == 0 for count in passes.values())
    lines = [
        "",
        "## Tekrarlar",
        "",
        f"Her denemede geçen vaka: {always}/{len(grouped)} · hiç geçmeyen: {never} · "
        f"arada bir kalan: {len(grouped) - always - never}",
    ]
    unstable = [(case_id, runs) for case_id, runs in grouped.items() if passes[case_id] != len(runs)]
    if unstable:
        lines += ["", "| Vaka | Geçen deneme |", "|---|---|"]
        lines += [f"| {case_id} | {passes[case_id]}/{len(runs)} |" for case_id, runs in unstable]
    return lines


def _rate(results: list[CaseResult], attribute: str = "passed") -> str:
    if not results:
        return "-"
    hits = sum(1 for result in results if getattr(result, attribute))
    return f"{hits}/{len(results)} (%{100 * hits / len(results):.0f})"


def render_report(
    results: list[CaseResult], *, model: str, firm: str, today: date, grader_model: str | None = None
) -> str:
    """Ölçüm raporu (Markdown). Rubrik bölümü yalnızca puanlayıcı çalıştırıldıysa yer alır."""
    turn_seconds = [turn.duration_ms / 1000 for result in results for turn in result.turns]
    costs = [result.cost_usd for result in results if result.cost_usd is not None]
    lines = [
        "# Ölçüm raporu",
        "",
        f"- Firma: {firm} · model: {model} · veri günü: {today.isoformat()}",
        f"- Vaka sayısı: {len(_by_case(results))}"
        + (f" · deneme sayısı: {len(results)} (oranlar deneme üzerinden)" if len(_by_case(results)) != len(results) else ""),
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
    turns = [turn for result in results for turn in result.turns]
    if turns:
        lines.append(
            f"- Kaynağı bulunamayan değer içeren yanıt: {sum(bool(turn.ungrounded) for turn in turns)}/{len(turns)} tur, "
            f"{sum(len(turn.ungrounded) for turn in turns)} değer (aşağıda; vaka sonucunu değiştirmez)"
        )
    if grader_model:
        graded = [result for result in results if result.rubric_ok is not None]
        grades = [grade for result in graded for grade in result.rubric]
        grader_costs = [result.grader_cost_usd for result in results if result.grader_cost_usd is not None]
        lines += [
            "",
            f"Rubrik (puanlayıcı model: {grader_model}):",
            "",
            f"- Karşılanan madde: {sum(grade.met for grade in grades)}/{len(grades)}"
            f" (karşılanmayan {sum(grade.verdict == NOT_MET for grade in grades)},"
            f" belirsiz {sum(grade.verdict == UNCLEAR for grade in grades)})",
            f"- Bütün maddeleri karşılanan vaka: {_rate(graded, 'rubric_ok')}",
            f"- Hem otomatik denetimleri hem rubriği geçen vaka: {_rate(graded, 'fully_ok')}",
        ]
        if grader_costs:
            lines.append(f"- Puanlama maliyeti: toplam ${sum(grader_costs):.4f} (yukarıdaki maliyete dahil değil)")
        lines.append("- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.")
    else:
        lines += ["", "Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı."]

    header = "| Kategori | Geçen | Araç çağrısı | Yanıt |" + (" Rubrik |" if grader_model else "")
    lines += ["", "## Kategoriye göre", "", header, "|---|---|---|---|" + ("---|" if grader_model else "")]

    def row(label: str, group: list[CaseResult]) -> str:
        cells = [label, _rate(group), _rate(group, "tools_ok"), _rate(group, "reply_ok")]
        if grader_model:
            cells.append(_rate([result for result in group if result.rubric_ok is not None], "rubric_ok"))
        return "| " + " | ".join(cells) + " |"

    for category in sorted({result.category for result in results}):
        lines.append(row(category, [result for result in results if result.category == category]))
    hard = [result for result in results if result.hard]
    if hard:
        lines.append(row("*zor vakalar (kategoriler arası)*", hard))
    lines += _repeat_section(results)

    failed = [result for result in results if not result.passed or result.rubric_ok is False]
    kinds = Counter(
        check.kind for result in results for turn in result.turns for check in turn.checks if not check.passed
    )
    kinds["calisma_hatasi"] = sum(1 for result in results if result.error)
    kinds["rubrik"] = sum(1 for result in results for grade in result.rubric if not grade.met)
    if failed:
        lines += ["", "## Hata türüne göre", "", "| Tür | Adet |", "|---|---|"]
        lines += [f"| {_KIND_LABELS[kind]} | {count} |" for kind, count in kinds.most_common() if count]

    lines += ["", f"## Kalan vakalar ({len(failed)})", ""]
    if not failed:
        lines.append("Denetimlerin tamamı geçti.")
    for result in failed:
        lines.append(f"### {result.label} ({result.category})")
        lines += [f"- {failure}" for failure in [*result.failures(), *result.rubric_failures()]]
        if result.turns:
            calls = ", ".join(call["name"] for turn in result.turns for call in turn.tool_calls) or "yok"
            lines.append(f"- Çağrılan araçlar: {calls}")
            lines.append(f"- Son yanıt: {result.turns[-1].reply}")
        lines.append("")

    flagged = [(result, number, turn) for result in results for number, turn in enumerate(result.turns, 1) if turn.ungrounded]
    if flagged:
        lines += [
            "## Kaynağı bulunamayan değerler",
            "",
            "Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, "
            "tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); "
            "yazışma okunarak karar verilir.",
            "",
        ]
        lines += [f"- {result.label} tur {number}: {'; '.join(turn.ungrounded)}" for result, number, turn in flagged]
    return "\n".join(lines).rstrip() + "\n"


def render_review(results: list[CaseResult]) -> str:
    """Elle denetim için döküm: her vakanın yazışması, otomatik denetimleri ve rubrik kararları."""
    lines = [
        "# Elle denetim dökümü",
        "",
        "Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.",
        "Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.",
    ]
    for result in results:
        lines += ["", f"## {result.label} ({result.category}{', zor' if result.hard else ''})", ""]
        if result.error:
            lines.append(f"Vaka çalışmadı: {result.error}")
            continue
        for number, turn in enumerate(result.turns, 1):
            if turn.operator_decision:
                verb = "onayladı" if turn.operator_decision == "APPROVED" else "reddetti"
                lines += [f"*Bu turdan önce yetkili, bekleyen iade talebini {verb}.*", ""]
            lines += [f"**Tur {number} · işyeri:** {turn.user}", ""]
            for call in turn.tool_calls:
                lines.append(f"- araç: `{call['name']}` {json.dumps(call['input'], ensure_ascii=False)} → {call['outcome']}")
            if turn.tool_calls:
                lines.append("")
            lines += ["**Asistan:**", "", *[f"> {line}" for line in turn.reply.splitlines()], ""]
            for check in turn.checks:
                lines.append(f"- [{'x' if check.passed else ' '}] otomatik · {check.detail}")
            for finding in turn.ungrounded:
                lines.append(f"- [ ] kaynağı bulunamadı · {finding}")
            for grade in (grade for grade in result.rubric if grade.turn == number):
                lines.append(f"- [{'x' if grade.met else ' '}] rubrik ({VERDICT_LABELS[grade.verdict]}) · {grade.text}")
                lines.append(f"  - kanıt: {grade.evidence}")
                lines.append("  - elle: katılıyorum / katılmıyorum")
            lines.append("")
        if result.rubric_error:
            lines.append(f"Rubrik puanlanamadı: {result.rubric_error}")
    return "\n".join(lines).rstrip() + "\n"
