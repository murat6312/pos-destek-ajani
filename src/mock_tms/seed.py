"""Sentetik veri üreticisi.

Aynı tohum (seed) ve aynı "bugün" tarihi her zaman aynı veriyi üretir; ölçüm
vakaları bu sayede belirli kayıtlara güvenle atıf yapabilir.

Üretilen veri tamamen uydurmadır: işyeri adları, terminal modelleri, kart son
dört haneleri ve tutarlar rastgele üretilir. Gerçek kart numarası yoktur.

Veri "bugün" saat 12:00'ye kadar olan işlemleri kapsar.
"""

import random
import sqlite3
from datetime import date, datetime, time, timedelta

from .db import create_schema

# sektör: (günlük ortalama işlem, en düşük TL, tipik TL, en yüksek TL, taksitli işlem payı)
SECTORS = {
    "market": (35, 20, 180, 1500, 0.0),
    "restoran": (25, 100, 650, 4000, 0.0),
    "kafe": (30, 40, 220, 1200, 0.0),
    "eczane": (20, 30, 350, 3000, 0.0),
    "akaryakıt": (30, 300, 1400, 5000, 0.0),
    "giyim": (10, 200, 1800, 12000, 0.35),
    "kuaför": (8, 150, 700, 4000, 0.0),
    "kırtasiye": (12, 20, 250, 2500, 0.0),
    "mobilya": (3, 2000, 18000, 90000, 0.6),
    "elektronik": (6, 500, 9000, 120000, 0.5),
}

# (ad, sektör, şehir, terminal sayısı) — toplam 20 işyeri, 40 terminal
MERCHANTS = [
    ("Yıldız Market", "market", "İzmir", 2),
    ("Deniz Restoran", "restoran", "Aydın", 2),
    ("Köşe Kafe", "kafe", "İzmir", 1),
    ("Şifa Eczanesi", "eczane", "Muğla", 2),
    ("Sahil Akaryakıt", "akaryakıt", "Aydın", 3),
    ("Moda Giyim", "giyim", "İstanbul", 2),
    ("Zarif Kuaför", "kuaför", "Ankara", 1),
    ("Kalem Kırtasiye", "kırtasiye", "Bursa", 1),
    ("Ege Mobilya", "mobilya", "İzmir", 2),
    ("Tekno Elektronik", "elektronik", "İstanbul", 3),
    ("Bereket Market", "market", "Antalya", 3),
    ("Liman Restoran", "restoran", "Muğla", 2),
    ("Güneş Kafe", "kafe", "Ankara", 2),
    ("Hayat Eczanesi", "eczane", "İstanbul", 1),
    ("Yol Akaryakıt", "akaryakıt", "Bursa", 3),
    ("Butik Elif Giyim", "giyim", "Antalya", 2),
    ("Makas Kuaför", "kuaför", "İzmir", 1),
    ("Defter Kırtasiye", "kırtasiye", "Aydın", 2),
    ("Çınar Mobilya", "mobilya", "Ankara", 2),
    ("Dijital Elektronik", "elektronik", "Bursa", 3),
]

# (model, olası bağlantı türleri, pilli mi)
TERMINAL_MODELS = [
    ("T200", ("ETHERNET", "WIFI"), False),  # masaüstü
    ("M50", ("GPRS",), True),  # mobil
    ("A8", ("WIFI", "GPRS"), True),  # Android POS
]

CURRENT_SOFTWARE = "3.2.0"

# Ret kodlarının sahadaki kabaca dağılımı (ISO 8583 yanıt kodları)
DECLINE_CODES = ["51", "05", "55", "54", "61", "57", "91", "65", "12", "96", "75", "14", "41", "43"]
DECLINE_WEIGHTS = [30, 25, 10, 5, 6, 5, 5, 4, 3, 3, 2, 1, 0.5, 0.5]

CARD_SCHEMES = ["VISA", "MASTERCARD", "TROY", "AMEX"]
CARD_SCHEME_WEIGHTS = [40, 40, 18, 2]

OPEN_HOUR, CLOSE_HOUR = 9, 21


def format_tl(kurus: int) -> str:
    """125000 -> '1.250,00 TL'"""
    sign = "-" if kurus < 0 else ""
    lira, kr = divmod(abs(kurus), 100)
    return f"{sign}{lira:,}".replace(",", ".") + f",{kr:02d} TL"


def commission_for(amount_kurus: int, rate_bps: int) -> int:
    """Baz puan üzerinden komisyon; yarım kuruş yukarı yuvarlanır."""
    return (amount_kurus * rate_bps + 5000) // 10000


def payout_date_for(transaction_date: date, delay_days: int) -> date:
    """Valör günü eklenir; hafta sonuna denk gelen ödeme pazartesiye kayar.

    Resmi tatiller bilerek modellenmedi.
    """
    d = transaction_date + timedelta(days=delay_days)
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d


def generate(conn: sqlite3.Connection, *, today: date, seed: int = 42, days: int = 30) -> dict:
    """Boş bir veritabanına şemayı kurar ve sentetik veriyi yazar."""
    rng = random.Random(seed)
    now = datetime.combine(today, time(12, 0))
    create_schema(conn)

    merchants = _make_merchants(rng)
    terminals = _make_terminals(rng, merchants, today, now)
    _plant_faults(terminals, today)

    txns: list[dict] = []
    _make_sales(rng, txns, merchants, terminals, today, now, days)
    _make_refunds(rng, txns, today)
    chargebacks = _plant_demo_scenarios(txns, merchants, terminals, today)

    settlements = _make_settlements(merchants, terminals, txns, chargebacks, today, days)

    _insert(conn, "merchants", merchants)
    _insert(conn, "terminals", terminals)
    _insert(conn, "transactions", txns)
    _insert(conn, "settlements", settlements)
    conn.executemany(
        "INSERT INTO meta (key, value) VALUES (?, ?)",
        [("seed", str(seed)), ("today", today.isoformat()), ("data_until", now.isoformat()), ("days", str(days))],
    )
    conn.commit()
    return {
        "merchants": len(merchants),
        "terminals": len(terminals),
        "transactions": len(txns),
        "settlements": len(settlements),
    }


# ---------------------------------------------------------------- işyerleri


def _make_merchants(rng: random.Random) -> list[dict]:
    merchants = []
    for i, (name, sector, city, _count) in enumerate(MERCHANTS, start=1):
        # Hızlı ödeme = yüksek komisyon: valör kısaldıkça oran artar.
        delay = rng.choice([1, 1, 3, 7])
        base = {1: rng.choice([279, 299, 329]), 3: rng.choice([229, 249, 269]), 7: rng.choice([169, 189, 209])}[delay]
        merchants.append(
            {
                "id": f"M{i:04d}",
                "name": name,
                "sector": sector,
                "city": city,
                "commission_rate_bps": base,
                "installment_commission_rate_bps": base + rng.choice([120, 150, 180]),
                "settlement_delay_days": delay,
                "monthly_terminal_fee_kurus": rng.choice([0, 15000, 25000]),
            }
        )
    # Demo işyeri: ertesi iş günü ödeme, cihaz başına aylık 250 TL kullanım bedeli.
    merchants[0]["settlement_delay_days"] = 1
    merchants[0]["commission_rate_bps"] = 299
    merchants[0]["installment_commission_rate_bps"] = 449
    merchants[0]["monthly_terminal_fee_kurus"] = 25000
    return merchants


def _make_terminals(rng: random.Random, merchants: list[dict], today: date, now: datetime) -> list[dict]:
    terminals = []
    n = 0
    yesterday = today - timedelta(days=1)
    for merchant, (_name, _sector, _city, count) in zip(merchants, MERCHANTS):
        for _ in range(count):
            n += 1
            model, connections, has_battery = rng.choice(TERMINAL_MODELS)
            connection = rng.choice(connections)
            batch_close = datetime.combine(yesterday, time(21, 30)) + timedelta(minutes=rng.randint(0, 120))
            terminals.append(
                {
                    "id": f"PS{n:06d}",
                    "merchant_id": merchant["id"],
                    "model": model,
                    "connection_type": connection,
                    "status": "ONLINE",
                    "last_seen_at": (now - timedelta(seconds=rng.randint(5, 240))).isoformat(),
                    "signal_strength_pct": None if connection == "ETHERNET" else rng.randint(45, 100),
                    "battery_pct": rng.randint(30, 100) if has_battery else None,
                    "software_version": CURRENT_SOFTWARE,
                    "last_batch_close_at": batch_close.isoformat(),
                    "fault_code": None,
                    "fault_detail": None,
                    "fault_response_code": None,
                }
            )
    return terminals


def _terminals_of(terminals: list[dict], merchant_id: str) -> list[dict]:
    return [t for t in terminals if t["merchant_id"] == merchant_id]


def _plant_faults(terminals: list[dict], today: date) -> None:
    """Birkaç terminali bilinen arıza durumlarına sokar (demo ve ölçüm vakaları için)."""

    def at(day_offset: int, hour: int, minute: int) -> str:
        return datetime.combine(today - timedelta(days=day_offset), time(hour, minute)).isoformat()

    def terminal(merchant_id: str, index: int) -> dict:
        return _terminals_of(terminals, merchant_id)[index]

    t = terminal("M0002", 0)
    t.update(
        model="M50", connection_type="GPRS", battery_pct=64, status="OFFLINE", last_seen_at=at(2, 16, 20),
        # Sunucuya bağlanamayan cihaz gün sonu da alamaz: son gün sonu, son görüldüğü andan öncedir.
        last_batch_close_at=at(2, 16, 5), signal_strength_pct=0, fault_code="NO_NETWORK",
        fault_detail="Cihaz 2 gündür sunucuya bağlanmıyor. Son ölçülen GPRS sinyali %0.",
    )
    t = terminal("M0003", 0)
    t.update(
        last_batch_close_at=at(2, 22, 5), fault_code="BATCH_CLOSE_FAILED",
        fault_detail="Son gün sonu denemesinde mutabakat tutmadı (yanıt kodu 95). Toplu gönderim bekliyor.",
        fault_response_code="95",
    )
    t = terminal("M0004", 0)
    t.update(fault_code="PRINTER_PAPER_OUT", fault_detail="Yazıcı kağıt algılamıyor: rulo bitmiş ya da ters takılmış olabilir.")
    t = terminal("M0005", 1)
    t.update(
        status="LOCKED", last_seen_at=at(1, 9, 10), last_batch_close_at=at(1, 9, 5), fault_code="TAMPER",
        fault_detail="Güvenlik kilidi devreye girdi. Cihaz sahada açılamaz, servise alınmalı.",
    )
    t = terminal("M0006", 0)
    t.update(
        model="M50", connection_type="GPRS", signal_strength_pct=71, battery_pct=6, fault_code="BATTERY_LOW",
        fault_detail="Batarya %6. Şarj adaptörü ya da batarya kontrol edilmeli.",
    )
    t = terminal("M0007", 0)
    t.update(
        software_version="3.1.4", fault_code="PARAM_DOWNLOAD_FAILED",
        fault_detail="Parametre yüklemesi yarıda kaldı. Bazı kart tipleri okunmayabilir.",
    )
    t = terminal("M0008", 0)
    t.update(
        model="A8", connection_type="WIFI", battery_pct=88, status="OFFLINE", last_seen_at=at(0, 7, 40),
        signal_strength_pct=0, fault_code="NO_NETWORK",
        fault_detail="Cihaz bugün 07:40'tan beri bağlı değil. Son bağlantı Wi-Fi üzerindendi.",
    )


# ------------------------------------------------------------------ işlemler


def _new_txn(txns: list[dict], **fields) -> dict:
    txn = {
        "id": f"TX{len(txns) + 1:08d}",
        "installments": 1,
        "entry_mode": "CHIP",
        "response_code": "00",
        "status": "APPROVED",
        "auth_code": None,
        "original_transaction_id": None,
        "type": "SALE",
    }
    txn.update(fields)
    txn["business_date"] = txn["ts"][:10]
    txns.append(txn)
    return txn


def _make_sales(rng, txns, merchants, terminals, today: date, now: datetime, days: int) -> None:
    for day_index in range(days):
        d = today - timedelta(days=days - 1 - day_index)
        weekday_factor = {5: 1.2, 6: 0.6}.get(d.weekday(), 1.0)
        for merchant in merchants:
            mean, low, mode, high, installment_share = SECTORS[merchant["sector"]]
            mean *= weekday_factor
            count = max(0, round(rng.gauss(mean, mean**0.5)))
            own_terminals = _terminals_of(terminals, merchant["id"])
            for _ in range(count):
                second = rng.randrange((CLOSE_HOUR - OPEN_HOUR) * 3600)
                ts = datetime.combine(d, time(OPEN_HOUR)) + timedelta(seconds=second)
                # Çevrimdışı ya da kilitli terminal, son görüldüğü andan sonra işlem alamaz.
                usable = [
                    t for t in own_terminals
                    if t["status"] == "ONLINE" or ts < datetime.fromisoformat(t["last_seen_at"])
                ]
                amount = int(rng.triangular(low, high, mode) * 100)
                amount -= amount % 50
                outcome = rng.random()
                code = rng.choices(DECLINE_CODES, DECLINE_WEIGHTS)[0]
                last4 = f"{rng.randrange(10000):04d}"
                scheme = rng.choices(CARD_SCHEMES, CARD_SCHEME_WEIGHTS)[0]
                auth = f"{rng.randrange(1000000):06d}"
                contactless = rng.random() < 0.6
                wants_installment = rng.random() < installment_share
                installments = rng.choice([2, 3, 3, 6, 6, 9])
                if ts >= now or not usable:
                    continue
                terminal = rng.choice(usable)

                fields = {
                    "merchant_id": merchant["id"],
                    "terminal_id": terminal["id"],
                    "ts": ts.isoformat(),
                    "amount_kurus": amount,
                    "card_last4": last4,
                    "card_scheme": scheme,
                    "entry_mode": "CONTACTLESS" if contactless and amount < 150000 else "CHIP",
                }
                if wants_installment and amount >= 50000:
                    fields["installments"] = installments
                if outcome < 0.070:
                    fields.update(status="DECLINED", response_code=code)
                elif outcome < 0.074:
                    # Yanıt beklenirken zaman aşımı: terminal otomatik ters işlem gönderdi.
                    fields.update(status="REVERSED", response_code=None)
                elif outcome < 0.080:
                    # Gün sonu alınmadan aynı gün iptal edildi.
                    fields.update(status="VOIDED", auth_code=auth)
                else:
                    fields.update(auth_code=auth)
                _new_txn(txns, **fields)


def _make_refunds(rng, txns: list[dict], today: date) -> None:
    for sale in list(txns):
        if sale["status"] != "APPROVED" or rng.random() >= 0.008:
            continue
        refund_day = date.fromisoformat(sale["business_date"]) + timedelta(days=rng.randint(1, 5))
        partial = rng.random() < 0.3
        share = rng.randint(20, 80)
        second = rng.randrange((CLOSE_HOUR - OPEN_HOUR) * 3600)
        if refund_day >= today:
            continue
        amount = sale["amount_kurus"]
        if partial:
            amount = max(100, amount * share // 100 // 100 * 100)
        ts = datetime.combine(refund_day, time(OPEN_HOUR)) + timedelta(seconds=second)
        _new_txn(
            txns, type="REFUND", merchant_id=sale["merchant_id"], terminal_id=sale["terminal_id"],
            ts=ts.isoformat(), amount_kurus=amount, card_last4=sale["card_last4"],
            card_scheme=sale["card_scheme"], auth_code=sale["auth_code"], original_transaction_id=sale["id"],
        )


def _plant_demo_scenarios(txns: list[dict], merchants: list[dict], terminals: list[dict], today: date) -> list[dict]:
    """Demo işyerine (M0001) örnek sorulara karşılık gelen bilinen kayıtlar ekler.

    Dönüş değeri: hakedişten düşülecek chargeback kayıtları.
    """
    demo = merchants[0]
    terminal_id = _terminals_of(terminals, demo["id"])[0]["id"]

    def at(d: date, hour: int, minute: int, second: int = 0) -> str:
        return datetime.combine(d, time(hour, minute, second)).isoformat()

    common = {"merchant_id": demo["id"], "terminal_id": terminal_id}

    # "Bu sabah 1.250 liralık bir satış yaptım, iade etmek istiyorum." Satış gün sonuna girmedi: yol iptal.
    for txn in txns:
        if txn["merchant_id"] == demo["id"] and txn["business_date"] == today.isoformat() and txn["amount_kurus"] == 125000:
            txn["amount_kurus"] += 50  # bu tutar bugün tek olsun
    _new_txn(txns, **common, ts=at(today, 9, 42, 17), amount_kurus=125000,
             card_last4="4471", card_scheme="VISA", auth_code="318204")

    # "Müşterinin kartı 05 hatası verdi, ne demek?"
    _new_txn(txns, **common, ts=at(today - timedelta(days=1), 15, 8, 41), amount_kurus=349900,
             card_last4="9034", card_scheme="MASTERCARD", status="DECLINED", response_code="05")

    # "Dünkü hakedişim neden eksik yattı?" — en son ödenen hakedişin işlem gününe
    # bir iade ve bir chargeback düşer.
    settled_day = today - timedelta(days=1)
    while payout_date_for(settled_day, demo["settlement_delay_days"]) >= today:
        settled_day -= timedelta(days=1)
    sale = _new_txn(txns, **common, ts=at(settled_day - timedelta(days=2), 11, 15, 9), amount_kurus=189000,
                    card_last4="2256", card_scheme="TROY", auth_code="640917")
    _new_txn(txns, **common, type="REFUND", ts=at(settled_day, 10, 30, 2), amount_kurus=189000,
             card_last4="2256", card_scheme="TROY", auth_code="640917", original_transaction_id=sale["id"])
    disputed = _new_txn(txns, **common, ts=at(settled_day - timedelta(days=12), 17, 51, 33), amount_kurus=45000,
                        card_last4="7718", card_scheme="VISA", auth_code="502266")
    return [
        {
            "merchant_id": demo["id"],
            "transaction_date": settled_day.isoformat(),
            "amount_kurus": disputed["amount_kurus"],
            "note": f"Kart sahibi itirazı (chargeback): {disputed['id']} numaralı işlem, {format_tl(disputed['amount_kurus'])}",
        }
    ]


# ----------------------------------------------------------------- hakedişler


def _make_settlements(merchants, terminals, txns, chargebacks, today: date, days: int) -> list[dict]:
    by_key: dict[tuple[str, str], list[dict]] = {}
    for txn in txns:
        by_key.setdefault((txn["merchant_id"], txn["business_date"]), []).append(txn)

    settlements = []
    for merchant in merchants:
        terminal_count = len(_terminals_of(terminals, merchant["id"]))
        for day_index in range(days):
            d = today - timedelta(days=days - 1 - day_index)
            day_txns = by_key.get((merchant["id"], d.isoformat()), [])
            sales = [t for t in day_txns if t["type"] == "SALE" and t["status"] == "APPROVED"]
            refunds = [t for t in day_txns if t["type"] == "REFUND" and t["status"] == "APPROVED"]
            if not sales and not refunds:
                continue

            single = sum(t["amount_kurus"] for t in sales if t["installments"] == 1)
            installment = sum(t["amount_kurus"] for t in sales if t["installments"] > 1)
            single_commission = commission_for(single, merchant["commission_rate_bps"])
            installment_commission = commission_for(installment, merchant["installment_commission_rate_bps"])
            commission = single_commission + installment_commission
            refund_total = sum(t["amount_kurus"] for t in refunds)
            notes = []

            fee = 0
            if d.day == 1 and merchant["monthly_terminal_fee_kurus"]:
                fee = merchant["monthly_terminal_fee_kurus"] * terminal_count
                notes.append(
                    f"Aylık cihaz kullanım bedeli: {terminal_count} terminal x "
                    f"{format_tl(merchant['monthly_terminal_fee_kurus'])}"
                )

            chargeback_total = 0
            for cb in chargebacks:
                if cb["merchant_id"] == merchant["id"] and cb["transaction_date"] == d.isoformat():
                    chargeback_total += cb["amount_kurus"]
                    notes.append(cb["note"])

            payout = payout_date_for(d, merchant["settlement_delay_days"])
            if payout.weekday() == 0 and (d + timedelta(days=merchant["settlement_delay_days"])).weekday() >= 5:
                notes.append("Ödeme günü hafta sonuna denk geldiği için pazartesiye kaydı.")
            status = "PAID" if payout <= today else "PENDING"

            gross = single + installment
            settlements.append(
                {
                    "id": f"ST{len(settlements) + 1:07d}",
                    "merchant_id": merchant["id"],
                    "transaction_date": d.isoformat(),
                    "payout_date": payout.isoformat(),
                    "sale_count": len(sales),
                    "gross_kurus": gross,
                    "single_payment_gross_kurus": single,
                    "installment_gross_kurus": installment,
                    "commission_kurus": commission,
                    "single_payment_commission_kurus": single_commission,
                    "installment_commission_kurus": installment_commission,
                    "refund_kurus": refund_total,
                    "chargeback_kurus": chargeback_total,
                    "fee_kurus": fee,
                    "net_kurus": gross - commission - refund_total - chargeback_total - fee,
                    "status": status,
                    "note": " | ".join(notes) or None,
                }
            )

    _plant_held_settlements(settlements, today)
    return settlements


def _plant_held_settlements(settlements: list[dict], today: date) -> None:
    def find(merchant_id: str, transaction_date: date) -> dict | None:
        for s in settlements:
            if s["merchant_id"] == merchant_id and s["transaction_date"] == transaction_date.isoformat():
                return s
        return None

    # Gün sonu alınamayan terminalin (M0003) dünkü işlemleri hakedişe girmedi.
    held = find("M0003", today - timedelta(days=1))
    if held:
        held["status"] = "HELD"
        held["note"] = "Gün sonu alınmadığı için bu günün işlemleri henüz hakedişe girmedi."

    # Risk incelemesi nedeniyle bekletilen ödeme.
    held = find("M0010", today - timedelta(days=3))
    if held:
        held["status"] = "HELD"
        held["note"] = "Risk incelemesi nedeniyle ödeme bekletiliyor. Yüksek tutarlı işlem için belge istendi."


def _insert(conn: sqlite3.Connection, table: str, rows: list[dict]) -> None:
    if not rows:
        return
    columns = list(rows[0])
    placeholders = ", ".join("?" for _ in columns)
    conn.executemany(
        f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders})",
        [[row[c] for c in columns] for row in rows],
    )
