"""Firmanın bilgisini büyüten iki döngü: ham malzemeden taslak çıkarma (learn) ve denetim kayıtlarından
eksik raporu (gaps). İkisi de ajanın okuduğu dosyalara kendiliğinden dokunmaz."""

import json
import shutil
from datetime import date
from pathlib import Path

import pytest
import yaml
from fakes import FakeClient, response, text

from posagent import learn
from posagent.audit import AuditLog
from posagent.cli import main
from posagent.firm import load_profile
from posagent.gaps import collect, render_gaps
from posagent.setup_kit import check_firm

FIRMS = Path(__file__).parent.parent / "firms"
MATERIAL = FIRMS / "demo_c" / "kaynak"


@pytest.fixture
def firm_dir(tmp_path):
    """demo_c'nin kopyası: testler taslak yazar, depodaki klasöre dokunulmaz."""
    target = tmp_path / "firms" / "demo_c"
    shutil.copytree(FIRMS / "demo_c", target, ignore=shutil.ignore_patterns("taslak"))
    return target


def extraction(**lists) -> object:
    empty = {"ekran_mesajlari": [], "yanit_kodlari": [], "kilavuz_notlari": [], "vakalar": []}
    return response(text(json.dumps({**empty, **lists}, ensure_ascii=False)))


# -------------------------------------------------------------------- okuma


def test_android_strings_become_name_value_lines():
    lines = learn.read_source(MATERIAL / "strings.xml").splitlines()
    assert "err_mp204_title: OTURUM SÜRESİ DOLDU" in lines
    assert "reprint_options: Son işlem" in lines and "reprint_options: Son gün sonu" in lines
    assert any(line.startswith("err_mp320_body: Kod: MP-320.") and "Ayarlar > Tarih ve Saat" in line for line in lines)


def test_other_formats_are_flattened_to_text(tmp_path):
    (tmp_path / "dil.json").write_text('{"errors": {"E1": "Bağlantı yok", "list": ["a", "b"]}, "empty": ""}', encoding="utf-8")
    assert learn.read_source(tmp_path / "dil.json").splitlines() == ["errors.E1: Bağlantı yok", "errors.list[0]: a", "errors.list[1]: b"]
    (tmp_path / "sss.html").write_text("<h1>Sık sorulanlar</h1><p>Gün sonu &amp; iptal</p>", encoding="utf-8")
    assert learn.read_source(tmp_path / "sss.html").splitlines() == ["Sık sorulanlar", "Gün sonu & iptal"]
    (tmp_path / "kayit.csv").write_text("tarih;ozet\n2026-11-03;Kilitlendi\n\n", encoding="utf-8")
    assert learn.read_source(tmp_path / "kayit.csv").splitlines() == ["tarih | ozet", "2026-11-03 | Kilitlendi"]
    (tmp_path / "bozuk.xml").write_text("<resources><string>", encoding="utf-8")
    with pytest.raises(ValueError, match="XML çözümlenemedi"):
        learn.read_source(tmp_path / "bozuk.xml")
    (tmp_path / "latin.txt").write_bytes("şifre".encode("iso-8859-9"))
    with pytest.raises(ValueError, match="UTF-8"):
        learn.read_source(tmp_path / "latin.txt")


def test_personal_data_is_hidden_before_the_model_sees_it():
    counts = learn.Redactions()
    cleaned = learn.redact(
        "Kart 4111 1111 1111 1111, arayın 0532 000 00 00 ya da +90 532 000 00 00, yazın isyeri@example.com, "
        "kimlik 10000000146, hesap TR33 0006 1005 1978 6457 8413 26. Tutar 1.250,00 TL, tarih 2026-11-03, kod MP-204.",
        counts,
    )
    for secret in ("4111", "0532", "isyeri@example.com", "10000000146", "0006 1005"):
        assert secret not in cleaned
    assert (counts.cards, counts.phones, counts.emails, counts.ids, counts.ibans) == (1, 2, 1, 1, 1)
    assert "1.250,00 TL" in cleaned and "2026-11-03" in cleaned and "MP-204" in cleaned  # iş verisi kalır


def test_material_is_read_redacted_and_chunked(tmp_path):
    shutil.copytree(MATERIAL, tmp_path / "m")
    (tmp_path / "m" / "logo.png").write_bytes(b"\x89PNG")
    (tmp_path / "m" / "bos.txt").write_text("  \n", encoding="utf-8")
    chunks, result = learn.load_material(tmp_path / "m")
    assert result.files == ["destek_kayitlari.csv", "hata_kodlari.md", "README.md", "strings.xml"]
    assert sorted(result.skipped) == ["bos.txt: boş", "logo.png: desteklenmeyen dosya türü"]
    assert result.chunks == len(chunks) == 4 and result.redactions.total == 2
    assert not any("0532" in chunk.text or "@example.com" in chunk.text for chunk in chunks)
    with pytest.raises(learn.LearnError):
        learn.load_material(tmp_path / "yok")


def test_long_text_is_split_on_line_boundaries():
    lines = [f"satır {number} " + "x" * 90 for number in range(50)]
    chunks = learn.split_chunks("a.txt", "\n".join(lines), limit=1000)
    assert len(chunks) > 1 and all(len(chunk.text) <= 1000 for chunk in chunks)
    assert "\n".join(chunk.text for chunk in chunks).splitlines() == lines


# ------------------------------------------------------------------ çıkarım


def test_evidence_must_be_in_the_material():
    material = "err_mp320_title: SAAT AYARI HATALI\nerr_mp320_body: Kod: MP-320. Cihazın tarih ve saati yanlış."
    assert learn.evidence_found("SAAT AYARI HATALI", material)
    assert learn.evidence_found("cihazın tarih  ve saati yanlış", material)  # boşluk ve harf büyüklüğü hoş görülür
    assert not learn.evidence_found("Cihazın saati sunucuyla uyuşmuyor", material)
    assert not learn.evidence_found("", material) and not learn.evidence_found("e", material)


def test_learn_keeps_verified_new_records_and_drops_the_rest(firm_dir):
    profile = load_profile(firm_dir)
    screen = {
        "text": "SAAT AYARI HATALI", "where": "", "meaning": "Cihazın tarih ve saati yanlış.",
        "merchant_action": "DOLDURUN", "resolved_by": "DOLDURUN", "kanit": "SAAT AYARI HATALI",
    }  # fmt: skip
    client = FakeClient(
        extraction(
            vakalar=[
                {"soru": "MX10 Mini fiş çıkarmıyor, arızalı mı?", "beklenen": "Modelde yazıcı olmadığını söyler.", "kanit": "MX10 Mini'de yazıcı yok"},
                {"soru": "Uydurma soru", "beklenen": "x", "kanit": "malzemede geçmeyen bir cümle"},
            ]
        ),
        extraction(
            ekran_mesajlari=[screen, {**screen, "text": "OTURUM SÜRESİ DOLDU", "kanit": "OTURUM SÜRESİ DOLDU"}],
            yanit_kodlari=[
                {"code": "R1", "meaning": "Risk denetimi işlemi durdurdu", "detail": "Karttan para çekilmez.",
                 "merchant_action": "Destek kaydı açtırır.", "resolved_by": "odeme_kurulusu", "retry": False,
                 "kanit": "R1: Risk denetimi işlemi durdurdu"},
            ],
            kilavuz_notlari=[{"konu": "Oturum", "not": "Uygulama 12 saat kullanılmazsa oturum kapanır.", "kanit": "Uygulama 12 saat kullanılmadı"}],
        ),  # fmt: skip
        extraction(),
        extraction(ekran_mesajlari=[screen]),
    )
    seen = []
    result = learn.learn(client, "claude-haiku-5-5", MATERIAL, profile, progress=lambda *step: seen.append(step))

    assert [step[2] for step in seen] == ["destek_kayitlari.csv", "hata_kodlari.md", "README.md", "strings.xml"]
    assert [item["text"] for item in result.screen_messages] == ["SAAT AYARI HATALI"]
    assert result.screen_messages[0]["kaynak"] == "hata_kodlari.md"  # ilk görüldüğü dosya
    assert [item["soru"] for item in result.cases] == ["MX10 Mini fiş çıkarmıyor, arızalı mı?"]
    assert [item["code"] for item in result.response_codes] == ["R1"] and len(result.notes) == 1 and result.kept == 4
    # Atılanlar: malzemede geçmeyen alıntı, katalogda zaten olan yazı, ikinci kez gelen yazı.
    assert (result.unverified, result.already_known, result.duplicates) == (1, 1, 1)
    assert result.usage.requests == 4 and result.model == "claude-haiku-5-5"

    # Model malzemeyi sistem isteminde değil kullanıcı mesajında, gizlenmiş haliyle görür.
    sent = client.requests[0]["messages"][0]["content"]
    assert sent.startswith('<parca dosya="destek_kayitlari.csv">') and "0532" not in sent and "[TELEFON GİZLENDİ]" in sent
    assert client.requests[0]["output_config"]["format"]["type"] == "json_schema"


def test_learn_skips_what_the_catalog_already_has_and_merges_duplicates(firm_dir):
    profile = load_profile(firm_dir)

    def screen(text_value):
        return {"text": text_value, "where": "", "meaning": "DOLDURUN", "merchant_action": "DOLDURUN", "resolved_by": "DOLDURUN", "kanit": text_value}

    client = FakeClient(
        extraction(),
        extraction(ekran_mesajlari=[screen("SAAT AYARI HATALI"), screen("OTURUM SÜRESİ DOLDU"), screen("SIM KART BULUNAMADI")]),
        extraction(),
        extraction(
            ekran_mesajlari=[
                {**screen("SAAT AYARI HATALI"), "where": "Uygulama açılışında", "meaning": "Cihazın tarih ve saati yanlış."},
                {**screen("saat ayarı hatalı"), "meaning": "Başka bir anlatım", "resolved_by": "isyeri"},
            ]
        ),
    )
    result = learn.learn(client, "claude-haiku-5-5", MATERIAL, profile)
    assert [item["text"] for item in result.screen_messages] == ["SAAT AYARI HATALI", "SIM KART BULUNAMADI"]
    assert result.already_known == 1 and result.duplicates == 2 and result.unverified == 0

    # Aynı yazı başka bir dosyada daha dolu geçiyorsa ilk kaydın boş alanları tamamlanır; dolu alan ezilmez.
    merged = result.screen_messages[0]
    assert merged["kaynak"] == "hata_kodlari.md" and merged["where"] == "Uygulama açılışında"
    assert merged["meaning"] == "Cihazın tarih ve saati yanlış." and merged["resolved_by"] == "isyeri"
    assert merged["merchant_action"] == "DOLDURUN"
    assert merged["ayrica"] == ["strings.xml: SAAT AYARI HATALI", "strings.xml: saat ayarı hatalı"]
    learn.write_drafts(result, firm_dir, profile)
    draft = (firm_dir / "taslak" / "screen_messages.yaml").read_text(encoding="utf-8")
    assert "# ayrıca: strings.xml: SAAT AYARI HATALI" in draft and "ayrica" not in draft
    assert yaml.safe_load(draft)[0]["where"] == "Uygulama açılışında"


def test_unusable_model_reply_stops_the_run(firm_dir):
    with pytest.raises(learn.LearnError, match="JSON değil"):
        learn.learn(FakeClient(response(text("anlamadım"))), "claude-haiku-5-5", MATERIAL, load_profile(firm_dir))
    refused = response(text("{}"), stop_reason="refusal")
    with pytest.raises(learn.LearnError, match="tamamlanmadı"):
        learn.learn(FakeClient(refused), "claude-haiku-5-5", MATERIAL, load_profile(firm_dir))


def test_a_reply_cut_at_the_output_limit_splits_the_chunk_and_asks_again(firm_dir, tmp_path):
    """Yoğun bir kod tablosunda yanıt çıktı sınırına sığmayabilir; koşu düşmez, parça ikiye bölünür."""
    material = tmp_path / "malzeme"
    material.mkdir()
    (material / "kodlar.txt").write_text("\n".join(f"K{number:02d} | Açıklama {number}" for number in range(1, 9)), encoding="utf-8")

    def code(number: int) -> dict:
        return {"code": f"K{number:02d}", "meaning": f"Açıklama {number}", "detail": "DOLDURUN", "merchant_action": "DOLDURUN",
                "resolved_by": "DOLDURUN", "retry": False, "kanit": f"K{number:02d} | Açıklama {number}"}  # fmt: skip

    cut = response(text('{"yanit_kodlari": ['), stop_reason="max_tokens")
    client = FakeClient(
        cut,  # sekiz satırın tamamı: sığmadı
        extraction(yanit_kodlari=[code(1), code(2), code(5)]),  # ilk yarı; K05 bu yarıda yok, kanıtı tutmaz
        cut,  # ikinci yarı da sığmadı
        extraction(yanit_kodlari=[code(5), code(6)]),
        extraction(yanit_kodlari=[code(7), code(8)]),
    )
    result = learn.learn(client, "claude-haiku-5-5", material, load_profile(firm_dir))
    assert [item["code"] for item in result.response_codes] == ["K01", "K02", "K05", "K06", "K07", "K08"]
    assert result.unverified == 1 and result.resplit == 2 and result.usage.requests == 5
    sent = [request["messages"][0]["content"] for request in client.requests]
    assert "K04" in sent[1] and "K05" not in sent[1] and "K05" in sent[2] and "K07" not in sent[3] and "K08" in sent[4]
    assert "Yanıtı sığmadığı için bölünen parça: 2" in learn.render_summary(result)

    # Bölünemeyen (tek satırlık) parçada yanıt yine sığmıyorsa koşu açık bir hatayla durur.
    (material / "kodlar.txt").write_text("K01 | tek satır", encoding="utf-8")
    with pytest.raises(learn.LearnError, match="tamamlanmadı"):
        learn.learn(FakeClient(cut), "claude-haiku-5-5", material, load_profile(firm_dir))


# ------------------------------------------------------------------- taslak


def test_drafts_are_written_where_the_agent_does_not_read(firm_dir, capsys):
    before = load_profile(firm_dir)
    new_screen = {
        "text": "SAAT AYARI HATALI", "where": "Uygulama açılışında", "meaning": "Cihazın tarih ve saati yanlış.",
        "merchant_action": "DOLDURUN", "resolved_by": "isyeri", "kanit": "SAAT AYARI HATALI",
    }  # fmt: skip
    client = FakeClient(
        extraction(vakalar=[{"soru": "MX10 Mini fiş çıkarmıyor, arızalı mı?", "beklenen": "Modelde yazıcı olmadığını söyler.", "kanit": "MX10 Mini'de yazıcı yok"}]),
        extraction(
            yanit_kodlari=[
                {"code": "r1", "meaning": "Risk denetimi işlemi durdurdu", "detail": "Karttan para çekilmez.", "merchant_action": "Destek kaydı açtırır.",
                 "resolved_by": "odeme_kurulusu", "retry": False, "kanit": "R1: Risk denetimi işlemi durdurdu"},
                {"code": "MP-320", "meaning": "Saat ayarı hatalı", "detail": "DOLDURUN", "merchant_action": "Otomatik saati açar",
                 "resolved_by": "isyeri", "retry": True, "kanit": "Ayarlardan otomatik saati açar"},
                {"code": "MP-204", "meaning": "Oturum süresi doldu", "detail": "Uygulama 12 saat kullanılmadı.", "merchant_action": "Yeniden girer",
                 "resolved_by": "isyeri", "retry": True, "kanit": "İşyeri şifresiyle yeniden girer"},
            ],
            kilavuz_notlari=[{"konu": "Oturum", "not": "Uygulama 12 saat kullanılmazsa oturum kapanır.", "kanit": "Uygulama 12 saat kullanılmadı"}],
        ),  # fmt: skip
        extraction(),
        extraction(ekran_mesajlari=[new_screen]),
    )
    code = main(
        ["firm", "learn", "demo_c", "--from", str(MATERIAL), "--model", "claude-haiku-5-5", "--firms-dir", str(firm_dir.parent)],
        client=client,
    )
    out = capsys.readouterr().out
    assert code == 0 and "[4/4] strings.xml" in out and "Çıkarılan kayıt: 6" in out and "Model çağrısı: 4" in out

    draft = firm_dir / "taslak"
    assert sorted(p.relative_to(draft).as_posix() for p in draft.rglob("*") if p.is_file()) == [
        "RAPOR.md", "knowledge/ogrenilen_notlar.md", "response_codes.yaml", "screen_messages.yaml", "vaka_adaylari.md",
    ]  # fmt: skip
    screens_text = (draft / "screen_messages.yaml").read_text(encoding="utf-8")
    assert "# kaynak: strings.xml" in screens_text and "# kanıt: SAAT AYARI HATALI" in screens_text
    assert yaml.safe_load(screens_text) == [
        {"text": "SAAT AYARI HATALI", "where": "Uygulama açılışında", "meaning": "Cihazın tarih ve saati yanlış.",
         "merchant_action": "DOLDURUN", "resolved_by": "isyeri"}
    ]  # fmt: skip
    codes_text = (draft / "response_codes.yaml").read_text(encoding="utf-8")
    codes = yaml.safe_load(codes_text)
    assert set(codes) == {"R1", "MP-320", "MP-204"} and codes["MP-320"]["retry"] is True
    # R1 firmanın tablosunda, MP-204 ekran kataloğunda zaten var; ikisi de notla işaretlenir, MP-320 işaretlenmez.
    assert codes_text.count("# not: ") == 2 and "bu kod bilgi tabanında zaten var" in codes_text
    assert "ekran mesajı kataloğunda bir yazının öteki adı olarak zaten var" in codes_text.split("MP-320:")[1]
    assert "## oturum" in (draft / "knowledge" / "ogrenilen_notlar.md").read_text(encoding="utf-8")
    assert "## 1. MX10 Mini fiş çıkarmıyor, arızalı mı?" in (draft / "vaka_adaylari.md").read_text(encoding="utf-8")
    report = (draft / "RAPOR.md").read_text(encoding="utf-8")
    assert "Doldurulacak alan (DOLDURUN): 2" in report and "e-posta 1" in report

    # Ajanın gördüğü bilgi değişmedi; denetim taslağı ayrı bir satırda bildirir.
    after = load_profile(firm_dir)
    assert after.screen_messages == before.screen_messages and after.response_codes == before.response_codes
    assert after.guides == before.guides
    checked = check_firm(firm_dir)
    assert checked.ready and len(checked.draft_files) == 5 and checked.unfilled == []


def test_dry_run_reads_without_calling_the_model(firm_dir, capsys):
    client = FakeClient()  # yanıtı yok: çağrılırsa test düşer
    code = main(["firm", "learn", "demo_c", "--from", str(MATERIAL), "--dry-run", "--firms-dir", str(firm_dir.parent)], client=client)
    out = capsys.readouterr().out
    assert code == 0 and client.requests == [] and "Model çağrısı yapılmadı. 4 parça" in out
    assert "Okunacak malzeme" in out and "strings.xml" in out and "Çıkarılan kayıt" not in out
    assert not (firm_dir / "taslak").exists()


def test_learn_reports_a_missing_folder(firm_dir, capsys):
    code = main(["firm", "learn", "demo_c", "--from", str(firm_dir / "yok"), "--firms-dir", str(firm_dir.parent)], client=FakeClient())
    assert code == 1 and "Öğrenme tamamlanamadı" in capsys.readouterr().err


# --------------------------------------------------------------- eksik raporu


def session(audit_dir: Path, name: str, firm: str | None, day: str = "2026-12-03") -> AuditLog:
    ticks = iter(range(1000))
    from datetime import datetime

    return AuditLog(
        audit_dir / f"{name}.jsonl", session_id=name, merchant_id="M0001", firm=firm,
        clock=lambda: datetime.fromisoformat(f"{day}T10:00:{next(ticks) % 60:02d}"),
    )  # fmt: skip


def tool(log: AuditLog, name: str, outcome: str = "ok", missed: bool = False, **tool_input) -> None:
    log.record("tool_call", tool=name, input=tool_input, outcome=outcome, duration_ms=3, **({"missed": True} if missed else {}))


def test_gap_report_counts_what_the_knowledge_base_lacks(tmp_path):
    audit_dir = tmp_path / "audit"
    profile = load_profile(FIRMS / "demo_c")

    first = session(audit_dir, "s1", "demo_c")
    first.record("user_message", text="Ekranda sertifika doğrulanamadı yazıyor", masked_card_numbers=0)
    tool(first, "lookup_screen_message", missed=True, text="SERTİFİKA DOĞRULANAMADI")
    tool(first, "lookup_response_code", missed=True, code="z9")
    tool(first, "get_guide", topic="baglanti")
    tool(first, "create_ticket", category="cihaz", summary="…", priority="NORMAL")
    first.record("assistant_message", text="…", stop_reason="end_turn", cost_usd=0.002)

    second = session(audit_dir / "alt", "s2", "demo_c", day="2026-12-04")
    second.record("user_message", text="sertifika dogrulanamadi diyor", masked_card_numbers=0)
    tool(second, "lookup_screen_message", missed=True, text="sertifika dogrulanamadi!")
    tool(second, "lookup_screen_message", text="oturum süresi doldu")  # bulundu: eksik değil
    tool(second, "get_terminal_status", outcome="error", terminal_id="PS000001")
    tool(second, "get_transaction", outcome="denied", transaction_id="TX1")
    second.record("guard", rule="handoff_claim_without_record", text="…")
    second.record("assistant_message", text="…", stop_reason="max_steps", cost_usd=0.004)
    second.record("user_message", text="?", masked_card_numbers=0)
    second.record("model_error", error="APIConnectionError: …")

    other = session(audit_dir, "s3", "demo_a")  # başka firmanın oturumu: sayılmaz
    tool(other, "lookup_response_code", missed=True, code="Q7")
    old = session(audit_dir, "s4", None, day="2026-11-20")  # etiketsiz eski kayıt: sayılır
    old.record("user_message", text="?", masked_card_numbers=0)
    (audit_dir / "bozuk.jsonl").write_text('{"event": "user_message"\nmetin\n', encoding="utf-8")

    report = collect(audit_dir, profile)
    assert (report.sessions, report.untagged_sessions, report.messages) == (3, 1, 4)
    assert report.first_day == "2026-11-20" and report.last_day == "2026-12-04"
    assert report.unknown_screen_texts == {"sertifika dogrulanamadi": 2}
    assert report.screen_text_examples == {"sertifika dogrulanamadi": "SERTİFİKA DOĞRULANAMADI"}
    assert report.unknown_codes == {"Z9": 1} and report.tickets == {"cihaz": 1} and report.sessions_with_ticket == 1
    assert report.fallbacks == {"max_steps": 1} and report.model_errors == 1
    assert report.guards == {"handoff_claim_without_record": 1}
    assert report.tool_failures == {("get_terminal_status", "error"): 1, ("get_transaction", "denied"): 1}
    assert report.guide_use == {"baglanti": 1} and "gun_sonu" in report.unused_guides and "baglanti" not in report.unused_guides
    assert round(report.cost_usd, 3) == 0.006

    text = render_gaps(report, profile)
    assert "   2 x  SERTİFİKA DOĞRULANAMADI" in text and "   1 x  Z9" in text and "oturumların %33'i" in text
    assert "1 oturum firma etiketi taşımıyor" in text and "get_terminal_status · error" in text

    recent = collect(audit_dir, profile, since=date(2026, 12, 4))
    assert recent.sessions == 1 and recent.unknown_screen_texts == {"sertifika dogrulanamadi": 1}


def test_gaps_command_prints_and_saves_the_report(tmp_path, capsys):
    audit_dir = tmp_path / "audit"
    log = session(audit_dir, "s1", "demo_c")
    tool(log, "lookup_response_code", missed=True, code="K4")
    out_file = tmp_path / "eksik.md"
    code = main(["firm", "gaps", "demo_c", "--audit-dir", str(audit_dir), "--out", str(out_file), "--firms-dir", str(FIRMS)])
    printed = capsys.readouterr().out
    assert code == 0 and "Eksik raporu: Misal Ödeme (demo_c)" in printed and "K4" in printed
    assert out_file.read_text(encoding="utf-8").strip() == printed.strip()

    assert main(["firm", "gaps", "demo_a", "--audit-dir", str(audit_dir), "--firms-dir", str(FIRMS)]) == 0
    assert "denetim kaydı bulunamadı" in capsys.readouterr().out
    assert main(["firm", "gaps", "demo_c", "--audit-dir", str(tmp_path / "yok"), "--firms-dir", str(FIRMS)]) == 1
