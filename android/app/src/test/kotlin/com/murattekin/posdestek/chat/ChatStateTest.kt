package com.murattekin.posdestek.chat

import com.murattekin.posdestek.data.Approval
import com.murattekin.posdestek.data.ServerEvent
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

private fun ChatState.receive(vararg events: ServerEvent): ChatState = events.fold(this) { state, event -> state.reduce(event) }

private val PENDING = Approval("RR000001", "TX00010253", 400.0, Approval.PENDING)

class ChatStateTest {

    @Test
    fun `text streamed before a tool call is discarded and the final text wins`() {
        var chat = ChatState().sent("Sabahki satışı iade edin.")
        assertEquals(PendingReply(userText = "Sabahki satışı iade edin."), chat.reply)

        chat = chat.receive(ServerEvent.Delta("Bakı"), ServerEvent.Delta("yorum."))
        assertEquals("Bakıyorum.", chat.reply?.text)

        chat = chat.receive(ServerEvent.Reset, ServerEvent.Tool("İşlemleriniz inceleniyor"))
        assertEquals("", chat.reply?.text)
        assertEquals("İşlemleriniz inceleniyor", chat.reply?.activity)

        chat = chat.receive(ServerEvent.Delta("Satışı bul"), ServerEvent.Final("Satışı buldum."))
        assertNull(chat.reply)
        assertEquals(listOf(ChatItem.User("Sabahki satışı iade edin."), ChatItem.Agent("Satışı buldum.")), chat.items)
    }

    @Test
    fun `approval card sits below the reply and follows the decision`() {
        var chat = ChatState().sent("Onaylıyorum.").receive(ServerEvent.ApprovalOpened(PENDING))
        assertTrue(chat.hasPendingApproval) // yanıt bitmeden de yoklama başlayabilir

        chat = chat.receive(ServerEvent.Final("Talebiniz oluşturuldu."))
        assertEquals(
            listOf(ChatItem.User("Onaylıyorum."), ChatItem.Agent("Talebiniz oluşturuldu."), ChatItem.ApprovalCard(PENDING)),
            chat.items,
        )

        chat = chat.withApprovals(listOf(PENDING)) // yetkili henüz karar vermedi
        assertTrue(chat.hasPendingApproval)

        val approved = PENDING.copy(status = Approval.APPROVED)
        chat = chat.withApprovals(listOf(approved))
        assertEquals(ChatItem.ApprovalCard(approved), chat.items.last())
        assertFalse(chat.hasPendingApproval)
    }

    @Test
    fun `ticket card is kept with the reply`() {
        val chat = ChatState().sent("Cihazım kilitlendi.")
            .receive(ServerEvent.TicketOpened("TK000001", "HIGH"), ServerEvent.Final("Kaydınız açıldı."))
        assertEquals(listOf(ChatItem.Agent("Kaydınız açıldı."), ChatItem.TicketCard("TK000001", "HIGH")), chat.items.drop(1))
    }

    @Test
    fun `failed reply can be resent without repeating the message`() {
        var chat = ChatState().sent("Merhaba").receive(ServerEvent.Delta("Mer"), ServerEvent.Error("Yanıt üretilemedi."))
        assertNull(chat.reply)
        assertEquals(listOf(ChatItem.User("Merhaba"), ChatItem.Failure("Yanıt üretilemedi.", retryText = "Merhaba")), chat.items)

        chat = chat.retried()
        assertEquals(listOf<ChatItem>(ChatItem.User("Merhaba")), chat.items)
        assertEquals(PendingReply(userText = "Merhaba"), chat.reply)

        // Bağlantı hatası da aynı yoldan geçer.
        chat = chat.failed("Sunucuya ulaşılamadı.")
        assertEquals(ChatItem.Failure("Sunucuya ulaşılamadı.", retryText = "Merhaba"), chat.items.last())

        // Yeniden göndermek yerine yeni mesaj yazılırsa eski hata satırı kalkar.
        chat = chat.sent("Orada mısınız?")
        assertEquals(listOf<ChatItem>(ChatItem.User("Merhaba"), ChatItem.User("Orada mısınız?")), chat.items)
    }

    @Test
    fun `card number notice is shown once, above the reply`() {
        val notice = "Güvenliğiniz için mesajınızdaki kart numarası gizlendi."
        var chat = ChatState().sent("Kart numarası 4111 1111 1111 1111").receive(ServerEvent.Notice(notice))
        assertEquals(notice, chat.reply?.notice)

        chat = chat.receive(ServerEvent.Delta("Saat ve tutar yeterli."), ServerEvent.Final("$notice\n\nSaat ve tutar yeterli."))
        assertEquals(listOf(ChatItem.Notice(notice), ChatItem.Agent("Saat ve tutar yeterli.")), chat.items.drop(1))
    }

    @Test
    fun `events are ignored when no reply is awaited`() {
        val chat = ChatState(items = listOf(ChatItem.Agent("Merhaba")))
        assertEquals(chat, chat.receive(ServerEvent.Delta("geç kalan parça"), ServerEvent.Final("geç kalan yanıt")))
        assertEquals(chat, chat.failed("hata"))
        assertEquals(chat, chat.retried())
    }
}
