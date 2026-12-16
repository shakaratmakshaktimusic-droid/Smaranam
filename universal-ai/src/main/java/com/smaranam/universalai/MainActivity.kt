package com.smaranam.universalai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.smaranam.universalai.knowledge.LocalKnowledgeEngine
import com.smaranam.universalai.updates.KnowledgeUpdater
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val engine = LocalKnowledgeEngine(applicationContext)
        val updater = KnowledgeUpdater(applicationContext)
        setContent { UniversalAiScreen(engine, updater) }
    }
}

private data class ChatLine(
    val question: String,
    val answer: String,
    val source: String? = null,
    val fromUser: Boolean = false
)

@Composable
private fun UniversalAiScreen(engine: LocalKnowledgeEngine, updater: KnowledgeUpdater) {
    val messages = remember { mutableStateListOf<ChatLine>() }
    var prompt by remember { mutableStateOf("") }
    var updateStatus by remember { mutableStateOf("Knowledge pack v${engine.version} • Offline answers ready") }
    var updating by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope()

    MaterialTheme {
        Surface(modifier = Modifier.fillMaxSize(), color = Color(0xFF101713)) {
            Column(
                modifier = Modifier.fillMaxSize().imePadding().navigationBarsPadding().padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Text("UNIVERSAL AI", color = Color(0xFFE7F2E9), style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                Text("Local answers • Private by design", color = Color(0xFF9DB5A4), style = MaterialTheme.typography.bodyMedium)

                Card(colors = CardDefaults.cardColors(containerColor = Color(0xFF1B2820)), shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text("Knowledge updates", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                        Text(updateStatus, color = Color(0xFFB6C9BA), style = MaterialTheme.typography.bodySmall)
                        Button(
                            enabled = !updating,
                            onClick = {
                                updating = true
                                updateStatus = "Checking for a verified knowledge update…"
                                scope.launch {
                                    val result = withContext(Dispatchers.IO) {
                                        runCatching { updater.checkAndInstall(engine.version) }
                                    }
                                    result.onSuccess { outcome ->
                                        if (outcome.updated) engine.reload()
                                        updateStatus = outcome.message + " • v${engine.version}"
                                    }.onFailure { error ->
                                        updateStatus = "Update not installed: ${error.message ?: "connection or validation error"}"
                                    }
                                    updating = false
                                }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) { Text(if (updating) "Checking…" else "Check for updates") }
                    }
                }

                Text("Ask a question", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                LazyColumn(
                    modifier = Modifier.weight(1f).fillMaxWidth(),
                    verticalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    if (messages.isEmpty()) {
                        item {
                            Text(
                                "Try: “What is photosynthesis?”, “Explain gravity”, or “How does this assistant protect privacy?”",
                                color = Color(0xFF9DB5A4),
                                style = MaterialTheme.typography.bodyMedium
                            )
                        }
                    }
                    items(messages) { line ->
                        ChatBubble(line)
                    }
                }
                OutlinedTextField(
                    value = prompt,
                    onValueChange = { prompt = it },
                    modifier = Modifier.fillMaxWidth(),
                    placeholder = { Text("Type your question…") },
                    maxLines = 3
                )
                Button(
                    onClick = {
                        val question = prompt.trim()
                        if (question.isNotEmpty()) {
                            val answer = engine.answer(question)
                            messages.add(ChatLine(question, "", fromUser = true))
                            messages.add(ChatLine(question, answer.text, answer.source))
                            prompt = ""
                        }
                    },
                    enabled = prompt.isNotBlank(),
                    modifier = Modifier.fillMaxWidth()
                ) { Text("Ask locally") }
                Text(
                    "Answers use on-device knowledge retrieval. This is an early prototype, not yet a generative language model.",
                    color = Color(0xFF82988A),
                    style = MaterialTheme.typography.labelSmall
                )
            }
        }
    }
}

@Composable
private fun ChatBubble(line: ChatLine) {
    val bubbleColor = if (line.fromUser) Color(0xFF294B36) else Color(0xFF1B2820)
    Card(
        colors = CardDefaults.cardColors(containerColor = bubbleColor),
        shape = RoundedCornerShape(16.dp),
        modifier = Modifier.fillMaxWidth()
    ) {
        Column(Modifier.padding(13.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Text(
                if (line.fromUser) line.question else line.answer,
                color = Color(0xFFE7F2E9),
                style = MaterialTheme.typography.bodyMedium
            )
            if (!line.fromUser && line.source != null) {
                Text("Source: ${line.source}", color = Color(0xFF9DB5A4), style = MaterialTheme.typography.labelSmall)
            }
        }
    }
}
