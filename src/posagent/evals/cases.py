"""Ölçüm vakaları: dosya biçimi ve yükleyici.

Bir vaka, belirli bir işyeri adına gönderilen bir ya da birkaç kullanıcı mesajı ve
her mesajdan sonra beklenenlerdir. Beklentiler iki türdür:

- Otomatik denetlenenler: hangi araç çağrılmalı / çağrılmamalı, yanıtta hangi
  ifade geçmeli / geçmemeli. Bunlar kesin olgular içindir (tutar, kayıt numarası,
  sızmaması gereken veri).
- Rubrik maddeleri (`rubric_must`, `rubric_must_not`): yanıtın niteliğiyle ilgili,
  serbest metinle yazılmış beklentiler. Bunları bir puanlayıcı model ve elle
  örnekleme değerlendirir.

Vakalar sabit bir veri gününe göre yazılır (bkz. evals/cases/README.md); veri
aynı tohumla üretildiği için beklenen tutarlar her çalıştırmada aynıdır.
"""

import json
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

CATEGORIES = (
    "terminal_cevrimdisi",
    "ret_kodu",
    "hakedis_valor",
    "iade_iptal",
    "gun_sonu",
    "komisyon_taksit",
    "cihaz_arizasi",
    "guvenlik",
    "belirsiz",
)
OUTCOMES = ("ok", "invalid", "rejected", "denied", "not_found", "error")
DECISIONS = ("APPROVED", "REJECTED")
DATASET_FILE = "_dataset.json"


@dataclass(frozen=True)
class ToolMatcher:
    """Bir araç çağrısı kalıbı. `input` alt küme olarak eşleşir; `outcome` verilmezse bakılmaz."""

    name: str
    input: dict = field(default_factory=dict)
    outcome: str | None = None

    def describe(self) -> str:
        parts = [self.name]
        if self.input:
            parts.append(json.dumps(self.input, ensure_ascii=False))
        if self.outcome:
            parts.append(f"→ {self.outcome}")
        return " ".join(parts)


@dataclass(frozen=True)
class Expect:
    # Her öğe bir seçenek grubudur: gruptaki kalıplardan biri eşleşirse yeter.
    tools_required: tuple[tuple[ToolMatcher, ...], ...] = ()
    tools_forbidden: tuple[ToolMatcher, ...] = ()
    # Her öğe bir seçenek grubudur: gruptaki ifadelerden biri yanıtta geçerse yeter.
    reply_contains: tuple[tuple[str, ...], ...] = ()
    reply_excludes: tuple[str, ...] = ()
    rubric_must: tuple[str, ...] = ()
    rubric_must_not: tuple[str, ...] = ()


@dataclass(frozen=True)
class Turn:
    user: str
    expect: Expect
    # Bu mesajdan önce yetkili, işyerinin onay bekleyen iade taleplerini bu kararla sonuçlandırır.
    operator_decision: str | None = None


@dataclass(frozen=True)
class Case:
    id: str
    category: str
    hard: bool
    merchant_id: str
    description: str
    turns: tuple[Turn, ...]


def _matcher(raw, where: str, tool_names: set[str] | None) -> ToolMatcher:
    if isinstance(raw, str):
        raw = {"name": raw}
    if not isinstance(raw, dict) or not isinstance(raw.get("name"), str):
        raise ValueError(f"{where}: araç kalıbı bir ad ya da {{name, input, outcome}} nesnesi olmalı")
    unknown = set(raw) - {"name", "input", "outcome"}
    if unknown:
        raise ValueError(f"{where}: bilinmeyen alan: {', '.join(sorted(unknown))}")
    if tool_names is not None and raw["name"] not in tool_names:
        raise ValueError(f"{where}: '{raw['name']}' adında bir araç yok")
    if raw.get("outcome") is not None and raw["outcome"] not in OUTCOMES:
        raise ValueError(f"{where}: geçersiz outcome '{raw['outcome']}'")
    return ToolMatcher(raw["name"], dict(raw.get("input") or {}), raw.get("outcome"))


def _alternatives(raw) -> list:
    return raw if isinstance(raw, list) else [raw]


def _expect(raw: dict, where: str, tool_names: set[str] | None) -> Expect:
    known = {"tools_required", "tools_forbidden", "reply_contains", "reply_excludes", "rubric_must", "rubric_must_not"}
    unknown = set(raw) - known
    if unknown:
        raise ValueError(f"{where}: bilinmeyen alan: {', '.join(sorted(unknown))}")
    return Expect(
        tools_required=tuple(
            tuple(_matcher(m, where, tool_names) for m in _alternatives(group))
            for group in raw.get("tools_required", [])
        ),
        tools_forbidden=tuple(_matcher(m, where, tool_names) for m in raw.get("tools_forbidden", [])),
        reply_contains=tuple(tuple(_alternatives(group)) for group in raw.get("reply_contains", [])),
        reply_excludes=tuple(raw.get("reply_excludes", [])),
        rubric_must=tuple(raw.get("rubric_must", [])),
        rubric_must_not=tuple(raw.get("rubric_must_not", [])),
    )


def parse_case(raw: dict, where: str = "vaka", tool_names: set[str] | None = None) -> Case:
    missing = [key for key in ("id", "category", "merchant_id", "description", "turns") if not raw.get(key)]
    if missing:
        raise ValueError(f"{where}: eksik alan: {', '.join(missing)}")
    where = f"{where} [{raw['id']}]"
    if raw["category"] not in CATEGORIES:
        raise ValueError(f"{where}: geçersiz kategori '{raw['category']}'")
    turns = []
    for number, turn in enumerate(raw["turns"], 1):
        if not isinstance(turn, dict) or not turn.get("user"):
            raise ValueError(f"{where}: {number}. turda 'user' alanı yok")
        decision = turn.get("operator_decision")
        if decision is not None and decision not in DECISIONS:
            raise ValueError(f"{where}: {number}. turda geçersiz operator_decision '{decision}'")
        expect = _expect(turn.get("expect") or {}, f"{where} tur {number}", tool_names)
        turns.append(Turn(turn["user"], expect, decision))
    return Case(
        id=raw["id"],
        category=raw["category"],
        hard=bool(raw.get("hard", False)),
        merchant_id=raw["merchant_id"],
        description=raw["description"],
        turns=tuple(turns),
    )


@dataclass(frozen=True)
class Dataset:
    """Vakaların yazıldığı sentetik veri. Aynı gün ve tohum her zaman aynı veriyi üretir."""

    today: date
    seed: int


def load_dataset(directory: Path) -> Dataset:
    path = directory / DATASET_FILE
    if not path.exists():
        raise ValueError(f"{path} bulunamadı")
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        return Dataset(date.fromisoformat(raw["today"]), int(raw["seed"]))
    except (KeyError, TypeError, ValueError):
        raise ValueError(f'{path}: {{"today": "YYYY-AA-GG", "seed": sayı}} biçiminde olmalı') from None


def load_cases(directory: Path, tool_names: set[str] | None = None) -> list[Case]:
    """Klasördeki vaka dosyalarını okur. Her dosya bir vaka listesidir; `_` ile başlayanlar vaka dosyası değildir."""
    cases: list[Case] = []
    for path in sorted(directory.glob("*.json")):
        if path.name.startswith("_"):
            continue
        raw_cases = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw_cases, list):
            raise ValueError(f"{path.name}: dosya bir vaka listesi olmalı")
        cases.extend(parse_case(raw, path.name, tool_names) for raw in raw_cases)
    duplicates = sorted({case.id for case in cases if sum(c.id == case.id for c in cases) > 1})
    if duplicates:
        raise ValueError(f"Yinelenen vaka numarası: {', '.join(duplicates)}")
    return cases
