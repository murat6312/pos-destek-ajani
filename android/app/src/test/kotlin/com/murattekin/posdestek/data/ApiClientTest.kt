package com.murattekin.posdestek.data

import kotlinx.coroutines.CoroutineStart
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import okhttp3.mockwebserver.MockResponse
import okhttp3.mockwebserver.MockWebServer
import okhttp3.mockwebserver.SocketPolicy
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Before
import org.junit.Test

/** İstemcinin gerçek HTTP üzerinden davranışı; sunucunun yerinde hazır yanıt veren bir sahte sunucu var. */
class ApiClientTest {
    private val server = MockWebServer()
    private val api = ApiClient()
    private lateinit var config: ServerConfig

    @Before
    fun start() {
        server.start()
        config = ServerConfig(server.url("/").toString(), token = "")
    }

    @After
    fun stop() = server.shutdown()

    private fun sse(vararg events: Pair<String, String>): MockResponse = MockResponse()
        .setHeader("Content-Type", "text/event-stream")
        .setBody(events.joinToString("") { (name, data) -> "event: $name\ndata: $data\n\n" })

    @Test
    fun `merchant list is fetched, with the access token only when one is set`() = runBlocking {
        val body = """[{"id": "M0001", "name": "Yıldız Market", "sector": "market", "city": "İzmir"}]"""
        server.enqueue(MockResponse().setBody(body))
        server.enqueue(MockResponse().setBody(body))

        assertEquals(listOf(Merchant("M0001", "Yıldız Market", "market", "İzmir")), api.merchants(config))
        val plain = server.takeRequest()
        assertEquals("/api/merchants", plain.path)
        assertNull(plain.getHeader("Authorization"))

        api.merchants(config.copy(token = " gizli-deger-123 "))
        assertEquals("Bearer gizli-deger-123", server.takeRequest().getHeader("Authorization"))
    }

    @Test
    fun `session is opened for the chosen merchant`() = runBlocking {
        server.enqueue(
            MockResponse().setResponseCode(201).setBody(
                """{"session_id": "20261203-M0001-ab12", "merchant": {"id": "M0001", "name": "Yıldız Market"},
                    "firm": {"name": "Örnek Ödeme", "support_phone": "0850 000 00 00", "support_hours": "Hafta içi 09:00-18:00"}}""",
            ),
        )

        val session = api.openSession(config, "M0001")

        assertEquals("20261203-M0001-ab12", session.id)
        assertEquals("Yıldız Market", session.merchant.name)
        assertEquals(Firm("Örnek Ödeme", "0850 000 00 00", "Hafta içi 09:00-18:00"), session.firm)
        val request = server.takeRequest()
        assertEquals("POST /api/sessions HTTP/1.1", request.requestLine)
        assertEquals("""{"merchant_id":"M0001"}""", request.body.readUtf8())
    }

    @Test
    fun `firm look is read from the server`() = runBlocking {
        server.enqueue(
            MockResponse().setBody(
                """{"name": "Misal Ödeme", "support_phone": "0850 222 22 22",
                    "support_hours": "Hafta içi 08:30-19:00, cumartesi 09:00-14:00", "support_phone_hours": "Hafta içi 09:00-18:00",
                    "branding": {"primary_color": "#00695C", "welcome": "Merhaba", "quick_replies": ["Gün sonu alamıyorum"]},
                    "ileride_eklenecek_alan": true}""",
            ),
        )

        val firm = api.firm(config)

        assertEquals("/api/firm", server.takeRequest().path)
        assertEquals("Misal Ödeme", firm.name)
        assertEquals(Branding("#00695C", "Merhaba", listOf("Gün sonu alamıyorum")), firm.branding)
        // Telefon numarasının yanında telefon hattının saatleri gösterilir.
        assertEquals("Hafta içi 09:00-18:00", firm.phoneHours)
    }

    @Test
    fun `firm without look settings falls back to the app's defaults`() = runBlocking {
        // Görünüm bölümünü hiç göndermeyen eski sunucu ve boş gönderen yeni sunucu aynı sonucu verir.
        val bare = """{"name": "Örnek Ödeme", "support_phone": "0850 000 00 00", "support_hours": "Hafta içi 09:00-18:00"}"""
        val empty = bare.dropLast(1) +
            """, "support_phone_hours": "", "branding": {"primary_color": "", "welcome": "", "quick_replies": []}}"""
        for (body in listOf(bare, empty)) {
            server.enqueue(MockResponse().setBody(body))
            val firm = api.firm(config)
            assertEquals(Branding(), firm.branding)
            assertEquals("Hafta içi 09:00-18:00", firm.phoneHours)
        }
    }

    @Test
    fun `rejected request carries the server's explanation`() = runBlocking {
        server.enqueue(MockResponse().setResponseCode(401).setBody("""{"detail": "Erişim anahtarı eksik ya da hatalı"}"""))
        server.enqueue(MockResponse().setResponseCode(422).setBody("""{"detail": [{"loc": ["body", "text"], "msg": "too long"}]}"""))
        server.enqueue(MockResponse().setResponseCode(502).setBody("<html>Bad Gateway</html>"))

        val denied = failure { api.merchants(config) }
        assertEquals(401, denied.status)
        assertEquals("Erişim anahtarı eksik ya da hatalı", denied.message)

        // Açıklama düz metin değilse ya da gövde JSON değilse genel bir metin kullanılır.
        assertEquals("Sunucu isteği kabul etmedi (422).", failure { api.merchants(config) }.message)
        assertEquals("Sunucu isteği kabul etmedi (502).", failure { api.merchants(config) }.message)
    }

    @Test
    fun `reply events are delivered in order`() = runBlocking {
        server.enqueue(
            sse(
                "tool" to """{"name": "create_refund_request", "label": "İade talebi oluşturuluyor"}""",
                "approval" to """{"request_id": "RR000001", "transaction_id": "TX00010253", "amount_tl": 1250.0, "status": "PENDING_APPROVAL"}""",
                "delta" to """{"text": "Talebiniz "}""",
                "final" to """{"text": "Talebiniz oluşturuldu.", "stop_reason": "end_turn", "tools": [], "cost_usd": 0.0004, "duration_ms": 3468}""",
            ),
        )

        val events = api.sendMessage(config, "oturum-1", "Evet, iade edin.").toList()

        assertEquals(
            listOf(
                ServerEvent.Tool("İade talebi oluşturuluyor"),
                ServerEvent.ApprovalOpened(Approval("RR000001", "TX00010253", 1250.0, Approval.PENDING)),
                ServerEvent.Delta("Talebiniz "),
                ServerEvent.Final("Talebiniz oluşturuldu."),
            ),
            events,
        )
        val request = server.takeRequest()
        assertEquals("/api/sessions/oturum-1/messages", request.path)
        assertEquals("""{"text":"Evet, iade edin."}""", request.body.readUtf8())
    }

    @Test
    fun `stream that ends without a final event is an error`() = runBlocking {
        server.enqueue(sse("delta" to """{"text": "Yarım kalan"}"""))
        val seen = mutableListOf<ServerEvent>()
        try {
            api.sendMessage(config, "oturum-1", "Merhaba").collect { seen += it }
            fail("akış hatasız bitti")
        } catch (_: StreamInterruptedException) {
            assertEquals(listOf<ServerEvent>(ServerEvent.Delta("Yarım kalan")), seen)
        }
    }

    @Test
    fun `expired session is reported before any event`() = runBlocking {
        server.enqueue(MockResponse().setResponseCode(404).setBody("""{"detail": "Oturum bulunamadı ya da süresi doldu"}"""))
        try {
            api.sendMessage(config, "eski-oturum", "Merhaba").toList()
            fail("hata bekleniyordu")
        } catch (e: ApiException) {
            assertEquals(404, e.status)
        }
    }

    @Test
    fun `cancelling the collector stops a reply that is still waiting`() = runBlocking {
        // Sunucu bağlantıyı kabul edip hiç yanıt vermez: okuma zaman aşımı (120 sn) beklenmeden çıkılmalı.
        server.enqueue(MockResponse().setSocketPolicy(SocketPolicy.NO_RESPONSE))
        val collecting = launch(start = CoroutineStart.UNDISPATCHED) {
            api.sendMessage(config, "oturum-1", "Merhaba").collect { }
        }
        server.takeRequest()

        withTimeout(5_000) { collecting.cancelAndJoin() }
        assertTrue(collecting.isCancelled)
    }

    private suspend fun failure(block: suspend () -> Unit): ApiException = try {
        block()
        throw AssertionError("hata bekleniyordu")
    } catch (e: ApiException) {
        e
    }
}
