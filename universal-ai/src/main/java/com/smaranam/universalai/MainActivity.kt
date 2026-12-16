package com.smaranam.universalai

import android.os.Bundle
import android.content.Context
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.weight
import androidx.compose.foundation.layout.height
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
import androidx.compose.runtime.setValue
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.smaranam.universalai.runtime.LocalRuntimeStatus

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val runtimeStatus = LocalRuntimeStatus.inspect(assets)
        setContent { UniversalAiScreen(runtimeStatus, applicationContext) }
    }
}

private data class ChatLine(val text: String, val fromUser: Boolean)

@Composable
private fun UniversalAiScreen(runtimeStatus: LocalRuntimeStatus.State, context: Context) {
    val messages = remember { mutableStateListOf<ChatLine>() }
    var prompt by remember { mutableStateOf("") }
    var updateStatus by remember { mutableStateOf("Model updates can be checked when you are online.") }
    var checkingUpdates by remember { mutableStateOf(false) }

    MaterialTheme {
        Surface(
            modifier = Modifier.fillMaxSize(),
            color = Color(0xFF101713)
        ) {
            Column(
                modifier = Modifier.fillMaxSize().padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Text("UNIVERSAL AI", color = Color(0xFFE7F2E9), style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                Text("Private • Offline-first • On-device", color = Color(0xFF9DB5A4), style = MaterialTheme.typography.bodyMedium)

                Card(
                    colors = CardDefaults.cardColors(containerColor = Color(0xFF1B2820)),
                    shape = RoundedCornerShape(18.dp)
                ) {
                    Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Text(
                            if (runtimeStatus.ready) "Local model detected" else "Local AI model not installed",
                            color = Color(0xFFE7F2E9),
                            fontWeight = FontWeight.SemiBold
                        )
                        Text(
                            runtimeStatus.detail,
                            color = Color(0xFFB6C9BA),
                            style = MaterialTheme.typography.bodySmall
                        )
                        Text(
                            "Internet is used only for explicit model/knowledge updates. AI inference is designed to stay on this phone.",
                            color = Color(0xFF9DB5A4),
                            style = MaterialTheme.typography.labelSmall
                        )
                        Button(
                            onClick = {
                                checkingUpdates = true
                                updateStatus = "Checking the model update manifest…"
                                androidx.lifecycle.ProcessLifecycleOwner.get()
                                kotlinx.coroutines.MainScope().launch {
                                    val result = withContext(Dispatchers.IO) {
                                        ModelUpdateRepository(context).checkForUpdate(installedVersion = 0)
                                    }
                                    updateStatus = when (result) {
                                        is ModelUpdateRepository.CheckResult.Available ->
                                            "Model version ${result.release.version} is available. Download and runtime validation will be enabled next."
                                        is ModelUpdateRepository.CheckResult.NoRelease -> result.message
                                        is ModelUpdateRepository.CheckResult.Failed -> "Update check failed: ${result.reason}"
                                    }
                                    checkingUpdates = false
                                }
                            },
                            enabled = !checkingUpdates,
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text(if (checkingUpdates) "Checking…" else "Check model updates")
                        }
                        Text(updateStatus, color = Color(0xFFB6C9BA), style = MaterialTheme.typography.bodySmall)
                    }
                }

                Text("Conversation", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                LazyColumn(
                    modifier = Modifier.weight(1f).fillMaxWidth(),
                    verticalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    if (messages.isEmpty()) {
                        item {
                            Text(
                                "Your conversations will appear here when a verified local model is installed.",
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
                    enabled = runtimeStatus.ready,
                    placeholder = { Text("Ask something…") },
                    maxLines = 4
                )
                Button(
                    onClick = {
                        val text = prompt.trim()
                        if (text.isNotEmpty()) {
                            messages.add(ChatLine(text, true))
                            messages.add(ChatLine("The local model runtime is not connected yet. No answer was fabricated.", false))
                            prompt = ""
                        }
                    },
                    enabled = runtimeStatus.ready && prompt.isNotBlank(),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Text("Send")
                }
                Spacer(Modifier.height(2.dp))
                Text("Prototype foundation  •  Version 0.1.0", color = Color(0xFF82988A), style = MaterialTheme.typography.labelSmall)
            }
        }
    }
}

@Composable
private fun ChatBubble(line: ChatLine) {
    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.Start) {
        Card(
            colors = CardDefaults.cardColors(
                containerColor = if (line.fromUser) Color(0xFF294B36) else Color(0xFF1B2820)
            ),
            shape = RoundedCornerShape(16.dp)
        ) {
            Text(
                line.text,
                modifier = Modifier.padding(horizontal = 14.dp, vertical = 10.dp),
                color = Color(0xFFE7F2E9)
            )
        }
    }
}
