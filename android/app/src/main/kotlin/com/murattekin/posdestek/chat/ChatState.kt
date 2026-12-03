package com.murattekin.posdestek.chat

import com.murattekin.posdestek.data.Approval
import com.murattekin.posdestek.data.ServerEvent

/** Sohbet ekranında alt alta dizilen öğeler. */
sealed interface ChatItem {
    data class User(val text: String) : ChatItem
    data class Agent(val text: String) : ChatItem

    /** Sunucunun sabit uyarısı (mesajdaki kart numarası gizlendi). */
    data class Notice(val text: String) : ChatItem

    /** İade talebi: insan onayı bekliyor, onaylandı ya da reddedildi. */
    data class ApprovalCard(val approval: Approval) : ChatItem
    data class TicketCard(val ticketId: String, val priority: String) : ChatItem

    /** Yanıt alınamadı; [retryText] yeniden gönderilecek mesajdır. */
    data class Failure(val message: String, val retryText: String) : ChatItem
}

/** Henüz bitmemiş yanıt. Bitince içeriği [ChatState.items] listesine taşınır. */
data class PendingReply(
    val userText: String,
    val text: String = "",
    /** Ajanın o an yaptığı iş ("İşlemleriniz inceleniyor"); metin akmaya başlayınca gösterilmez. */
    val activity: String? = null,
    val notice: String? = null,
    /** Yanıt sırasında açılan iade talebi ve destek kaydı kartları; yanıt metninin altında durur. */
    val cards: List<ChatItem> = emptyList(),
)

data class ChatState(val items: List<ChatItem> = emptyList(), val reply: PendingReply? = null) {
    val hasPendingApproval: Boolean
        get() = (items + reply?.cards.orEmpty()).any { it is ChatItem.ApprovalCard && it.approval.status == Approval.PENDING }
}

/** Kullanıcı mesaj gönderdi. Yanıtsız kalmış eski mesajın "yeniden gönder" seçeneği kalkar. */
fun ChatState.sent(text: String): ChatState =
    copy(items = items.filterNot { it is ChatItem.Failure } + ChatItem.User(text), reply = PendingReply(text))

/** Yanıtı alınamayan son mesaj yeniden gönderiliyor; mesaj balonu ikinci kez eklenmez. */
fun ChatState.retried(): ChatState {
    val failure = items.lastOrNull() as? ChatItem.Failure ?: return this
    return copy(items = items.dropLast(1), reply = PendingReply(failure.retryText))
}

/** Sunucudan gelen olayı duruma işler. Yanıt beklenmiyorken gelen olay yok sayılır. */
fun ChatState.reduce(event: ServerEvent): ChatState {
    val reply = reply ?: return this
    return when (event) {
        is ServerEvent.Notice -> copy(reply = reply.copy(notice = event.text))
        is ServerEvent.Tool -> copy(reply = reply.copy(activity = event.label))
        is ServerEvent.Delta -> copy(reply = reply.copy(text = reply.text + event.text))
        ServerEvent.Reset -> copy(reply = reply.copy(text = ""))
        is ServerEvent.ApprovalOpened -> copy(reply = reply.copy(cards = reply.cards + ChatItem.ApprovalCard(event.approval)))
        is ServerEvent.TicketOpened ->
            copy(reply = reply.copy(cards = reply.cards + ChatItem.TicketCard(event.ticketId, event.priority)))
        is ServerEvent.Final -> {
            // Sunucu uyarıyı kesin metnin başına da ekler; uyarı ayrı bir öğe olarak gösterildiği için metinden çıkarılır.
            val answer = if (reply.notice == null) event.text else event.text.removePrefix(reply.notice).trimStart()
            val notice = listOfNotNull(reply.notice?.let(ChatItem::Notice))
            copy(items = items + notice + ChatItem.Agent(answer) + reply.cards, reply = null)
        }
        is ServerEvent.Error -> failed(event.message)
    }
}

/** Yanıt alınamadı (sunucu hatası ya da bağlantı kesildi). Açılmış kartlar kalır: kayıtlar sunucuda oluştu. */
fun ChatState.failed(message: String): ChatState {
    val reply = reply ?: return this
    return copy(items = items + reply.cards + ChatItem.Failure(message, reply.userText), reply = null)
}

/** İade taleplerinin güncel durumunu kartlara işler. */
fun ChatState.withApprovals(latest: List<Approval>): ChatState {
    val byId = latest.associateBy { it.requestId }
    fun refresh(item: ChatItem) =
        if (item is ChatItem.ApprovalCard) ChatItem.ApprovalCard(byId[item.approval.requestId] ?: item.approval) else item
    return copy(items = items.map(::refresh), reply = reply?.copy(cards = reply.cards.map(::refresh)))
}
