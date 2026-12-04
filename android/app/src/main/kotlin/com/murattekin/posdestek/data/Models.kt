package com.murattekin.posdestek.data

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** Servisin adresi ve (varsa) erişim anahtarı. Ayarlar ekranından değişir. */
data class ServerConfig(val baseUrl: String, val token: String) {
    companion object {
        /** Emülatörden bakınca geliştirme bilgisayarı. */
        const val DEFAULT_URL = "http://10.0.2.2:8200"
    }
}

@Serializable
data class Merchant(val id: String, val name: String, val sector: String = "", val city: String = "")

/** Firmaya göre değişen görünüm. Boş alanlar uygulamanın varsayılanıdır; eski sunucu bu bölümü göndermez. */
@Serializable
data class Branding(
    /** "#RRGGBB" */
    @SerialName("primary_color") val primaryColor: String = "",
    val welcome: String = "",
    @SerialName("quick_replies") val quickReplies: List<String> = emptyList(),
)

@Serializable
data class Firm(
    val name: String,
    @SerialName("support_phone") val supportPhone: String,
    @SerialName("support_hours") val supportHours: String,
    /** Telefon hattı yazılı destekten farklı saatlerde çalışıyorsa o saatler. */
    @SerialName("support_phone_hours") val supportPhoneHours: String = "",
    val branding: Branding = Branding(),
) {
    /** Telefon numarasının yanında gösterilecek saatler. */
    val phoneHours: String get() = supportPhoneHours.ifBlank { supportHours }
}

@Serializable
data class Session(
    @SerialName("session_id") val id: String,
    val merchant: Merchant,
    val firm: Firm,
)

/** İade talebi. Ajan yalnızca talep açar; durumu ödeme şirketindeki yetkili değiştirir. */
@Serializable
data class Approval(
    @SerialName("request_id") val requestId: String,
    @SerialName("transaction_id") val transactionId: String,
    @SerialName("amount_tl") val amountTl: Double,
    val status: String,
) {
    companion object {
        const val PENDING = "PENDING_APPROVAL"
        const val APPROVED = "APPROVED"
        const val REJECTED = "REJECTED"
    }
}
