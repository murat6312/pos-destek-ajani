"""İki ölçüm koşusunu karşılaştırır: hangi vaka düzeldi, hangisi bozuldu, maliyet ve süre nasıl değişti.

    uv run posagent compare data/evals/<eski koşu> data/evals/<yeni koşu>

Aynı kod aynı vakada bir geçip bir kalabiliyor; tek denemelik iki koşu arasındaki fark değişikliğin
kanıtı sayılmaz. Karşılaştırmayı `--repeat` ile alınmış koşular üzerinde yapın: vaka başına geçen
deneme sayısı (örn. 1/3 → 3/3) farkın koşudan mı koddan mı geldiğini gösterir.
"""

import json
import statistics
from pathlib import Path


def load_run(path: Path) -> dict:
    """Koşu klasörünü ya da doğrudan `results.json` dosyasını okur."""
    file = path / "results.json" if path.is_dir() else path
    if not file.exists():
        raise ValueError(f"{file} bulunamadı")
    run = json.loads(file.read_text(encoding="utf-8"))
    if not isinstance(run, dict) or not isinstance(run.get("results"), list):
        raise ValueError(f"{file}: ölçüm sonucu dosyası değil")
    return run


def _passes(run: dict) -> dict[str, tuple[int, int]]:
    """Vaka başına (geçen deneme, toplam deneme)."""
    counts: dict[str, list[int]] = {}
    for result in run["results"]:
        bucket = counts.setdefault(result["case_id"], [0, 0])
        bucket[0] += bool(result["passed"])
        bucket[1] += 1
    return {case_id: (passed, total) for case_id, (passed, total) in counts.items()}


def _summary(run: dict) -> dict:
    results = run["results"]
    costs = [result["cost_usd"] for result in results if result.get("cost_usd") is not None]
    seconds = [turn["duration_ms"] / 1000 for result in results for turn in result["turns"]]
    return {
        "cases": len(_passes(run)),
        "attempts": len(results),
        "passed": sum(bool(result["passed"]) for result in results),
        "cost": statistics.mean(costs) if costs else None,
        "seconds": statistics.median(seconds) if seconds else None,
        "ungrounded": sum(len(turn.get("ungrounded") or []) for result in results for turn in result["turns"]),
    }


def _fraction(pair: tuple[int, int]) -> str:
    return f"{pair[0]}/{pair[1]}"


def render_comparison(old: dict, new: dict) -> str:
    before, after = _summary(old), _summary(new)

    def describe(label: str, run: dict, summary: dict) -> str:
        return (
            f"{label}: firma {run.get('firm')} · model {run.get('model')} · "
            f"{summary['cases']} vaka, {summary['attempts']} deneme"
        )

    def change(title: str, key: str, template: str) -> str:
        values = [template.format(summary[key]) if summary[key] is not None else "-" for summary in (before, after)]
        return f"{title}: {values[0]} → {values[1]}"

    lines = [
        describe("Eski", old, before),
        describe("Yeni", new, after),
        "",
        f"Geçen deneme: {before['passed']}/{before['attempts']} → {after['passed']}/{after['attempts']}",
        change("Deneme başına maliyet", "cost", "${:.5f}"),
        change("Yanıt süresi (tur başına ortanca)", "seconds", "{:.1f} sn"),
        change("Kaynağı bulunamayan değer", "ungrounded", "{}"),
    ]
    if (old.get("firm"), old.get("model")) != (new.get("firm"), new.get("model")):
        lines.append("Uyarı: iki koşunun firması ya da modeli farklı; fark yalnızca koddan gelmiyor olabilir.")

    old_passes, new_passes = _passes(old), _passes(new)
    shared = [case_id for case_id in old_passes if case_id in new_passes]

    def rate(pair: tuple[int, int]) -> float:
        return pair[0] / pair[1]

    improved = [case_id for case_id in shared if rate(new_passes[case_id]) > rate(old_passes[case_id])]
    worsened = [case_id for case_id in shared if rate(new_passes[case_id]) < rate(old_passes[case_id])]
    for title, group in (("Düzelen", improved), ("Bozulan", worsened)):
        lines += ["", f"{title} ({len(group)}):"]
        lines += [f"  {case_id}: {_fraction(old_passes[case_id])} → {_fraction(new_passes[case_id])}" for case_id in group]
    lines += ["", f"Değişmeyen: {len(shared) - len(improved) - len(worsened)}"]
    for title, only in (
        ("Yalnızca eski koşuda", [case_id for case_id in old_passes if case_id not in new_passes]),
        ("Yalnızca yeni koşuda", [case_id for case_id in new_passes if case_id not in old_passes]),
    ):
        if only:
            lines.append(f"{title} ({len(only)}): {', '.join(only)}")
    if before["attempts"] == before["cases"] or after["attempts"] == after["cases"]:
        lines += ["", "Not: koşulardan en az biri vaka başına tek deneme içeriyor; tek denemelik fark koşu farkı olabilir."]
    return "\n".join(lines)
