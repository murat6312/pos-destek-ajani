package com.murattekin.posdestek.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Firmanın tek renginden türetilen tema renkleri okunabilir kalmalı. */
class BrandTest {

    @Test
    fun `missing or malformed colour keeps the app's own theme`() {
        for (value in listOf("", "  ", "teal", "#12345", "#GGGGGG", "00695C", "#00695C80")) {
            assertNull(value, brandPalette(value, dark = false))
            assertNull(value, brandPalette(value, dark = true))
        }
    }

    @Test
    fun `light theme uses the firm's colour as it is, with tones derived around it`() {
        val palette = brandPalette(" #00695C ", dark = false)!!
        assertEquals(0xFF00695C.toInt(), palette.primary)
        assertEquals(0xFFFFFFFF.toInt(), palette.onPrimary)
        assertTrue(luma(palette.primaryContainer) > 0.8) // açık zemin
        assertTrue(luma(palette.onPrimaryContainer) < 0.2) // üstünde koyu yazı
    }

    @Test
    fun `a very light brand colour is darkened until it reads on a white background`() {
        val yellow = brandPalette("#FFEB3B", dark = false)!!
        assertTrue(luma(yellow.primary) <= 0.55)
        assertEquals(0xFFFFFFFF.toInt(), yellow.onPrimary)
        // Ton korunur: kırmızı ve yeşil kanal maviden yüksek kalır.
        assertTrue((yellow.primary shr 16 and 0xFF) > (yellow.primary and 0xFF))
    }

    @Test
    fun `dark theme lightens the colour and puts dark text on it`() {
        val palette = brandPalette("#00695C", dark = true)!!
        assertTrue(luma(palette.primary) > luma(0x00695C))
        assertTrue(luma(palette.onPrimary) < luma(palette.primary))
        assertTrue(luma(palette.primaryContainer) < luma(palette.onPrimaryContainer))
    }

    @Test
    fun `derived colours are always opaque`() {
        for (dark in listOf(false, true)) {
            val palette = brandPalette("#C62828", dark)!!
            for (color in listOf(palette.primary, palette.onPrimary, palette.primaryContainer, palette.onPrimaryContainer)) {
                assertEquals(0xFF, color ushr 24)
            }
        }
    }
}
