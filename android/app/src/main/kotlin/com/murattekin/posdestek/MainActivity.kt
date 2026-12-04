package com.murattekin.posdestek

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.getValue
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.murattekin.posdestek.ui.ChatScreen
import com.murattekin.posdestek.ui.MerchantScreen
import com.murattekin.posdestek.ui.PosDestekTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            val viewModel: AppViewModel = viewModel()
            val state by viewModel.state.collectAsStateWithLifecycle()
            PosDestekTheme(brandColor = state.firm?.branding?.primaryColor.orEmpty()) {
                // İki ekran var ve hangisinin gösterileceğini durum belirliyor; gezinme kitaplığına gerek yok.
                val session = state.session
                if (session == null) {
                    MerchantScreen(
                        state = state,
                        onSelect = viewModel::openSession,
                        onRetry = viewModel::loadMerchants,
                        onSaveConfig = viewModel::saveConfig,
                    )
                } else {
                    ChatScreen(
                        session = session,
                        chat = state.chat,
                        onSend = viewModel::send,
                        onRetry = viewModel::retry,
                        onNewChat = viewModel::newChat,
                        onBack = viewModel::leaveSession,
                    )
                }
            }
        }
    }
}
