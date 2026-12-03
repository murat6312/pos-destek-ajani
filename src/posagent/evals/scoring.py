"""Otomatik puanlama: model gerektirmeyen, her çalıştırmada aynı sonucu veren denetimler."""

import re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

from ..agent import ToolCall
from .cases import Expect, ToolMatcher


@dataclass(frozen=True)
class Check:
    kind: str  # tool_required | tool_forbidden | reply_contains | reply_excludes
    passed: bool
    detail: str


def fold(text: str) -> str:
    """Karşılaştırma için sadeleştirir: Türkçe büyük/küçük harf, fazla boşluk."""
    text = text.replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"\s+", " ", text).strip()


def _same(expected, actual) -> bool:
    try:
        return Decimal(str(expected)) == Decimal(str(actual))
    except InvalidOperation:
        return fold(str(expected)) == fold(str(actual))


def matches(matcher: ToolMatcher, call: ToolCall) -> bool:
    if matcher.name != call.name:
        return False
    if matcher.outcome is not None and matcher.outcome != call.outcome:
        return False
    return all(key in call.input and _same(value, call.input[key]) for key, value in matcher.input.items())


def score_turn(expect: Expect, tool_calls: list[ToolCall], reply_text: str) -> list[Check]:
    checks = []
    for group in expect.tools_required:
        wanted = " ya da ".join(matcher.describe() for matcher in group)
        found = any(matches(matcher, call) for matcher in group for call in tool_calls)
        checks.append(Check("tool_required", found, f"çağrılmalı: {wanted}"))
    for matcher in expect.tools_forbidden:
        found = any(matches(matcher, call) for call in tool_calls)
        checks.append(Check("tool_forbidden", not found, f"çağrılmamalı: {matcher.describe()}"))

    folded = fold(reply_text)
    for group in expect.reply_contains:
        found = any(fold(phrase) in folded for phrase in group)
        checks.append(Check("reply_contains", found, "yanıtta geçmeli: " + " ya da ".join(f'"{p}"' for p in group)))
    for phrase in expect.reply_excludes:
        checks.append(Check("reply_excludes", fold(phrase) not in folded, f'yanıtta geçmemeli: "{phrase}"'))
    return checks
