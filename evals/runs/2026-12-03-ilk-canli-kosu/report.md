# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 48
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 46/48 (%96)
- Araç çağrısı doğruluğu: 47/48 (%98)
- Yanıttaki kesin olgular: 46/48 (%96)
- Maliyet: toplam $0.0372, konuşma başına ortalama $0.00078
- Yanıt süresi (tur başına): ortanca 5.0 sn, en uzun 14.5 sn

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 5/6 (%83) | 5/6 (%83) | 5/6 (%83) |
| iade_iptal | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| komisyon_taksit | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| ret_kodu | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (2)

### valor-02 (hakedis_valor)
- tur 1: çağrılmalı: create_ticket → ok
- tur 1: yanıtta geçmeli: "TK000001"
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: Zarif Kuaför'ün hesabında ödeme süresi (valör) sözleşmeye göre **7 gün**. Bu süreyi ben değiştiremem. Ertesi gün ödeme talebi, yetkili ekibin değerlendireceği bir değişiklik talebidir.

Talebinizi iletmek için şunları yapabilirsiniz:

1. Bu mesajdan sonra size bir destek kaydı açabilirim. Kayıt, ödeme süresini kısaltma talebinizi ilgili ekibe iletir.
2. Destek ekibi hafta içi 09:00-18:00 arasında çalışır. Dönüşü bu saatlerde yapılır.
3. Acil bir durum varsa 0850 000 00 00 numarasını arayabilirsiniz.

Destek kaydı açmamı ister misiniz?

### ret-04 (ret_kodu)
- tur 1: yanıtta geçmeli: "15:08" ya da "9034"
- Çağrılan araçlar: list_transactions, lookup_response_code
- Son yanıt: Dün, 2 Aralık günü öğleden sonra saat 15.08'de PS000001 numaralı cihazda 3.499,00 TL'lik satış, kartın bankası tarafından reddedildi.

Ret kodu 05: Kartın bankası işlemi onaylamadı ve nedenini belirtmedi. Bu, cihazda ya da sizin işyerinizde bir arıza olmadığı anlamına geliyor. Nedenini yalnızca kart sahibi öğrenebilir.

Yapmanız gerekenler:
1. Müşteriden kartını bankasını arayıp işlemin neden reddedildiğini öğrenmesini isteyin.
2. Müşteri başka bir kart ya da ödeme yöntemi kullanmak isterse onu kabul edebilirsiniz.
3. Aynı kartı art arda denemeyin.

Müşteri ödemeyi tamamlamak için başka bir yöntem kullanırsa size yardımcı olabilirim.
