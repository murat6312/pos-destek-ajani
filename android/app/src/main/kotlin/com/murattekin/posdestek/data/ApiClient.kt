package com.murattekin.posdestek.data

import java.io.IOException
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.ensureActive
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOn
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonPrimitive
import okhttp3.Call
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import okhttp3.Response

/** Sunucu isteği reddetti. [message] sunucunun Türkçe açıklamasıdır (varsa). */
class ApiException(val status: Int, message: String) : IOException(message)

/** Yanıt akışı `final` ya da `error` olayı gelmeden bitti. */
class StreamInterruptedException : IOException("Yanıt akışı yarıda kesildi")

/** Ajan servisinin uçları. Adres ayarlardan değişebildiği için her çağrıda verilir. */
class ApiClient(private val http: OkHttpClient = OkHttpClient()) {

    // Model araç çağırırken akışta uzun sessizlikler olur; okuma zaman aşımı buna göre geniş tutulur.
    private val streamingHttp = http.newBuilder().readTimeout(120, TimeUnit.SECONDS).build()

    /** Servisin hangi firma için çalıştığı: ad, destek bilgileri ve görünüm. */
    suspend fun firm(config: ServerConfig): Firm =
        http.fetch(config.request("/api/firm")) { json.decodeFromString(it.bodyText()) }

    suspend fun merchants(config: ServerConfig): List<Merchant> =
        http.fetch(config.request("/api/merchants")) { json.decodeFromString(it.bodyText()) }

    suspend fun openSession(config: ServerConfig, merchantId: String): Session =
        http.fetch(config.request("/api/sessions", SessionIn(merchantId))) { json.decodeFromString(it.bodyText()) }

    suspend fun approvals(config: ServerConfig, sessionId: String): List<Approval> =
        http.fetch(config.request("/api/sessions/$sessionId/approvals")) { json.decodeFromString(it.bodyText()) }

    /**
     * Mesajı gönderir; yanıt olayları geldikçe yayımlanır. Akış [ServerEvent.Final] ya da
     * [ServerEvent.Error] ile biter; ikisi de gelmeden kesilirse [StreamInterruptedException] atar.
     */
    fun sendMessage(config: ServerConfig, sessionId: String, text: String): Flow<ServerEvent> = flow {
        val request = config.request("/api/sessions/$sessionId/messages", MessageIn(text))
        streamingHttp.newCall(request).executeCancellable { response ->
            var finished = false
            for (event in response.checked().body!!.source().serverEvents()) {
                emit(event)
                finished = finished || event is ServerEvent.Final || event is ServerEvent.Error
            }
            if (!finished) throw StreamInterruptedException()
        }
    }.flowOn(Dispatchers.IO)
}

@Serializable
private class SessionIn(@SerialName("merchant_id") val merchantId: String)

@Serializable
private class MessageIn(val text: String)

@Serializable
private class ErrorBody(val detail: JsonElement? = null)

private val JSON_MEDIA_TYPE = "application/json; charset=utf-8".toMediaType()

/** Geçersiz adres ya da başlığa yazılamayan anahtar [IllegalArgumentException] atar. */
private inline fun <reified T> ServerConfig.request(path: String, body: T): Request =
    requestBuilder(path).post(json.encodeToString(body).toRequestBody(JSON_MEDIA_TYPE)).build()

private fun ServerConfig.request(path: String): Request = requestBuilder(path).build()

private fun ServerConfig.requestBuilder(path: String): Request.Builder {
    val builder = Request.Builder().url(baseUrl.trim().trimEnd('/') + path)
    if (token.isNotBlank()) builder.header("Authorization", "Bearer ${token.trim()}")
    return builder
}

private suspend fun <T> OkHttpClient.fetch(request: Request, read: (Response) -> T): T =
    withContext(Dispatchers.IO) { newCall(request).executeCancellable { read(it.checked()) } }

/**
 * İsteği bulunduğu iş parçacığında çalıştırır. Soket okuması coroutine iptalini görmez; bu yüzden
 * bekleyen coroutine iptal edilince çağrıyı kesen bir gözcü başlatılır. Çağrı olağan biçimde
 * bittiğinde de gözcü çalışır; bitmiş çağrıda `cancel` etkisizdir.
 */
private suspend fun <T> Call.executeCancellable(read: suspend (Response) -> T): T = coroutineScope {
    val call = this@executeCancellable
    val watcher = launch {
        try {
            awaitCancellation()
        } finally {
            call.cancel()
        }
    }
    try {
        call.execute().use { read(it) }
    } catch (e: IOException) {
        ensureActive() // gözcünün kestiği okuma ağ hatası değil, iptaldir
        throw e
    } finally {
        watcher.cancel()
    }
}

private fun Response.checked(): Response {
    if (isSuccessful) return this
    val detail = try {
        (json.decodeFromString<ErrorBody>(bodyText()).detail as? JsonPrimitive)?.content
    } catch (_: SerializationException) {
        null
    }
    throw ApiException(code, detail ?: "Sunucu isteği kabul etmedi ($code).")
}

private fun Response.bodyText(): String = body?.string().orEmpty()
