"""Komut satırı: sentetik veriyi üretir ve sahte API'yi çalıştırır.

    uv run mock-tms seed
    uv run mock-tms seed --scenarios firms/demo_b/scenarios.yaml
    uv run mock-tms serve
    uv run mock-tms serve --shape legacy --port 8101
"""

import argparse
import sys
from datetime import date
from pathlib import Path

from . import scenarios
from .db import connect
from .seed import generate

DEFAULT_DB = "data/tms.db"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="mock-tms", description="Sahte Terminal Yönetim API'si")
    commands = parser.add_subparsers(dest="command", required=True)

    seed = commands.add_parser("seed", help="Sentetik veritabanını baştan üretir")
    seed.add_argument("--db", default=DEFAULT_DB)
    seed.add_argument("--seed", type=int, default=42)
    seed.add_argument(
        "--today", type=date.fromisoformat, default=None,
        help="Verinin 'bugünü' (YYYY-AA-GG). Verilmezse gerçek bugün kullanılır.",
    )

    seed.add_argument("--scenarios", help="Firmaya özel veri kalıpları dosyası (firms/<firma>/scenarios.yaml)")

    serve = commands.add_parser("serve", help="API'yi çalıştırır")
    serve.add_argument("--db", default=DEFAULT_DB)
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8100)
    serve.add_argument(
        "--shape", choices=("reference", "legacy"), default="reference",
        help="legacy: aynı veriyi farklı biçimli bir API olarak sunar (bkz. legacy.py, firms/demo_c)",
    )  # fmt: skip

    args = parser.parse_args()
    db_path = Path(args.db)

    if args.command == "seed":
        db_path.parent.mkdir(parents=True, exist_ok=True)
        db_path.unlink(missing_ok=True)  # veri sentetik; her seferinde baştan üretilir
        conn = connect(db_path)
        today = args.today or date.today()
        summary = generate(conn, today=today, seed=args.seed)
        try:
            if args.scenarios:
                firm = scenarios.load_scenarios(Path(args.scenarios))
                scenarios.apply(conn, firm, today=today)
                summary["scenarios"] = scenarios.count(firm)
        except (OSError, scenarios.ScenarioError) as exc:
            conn.close()
            db_path.unlink(missing_ok=True)
            parser.error(f"Veri kalıpları uygulanamadı: {exc}")
        conn.close()
        print(f"{db_path} üretildi (bugün={today}, tohum={args.seed}): {summary}")
        return

    if not db_path.exists():
        parser.error(f"{db_path} bulunamadı. Önce 'mock-tms seed' çalıştırın.")
    import uvicorn

    from .app import create_app
    from .legacy import create_legacy_app

    app = create_legacy_app(db_path) if args.shape == "legacy" else create_app(db_path)
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
