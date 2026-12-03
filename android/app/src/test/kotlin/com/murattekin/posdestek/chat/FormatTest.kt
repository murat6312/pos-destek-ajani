package com.murattekin.posdestek.chat

import org.junit.Assert.assertEquals
import org.junit.Test

class FormatTest {

    @Test
    fun `amounts are written the Turkish way`() {
        assertEquals("400,00 TL", formatTl(400.0))
        assertEquals("1.250,00 TL", formatTl(1250.0))
        assertEquals("21.593,50 TL", formatTl(21593.5))
    }
}
