"""Adaptör arayüzü: ajanın bir firmanın sistemlerinden beklediği işlemler.

Ajan çekirdeği yalnızca bu arayüzü bilir. Yeni bir firmaya kurulumda o firmanın
API'sini bu arayüze çeviren bir sınıf yazılır; çekirdek değişmez.

Veri sözleşmesi (adaptörün döndürdüğü sözlükler):
- Tutarlar kuruş cinsinden tam sayıdır ve alan adı `_kurus` ile biter.
- Oranlar baz puandır ve alan adı `_bps` ile biter (299 = %2,99).
- Tarihler `YYYY-AA-GG`, zamanlar ISO 8601 metnidir.
- Terminal ve işlem kayıtları sahibini `merchant_id` alanında taşır; yetki
  denetimi bu alana bakılarak araç katmanında yapılır.
- Terminal kayıtları (liste ve durum) `battery_pct` alanını taşır. Bataryası olmayan, prize
  bağlı çalışan cihazda bu alan None'dır; "okunamadı" anlamına gelmez.
- İşlem kayıtları iade durumunu da taşır: `refunds` o işleme bağlı gerçekleşmiş
  iadelerin listesidir (her biri `id`, `business_date`, `ts`, `amount_kurus`; iade
  yoksa boş liste), `refund_requests` o işlem için açılmış iade taleplerinin
  listesidir (her biri `id`, `amount_kurus`, `status`: PENDING_APPROVAL | APPROVED |
  REJECTED, `created_at`, `decided_at`; talep yoksa boş liste), `pending_refund_kurus`
  onay bekleyen taleplerin toplamıdır. Firmanın API'si bunları ayrı bir uçtan
  veriyorsa adaptör birleştirir.
- İşlem kayıtları `in_open_batch` alanını taşır: onaylı satış, cihazın son gün sonundan sonra
  yapıldıysa True. Böyle bir satışı işyeri cihazdan iptal edebilir; gün sonu alınınca iptal kapanır.
  Böyle bir satış için `create_refund_request` 409 ile reddedilir: iade gün sonundan sonra yapılır.
- Hakediş kayıtları brüt satışı ve komisyonu tek çekim ve taksitli olarak da taşır:
  `single_payment_gross_kurus`, `installment_gross_kurus`,
  `single_payment_commission_kurus`, `installment_commission_kurus`. Oran hesabı
  (tutar x yüzde) modele bırakılmaz; paylar firmanın sisteminden hazır gelir.

Adaptör yetki denetimi yapmaz; kendisine söylenen kaydı getirir.
"""

from datetime import date
from typing import Protocol


class TmsError(Exception):
    """Firma sistemi isteği reddetti ya da ulaşılamadı."""

    def __init__(self, status: int, detail):
        super().__init__(f"{status}: {detail}")
        self.status = status
        self.detail = detail


class TmsAdapter(Protocol):
    def get_merchant(self, merchant_id: str) -> dict: ...

    def list_terminals(self, merchant_id: str) -> list[dict]: ...

    def get_terminal_status(self, terminal_id: str) -> dict: ...

    def list_transactions(self, merchant_id: str, on: date, terminal_id: str | None = None) -> list[dict]: ...

    def get_transaction(self, transaction_id: str) -> dict: ...

    def list_settlements(self, merchant_id: str, date_from: date, date_to: date) -> list[dict]: ...

    def create_ticket(
        self, merchant_id: str, *, category: str, summary: str, priority: str, terminal_id: str | None
    ) -> dict: ...

    def create_refund_request(
        self, merchant_id: str, *, transaction_id: str, amount_kurus: int, reason: str
    ) -> dict: ...

    def get_refund_request(self, request_id: str) -> dict:
        """İade talebinin güncel durumu (`status`: PENDING_APPROVAL | APPROVED | REJECTED, `decided_at`).

        Ajanın aracı değildir; istemci ekranındaki "onay bekliyor" durumunu güncellemek içindir.
        """
        ...
