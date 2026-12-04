package com.murattekin.posdestek

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.murattekin.posdestek.chat.ChatItem
import com.murattekin.posdestek.chat.ChatState
import com.murattekin.posdestek.chat.failed
import com.murattekin.posdestek.chat.reduce
import com.murattekin.posdestek.chat.retried
import com.murattekin.posdestek.chat.sent
import com.murattekin.posdestek.chat.withApprovals
import com.murattekin.posdestek.data.ApiClient
import com.murattekin.posdestek.data.ApiException
import com.murattekin.posdestek.data.Firm
import com.murattekin.posdestek.data.Merchant
import com.murattekin.posdestek.data.ServerConfig
import com.murattekin.posdestek.data.ServerEvent
import com.murattekin.posdestek.data.Session
import com.murattekin.posdestek.data.SettingsStore
import com.murattekin.posdestek.data.StreamInterruptedException
import java.io.IOException
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

sealed interface MerchantList {
    data object Loading : MerchantList
    data class Failed(val message: String) : MerchantList
    data class Loaded(val merchants: List<Merchant>) : MerchantList
}

/** Uygulamanın bütün ekran durumu. [session] yoksa işyeri seçimi, varsa sohbet gösterilir. */
data class AppState(
    val config: ServerConfig,
    val merchants: MerchantList = MerchantList.Loading,
    /** Servisin firması; görünümü belirler. Öğrenilene kadar (ya da eski sunucuda) uygulamanın varsayılanı kullanılır. */
    val firm: Firm? = null,
    /** Oturumu açılmakta olan işyeri. */
    val openingMerchantId: String? = null,
    val openError: String? = null,
    val session: Session? = null,
    val chat: ChatState = ChatState(),
)

class AppViewModel(application: Application) : AndroidViewModel(application) {
    private val settings = SettingsStore(application)
    private val api = ApiClient()

    private val _state = MutableStateFlow(AppState(config = settings.load()))
    val state: StateFlow<AppState> = _state.asStateFlow()

    private var loadJob: Job? = null
    private var replyJob: Job? = null
    private var pollJob: Job? = null

    init {
        loadMerchants()
    }

    fun loadMerchants() {
        loadJob?.cancel()
        _state.update { it.copy(merchants = MerchantList.Loading, openError = null) }
        loadJob = viewModelScope.launch {
            val config = state.value.config
            val result = request { api.merchants(config) }
            // Firma bilgisi yalnızca görünüm içindir; alınamazsa liste yine gösterilir.
            val firm = if (result.isSuccess) request { api.firm(config) }.getOrNull() else null
            _state.update { state ->
                state.copy(
                    merchants = result.fold({ MerchantList.Loaded(it) }, { MerchantList.Failed(it.userMessage()) }),
                    firm = firm,
                )
            }
        }
    }

    fun saveConfig(config: ServerConfig) {
        val cleaned = ServerConfig(config.baseUrl.trim().ifEmpty { ServerConfig.DEFAULT_URL }, config.token.trim())
        settings.save(cleaned)
        _state.update { it.copy(config = cleaned) }
        loadMerchants()
    }

    fun openSession(merchantId: String) {
        if (state.value.openingMerchantId != null) return
        _state.update { it.copy(openingMerchantId = merchantId, openError = null) }
        viewModelScope.launch {
            val result = request { api.openSession(state.value.config, merchantId) }
            _state.update { state ->
                result.fold(
                    { state.copy(openingMerchantId = null, session = it, firm = it.firm, chat = ChatState()) },
                    { state.copy(openingMerchantId = null, openError = it.userMessage()) },
                )
            }
        }
    }

    fun leaveSession() {
        replyJob?.cancel()
        pollJob?.cancel()
        _state.update { it.copy(session = null, chat = ChatState()) }
    }

    /** Aynı işyeri için temiz bir oturum açar; sunucudaki konuşma geçmişi de sıfırlanır. */
    fun newChat() {
        val merchantId = state.value.session?.merchant?.id ?: return
        leaveSession()
        openSession(merchantId)
    }

    fun send(text: String) {
        val message = text.trim()
        if (message.isEmpty() || state.value.chat.reply != null) return
        _state.update { it.copy(chat = it.chat.sent(message)) }
        streamReply(message)
    }

    fun retry() {
        val chat = state.value.chat
        val failure = chat.items.lastOrNull() as? ChatItem.Failure ?: return
        if (chat.reply != null) return
        _state.update { it.copy(chat = it.chat.retried()) }
        streamReply(failure.retryText)
    }

    private fun streamReply(text: String) {
        val config = state.value.config
        val session = state.value.session ?: return
        replyJob = viewModelScope.launch {
            val result = request {
                api.sendMessage(config, session.id, text).collect { event ->
                    _state.update { it.copy(chat = it.chat.reduce(event)) }
                    if (event is ServerEvent.ApprovalOpened) pollApprovals(config, session)
                }
            }
            result.onFailure { error ->
                // Sunucu yeniden başladıysa oturum silinmiştir; aynı mesajı yeniden göndermek işe yaramaz.
                val sessionGone = error is ApiException && error.status == 404
                val message = if (sessionGone) text(R.string.error_session_gone) else error.userMessage()
                _state.update { it.copy(chat = it.chat.failed(message)) }
            }
        }
    }

    /** Onay bekleyen iade talebi kaldıkça durumunu yoklar; hepsi sonuçlanınca durur. */
    private fun pollApprovals(config: ServerConfig, session: Session) {
        if (pollJob?.isActive == true) return
        pollJob = viewModelScope.launch {
            while (state.value.chat.hasPendingApproval) {
                delay(APPROVAL_POLL_MS)
                // Yoklama başarısız olursa bir sonraki turda yeniden denenir.
                request { api.approvals(config, session.id) }
                    .onSuccess { latest -> _state.update { it.copy(chat = it.chat.withApprovals(latest)) } }
            }
        }
    }

    /** Ağ ve sunucu hatalarını yakalar; coroutine iptali olduğu gibi geçer. */
    private suspend fun <T> request(block: suspend () -> T): Result<T> = try {
        Result.success(block())
    } catch (e: IOException) {
        Result.failure(e)
    } catch (e: IllegalArgumentException) { // geçersiz adres ya da çözülemeyen yanıt
        Result.failure(e)
    }

    private fun Throwable.userMessage(): String = when (this) {
        is ApiException -> message ?: text(R.string.error_invalid)
        is StreamInterruptedException -> text(R.string.error_interrupted)
        is IOException -> text(R.string.error_unreachable)
        else -> text(R.string.error_invalid)
    }

    private fun text(id: Int): String = getApplication<Application>().getString(id)

    private companion object {
        const val APPROVAL_POLL_MS = 3_000L
    }
}
