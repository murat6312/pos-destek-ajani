package com.murattekin.posdestek.data

import okio.Buffer
import okio.Source
import okio.Timeout
import okio.buffer
import org.junit.Assert.assertEquals
import org.junit.Test

/** Sunucunun yazdığı biçimde (bkz. `server.py`, `_sse`) bir yanıt akışı. */
private val REPLY = """
    event: delta
    data: {"text": "Bakıyorum"}

    event: reset
    data: {}

    event: tool
    data: {"name": "list_transactions", "label": "İşlemleriniz inceleniyor"}

    event: delta
    data: {"text": "Bu satışı "}

    event: delta
    data: {"text": "buldum.\n\n- Tutar: 1.250,00 TL"}

    event: final
    data: {"text": "Bu satışı buldum.\n\n- Tutar: 1.250,00 TL", "stop_reason": "end_turn", "tools": ["list_transactions"], "cost_usd": 0.00141957, "duration_ms": 6787}
""".trimIndent() + "\n\n"

private val REPLY_EVENTS = listOf(
    ServerEvent.Delta("Bakıyorum"),
    ServerEvent.Reset,
    ServerEvent.Tool("İşlemleriniz inceleniyor"),
    ServerEvent.Delta("Bu satışı "),
    ServerEvent.Delta("buldum.\n\n- Tutar: 1.250,00 TL"),
    ServerEvent.Final("Bu satışı buldum.\n\n- Tutar: 1.250,00 TL"),
)

/** Baytları birkaçar birkaçar veren kaynak: ağdan parça parça gelen yanıtı taklit eder. */
private class TrickleSource(text: String, private val step: Long) : Source {
    private val data = Buffer().writeUtf8(text)

    override fun read(sink: Buffer, byteCount: Long): Long =
        if (data.exhausted()) -1 else data.read(sink, minOf(step, byteCount))

    override fun timeout(): Timeout = Timeout.NONE

    override fun close() = Unit
}

private fun events(body: String): List<ServerEvent> = Buffer().writeUtf8(body).serverEvents().toList()

class ServerEventTest {

    @Test
    fun `a whole reply is read in order`() {
        assertEquals(REPLY_EVENTS, events(REPLY))
    }

    @Test
    fun `bytes arriving in small pieces produce the same events`() {
        // 1, 2 ve 3 baytlık adımlar satırları da iki baytlık Türkçe harfleri de ortasından böler.
        for (step in listOf(1L, 2L, 3L, 7L)) {
            assertEquals("adım $step", REPLY_EVENTS, TrickleSource(REPLY, step).buffer().serverEvents().toList())
        }
    }

    @Test
    fun `an event cut off by a dropped connection is not delivered`() {
        val cut = "event: delta\ndata: {\"text\": \"Tamam\"}\n\nevent: delta\ndata: {\"text\": \"yarım kal"
        assertEquals(listOf(ServerEvent.Delta("Tamam")), events(cut))

        val withoutBlankLine = "event: delta\ndata: {\"text\": \"Tamam\"}\n"
        assertEquals(emptyList<ServerEvent>(), events(withoutBlankLine))
    }

    @Test
    fun `notice, approval, ticket and error carry their fields`() {
        val body = """
            event: notice
            data: {"text": "Kart numarası gizlendi."}

            event: approval
            data: {"request_id": "RR000001", "transaction_id": "TX00010253", "amount_tl": 400.0, "status": "PENDING_APPROVAL"}

            event: ticket
            data: {"ticket_id": "TK000001", "priority": "HIGH"}

            event: error
            data: {"message": "Yanıt üretilemedi."}
        """.trimIndent() + "\n\n"

        assertEquals(
            listOf(
                ServerEvent.Notice("Kart numarası gizlendi."),
                ServerEvent.ApprovalOpened(Approval("RR000001", "TX00010253", 400.0, Approval.PENDING)),
                ServerEvent.TicketOpened("TK000001", "HIGH"),
                ServerEvent.Error("Yanıt üretilemedi."),
            ),
            events(body),
        )
    }

    @Test
    fun `unknown events and broken payloads are skipped`() {
        val body = """
            event: typing
            data: {"since": 3}

            event: delta
            data: {"metin": "alan adı yanlış"}

            event: delta
            data: bu JSON değil

            : açıklama satırı

            event: delta
            data: {"text": "Merhaba", "yeni_alan": true}
        """.trimIndent() + "\n\n"

        assertEquals(listOf(ServerEvent.Delta("Merhaba")), events(body))
    }
}
