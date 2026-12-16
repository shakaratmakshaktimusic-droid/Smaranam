package com.smaranam.universalai.runtime

import com.google.ai.edge.litertlm.Backend
import com.google.ai.edge.litertlm.Contents
import com.google.ai.edge.litertlm.Conversation
import com.google.ai.edge.litertlm.ConversationConfig
import com.google.ai.edge.litertlm.Engine
import com.google.ai.edge.litertlm.EngineConfig
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOn
import kotlinx.coroutines.asCoroutineDispatcher
import kotlinx.coroutines.withContext
import java.io.File
import java.util.concurrent.Executors

/**
 * Owns one LiteRT-LM engine and one multi-turn conversation.
 * All native runtime calls are serialized on a single dedicated thread.
 */
class LocalAiRuntime(cacheDirectory: File) : AutoCloseable {
    private val executor = Executors.newSingleThreadExecutor { task ->
        Thread(task, "UniversalAI-LiteRT")
    }
    private val dispatcher = executor.asCoroutineDispatcher()
    private val cachePath = cacheDirectory.absolutePath

    private var engine: Engine? = null
    private var conversation: Conversation? = null
    private var loadedPath: String? = null

    suspend fun initialize(modelFile: File, forceReload: Boolean = false) = withContext(dispatcher) {
        require(modelFile.isFile && modelFile.length() > 0L) { "AI model file is missing" }
        val path = modelFile.absolutePath
        if (!forceReload && loadedPath == path && engine != null && conversation != null) return@withContext

        releaseCurrent()
        val candidate = Engine(
            EngineConfig(
                modelPath = path,
                backend = Backend.CPU(),
                cacheDir = cachePath
            )
        )
        candidate.initialize()
        engine = candidate
        try {
            conversation = candidate.createConversation(
                ConversationConfig(
                    systemInstruction = Contents.of(
                        "You are Universal AI, a helpful offline assistant. " +
                            "Answer clearly and accurately. Think through the question before answering, " +
                            "but do not reveal private chain-of-thought. If unsure, say so. " +
                            "Do not claim to browse the internet or access phone data. " +
                            "Respect privacy and the user's stated values. Keep answers concise unless detail is requested."
                    )
                )
            )
            loadedPath = path
        } catch (error: Exception) {
            engine?.close()
            engine = null
            throw error
        }
    }

    fun streamReply(prompt: String): Flow<String> = flow {
        require(prompt.isNotBlank()) { "Message cannot be empty" }
        val activeConversation = conversation
            ?: error("The on-device AI model is not loaded yet")
        activeConversation.sendMessageAsync(prompt).collect { chunk ->
            emit(chunk.toString())
        }
    }.flowOn(dispatcher)

    private fun releaseCurrent() {
        conversation?.close()
        conversation = null
        engine?.close()
        engine = null
        loadedPath = null
    }

    override fun close() {
        runCatching {
            executor.execute {
                runCatching { releaseCurrent() }
                dispatcher.close()
                executor.shutdown()
            }
        }.onFailure {
            dispatcher.close()
            executor.shutdown()
        }
    }
}
