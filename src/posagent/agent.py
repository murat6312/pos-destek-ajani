"""Ajan döngüsü.

Bir kullanıcı mesajı için: metni kart numarası süzgecinden geçir, modeli çağır,
model araç isterse çalıştırıp sonucu geri ver, model yanıt yazana kadar sürdür.

Döngü hazır bir çatı yerine elle yazıldı: her adımı denetim kaydına yazmak, adım
sayısını sınırlamak ve maliyeti ölçmek için adımların açıkta olması gerekiyor.

`reply(..., on_event=...)` verilirse model akışla çağrılır ve döngü ilerledikçe olay
bildirir (bkz. `Agent.reply`). Olaylar ekran içindir; dönen `Reply` iki kullanımda
da aynıdır.
"""

import json
import re
import time
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date

from .pricing import Usage
from .prompts import build_system
from .safety import mask_card_numbers
from .screen import find_screen_messages, similar_screen_messages
from .tools import ToolBox

CARD_WARNING = (
    "Güvenliğiniz için mesajınızdaki kart numarası gizlendi. Lütfen kart numarasını hiçbir "
    "kanalda paylaşmayın; bir işlemi bulmak için saat, tutar ve kartın son 4 hanesi yeterlidir."
)
FALLBACK = (
    "Talebinizi şu anda tamamlayamadım. Lütfen biraz sonra yeniden deneyin ya da "
    "{support_phone} numarasından destek ekibimize ulaşın ({support_hours})."
)

# Mesajlaşma ekranı Markdown işlemez. Sistem istemi kalın yazıyı yasaklar ama model ara sıra yine
# kullanır (ölçümde 48 vakanın 2'si); işyerinin gördüğü metinde yıldız kalmaması burada sağlanır.
_BOLD = re.compile(r"\*\*(?!\s)([^*\n]+?)(?<!\s)\*\*")

# Model arada bir destek kaydı açmadan "talebinizi ilettim" yazdı (kayıtlı 3.284 turun 1'inde); işyeri
# olmayan bir kaydın dönüşünü bekler. Birinci tekil/çoğul geçmiş zamanlı bu fiiller yalnızca kayıt açılan
# turlarda geçiyor; "açıldı", "oluşturuldu" gibi edilgenler eski bir talebi anlatırken de geçtiği için aranmaz.
_HANDOFF_CLAIM = re.compile(r"\b(?:ilett|açt|oluşturd)(?:[iıu]m|[iıu]k)\b")
_RECORD_TOOLS = ("create_ticket", "create_refund_request")
_HANDOFF_NOTE = """\
# Denetim notu

Bu mesaja yazdığın yanıt taslağı işyerine gönderilmedi: taslakta talebi ilettiğini ya da kayıt \
açtığını söylüyordun, ama bu oturumda create_ticket ya da create_refund_request başarıyla \
çağrılmadı. İşyeri olmayan bir kaydın dönüşünü beklememeli. Yanıtını baştan yaz: devretmen gereken \
bir talep varsa önce kaydı aç ve numarasını ver; kayıt gerekmiyorsa iletme ya da kayıt açma \
cümlesini çıkar. Bu nottan işyerine söz etme.
"""

# Model arada bir Türkçe bir sözcüğün ortasına başka alfabeden harf karıştırdı ("bulдум"; kayıtlı 3.203
# yanıtın 4'ünde). İşyeri bozuk yazı görmemeli.
_SCRIPT_NOTE = """\
# Denetim notu

Bu mesaja yazdığın yanıt taslağı işyerine gönderilmedi: taslakta Latin alfabesinde olmayan harfler \
vardı ({found}). Yanıtını yalnızca Türkçe harflerle baştan yaz; içeriğini değiştirme. Bu nottan \
işyerine söz etme.
"""

# Model arada bir kayıt numarasını kısaltarak yazdı ("TX00010258" yerine "TX10258"; 3.203 yanıtın 2'sinde)
# ya da örnek olsun diye numara uydurdu. İşyeri var olmayan bir numarayla işlem aramamalı. Numara: büyük
# harflerle başlayan, en az dört rakamlı belirteç (TX00010258, PS000009, TK000001, E-1024).
_RECORD_ID = re.compile(r"(?<![\w-])[A-Z]{1,5}[-_]?\d{4,}(?![\w-])")
_RECORD_NOTE = """\
# Denetim notu

Bu mesaja yazdığın yanıt taslağı işyerine gönderilmedi: taslakta bu oturumun kayıtlarında geçmeyen \
bir numara vardı ({found}). İşlem, cihaz, talep ve kayıt numaralarını araç sonuçlarında yazdığı gibi, \
kısaltmadan ve değiştirmeden yaz; örnek olsun diye numara uydurma, emin olmadığın numarayı yazma. \
Yanıtını baştan yaz. Bu nottan işyerine söz etme.
"""

# İstemdeki kural tek başına yetmedi: işyeri yazıyı "ekranda yazıyor" demeden aktardığında ("cihaz güncelleme
# lazım diyor") model genel kılavuza gidip firmanın kaydına hiç bakmadı (ölçümde 5 denemenin 3'ü) ve firmanın
# adımı yerine genel adımı anlattı. Mesaj firmanın ekran yazılarından birine benziyorsa bu not mesajın ardına eklenir.
_SCREEN_HINT = """\
# Sistem notu

İşyerinin mesajındaki sözcükler firmanın ekran yazısı kataloğundaki şu yazılara benziyor: {texts}. \
İşyeri cihazın ya da uygulamanın gösterdiği bir yazıyı, uyarıyı ya da isteği aktarıyorsa kılavuza ya da \
başka bir araca geçmeden önce lookup_screen_message ile bu yazıya bak: firmanın kaydı genel kılavuzdan \
önce gelir. Benzerlik kesin değildir; işyerinin gördüğü yazının bu olduğundan emin değilsen anlamını \
kesinmiş gibi söyleme, "ekranda ... yazıyorsa" diye koşullu anlat. Mesaj bir ekran yazısı aktarmıyorsa \
(bir istek ya da genel bir soruysa) bu notu yok say. Bu nottan işyerine söz etme.
"""

EventSink = Callable[[str, dict], None]


def strip_bold(text: str) -> str:
    """`**kalın**` işaretlerini kaldırır, içindeki metni bırakır."""
    return _BOLD.sub(r"\1", text)


def claims_handoff(text: str) -> bool:
    """Metin, ajanın bir talebi ilettiğini ya da kayıt açtığını söylüyor mu ("ilettim", "açtım", "oluşturdum")."""
    return bool(_HANDOFF_CLAIM.search(text.replace("İ", "i").replace("I", "ı").lower()))


def foreign_letters(text: str) -> str:
    """Metindeki Latin alfabesi dışındaki harfler (yinelenmeden, geçtiği sırayla); yoksa boş metin."""
    found = dict.fromkeys(
        char for char in text if char.isalpha() and not unicodedata.name(char, "LATIN").startswith("LATIN")
    )
    return "".join(found)


def unknown_record_ids(text: str, known: str) -> list[str]:
    """Metinde geçen ama `known` içinde (oturumun kaynakları) bulunmayan kayıt numaraları."""
    known = known.upper()
    return list(dict.fromkeys(token for token in _RECORD_ID.findall(text) if token not in known))


def _clean(text: str) -> str:
    """Modelin yazdığı metin işyerine gösterilmeden önce: kalın yazı işareti ve kart numarası süzgeci."""
    return mask_card_numbers(strip_bold(text))[0]


def _streamable_length(raw: str) -> int:
    """Akan metnin şimdiden gösterilebilecek kısmının uzunluğu.

    Sondaki rakam, ayırıcı ve yıldız öbeği bekletilir: yarım gelmiş bir kart numarası ya da kalın
    yazı işareti, tamamı gelip süzgeçten geçmeden ekrana çıkmaz. Kapanmamış `**` da bekletilir.
    """
    cut = len(raw)
    while cut and (raw[cut - 1].isdigit() or raw[cut - 1].isspace() or raw[cut - 1] in "-./_*"):
        cut -= 1
    opening = raw.rfind("**", 0, cut)
    if opening != -1 and raw.count("**", 0, cut) % 2 and "\n" not in raw[opening:cut]:
        cut = opening
    return cut


@dataclass(frozen=True)
class ToolCall:
    name: str
    input: dict
    outcome: str


@dataclass
class Reply:
    text: str
    # end_turn: model yanıtladı. Diğer değerlerde (max_steps, max_tokens, refusal...) hazır metin döner.
    stop_reason: str
    masked_card_numbers: int = 0
    tool_calls: list[ToolCall] = field(default_factory=list)
    usage: Usage = field(default_factory=Usage)
    duration_ms: int = 0


class Agent:
    def __init__(
        self,
        client,
        model: str,
        toolbox: ToolBox,
        *,
        merchant_name: str,
        today: date,
        max_steps: int = 8,
        max_tokens: int = 8000,
    ):
        self.client = client  # anthropic.Anthropic ya da testte aynı arayüzü taklit eden nesne
        self.model = model
        self.toolbox = toolbox
        self.audit = toolbox.audit
        self.max_steps = max_steps
        self.max_tokens = max_tokens
        # Sistem istemi ve araç tanımları oturum boyunca değişmez; önbellek buna dayanır.
        self.system = build_system(toolbox.profile, toolbox.merchant_id, merchant_name, today)
        self.tools = toolbox.definitions()
        self.messages: list[dict] = []
        self.usage = Usage()  # oturum toplamı
        self._record_created = False  # bu oturumda destek kaydı ya da iade talebi açıldı mı
        # Oturumda görülen numaraların kaynağı: sistem istemi, işyerinin yazdıkları, araç girdileri ve sonuçları.
        self._known_text = [json.dumps(self.system, ensure_ascii=False)]

    def reply(self, user_text: str, *, on_event: EventSink | None = None) -> Reply:
        """Kullanıcı mesajını yanıtlar.

        `on_event(ad, ayrıntı)` verilirse döngü ilerledikçe çağrılır:
        - `text` {text}: yanıtın süzgeçten geçmiş yeni parçası.
        - `discard` {}: o ana kadar akan metin yanıt değildi (model araç çağırmaya geçti ya da taslak
          gönderilmedi); silinmeli.
        - `tool_start` {name, input}, `tool_end` {name, outcome, content}: araç çağrısı.
        Yanıtın kesin metni her zaman dönen `Reply.text` değeridir.
        """
        started = time.perf_counter()
        # Kart numarası modele, konuşma geçmişine ve denetim kaydına girmeden burada gizlenir.
        text, masked = mask_card_numbers(user_text)
        self.audit.record("user_message", text=text, masked_card_numbers=masked)

        self.toolbox.begin_turn()
        turn_start = len(self.messages)
        self.messages.append({"role": "user", "content": text})
        self._known_text.append(text)
        hint = self._screen_hint(text)
        if hint:
            self.messages.append({"role": "system", "content": hint})
        reply = Reply(text="", stop_reason="", masked_card_numbers=masked)
        try:
            answer, reply.stop_reason = self._run_turn(reply, on_event)
        except Exception as exc:
            # Yarım kalan turu geçmişten çıkar; kullanıcı aynı mesajı yeniden gönderebilir.
            del self.messages[turn_start:]
            self.audit.record("model_error", error=f"{type(exc).__name__}: {exc}")
            raise
        finally:
            self.usage.add(reply.usage)

        answer = _clean(answer)
        reply.text = f"{CARD_WARNING}\n\n{answer}" if masked else answer
        reply.duration_ms = round((time.perf_counter() - started) * 1000)
        self.audit.record(
            "assistant_message",
            text=reply.text,
            stop_reason=reply.stop_reason,
            model_calls=reply.usage.requests,
            tool_calls=len(reply.tool_calls),
            cost_usd=reply.usage.cost_usd(self.model),
            duration_ms=reply.duration_ms,
        )
        return reply

    def _call_model(self, on_event: EventSink | None):
        request = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "system": self.system,
            "tools": self.tools,
            "messages": self.messages,
            # Büyüyen konuşma her adımda otomatik önbelleğe alınır.
            "cache_control": {"type": "ephemeral"},
        }
        if on_event is None:
            return self.client.messages.create(**request)

        raw, shown = "", 0
        with self.client.messages.stream(**request) as stream:
            for delta in stream.text_stream:
                raw += delta
                visible = _clean(raw[: _streamable_length(raw)])
                if len(visible) > shown:
                    on_event("text", {"text": visible[shown:]})
                    shown = len(visible)
            # Akış bitti: bekletilen son parça artık bütünüyle süzgeçten geçebilir.
            visible = _clean(raw)
            if len(visible) > shown:
                on_event("text", {"text": visible[shown:]})
            return stream.get_final_message()

    def _screen_hint(self, text: str) -> str:
        """Mesaj firmanın ekran yazılarından birine benziyorsa modele eklenecek not; benzemiyorsa boş metin."""
        catalog = self.toolbox.profile.screen_messages
        found = find_screen_messages(catalog, text) + similar_screen_messages(catalog, text)
        texts = list(dict.fromkeys(message.text for message in found))[:3]
        if not texts:
            return ""
        self.audit.record("screen_hint", texts=texts)
        return _SCREEN_HINT.format(texts=", ".join(f'"{item}"' for item in texts))

    def _draft_problem(self, text: str) -> tuple[str, str, str] | None:
        """Taslak işyerine gönderilemeyecek durumdaysa (kural, modele not, vazgeçme nedeni); değilse None."""
        if claims_handoff(text) and not self._record_created:
            return "handoff_claim_without_record", _HANDOFF_NOTE, "unverified_claim"
        letters = foreign_letters(text)
        if letters:
            return "foreign_script", _SCRIPT_NOTE.format(found=letters), "garbled_text"
        unknown = unknown_record_ids(text, " ".join(self._known_text))
        if unknown:
            return "unknown_record_id", _RECORD_NOTE.format(found=", ".join(unknown)), "unverified_record"
        return None

    def _run_turn(self, reply: Reply, on_event: EventSink | None) -> tuple[str, str]:
        noted = False  # bu turda gönderilmeyen bir taslak için denetim notu eklendi mi
        for _ in range(self.max_steps):
            call_started = time.perf_counter()
            response = self._call_model(on_event)
            reply.usage.add_response(response.usage)
            self.audit.record(
                "model_call",
                model=self.model,
                stop_reason=response.stop_reason,
                input_tokens=response.usage.input_tokens,
                output_tokens=response.usage.output_tokens,
                cache_write_tokens=getattr(response.usage, "cache_creation_input_tokens", None) or 0,
                cache_read_tokens=getattr(response.usage, "cache_read_input_tokens", None) or 0,
                duration_ms=round((time.perf_counter() - call_started) * 1000),
            )

            if response.stop_reason == "tool_use":
                if on_event:
                    on_event("discard", {})
                # Modelin yanıtı (düşünme blokları dahil) değiştirilmeden geçmişe eklenir.
                self.messages.append({"role": "assistant", "content": response.content})
                results = []
                for block in response.content:
                    if block.type != "tool_use":
                        continue
                    if on_event:
                        on_event("tool_start", {"name": block.name, "input": block.input})
                    result = self.toolbox.execute(block.name, block.input)
                    if on_event:
                        on_event("tool_end", {"name": block.name, "outcome": result.outcome, "content": result.content})
                    reply.tool_calls.append(ToolCall(block.name, block.input, result.outcome))
                    if block.name in _RECORD_TOOLS and result.outcome == "ok":
                        self._record_created = True
                    self._known_text += [json.dumps(block.input, ensure_ascii=False), result.content]
                    tool_result = {"type": "tool_result", "tool_use_id": block.id, "content": result.content}
                    if result.is_error:
                        tool_result["is_error"] = True
                    results.append(tool_result)
                # Bütün araç sonuçları tek kullanıcı mesajında döner.
                self.messages.append({"role": "user", "content": results})
                continue

            text = "\n".join(block.text for block in response.content if block.type == "text").strip()
            if response.stop_reason == "end_turn" and text:
                problem = self._draft_problem(text)
                if problem:
                    rule, note, give_up_reason = problem
                    # Taslak gönderilmez ve geçmişe girmez. Model bir kez notla yeniden dener; sorun
                    # sürerse hazır metin döner.
                    self.audit.record("guard", rule=rule, text=_clean(text))
                    if on_event:
                        on_event("discard", {})
                    if noted:
                        return self._give_up(give_up_reason)
                    # Not, sistem istemine eklenmez: turun önceki adımlarındaki düşünme bloklarının
                    # imzası sistem istemine bağlıdır, istem değişince API isteği reddeder (400).
                    # Bunun yerine geçmişin sonuna sistem rolünde bir mesaj eklenir ve orada kalır.
                    # Bu rolü her model kabul etmez (Haiku 5.5, Sonnet 5.5, Opus 5.5 eder; Sonnet 5 etmez).
                    self.messages.append({"role": "system", "content": note})
                    noted = True
                    continue
                self.messages.append({"role": "assistant", "content": response.content})
                self._known_text.append(text)
                return text, "end_turn"
            if on_event:
                on_event("discard", {})
            return self._give_up(response.stop_reason or "unknown")

        return self._give_up("max_steps")

    def _give_up(self, reason: str) -> tuple[str, str]:
        """Model yanıt üretemedi (adım sınırı, kesilen çıktı, ret): tahmin yerine hazır metin."""
        profile = self.toolbox.profile
        text = FALLBACK.format(support_phone=profile.support_phone, support_hours=profile.phone_hours)
        self.messages.append({"role": "assistant", "content": text})
        return text, reason
