package com.murattekin.posdestek.ui

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.ime
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.union
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilledIconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SuggestionChip
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.unit.dp
import com.murattekin.posdestek.R
import com.murattekin.posdestek.chat.ChatItem
import com.murattekin.posdestek.chat.ChatState
import com.murattekin.posdestek.chat.PendingReply
import com.murattekin.posdestek.chat.formatTl
import com.murattekin.posdestek.data.Approval
import com.murattekin.posdestek.data.Firm
import com.murattekin.posdestek.data.Session

/** Sunucunun kabul ettiği en uzun mesaj (`server.py`, `MAX_MESSAGE_CHARS`). */
private const val MAX_MESSAGE_CHARS = 2000

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ChatScreen(
    session: Session,
    chat: ChatState,
    onSend: (String) -> Unit,
    onRetry: () -> Unit,
    onNewChat: () -> Unit,
    onBack: () -> Unit,
) {
    BackHandler(onBack = onBack)

    Scaffold(
        topBar = {
            Column {
                TopAppBar(
                    title = {
                        Column {
                            Text(session.merchant.name, style = MaterialTheme.typography.titleMedium)
                            Text(session.firm.name, style = MaterialTheme.typography.bodySmall)
                        }
                    },
                    navigationIcon = {
                        IconButton(onClick = onBack) {
                            Icon(painterResource(R.drawable.ic_arrow_back), stringResource(R.string.chat_back))
                        }
                    },
                    actions = { TextButton(onClick = onNewChat) { Text(stringResource(R.string.chat_new)) } },
                )
                SupportLine(session.firm)
            }
        },
        bottomBar = { MessageInput(enabled = chat.reply == null, onSend = onSend) },
    ) { padding ->
        Box(Modifier.fillMaxSize().padding(padding)) {
            if (chat.items.isEmpty() && chat.reply == null) {
                Welcome(session.firm, onSend)
            } else {
                Messages(chat, onRetry)
            }
        }
    }
}

@Composable
private fun SupportLine(firm: Firm) {
    Surface(color = MaterialTheme.colorScheme.surfaceContainer, modifier = Modifier.fillMaxWidth()) {
        Text(
            stringResource(R.string.chat_support_line, firm.supportPhone, firm.phoneHours),
            style = MaterialTheme.typography.labelMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(horizontal = 16.dp, vertical = 6.dp),
        )
    }
}

/** Karşılama metni ve hazır sorular firmanın ayarından gelir; firma vermediyse uygulamanınkiler gösterilir. */
@Composable
private fun Welcome(firm: Firm, onSend: (String) -> Unit) {
    val samples = firm.branding.quickReplies.ifEmpty {
        listOf(R.string.chat_sample_device, R.string.chat_sample_settlement, R.string.chat_sample_refund).map { stringResource(it) }
    }
    Column(
        modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        val welcome = firm.branding.welcome
        if (welcome.isBlank()) {
            Text(stringResource(R.string.chat_welcome_title), style = MaterialTheme.typography.titleLarge)
        } else {
            // Firmanın metni bir iki cümle olabilir; başlık boyutunda ekranı kaplar.
            Text(welcome, style = MaterialTheme.typography.titleMedium)
        }
        Text(
            // Firma kendi konularını yazdıysa uygulamanın konu listesi gösterilmez; kart uyarısı her zaman kalır.
            stringResource(if (welcome.isBlank()) R.string.chat_welcome_body else R.string.chat_card_note),
            style = MaterialTheme.typography.bodyMedium,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        for (text in samples) {
            SuggestionChip(onClick = { onSend(text) }, label = { Text(text) })
        }
    }
}

@Composable
private fun Messages(chat: ChatState, onRetry: () -> Unit) {
    val listState = rememberLazyListState()
    // Liste ters dizilir: 0. öğe en alttadır, akan yanıt uzadıkça alt kenar yerinde kalır.
    LaunchedEffect(chat.items.size, chat.reply == null) { listState.scrollToItem(0) }

    LazyColumn(
        state = listState,
        reverseLayout = true,
        contentPadding = PaddingValues(12.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.Bottom),
        modifier = Modifier.fillMaxSize(),
    ) {
        chat.reply?.let { reply ->
            items(reply.cards.asReversed()) { ChatRow(it, onRetry) }
            item { PendingBubble(reply) }
            reply.notice?.let { notice -> item { NoticeCard(notice) } }
        }
        items(chat.items.asReversed()) { ChatRow(it, onRetry) }
    }
}

@Composable
private fun ChatRow(item: ChatItem, onRetry: () -> Unit) {
    when (item) {
        is ChatItem.User -> Bubble(fromUser = true) { Text(item.text) }
        is ChatItem.Agent -> Bubble(fromUser = false) { Text(item.text) }
        is ChatItem.Notice -> NoticeCard(item.text)
        is ChatItem.ApprovalCard -> ApprovalCard(item.approval)
        is ChatItem.TicketCard -> TicketCard(item)
        is ChatItem.Failure -> FailureCard(item, onRetry)
    }
}

@Composable
private fun Bubble(fromUser: Boolean, content: @Composable () -> Unit) {
    val colors = MaterialTheme.colorScheme
    Box(Modifier.fillMaxWidth(), contentAlignment = if (fromUser) Alignment.CenterEnd else Alignment.CenterStart) {
        Surface(
            color = if (fromUser) colors.primaryContainer else colors.surfaceContainerHigh,
            contentColor = if (fromUser) colors.onPrimaryContainer else colors.onSurface,
            shape = RoundedCornerShape(
                topStart = 16.dp,
                topEnd = 16.dp,
                bottomStart = if (fromUser) 16.dp else 4.dp,
                bottomEnd = if (fromUser) 4.dp else 16.dp,
            ),
            modifier = Modifier.widthIn(max = 340.dp),
        ) {
            Box(Modifier.padding(horizontal = 14.dp, vertical = 10.dp)) { content() }
        }
    }
}

/** Henüz bitmemiş yanıt: metin akmaya başlayana kadar ajanın o an ne yaptığı görünür. */
@Composable
private fun PendingBubble(reply: PendingReply) {
    Bubble(fromUser = false) {
        if (reply.text.isEmpty()) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                CircularProgressIndicator(Modifier.size(16.dp), strokeWidth = 2.dp)
                Text(
                    reply.activity ?: stringResource(R.string.chat_preparing),
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        } else {
            Text(reply.text)
        }
    }
}

@Composable
private fun StatusCard(
    container: Color,
    content: Color,
    lines: List<String>,
    title: String? = null,
    action: @Composable () -> Unit = {},
) {
    Card(
        colors = CardDefaults.cardColors(containerColor = container, contentColor = content),
        modifier = Modifier.fillMaxWidth(),
    ) {
        Column(Modifier.padding(horizontal = 14.dp, vertical = 10.dp), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            if (title != null) Text(title, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.SemiBold)
            for (line in lines) Text(line, style = MaterialTheme.typography.bodyMedium)
            action()
        }
    }
}

@Composable
private fun NoticeCard(text: String) {
    StatusCard(StatusColors.pendingContainer, StatusColors.onPending, lines = listOf(text))
}

@Composable
private fun ApprovalCard(approval: Approval) {
    val summary = stringResource(R.string.approval_summary, approval.requestId, formatTl(approval.amountTl))
    when (approval.status) {
        Approval.APPROVED -> StatusCard(
            StatusColors.approvedContainer,
            StatusColors.onApproved,
            title = stringResource(R.string.approval_approved_title),
            lines = listOf(summary, stringResource(R.string.approval_approved_body)),
        )
        Approval.REJECTED -> StatusCard(
            StatusColors.rejectedContainer,
            StatusColors.onRejected,
            title = stringResource(R.string.approval_rejected_title),
            lines = listOf(summary, stringResource(R.string.approval_rejected_body)),
        )
        else -> StatusCard(
            StatusColors.pendingContainer,
            StatusColors.onPending,
            title = stringResource(R.string.approval_pending_title),
            lines = listOf(summary, stringResource(R.string.approval_pending_body)),
        )
    }
}

@Composable
private fun TicketCard(ticket: ChatItem.TicketCard) {
    val priority = when (ticket.priority) {
        "HIGH" -> stringResource(R.string.priority_high)
        "LOW" -> stringResource(R.string.priority_low)
        else -> stringResource(R.string.priority_normal)
    }
    StatusCard(
        MaterialTheme.colorScheme.secondaryContainer,
        MaterialTheme.colorScheme.onSecondaryContainer,
        title = stringResource(R.string.ticket_title),
        lines = listOf(stringResource(R.string.ticket_summary, ticket.ticketId, priority), stringResource(R.string.ticket_body)),
    )
}

@Composable
private fun FailureCard(failure: ChatItem.Failure, onRetry: () -> Unit) {
    StatusCard(
        MaterialTheme.colorScheme.errorContainer,
        MaterialTheme.colorScheme.onErrorContainer,
        lines = listOf(failure.message),
    ) {
        TextButton(onClick = onRetry) { Text(stringResource(R.string.chat_resend)) }
    }
}

@Composable
private fun MessageInput(enabled: Boolean, onSend: (String) -> Unit) {
    var text by rememberSaveable { mutableStateOf("") }
    val canSend = enabled && text.isNotBlank()

    Surface(tonalElevation = 2.dp) {
        Row(
            modifier = Modifier
                .windowInsetsPadding(WindowInsets.ime.union(WindowInsets.navigationBars))
                .padding(horizontal = 12.dp, vertical = 8.dp),
            verticalAlignment = Alignment.Bottom,
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            OutlinedTextField(
                value = text,
                onValueChange = { if (it.length <= MAX_MESSAGE_CHARS) text = it },
                placeholder = { Text(stringResource(R.string.chat_input_hint)) },
                maxLines = 4,
                keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Sentences),
                modifier = Modifier.weight(1f),
            )
            FilledIconButton(
                onClick = {
                    onSend(text)
                    text = ""
                },
                enabled = canSend,
                modifier = Modifier.padding(bottom = 4.dp),
            ) {
                Icon(painterResource(R.drawable.ic_send), stringResource(R.string.chat_send))
            }
        }
    }
}
