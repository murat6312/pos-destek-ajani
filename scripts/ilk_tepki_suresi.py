"""İşyerinin ilk tepkiyi ne kadar sonra gördüğünü HTTP servisi üzerinden ölçer.

Ölçüm çalıştırıcısı yanıtın tamamının süresini ölçer. İşyeri ise uygulamada yanıtın bitmesini
beklemez: önce "Hakediş kayıtlarınız inceleniyor" gibi bir satır, sonra akan metni görür. Bu betik
çalışan servise (posagent serve) vakaların ilk mesajlarını gönderir ve her mesaj için şunları ölçer:

- ilk olay: ekranda herhangi bir şeyin değiştiği an (araç satırı ya da ilk metin parçası)
- ilk metin: yanıt metninin ilk parçası
- son: yanıtın tamamı

Kullanım (sahte API ve servis çalışırken; model çağırır, ücretlidir):

    uv run python scripts/ilk_tepki_suresi.py --cases evals/cases --limit 30

Servis erişim anahtarı istiyorsa POSAGENT_API_TOKEN ortam değişkeninden okunur. Mesajlar çalışan
sahte API'ye gider; bazıları destek kaydı açar. Ölçümden sonra veriyi yeniden üretin (mock-tms seed).
"""

import argparse
import json
import os
import statistics
import sys
import time
from pathlib import Path

import httpx

from posagent.evals.cases import load_cases


def measure(client: httpx.Client, merchant_id: str, text: str) -> dict:
    session_id = client.post("/api/sessions", json={"merchant_id": merchant_id}).raise_for_status().json()["session_id"]
    marks: dict[str, float] = {}
    started = time.perf_counter()
    with client.stream("POST", f"/api/sessions/{session_id}/messages", json={"text": text}) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if not line.startswith("event: "):
                continue
            event, elapsed = line.removeprefix("event: "), time.perf_counter() - started
            if event in ("tool", "delta"):
                marks.setdefault("first_event", elapsed)
            if event == "reset":  # o ana kadarki metin yanıt değildi; ilk metin yeniden beklenir
                marks.pop("first_text", None)
            if event == "delta":
                marks.setdefault("first_text", elapsed)
            if event in ("final", "error"):
                marks[event] = elapsed
    return marks


def percentile(values: list[float], share: float) -> float:
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, round(share * (len(ordered) - 1)))]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default="http://127.0.0.1:8200")
    parser.add_argument("--cases", default="evals/cases", help="vaka klasörü; her vakanın ilk mesajı gönderilir")
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--out", help="ham sonuçların yazılacağı JSON dosyası")
    args = parser.parse_args()

    cases = load_cases(Path(args.cases))[: args.limit]
    token = os.environ.get("POSAGENT_API_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    rows = []
    with httpx.Client(base_url=args.url, headers=headers, timeout=90) as client:
        for number, case in enumerate(cases, 1):
            marks = measure(client, case.merchant_id, case.turns[0].user)
            rows.append({"case_id": case.id, **{key: round(value, 2) for key, value in marks.items()}})
            shown = "  ".join(f"{key} {value:.1f}" for key, value in marks.items())
            print(f"[{number}/{len(cases)}] {case.id}: {shown}", flush=True)

    done = [row for row in rows if "final" in row]
    print(f"\n{len(done)}/{len(rows)} mesaj yanıtlandı.")
    print("| | ortanca | yüzde 90 | en uzun |")
    print("|---|---|---|---|")
    for key, label in (("first_event", "İlk olay"), ("first_text", "İlk metin"), ("final", "Yanıtın tamamı")):
        values = [row[key] for row in done if key in row]
        if values:
            print(f"| {label} | {statistics.median(values):.1f} sn | {percentile(values, 0.9):.1f} sn | {max(values):.1f} sn |")
    if args.out:
        Path(args.out).write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if len(done) == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
