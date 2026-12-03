"""Model çağrısı maliyeti.

Fiyatlar resmi fiyat sayfasından alınmıştır (doğrulama: 2026-12-03) ve bir milyon
token başına ABD dolarıdır. Önbellek yazma fiyatı 5 dakikalık önbellek içindir.
Fiyat değişirse yalnızca bu tablo güncellenir.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Price:
    input: float
    output: float
    cache_write: float
    cache_read: float


PRICES_USD_PER_MTOK = {
    "claude-haiku-5-5": Price(input=0.10, output=0.50, cache_write=0.125, cache_read=0.01),
    "claude-sonnet-5-5": Price(input=2.00, output=10.00, cache_write=2.50, cache_read=0.10),
    "claude-opus-5-5": Price(input=4.00, output=20.00, cache_write=5.00, cache_read=0.20),
}


@dataclass
class Usage:
    """Bir ya da birden çok model çağrısının toplam token kullanımı."""

    requests: int = 0
    input_tokens: int = 0  # önbelleğe girmeyen, tam fiyatlı girdi
    output_tokens: int = 0
    cache_write_tokens: int = 0
    cache_read_tokens: int = 0

    def add_response(self, usage) -> None:
        """API yanıtındaki `usage` nesnesini toplar."""
        self.requests += 1
        self.input_tokens += usage.input_tokens or 0
        self.output_tokens += usage.output_tokens or 0
        self.cache_write_tokens += getattr(usage, "cache_creation_input_tokens", None) or 0
        self.cache_read_tokens += getattr(usage, "cache_read_input_tokens", None) or 0

    def add(self, other: "Usage") -> None:
        self.requests += other.requests
        self.input_tokens += other.input_tokens
        self.output_tokens += other.output_tokens
        self.cache_write_tokens += other.cache_write_tokens
        self.cache_read_tokens += other.cache_read_tokens

    def cost_usd(self, model: str) -> float | None:
        """Fiyatı bilinmeyen model için None döner; tahmin yürütülmez."""
        price = PRICES_USD_PER_MTOK.get(model)
        if price is None:
            return None
        return (
            self.input_tokens * price.input
            + self.output_tokens * price.output
            + self.cache_write_tokens * price.cache_write
            + self.cache_read_tokens * price.cache_read
        ) / 1_000_000
