package com.smaranam.universalai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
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
import androidx.compose.runtime.LaunchedEffect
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
import com.smaranam.universalai.runtime.LocalAiRuntime
import com.smaranam.universalai.updates.KnowledgeUpdater
import com.smaranam.universalai.updates.ModelDownloader
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

class MainActivity : ComponentActivity() {
    private lateinit var aiRuntime: LocalAiRuntime

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val engine = LocalKnowledgeEngine(applicationContext)
        val knowledgeUpdater = KnowledgeUpdater(applicationContext)
        val modelDownloader = ModelDownloader(applicationContext)
        aiRuntime = LocalAiRuntime(cacheDir)
        setContent {
            UniversalAiScreen(engine, knowledgeUpdater, modelDownloader, aiRuntime)
        }
    }

    override fun onDestroy() {
        if (::aiRuntime.isInitialized) aiRuntime.close()
        super.onDestroy()
    }
}

private data class ChatLine(
    val text: String,
    val fromUser: Boolean = false
)

@Composable
private fun UniversalAiScreen(
    knowledgeEngine: LocalKnowledgeEngine,
    knowledgeUpdater: KnowledgeUpdater,
    modelDownloader: ModelDownloader,
    aiRuntime: LocalAiRuntime
) {
    val messages = remember { mutableStateListOf<ChatLine>() }
    var prompt by remember { mutableStateOf("") }
    var knowledgeStatus by remember { mutableStateOf("Knowledge pack v${knowledgeEngine.version}") }
    var knowledgeUpdating by remember { mutableStateOf(false) }
    var modelInstalled by remember { mutableStateOf(modelDownloader.isInstalled()) }
    var modelReady by remember { mutableStateOf(false) }
    var modelBusy by remember { mutableStateOf(false) }
    var modelStatus by remember {
        mutableStateOf(
            if (modelDownloader.isInstalled()) "AI model found • loading locally…" 
            else "Download the 614 MB model once. It stays on this device."
        )
    }
    var downloadProgress by remember { mutableStateOf(0) }
    val scope = rememberCoroutineScope()

    LaunchedEffect(modelInstalled) {
        if (modelInstalled && !modelReady && !modelBusy) {
            modelBusy = true
            modelStatus = "Loading local AI model…"
            runCatching { aiRuntime.initialize(modelDownloader.modelFile) }
                .onSuccess {
                    modelReady = true
                    modelStatus = "AI ready • Qwen3 0.6B • CPU • offline"
                }
                .onFailure { error ->
                    modelStatus = "Could not load model: ${error.message ?: "runtime error"}"
                }
            modelBusy = false
        }
    }

    MaterialTheme {
        Surface(modifier = Modifier.fillMaxSize(), color = Color(0xFF101713)) {
            Column(
                modifier = Modifier.fillMaxSize().imePadding().navigationBarsPadding().padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Text("UNIVERSAL AI", color = Color(0xFFE7F2E9), style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                Text("Private • On-device • Generative AI", color = Color(0xFF9DB5A4), style = MaterialTheme.typography.bodyMedium)

                Card(colors = CardDefaults.cardColors(containerColor = Color(0xFF1B2820)), shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(13.dp), verticalArrangement = Arrangement.spacedBy(7.dp)) {
                        Text("On-device AI model", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                        Text(modelStatus, color = Color(0xFFB6C9BA), style = MaterialTheme.typography.bodySmall)
                        if (modelBusy && downloadProgress > 0) {
                            Text("Downloading: $downloadProgress%", color = Color(0xFFB6C9BA), style = MaterialTheme.typography.labelSmall)
                        }
                        Button(
                            enabled = !modelBusy && !modelReady,
                            onClick = {
                                modelBusy = true
                                downloadProgress = 0
                                modelStatus = "Downloading verified model… keep the app open."
                                scope.launch {
                                    try {
                                        var lastReported = 0L
                                        val file = withContext(Dispatchers.IO) {
                                            modelDownloader.download { downloaded, total ->
                                                if (downloaded - lastReported >= 2L * 1024L * 1024L || downloaded == total) {
                                                    lastReported = downloaded
                                                    val percent = ((downloaded * 100L) / total).toInt()
                                                    scope.launch { downloadProgress = percent }
                                                }
                                            }
                                        }
                                        modelInstalled = true
                                        modelStatus = "Download verified • loading model…"
                                        aiRuntime.initialize(file)
                                        modelReady = true
                                        modelStatus = "AI ready • Qwen3 0.6B • CPU • offline"
                                    } catch (error: Exception) {
                                        modelStatus = "Model setup failed: ${error.message ?: "download or verification error"}"
                                    } finally {
                                        modelBusy = false
                                    }
                                }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text(
                                when {
                                    modelReady -> "AI model ready"
                                    modelBusy -> "Please wait…"
                                    modelInstalled -> "Load on-device AI"
                                    else -> "Download AI model (614 MB)"
                                }
                            )
                        }
                        Text(
                            "The model downloads once into private app storage. Model updates can be downloaded in-app without reinstalling the APK. This starter model is not yet a model trained by this project.",
                            color = Color(0xFF82988A),
                            style = MaterialTheme.typography.labelSmall
                        )
                    }
                }

                Card(colors = CardDefaults.cardColors(containerColor = Color(0xFF1B2820)), shape = RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(13.dp), verticalArrangement = Arrangement.spacedBy(7.dp)) {
                        Text("Knowledge pack", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                        Text(knowledgeStatus, color = Color(0xFFB6C9BA), style = MaterialTheme.typography.bodySmall)
                        Button(
                            enabled = !knowledgeUpdating,
                            onClick = {
                                knowledgeUpdating = true
                                knowledgeStatus = "Checking the latest knowledge pack…"
                                scope.launch {
                                    val result = withContext(Dispatchers.IO) {
                                        runCatching { knowledgeUpdater.checkAndInstall(knowledgeEngine.version) }
                                    }
                                    result.onSuccess { outcome ->
                                        if (outcome.updated) knowledgeEngine.reload()
                                        knowledgeStatus = outcome.message + " • v${knowledgeEngine.version}"
                                    }.onFailure { error ->
                                        knowledgeStatus = "Update failed: ${error.message ?: "network or validation error"}"
                                    }
                                    knowledgeUpdating = false
                                }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) { Text(if (knowledgeUpdating) "Checking…" else "Check knowledge updates") }
                    }
                }

                Text("Chat with the local model", color = Color(0xFFE7F2E9), fontWeight = FontWeight.SemiBold)
                LazyColumn(
                    modifier = Modifier.weight(1f).fillMaxWidth(),
                    verticalArrangement = Arrangement.spacedBy(9.dp)
                ) {
                    if (messages.isEmpty()) {
                        item {
                            Text(
                                if (modelReady) "Ask anything. Replies are generated on this device."
                                else "Download the on-device model to start a real AI conversation.",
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
                    placeholder = { Text("Message Universal AI…") },
                    maxLines = 3,
                    enabled = modelReady
                )
                Button(
                    onClick = {
                        val question = prompt.trim()
                        if (question.isNotEmpty() && modelReady) {
                            messages.add(ChatLine(question, fromUser = true))
                            val responseIndex = messages.size
                            messages.add(ChatLine("…"))
                            prompt = ""
                            scope.launch {
                                try {
                                    aiRuntime.streamReply(question).collect { chunk ->
                                        val previous = messages[responseIndex]
                                        messages[responseIndex] = previous.copy(text = previous.text.removeSuffix("…") + chunk)
                                    }
                                } catch (error: Exception) {
                                    messages[responseIndex] = ChatLine(
                                        "I couldn't complete that response: ${error.message ?: "local inference error"}"
                                    )
                                }
                            }
                        }
                    },
                    enabled = prompt.isNotBlank() && modelReady,
                    modifier = Modifier.fillMaxWidth()
                ) { Text("Send") }
                Text(
                    "Inference runs locally. No prompt is sent to a cloud AI service. The starter model may be slow on older phones; performance still needs real-device testing.",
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
