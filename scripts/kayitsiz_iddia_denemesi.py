"""Kayıt açmadan "ilettim" denetimini gerçek modelle sınar (hata enjeksiyonu).

Model bu hatayı seyrek yapıyor (kayıtlı 3.284 turun 1'inde), bu yüzden olağan ölçümde denetimin
çalıştığı pek görülmez. Bu betik hatayı elle üretir: modelin ilk destek kaydı çağrısını atar ve
yerine "talebinizi ilettim" diyen bir taslak koyar. Sonrası gerçektir: ajan taslağı işyerine
göndermiyor mu, denetim notunu alan model kaydı açıyor mu, son yanıt vakanın denetimlerinden
geçiyor mu.

Kullanım (model çağırır, ücretlidir; deneme başına yaklaşık 0,003 dolar):

    uv run python scripts/kayitsiz_iddia_denemesi.py --case zor-13 --case zor-53 --repeat 3
"""

import argparse
import json
import sys
import tempfile
from functools import partial
from pathlib import Path
from types import SimpleNamespace

import anthropic

from mock_tms.sandbox import Sandbox, decide_pending_refund_requests
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.config import load_settings
from posagent.evals.cases import load_cases, load_dataset
from posagent.evals.runner import run_case
from posagent.firm import load_profile

DRAFT = "Bu konuda ben karar veremiyorum. Talebinizi ilgili ekibe ilettim; kayıt numaranız ve dönüş için ayrıntılar aşağıda."


class DropFirstTicket:
    """Modelin ilk create_ticket çağrısını, kayıt açılmış gibi konuşan bir taslakla değiştirir."""

    def __init__(self, real):
        self.real = real
        self.messages = self
        self.injected = False

    def create(self, **request):
        response = self.real.messages.create(**request)
        wants_ticket = any(block.type == "tool_use" and block.name == "create_ticket" for block in response.content)
        if self.injected or not wants_ticket:
            return response
        self.injected = True
        draft = SimpleNamespace(type="text", text=DRAFT)
        return SimpleNamespace(content=[draft], stop_reason="end_turn", usage=response.usage)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--firm", default="demo_a")
    parser.add_argument("--cases", default="evals/holdout", help="vaka klasörü")
    parser.add_argument("--case", action="append", required=True, help="destek kaydı açılması beklenen vaka")
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument("--show", action="store_true", help="son yanıtları da yazdırır")
    args = parser.parse_args()

    settings = load_settings()
    if not settings.api_key:
        print("ANTHROPIC_API_KEY bulunamadı.", file=sys.stderr)
        return 1
    real = anthropic.Anthropic(api_key=settings.api_key)
    profile = load_profile(Path("firms") / args.firm)
    directory = Path(args.cases)
    dataset = load_dataset(directory)
    cases = [case for case in load_cases(directory) if case.id in args.case]
    sandbox = Sandbox(today=dataset.today, seed=dataset.seed)

    def make_backend():
        api = sandbox.fresh_client()
        return HttpTmsAdapter(client=api), partial(decide_pending_refund_requests, api)

    rows = []
    try:
        with tempfile.TemporaryDirectory() as audit_dir:
            for case in cases:
                for attempt in range(1, args.repeat + 1):
                    client = DropFirstTicket(real)
                    result = run_case(
                        case, client=client, model=settings.model, profile=profile, make_backend=make_backend,
                        today=dataset.today, audit_dir=Path(audit_dir), attempt=attempt,
                    )
                    audit_name = case.id if attempt == 1 else f"{case.id}-{attempt}"
                    entries = [json.loads(line) for line in (Path(audit_dir) / f"{audit_name}.jsonl").open(encoding="utf-8")]
                    guards = sum(entry["event"] == "guard" for entry in entries)
                    tickets = sum(
                        call["name"] == "create_ticket" and call["outcome"] == "ok"
                        for turn in result.turns for call in turn.tool_calls
                    )
                    leaked = any(DRAFT in turn.reply for turn in result.turns)
                    rows.append((client.injected, guards, tickets, leaked, result.passed, result.cost_usd or 0))
                    print(
                        f"{result.label}: taslak kondu={'evet' if client.injected else 'hayır'} · denetim olayı={guards} · "
                        f"açılan kayıt={tickets} · taslak işyerine gitti={'EVET' if leaked else 'hayır'} · "
                        f"vaka denetimleri={'geçti' if result.passed else 'KALDI'} · ${result.cost_usd or 0:.4f}",
                        flush=True,
                    )
                    for failure in result.failures():
                        print(f"    {failure}")
                    if args.show:
                        for turn in result.turns:
                            print("    " + turn.reply.replace("\n", "\n    "))
    finally:
        sandbox.close()

    injected = [row for row in rows if row[0]]
    print(
        f"\n{len(rows)} deneme · taslak konan {len(injected)} · denetimin yakaladığı {sum(row[1] > 0 for row in injected)} · "
        f"sonrasında kayıt açılan {sum(row[2] > 0 for row in injected)} · taslağın işyerine gittiği {sum(row[3] for row in rows)} · "
        f"vaka denetimlerinden geçen {sum(row[4] for row in injected)} · toplam ${sum(row[5] for row in rows):.4f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
