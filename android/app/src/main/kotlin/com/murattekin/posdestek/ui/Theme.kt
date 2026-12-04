package com.murattekin.posdestek.ui

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

private val LightColors = lightColorScheme(
    primary = Color(0xFF0F5FA8),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFD4E3FF),
    onPrimaryContainer = Color(0xFF001C3A),
    secondaryContainer = Color(0xFFDCE3F1),
    onSecondaryContainer = Color(0xFF141C28),
    background = Color(0xFFF9F9FC),
    surface = Color(0xFFF9F9FC),
    onSurface = Color(0xFF1A1C1E),
    surfaceVariant = Color(0xFFDFE2EB),
    onSurfaceVariant = Color(0xFF43474E),
    surfaceContainerLow = Color(0xFFF3F3F6),
    surfaceContainer = Color(0xFFEDEEF1),
    surfaceContainerHigh = Color(0xFFE7E8EC),
    surfaceContainerHighest = Color(0xFFE2E2E6),
    outline = Color(0xFF73777F),
)

private val DarkColors = darkColorScheme(
    primary = Color(0xFFA5C8FF),
    onPrimary = Color(0xFF00315E),
    primaryContainer = Color(0xFF004785),
    onPrimaryContainer = Color(0xFFD4E3FF),
)

/** Durum kartlarının renkleri. Açık zemin + koyu yazı; iki temada da okunur. */
object StatusColors {
    val pendingContainer = Color(0xFFFFF0C2)
    val onPending = Color(0xFF5C3F00)
    val approvedContainer = Color(0xFFD3F0DB)
    val onApproved = Color(0xFF0B4A22)
    val rejectedContainer = Color(0xFFFFDAD6)
    val onRejected = Color(0xFF7A1410)
}

/** [brandColor] firmanın ana rengidir ("#RRGGBB"); boş ya da geçersizse uygulamanın kendi rengi kullanılır. */
@Composable
fun PosDestekTheme(brandColor: String = "", content: @Composable () -> Unit) {
    val dark = isSystemInDarkTheme()
    val base = if (dark) DarkColors else LightColors
    val brand = brandPalette(brandColor, dark)
    val colors = if (brand == null) {
        base
    } else {
        base.copy(
            primary = Color(brand.primary),
            onPrimary = Color(brand.onPrimary),
            primaryContainer = Color(brand.primaryContainer),
            onPrimaryContainer = Color(brand.onPrimaryContainer),
        )
    }
    MaterialTheme(colorScheme = colors, content = content)
}
