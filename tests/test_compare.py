"""İki ölçüm koşusunun karşılaştırılması."""

import json

import pytest

from posagent.evals.compare import load_run, render_comparison


def result(case_id: str, passed: bool, *, cost: float = 0.001, seconds: float = 5.0, ungrounded: int = 0) -> dict:
    turn = {"duration_ms": round(seconds * 1000), "ungrounded": ["tutar: 1,00 tl"] * ungrounded}
    return {"case_id": case_id, "passed": passed, "cost_usd": cost, "turns": [turn]}


def run_of(*results: dict, firm: str = "demo_a", model: str = "claude-haiku-5-5") -> dict:
    return {"firm": firm, "model": model, "results": list(results)}


def test_comparison_separates_improved_worsened_and_unchanged_cases():
    old = run_of(
        *[result("valor-01", False, ungrounded=1)] * 3,
        result("iade-05", True), result("iade-05", True), result("iade-05", False),
        *[result("ret-01", True)] * 3,
        *[result("eski-vaka", True)] * 3,
    )  # fmt: skip
    new = run_of(
        *[result("valor-01", True, cost=0.0005, seconds=4.0)] * 3,
        result("iade-05", True), result("iade-05", False), result("iade-05", False),
        *[result("ret-01", True)] * 3,
        *[result("yeni-vaka", True)] * 3,
    )  # fmt: skip

    text = render_comparison(old, new)

    assert "Eski: firma demo_a · model claude-haiku-5-5 · 4 vaka, 12 deneme" in text
    assert "Geçen deneme: 8/12 → 10/12" in text
    assert "Deneme başına maliyet: $0.00100 → $0.00088" in text
    assert "Yanıt süresi (tur başına ortanca): 5.0 sn → 5.0 sn" in text
    assert "Kaynağı bulunamayan değer: 3 → 0" in text
    assert "Düzelen (1):\n  valor-01: 0/3 → 3/3" in text
    assert "Bozulan (1):\n  iade-05: 2/3 → 1/3" in text
    assert "Değişmeyen: 1" in text
    assert "Yalnızca eski koşuda (1): eski-vaka" in text and "Yalnızca yeni koşuda (1): yeni-vaka" in text
    assert "Not:" not in text and "Uyarı:" not in text


def test_comparison_warns_about_single_attempts_and_different_setups():
    text = render_comparison(run_of(result("ret-01", True)), run_of(result("ret-01", False), model="claude-sonnet-5-5"))
    assert "Bozulan (1):\n  ret-01: 1/1 → 0/1" in text
    assert "tek denemelik fark koşu farkı olabilir" in text
    assert "firması ya da modeli farklı" in text


def test_load_run_reads_a_folder_or_a_file_and_explains_bad_input(tmp_path):
    (tmp_path / "results.json").write_text(json.dumps(run_of(result("ret-01", True))), encoding="utf-8")
    assert load_run(tmp_path) == load_run(tmp_path / "results.json")

    with pytest.raises(ValueError, match="bulunamadı"):
        load_run(tmp_path / "yok")
    (tmp_path / "baska.json").write_text("[]", encoding="utf-8")
    with pytest.raises(ValueError, match="ölçüm sonucu dosyası değil"):
        load_run(tmp_path / "baska.json")
