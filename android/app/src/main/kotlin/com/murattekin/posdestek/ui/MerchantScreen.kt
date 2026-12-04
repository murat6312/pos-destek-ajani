package com.murattekin.posdestek.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.ListItem
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import com.murattekin.posdestek.AppState
import com.murattekin.posdestek.MerchantList
import com.murattekin.posdestek.R
import com.murattekin.posdestek.data.Merchant
import com.murattekin.posdestek.data.ServerConfig

/** Giriş ekranı: demo işyerlerinden biri seçilir. Gerçek üründe bu ekranın yerini oturum açma alır. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MerchantScreen(
    state: AppState,
    onSelect: (merchantId: String) -> Unit,
    onRetry: () -> Unit,
    onSaveConfig: (ServerConfig) -> Unit,
) {
    var showSettings by rememberSaveable { mutableStateOf(false) }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(state.firm?.name ?: stringResource(R.string.app_name)) },
                actions = { TextButton(onClick = { showSettings = true }) { Text(stringResource(R.string.action_settings)) } },
            )
        },
    ) { padding ->
        Box(Modifier.fillMaxSize().padding(padding)) {
            when (val merchants = state.merchants) {
                MerchantList.Loading -> CircularProgressIndicator(Modifier.align(Alignment.Center))
                is MerchantList.Failed -> LoadFailed(
                    message = merchants.message,
                    onRetry = onRetry,
                    onOpenSettings = { showSettings = true },
                    modifier = Modifier.align(Alignment.Center),
                )
                is MerchantList.Loaded -> MerchantChoices(
                    merchants = merchants.merchants,
                    openingMerchantId = state.openingMerchantId,
                    openError = state.openError,
                    onSelect = onSelect,
                )
            }
        }
    }

    if (showSettings) {
        SettingsDialog(
            config = state.config,
            onSave = {
                showSettings = false
                onSaveConfig(it)
            },
            onDismiss = { showSettings = false },
        )
    }
}

@Composable
private fun MerchantChoices(
    merchants: List<Merchant>,
    openingMerchantId: String?,
    openError: String?,
    onSelect: (String) -> Unit,
) {
    LazyColumn(contentPadding = PaddingValues(bottom = 16.dp)) {
        item {
            Column(Modifier.padding(horizontal = 16.dp, vertical = 12.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                Text(stringResource(R.string.merchants_title), style = MaterialTheme.typography.titleLarge)
                Text(
                    stringResource(R.string.merchants_hint),
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
                if (openError != null) {
                    Text(openError, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.error)
                }
                if (merchants.isEmpty()) {
                    Text(stringResource(R.string.merchants_empty), style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
        items(merchants, key = { it.id }) { merchant ->
            ListItem(
                headlineContent = { Text(merchant.name) },
                supportingContent = {
                    Text(listOf(merchant.id, merchant.sector, merchant.city).filter { it.isNotBlank() }.joinToString(" · "))
                },
                trailingContent = {
                    if (merchant.id == openingMerchantId) CircularProgressIndicator(Modifier.size(20.dp), strokeWidth = 2.dp)
                },
                modifier = Modifier.clickable(enabled = openingMerchantId == null) { onSelect(merchant.id) },
            )
            HorizontalDivider()
        }
    }
}

@Composable
private fun LoadFailed(message: String, onRetry: () -> Unit, onOpenSettings: () -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(message, style = MaterialTheme.typography.bodyLarge)
        Button(onClick = onRetry) { Text(stringResource(R.string.action_retry)) }
        TextButton(onClick = onOpenSettings) { Text(stringResource(R.string.merchants_server_settings)) }
    }
}

@Composable
private fun SettingsDialog(config: ServerConfig, onSave: (ServerConfig) -> Unit, onDismiss: () -> Unit) {
    var url by rememberSaveable { mutableStateOf(config.baseUrl) }
    var token by rememberSaveable { mutableStateOf(config.token) }

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(stringResource(R.string.settings_title)) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                OutlinedTextField(
                    value = url,
                    onValueChange = { url = it },
                    label = { Text(stringResource(R.string.settings_url)) },
                    supportingText = { Text(stringResource(R.string.settings_url_hint)) },
                    singleLine = true,
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Uri),
                    modifier = Modifier.fillMaxWidth(),
                )
                OutlinedTextField(
                    value = token,
                    onValueChange = { token = it },
                    label = { Text(stringResource(R.string.settings_token)) },
                    singleLine = true,
                    visualTransformation = PasswordVisualTransformation(),
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Password),
                    modifier = Modifier.fillMaxWidth(),
                )
            }
        },
        confirmButton = { TextButton(onClick = { onSave(ServerConfig(url, token)) }) { Text(stringResource(R.string.action_save)) } },
        dismissButton = { TextButton(onClick = onDismiss) { Text(stringResource(R.string.action_cancel)) } },
    )
}
