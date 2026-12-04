package com.murattekin.posdestek.ui

/** Firmanın ana renginden türetilen dört tema rengi (ARGB). */
data class BrandPalette(val primary: Int, val onPrimary: Int, val primaryContainer: Int, val onPrimaryContainer: Int)

private val HEX = Regex("#[0-9a-fA-F]{6}")
private const val WHITE = 0xFFFFFF
private const val BLACK = 0x000000

/** Açık zeminde düğme ve bağlantı yazısı olarak okunabilen en açık ton. */
private const val MAX_LIGHT_THEME_LUMA = 0.55

/**
 * Sunucudan gelen "#RRGGBB" değerinden temanın ana renklerini türetir. Değer boş ya da geçersizse
 * null döner ve uygulamanın kendi renkleri kullanılır.
 *
 * Firma yalnızca tek renk verir; yazı rengi ve zemin tonları okunabilirlik için buradan hesaplanır.
 * Çok açık bir marka rengi (sarı gibi) açık temada koyulaştırılır, yoksa beyaz zeminde seçilmez.
 */
fun brandPalette(hex: String, dark: Boolean): BrandPalette? {
    val text = hex.trim()
    if (!HEX.matches(text)) return null
    val rgb = text.substring(1).toInt(16)
    if (dark) {
        return BrandPalette(
            primary = mix(rgb, WHITE, 0.60),
            onPrimary = mix(rgb, BLACK, 0.60),
            primaryContainer = mix(rgb, BLACK, 0.35),
            onPrimaryContainer = mix(rgb, WHITE, 0.85),
        )
    }
    var primary = rgb
    while (luma(primary) > MAX_LIGHT_THEME_LUMA) primary = mix(primary, BLACK, 0.15) and 0xFFFFFF
    return BrandPalette(
        primary = opaque(primary),
        onPrimary = opaque(WHITE),
        primaryContainer = mix(rgb, WHITE, 0.82),
        onPrimaryContainer = mix(primary, BLACK, 0.65),
    )
}

/** Algılanan parlaklık, 0 (siyah) ile 1 (beyaz) arasında. */
fun luma(color: Int): Double =
    (0.299 * (color shr 16 and 0xFF) + 0.587 * (color shr 8 and 0xFF) + 0.114 * (color and 0xFF)) / 255.0

private fun opaque(rgb: Int): Int = rgb or (0xFF shl 24)

/** [from] rengini [amount] oranında [to] rengine yaklaştırır; sonuç saydam değildir. */
private fun mix(from: Int, to: Int, amount: Double): Int {
    fun channel(shift: Int): Int {
        val a = from shr shift and 0xFF
        val b = to shr shift and 0xFF
        return (a + (b - a) * amount).toInt().coerceIn(0, 255)
    }
    return opaque(channel(16) shl 16 or (channel(8) shl 8) or channel(0))
}
