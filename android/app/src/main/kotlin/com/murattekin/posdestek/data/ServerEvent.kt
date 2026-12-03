package com.murattekin.posdestek.data

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.json.Json
import okio.BufferedSource

/** Yanıt akışındaki olaylar. Sunucu tarafındaki tanım: `src/posagent/server.py`. */
sealed interface ServerEvent {
    /** Yanıttan bağımsız sabit uyarı (mesajdaki kart numarası gizlendi). */
    data class Notice(val text: String) : ServerEvent

    /** Ajan bir sisteme bakıyor; [label] ekranda gösterilecek metin. */
    data class Tool(val label: String) : ServerEvent

    /** Yanıtın yeni parçası. */
    data class Delta(val text: String) : ServerEvent

    /** O ana kadar gelen [Delta] metni yanıt değildi (ajan araca geçti); silinmeli. */
    data object Reset : ServerEvent

    /** İade talebi açıldı, insan onayı bekliyor. */
    data class ApprovalOpened(val approval: Approval) : ServerEvent

    data class TicketOpened(val ticketId: String, val priority: String) : ServerEvent

    /** Yanıtın kesin metni; akan metnin yerine geçer. */
    data class Final(val text: String) : ServerEvent

    /** Yanıt üretilemedi; mesaj yeniden gönderilebilir. */
    data class Error(val message: String) : ServerEvent
}

internal val json = Json { ignoreUnknownKeys = true }

@Serializable
private class TextPayload(val text: String)

@Serializable
private class ToolPayload(val label: String)

@Serializable
private class TicketPayload(@SerialName("ticket_id") val ticketId: String, val priority: String)

@Serializable
private class ErrorPayload(val message: String)

/** Tanınmayan olay adı ya da bozuk veri `null` döner: istemci, sunucuya eklenen yeni olaylarda bozulmaz. */
internal fun parseServerEvent(name: String, data: String): ServerEvent? = try {
    when (name) {
        "notice" -> ServerEvent.Notice(json.decodeFromString<TextPayload>(data).text)
        "tool" -> ServerEvent.Tool(json.decodeFromString<ToolPayload>(data).label)
        "delta" -> ServerEvent.Delta(json.decodeFromString<TextPayload>(data).text)
        "reset" -> ServerEvent.Reset
        "approval" -> ServerEvent.ApprovalOpened(json.decodeFromString<Approval>(data))
        "ticket" -> json.decodeFromString<TicketPayload>(data).let { ServerEvent.TicketOpened(it.ticketId, it.priority) }
        "final" -> ServerEvent.Final(json.decodeFromString<TextPayload>(data).text)
        "error" -> ServerEvent.Error(json.decodeFromString<ErrorPayload>(data).message)
        else -> null
    }
} catch (_: SerializationException) {
    null
}

/**
 * SSE gövdesini olaylara çevirir: `event:` satırı ad, `data:` satırı JSON, boş satır olayın sonu.
 *
 * Satır satır okunur; ağdan yarım gelen satır (ya da ortasından bölünmüş bir UTF-8 karakteri)
 * tamamlanana kadar okuma bekler. Bağlantı olayın ortasında koparsa yarım olay atılır.
 */
fun BufferedSource.serverEvents(): Sequence<ServerEvent> = sequence {
    var name: String? = null
    val data = StringBuilder()
    while (true) {
        val line = readUtf8Line() ?: break
        when {
            line.isEmpty() -> {
                name?.let { parseServerEvent(it, data.toString()) }?.let { yield(it) }
                name = null
                data.clear()
            }
            line.startsWith("event:") -> name = line.removePrefix("event:").trim()
            line.startsWith("data:") -> {
                if (data.isNotEmpty()) data.append('\n')
                data.append(line.removePrefix("data:").removePrefix(" "))
            }
        }
    }
}
