package com.murattekin.posdestek.chat

import java.util.Locale

private val TURKISH = Locale.forLanguageTag("tr-TR")

/** 1250.0 -> "1.250,00 TL". Ajanın yanıtlarındaki yazımla aynıdır. */
fun formatTl(amount: Double): String = String.format(TURKISH, "%,.2f TL", amount)
