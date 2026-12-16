package com.smaranam.universalai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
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
        val knowledge = LocalKnowledgeEngine(applicationContext)
        val updater = KnowledgeUpdater(applicationContext)
        setContent { UniversalAiScreen(knowledge, updater) }
    }
}

private data class ChatLine(val text: String, val fromUser: Boolean = false)

@Composable
private fun UniversalAiScreen(knowledge: LocalKnowledgeEngine, updater: KnowledgeUpdater) {
    val messages = remember { mutableStateListOf<ChatLine>() }
    var prompt by remember { mutableStateOf("") }
    var knowledgeStatus by remember { mutableStateOf("Knowledge pack v${knowledge.version} • offline retrieval") }
    var updating by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope()

    MaterialTheme {
        Surface(modifier = Modifier.fillMaxSize(), color = Color(0xFF101713)) {
            Column(
                modifier = Modifier.fillMaxSize().imePadding().navigationBarsPadding().padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Text("UNIVERSAL AI", color = Color(0xFFE7F2E9), style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                Text("Project-owned model research • private • offline", color = Color(0xFF9DB5A4), style = MaterialTheme.typography.bodyMedium)

                Card(colors = CardDefaults.cardColors(containerColor = Color(0xFF1B2820)), shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(13.dp), verticalArrangement = Arrangement.spacedBy(7.dp)) {
                        Text("Local knowledge", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                        Text(knowledgeStatus, color = Color(0xFFB6C9BA), style = MaterialTheme.typography.bodySmall)
                        Button(
                            enabled = !updating,
                            onClick = {
                                updating = true
                                knowledgeStatus = "Checking for knowledge updates…"
                                scope.launch {
                                    val result = withContext(Dispatchers.IO) {
                                        runCatching { updater.checkAndInstall(knowledge.version) }
                                    }
                                    result.onSuccess { outcome ->
                                        if (outcome.updated) knowledge.reload()
                                        knowledgeStatus = "${outcome.message} • v${knowledge.version}"
                                    }.onFailure { error ->
                                        knowledgeStatus = "Update failed: ${error.message ?: "network or validation error"}"
                                    }
                                    updating = false
                                }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) { Text(if (updating) "Checking…" else "Check knowledge updates") }
                    }
                }

                Text("Knowledge-grounded answers", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                LazyColumn(
                    modifier = Modifier.weight(1f).fillMaxWidth(),
                    verticalArrangement = Arrangement.spacedBy(9.dp)
                ) {
                    if (messages.isEmpty()) {
                        item {
                            Text(
                                "This temporary build uses the curated offline knowledge pack. The original language model is being developed and trained separately; no third-party pretrained model is used.",
                                color = Color(0xFF9DB5A4),
                                style = MaterialTheme.typography.bodyMedium
                            )
                        }
                    }
                    items(messages) { line -> ChatBubble(line) }
                }
                OutlinedTextField(
                    value = prompt,
                    onValueChange = { prompt = it },
                    modifier = Modifier.fillMaxWidth(),
                    placeholder = { Text("Ask Universal AI…") },
                    maxLines = 3
                )
                Button(
                    onClick = {
                        val question = prompt.trim()
                        if (question.isNotEmpty()) {
                            messages.add(ChatLine(question, fromUser = true))
                            val answer = knowledge.answer(question)
                            val source = answer.source?.let { "\n\nSource: $it" }.orEmpty()
                            messages.add(ChatLine(answer.text + source))
                            prompt = ""
                        }
                    },
                    enabled = prompt.isNotBlank(),
                    modifier = Modifier.fillMaxWidth()
                ) { Text("Ask") }
                Text(
                    "This build does not yet contain the trained generative model. Answers come only from local knowledge entries.",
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
        Text(
            line.text,
            modifier = Modifier.padding(13.dp),
            color = Color(0xFFE7F2E9),
            style = MaterialTheme.typography.bodyMedium
        )
    }
}
