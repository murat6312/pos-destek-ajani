package com.murattekin.posdestek.data

import android.content.Context

/** Sunucu adresi ve erişim anahtarı. İki küçük değer için SharedPreferences yeterli. */
class SettingsStore(context: Context) {
    private val prefs = context.getSharedPreferences("settings", Context.MODE_PRIVATE)

    fun load() = ServerConfig(
        baseUrl = prefs.getString(KEY_URL, null) ?: ServerConfig.DEFAULT_URL,
        token = prefs.getString(KEY_TOKEN, null).orEmpty(),
    )

    fun save(config: ServerConfig) {
        prefs.edit().putString(KEY_URL, config.baseUrl).putString(KEY_TOKEN, config.token).apply()
    }

    private companion object {
        const val KEY_URL = "server_url"
        const val KEY_TOKEN = "api_token"
    }
}
