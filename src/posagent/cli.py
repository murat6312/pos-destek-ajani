"""Komut satırı: sohbet, ölçüm ve firma kurulumu.

    uv run posagent chat --firm demo_a --merchant M0001
    uv run posagent chat --firm demo_a --merchant M0001 -m "POS'um işlem almıyor."
    uv run posagent eval --firm demo_a
    uv run posagent eval --firm demo_b --firm-cases --repeat 3
    uv run posagent compare data/evals/<eski> data/evals/<yeni>
    uv run posagent serve --firm demo_a
    uv run posagent firm init yeni_firma --name "Yeni Firma"
    uv run posagent firm check yeni_firma
    uv run posagent firm check yeni_firma --live --merchant <işyeri no>
    uv run posagent firm learn yeni_firma --from <ham malzeme klasörü>
    uv run posagent firm gaps yeni_firma

Sohbetten önce sahte API çalışıyor olmalı: `uv run mock-tms seed` ve `uv run mock-tms serve`.
Ölçüm kendi veri kopyasını üretir; sunucu gerekmez.
"""

import argparse
import json
import sys
from datetime import date, datetime
from functools import partial
from pathlib import Path

from .adapters.base import TmsError
from .adapters.contract import check_adapter, render_contract_report
from .adapters.loader import build_adapter
from .adapters.tms_http import HttpTmsAdapter
from .agent import Agent, Reply
from .audit import AuditLog
from .config import Settings, load_settings
from .evals.cases import CATEGORIES, load_cases, load_dataset
from .evals.compare import load_run, render_comparison
from .evals.runner import render_report, render_review, run_case
from .firm import load_profile
from .gaps import collect as collect_gaps, render_gaps
from .setup_kit import check_firm, init_firm, render_report as render_firm_report
from .tools import TOOL_NAMES, ToolBox

EXIT_WORDS = {"", "çıkış", "cikis", "exit", "quit", "q"}


def _usd(cost: float | None) -> str:
    return "fiyatı bilinmiyor" if cost is None else f"${cost:.5f}"


def _turn_summary(reply: Reply, model: str) -> str:
    usage = reply.usage
    tools = ", ".join(call.name for call in reply.tool_calls) or "araç yok"
    return (
        f"  [{usage.requests} model çağrısı · {tools} · "
        f"girdi {usage.input_tokens + usage.cache_write_tokens + usage.cache_read_tokens} "
        f"(önbellekten {usage.cache_read_tokens}) / çıktı {usage.output_tokens} token · "
        f"{_usd(usage.cost_usd(model))} · {reply.duration_ms / 1000:.1f} sn]"
    )


def _model_client(settings: Settings):
    if not settings.api_key:
        print(
            "ANTHROPIC_API_KEY bulunamadı. .env.example dosyasını .env adıyla kopyalayıp anahtarınızı yazın.",
            file=sys.stderr,
        )
        return None
    import anthropic

    return anthropic.Anthropic(api_key=settings.api_key)


def chat(args, *, client=None, adapter=None) -> int:
    settings = load_settings()
    try:
        profile = load_profile(Path(args.firms_dir) / args.firm)
    except ValueError as exc:
        print(f"Firma profili okunamadı: {exc}", file=sys.stderr)
        return 1

    try:
        adapter = adapter or build_adapter(profile, base_url=settings.tms_base_url)
    except ValueError as exc:
        print(f"Firma adaptörü kurulamadı: {exc}", file=sys.stderr)
        return 1
    try:
        merchant = adapter.get_merchant(args.merchant)
    except TmsError as exc:
        if exc.status == 404:
            print(f"{args.merchant} numaralı işyeri bulunamadı.", file=sys.stderr)
        else:
            print(
                f"Terminal yönetim sistemine ulaşılamadı ({exc}).\n"
                "Sahte API'yi başka bir pencerede çalıştırın: uv run mock-tms seed  ve  uv run mock-tms serve",
                file=sys.stderr,
            )
        return 1

    client = client or _model_client(settings)
    if client is None:
        return 1

    session_id = f"{datetime.now():%Y%m%d-%H%M%S}-{args.merchant}"
    audit_path = Path(args.audit_dir) / f"{session_id}.jsonl"
    audit = AuditLog(audit_path, session_id=session_id, merchant_id=args.merchant, firm=profile.key)
    toolbox = ToolBox(adapter, profile, args.merchant, audit)
    agent = Agent(client, settings.model, toolbox, merchant_name=merchant["name"], today=args.today or date.today())

    print(f"{profile.name} destek asistanı · {merchant['name']} ({args.merchant}) · model {settings.model}")
    interactive = not args.message
    if interactive:
        print('Çıkmak için boş satır bırakın ya da "çıkış" yazın.')
    scripted = iter(args.message or [])
    failed = False

    while True:
        if interactive:
            try:
                user_text = input("\nSiz: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if user_text.lower() in EXIT_WORDS:
                break
        else:
            user_text = next(scripted, None)
            if user_text is None:
                break
            print(f"\nSiz: {user_text}")

        try:
            reply = agent.reply(user_text)
        except Exception as exc:  # ağ ya da API hatası: oturum sürer, mesaj yeniden gönderilebilir
            print(f"\nModel çağrısı başarısız oldu: {type(exc).__name__}: {exc}", file=sys.stderr)
            if not interactive:
                failed = True
                break
            continue
        print(f"\nAsistan: {reply.text}")
        print(_turn_summary(reply, settings.model))

    total = agent.usage
    print(
        f"\nOturum toplamı: {total.requests} model çağrısı, {_usd(total.cost_usd(settings.model))}. "
        f"Denetim kaydı: {audit_path}"
    )
    return 1 if failed else 0


def evaluate(args, *, client=None) -> int:
    settings = load_settings()
    firm_dir = Path(args.firms_dir) / args.firm
    # Firmanın kendi vakaları firma klasöründe durur; çekirdek set her firmada çalıştırılabilir.
    cases_dir = firm_dir / "evals" if args.firm_cases else Path(args.cases)
    try:
        profile = load_profile(firm_dir)
        dataset = load_dataset(cases_dir)
        cases = load_cases(cases_dir, set(TOOL_NAMES))
    except ValueError as exc:
        print(f"Ölçüm başlatılamadı: {exc}", file=sys.stderr)
        return 1
    if args.category:
        cases = [case for case in cases if case.category == args.category]
    if args.case:
        cases = [case for case in cases if case.id in args.case]
    cases = cases[: args.limit] if args.limit else cases
    if not cases:
        print("Seçime uyan vaka yok.", file=sys.stderr)
        return 1

    if args.check:
        print(f"{len(cases)} vaka geçerli (veri günü {dataset.today.isoformat()}, tohum {dataset.seed}).")
        for category in CATEGORIES:
            group = [case for case in cases if case.category == category]
            if group:
                print(f"  {category}: {len(group)} (zor: {sum(case.hard for case in group)})")
        return 0

    grader_model = None
    if args.rubric:
        grader_model = args.grader_model or settings.grader_model
        if not grader_model:
            print(
                "Puanlayıcı model seçilmedi: --grader-model verin ya da .env içinde POSAGENT_GRADER_MODEL tanımlayın.",
                file=sys.stderr,
            )
            return 1
        if grader_model == settings.model:
            print(
                "Uyarı: puanlayıcı ile ölçülen model aynı; bir modelin kendi yanıtını puanlaması yanlı olabilir.",
                file=sys.stderr,
            )

    client = client or _model_client(settings)
    if client is None:
        return 1

    # Sahte API süreç içinde çalışır; yalnızca ölçümde gerektiği için burada içe aktarılır.
    from mock_tms import scenarios as firm_scenarios
    from mock_tms.sandbox import Sandbox, decide_pending_refund_requests

    def make_backend():
        api = sandbox.fresh_client()
        return HttpTmsAdapter(client=api), partial(decide_pending_refund_requests, api)

    out_dir = Path(args.out) / f"{datetime.now():%Y%m%d-%H%M%S}"
    scenarios_path = firm_dir / firm_scenarios.SCENARIOS_FILE
    try:
        # Firmaya özel veri kalıpları varsa temel verinin üzerine uygulanır.
        scenarios = firm_scenarios.load_scenarios(scenarios_path) if scenarios_path.exists() else None
        sandbox = Sandbox(today=dataset.today, seed=dataset.seed, scenarios=scenarios)
    except firm_scenarios.ScenarioError as exc:
        print(f"Veri kalıpları uygulanamadı ({scenarios_path}): {exc}", file=sys.stderr)
        return 1
    results = []
    runs = [(case, attempt) for case in cases for attempt in range(1, args.repeat + 1)]
    grader_note = f" · puanlayıcı {grader_model}" if grader_model else ""
    repeat_note = f" · vaka başına {args.repeat} deneme" if args.repeat > 1 else ""
    print(f"{len(cases)} vaka · firma {profile.key} · model {settings.model}{grader_note}{repeat_note}")
    try:
        for number, (case, attempt) in enumerate(runs, 1):
            result = run_case(
                case,
                client=client,
                model=settings.model,
                profile=profile,
                make_backend=make_backend,
                today=dataset.today,
                audit_dir=out_dir / "audit",
                grader_model=grader_model,
                attempt=attempt,
            )
            results.append(result)
            verdict = "geçti" if result.passed else "KALDI"
            if result.rubric:
                verdict += f" · rubrik {sum(grade.met for grade in result.rubric)}/{len(result.rubric)}"
            print(f"[{number}/{len(runs)}] {result.label}: {verdict} · {_usd(result.cost_usd)} · {result.duration_ms / 1000:.1f} sn")
            for failure in [*result.failures(), *result.rubric_failures()]:
                print(f"    {failure}")
            for turn_number, turn in enumerate(result.turns, 1):
                if turn.ungrounded:
                    print(f"    tur {turn_number} kaynağı bulunamayan değer: {'; '.join(turn.ungrounded)}")
    except KeyboardInterrupt:
        print("\nYarıda kesildi; o ana kadarki sonuçlar yazılıyor.", file=sys.stderr)
    finally:
        sandbox.close()

    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "firm": profile.key,
        "model": settings.model,
        "grader_model": grader_model,
        "today": dataset.today.isoformat(),
        "seed": dataset.seed,
        "cases_dir": cases_dir.as_posix(),
        "repeat": args.repeat,
        "results": [result.to_dict() for result in results],
    }
    (out_dir / "results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    report = render_report(
        results, model=settings.model, firm=profile.key, today=dataset.today, grader_model=grader_model
    )
    (out_dir / "report.md").write_text(report, encoding="utf-8")
    (out_dir / "review.md").write_text(render_review(results), encoding="utf-8")
    passed = sum(result.passed for result in results)
    unit = "deneme" if args.repeat > 1 else "vaka"
    print(f"\n{passed}/{len(results)} {unit} otomatik denetimlerden geçti. Rapor: {out_dir / 'report.md'}")
    if grader_model:
        print(f"Rubrik kararlarını elle denetlemek için: {out_dir / 'review.md'}")
    return 0


def compare(args) -> int:
    try:
        print(render_comparison(load_run(Path(args.old)), load_run(Path(args.new))))
    except ValueError as exc:
        print(f"Karşılaştırılamadı: {exc}", file=sys.stderr)
        return 1
    return 0


def serve(args, *, client=None, adapter=None) -> int:
    """Ajanı HTTP servisi olarak çalıştırır (mobil istemci için)."""
    settings = load_settings()
    try:
        profile = load_profile(Path(args.firms_dir) / args.firm)
    except ValueError as exc:
        print(f"Firma profili okunamadı: {exc}", file=sys.stderr)
        return 1
    client = client or _model_client(settings)
    if client is None:
        return 1
    if args.host not in ("127.0.0.1", "localhost") and not settings.api_token:
        print(
            "Uyarı: servis ağa açılıyor ama POSAGENT_API_TOKEN tanımlı değil; adresi bilen herkes mesaj "
            "gönderip model anahtarınızı harcayabilir.",
            file=sys.stderr,
        )
    try:
        adapter = adapter or build_adapter(profile, base_url=settings.tms_base_url)
    except ValueError as exc:
        print(f"Firma adaptörü kurulamadı: {exc}", file=sys.stderr)
        return 1
    import uvicorn

    from .server import create_app

    app = create_app(
        client=client,
        model=settings.model,
        profile=profile,
        adapter=adapter,
        audit_dir=Path(args.audit_dir),
        today=args.today,
        api_token=settings.api_token,
    )
    print(f"{profile.name} destek asistanı servisi · model {settings.model} · http://{args.host}:{args.port}")
    uvicorn.run(app, host=args.host, port=args.port)
    return 0


def _firm_live_check(args, profile, adapter) -> int:
    """Adaptörü firmanın (test) sistemine karşı dener: ajanın beklediği alanlar gerçekten dönüyor mu."""
    if not args.merchant:
        print("--live için --merchant ile sistemde var olan bir işyeri numarası verin.", file=sys.stderr)
        return 1
    try:
        adapter = adapter or build_adapter(profile, base_url=load_settings().tms_base_url)
    except ValueError as exc:
        print(f"Firma adaptörü kurulamadı: {exc}", file=sys.stderr)
        return 1
    contract = check_adapter(
        adapter,
        args.merchant,
        args.date or date.today(),
        skip_tools=profile.disabled_tools,
        commercial_terms=profile.commercial_terms,
        write_ticket=args.write_ticket,
    )
    print()
    print(render_contract_report(contract))
    return 0 if contract.ok else 1


def _firm_learn(args, client) -> int:
    from . import learn

    firm_dir = Path(args.firms_dir) / args.key
    settings = load_settings()
    try:
        profile = load_profile(firm_dir)
        if args.dry_run:
            chunks, result = learn.load_material(Path(args.source))
            print(learn.render_summary(result, material_only=True))
            characters = sum(len(chunk.text) for chunk in chunks)
            print(f"Model çağrısı yapılmadı. {len(chunks)} parça, yaklaşık {characters // 3:,} token girdi gönderilecek.")
            return 0
        client = client or _model_client(settings)
        if client is None:
            return 1
        model = args.model or settings.grader_model or settings.model
        result = learn.learn(
            client, model, Path(args.source), profile,
            progress=lambda number, total, source: print(f"[{number}/{total}] {source}"),
        )  # fmt: skip
    except (ValueError, learn.LearnError) as exc:
        print(f"Öğrenme tamamlanamadı: {exc}", file=sys.stderr)
        return 1
    draft = learn.write_drafts(result, firm_dir, profile)
    print()
    print(learn.render_summary(result))
    print(f"Taslak: {draft}")
    return 0


def _firm_gaps(args) -> int:
    try:
        profile = load_profile(Path(args.firms_dir) / args.key)
    except ValueError as exc:
        print(f"Firma profili okunamadı: {exc}", file=sys.stderr)
        return 1
    audit_dir = Path(args.audit_dir)
    if not audit_dir.is_dir():
        print(f"{audit_dir} bulunamadı. Denetim kayıtlarının klasörünü --audit-dir ile verin.", file=sys.stderr)
        return 1
    text = render_gaps(collect_gaps(audit_dir, profile, since=args.since), profile)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    return 0


def firm(args, *, client=None, adapter=None) -> int:
    firms_dir = Path(args.firms_dir)
    if args.firm_command == "learn":
        return _firm_learn(args, client)
    if args.firm_command == "gaps":
        return _firm_gaps(args)
    if args.firm_command == "init":
        try:
            target = init_firm(firms_dir, args.key, args.name)
        except ValueError as exc:
            print(f"Firma klasörü oluşturulamadı: {exc}", file=sys.stderr)
            return 1
        print(f"{target} oluşturuldu. Sıradaki adımlar: {target / 'KURULUM.md'}")
        return 0
    report = check_firm(firms_dir / args.key)
    print(render_firm_report(report, args.key), file=sys.stderr if report.error else sys.stdout)
    if report.error is None and args.live:
        return max(_firm_live_check(args, report.profile, adapter), 0 if report.ready else 1)
    return 0 if report.ready else 1


def main(argv: list[str] | None = None, *, client=None, adapter=None) -> int:
    """`client` ve `adapter` testlerin sahte nesne verebilmesi içindir."""
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="posagent", description="Üye işyeri destek ajanı")
    commands = parser.add_subparsers(dest="command", required=True)

    chat_parser = commands.add_parser("chat", help="Bir işyeri adına ajanla sohbet eder")
    chat_parser.add_argument("--firm", required=True, help="Firma klasörünün adı (örn. demo_a)")
    chat_parser.add_argument("--merchant", required=True, help="Oturumdaki işyeri numarası (örn. M0001)")
    chat_parser.add_argument("-m", "--message", action="append", help="Etkileşimsiz kullanım; birden çok kez verilebilir")
    chat_parser.add_argument(
        "--today", type=date.fromisoformat, default=None,
        help="Ajanın 'bugünü' (YYYY-AA-GG). Veri başka bir günle üretildiyse aynı değeri verin.",
    )
    chat_parser.add_argument("--firms-dir", default="firms")
    chat_parser.add_argument("--audit-dir", default="data/audit")

    serve_parser = commands.add_parser("serve", help="Ajanı HTTP servisi olarak çalıştırır (mobil istemci için)")
    serve_parser.add_argument("--firm", required=True, help="Firma klasörünün adı (örn. demo_a)")
    serve_parser.add_argument("--host", default="127.0.0.1", help="Ağdaki başka cihazlar için 0.0.0.0")
    serve_parser.add_argument("--port", type=int, default=8200)
    serve_parser.add_argument(
        "--today", type=date.fromisoformat, default=None,
        help="Ajanın 'bugünü' (YYYY-AA-GG). Veri başka bir günle üretildiyse aynı değeri verin.",
    )
    serve_parser.add_argument("--firms-dir", default="firms")
    serve_parser.add_argument("--audit-dir", default="data/audit")

    eval_parser = commands.add_parser("eval", help="Ölçüm vakalarını çalıştırır ve rapor yazar")
    eval_parser.add_argument("--firm", required=True, help="Firma klasörünün adı (örn. demo_a)")
    eval_parser.add_argument("--cases", default="evals/cases", help="Vaka klasörü")
    eval_parser.add_argument(
        "--firm-cases", action="store_true", help="Çekirdek set yerine firmanın kendi vakaları (firms/<firma>/evals)"
    )
    eval_parser.add_argument(
        "--repeat", type=int, default=1, choices=range(1, 11), metavar="N",
        help="Her vakayı N kez çalıştırır (1-10); arada bir kalan vakaları gösterir",
    )
    eval_parser.add_argument("--case", action="append", help="Yalnızca bu vaka; birden çok kez verilebilir")
    eval_parser.add_argument("--category", choices=CATEGORIES, help="Yalnızca bu kategori")
    eval_parser.add_argument("--limit", type=int, help="En fazla bu kadar vaka")
    eval_parser.add_argument("--check", action="store_true", help="Vaka dosyalarını denetler; model çağrısı yapmaz")
    eval_parser.add_argument(
        "--rubric", action="store_true", help="Rubrik maddelerini puanlayıcı modelle değerlendirir (ek maliyet)"
    )
    eval_parser.add_argument("--grader-model", help="Puanlayıcı model; verilmezse POSAGENT_GRADER_MODEL")
    eval_parser.add_argument("--firms-dir", default="firms")
    eval_parser.add_argument("--out", default="data/evals", help="Sonuçların yazılacağı klasör")

    compare_parser = commands.add_parser("compare", help="İki ölçüm koşusunu karşılaştırır")
    compare_parser.add_argument("old", help="Eski koşunun klasörü ya da results.json dosyası")
    compare_parser.add_argument("new", help="Yeni koşunun klasörü ya da results.json dosyası")

    firm_parser = commands.add_parser("firm", help="Firma klasörü üretir ya da denetler")
    firm_commands = firm_parser.add_subparsers(dest="firm_command", required=True)
    init_parser = firm_commands.add_parser("init", help="Şablondan yeni bir firma klasörü üretir")
    init_parser.add_argument("key", help="Klasör adı (örn. yeni_firma)")
    init_parser.add_argument("--name", required=True, help="Firmanın işyerlerine görünen adı")
    check_parser = firm_commands.add_parser("check", help="Firma klasörünü denetler ve özetler")
    check_parser.add_argument("key", help="Klasör adı (örn. demo_a)")
    check_parser.add_argument(
        "--live", action="store_true",
        help="Adaptörü firmanın (test) sistemine karşı dener: ajanın beklediği alanlar dönüyor mu",
    )  # fmt: skip
    check_parser.add_argument("--merchant", help="--live için: sistemde var olan bir işyeri numarası")
    check_parser.add_argument(
        "--date", type=date.fromisoformat, default=None, help="--live için: işlem olan bir gün (YYYY-AA-GG); verilmezse bugün"
    )
    check_parser.add_argument(
        "--write-ticket", action="store_true", help="--live için: bir deneme destek kaydı da açar (yalnızca test ortamında)"
    )
    learn_parser = firm_commands.add_parser("learn", help="Firmanın ham malzemesinden bilgi taslağı çıkarır (model çağrısı yapar)")
    learn_parser.add_argument("key", help="Klasör adı (örn. demo_c)")
    learn_parser.add_argument(
        "--from", dest="source", required=True,
        help="Ham malzeme klasörü: ekran metinleri, kod tabloları, destek kayıtları, kılavuzlar",
    )  # fmt: skip
    learn_parser.add_argument("--model", help="Çıkarımı yapan model; verilmezse POSAGENT_GRADER_MODEL, o da yoksa ajanın modeli")
    learn_parser.add_argument("--dry-run", action="store_true", help="Dosyaları okur ve parça sayısını gösterir; model çağrısı yapmaz")
    gaps_parser = firm_commands.add_parser("gaps", help="Denetim kayıtlarından bilgi tabanındaki eksikleri raporlar")
    gaps_parser.add_argument("key", help="Klasör adı (örn. demo_a)")
    gaps_parser.add_argument("--audit-dir", default="data/audit", help="Denetim kayıtlarının klasörü (alt klasörler de okunur)")
    gaps_parser.add_argument("--since", type=date.fromisoformat, default=None, help="Yalnızca bu günden sonraki oturumlar (YYYY-AA-GG)")
    gaps_parser.add_argument("--out", help="Raporu bu dosyaya da yazar")
    for sub_parser in (init_parser, check_parser, learn_parser, gaps_parser):
        sub_parser.add_argument("--firms-dir", default="firms")

    args = parser.parse_args(argv)
    if args.command == "eval":
        return evaluate(args, client=client)
    if args.command == "firm":
        return firm(args, client=client, adapter=adapter)
    if args.command == "compare":
        return compare(args)
    if args.command == "serve":
        return serve(args, client=client, adapter=adapter)
    return chat(args, client=client, adapter=adapter)
