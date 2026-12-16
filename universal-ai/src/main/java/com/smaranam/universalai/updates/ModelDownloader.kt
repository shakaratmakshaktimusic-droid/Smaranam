package com.smaranam.universalai.updates

import android.content.Context
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest

/**
 * Checks a small model manifest and downloads model weights directly into private app storage.
 * APK and model releases are independent: new weights can be installed without reinstalling the app.
 */
class ModelDownloader(context: Context) {
    companion object {
        const val MODEL_NAME = "Qwen3 0.6B (on-device)"
        private const val MANIFEST_URL = "https://raw.githubusercontent.com/shakaratmakshaktimusic-droid/Smaranam/research/universal-on-device-intelligence/updates/model-manifest.json"
        private const val MAX_MANIFEST_BYTES = 32 * 1024
        private const val USER_AGENT = "UniversalAI-Android/0.2"
    }

    data class Result(
        val file: File,
        val updated: Boolean,
        val version: Int,
        val message: String
    )

    private val appContext = context.applicationContext
    private val preferences = appContext.getSharedPreferences("local_ai_model", Context.MODE_PRIVATE)
    private val modelDirectory = File(appContext.filesDir, "models")
    val modelFile = File(modelDirectory, "qwen3-0.6b.litertlm")

    fun currentVersion(): Int = preferences.getInt("model_version", 0)

    fun isInstalled(): Boolean =
        currentVersion() > 0 && modelFile.isFile && modelFile.length() > 0L

    fun checkAndInstall(onProgress: (downloaded: Long, total: Long) -> Unit): Result {
        val manifest = JSONObject(String(fetch(MANIFEST_URL, MAX_MANIFEST_BYTES), Charsets.UTF_8))
        require(manifest.optInt("schema_version") == 1) { "Unsupported model manifest" }
        val nextVersion = manifest.getInt("model_version")
        require(nextVersion > 0) { "Invalid model version" }

        if (nextVersion <= currentVersion() && isInstalled()) {
            return Result(modelFile, false, currentVersion(), "AI model is already up to date")
        }

        val modelUrl = URL(manifest.getString("model_url"))
        require(modelUrl.protocol == "https" && modelUrl.host == "huggingface.co") {
            "Untrusted model download host"
        }
        require(modelUrl.path.startsWith("/litert-community/Qwen3-0.6B/resolve/")) {
            "Unexpected model repository or path"
        }
        val minimumBytes = manifest.getLong("minimum_bytes")
        val maximumBytes = manifest.getLong("maximum_bytes")
        require(minimumBytes in 1..maximumBytes && maximumBytes <= 800L * 1024L * 1024L) {
            "Invalid model size limits"
        }
        val expectedHash = manifest.getString("sha256").lowercase()
        require(expectedHash.matches(Regex("[a-f0-9]{64}"))) { "Invalid model checksum" }

        modelDirectory.mkdirs()
        val temporary = File(modelDirectory, "assistant-model.part")
        if (temporary.exists()) temporary.delete()
        val connection = modelUrl.openConnection() as HttpURLConnection
        connection.connectTimeout = 20_000
        connection.readTimeout = 60_000
        connection.instanceFollowRedirects = true
        connection.setRequestProperty("User-Agent", USER_AGENT)

        try {
            require(connection.responseCode == HttpURLConnection.HTTP_OK) {
                "Model server returned HTTP ${connection.responseCode}"
            }
            val finalHost = connection.url.host.lowercase()
            require(finalHost == "huggingface.co" ||
                finalHost.endsWith(".huggingface.co") ||
                finalHost.endsWith(".hf.co")) { "Model download redirected to an untrusted host" }

            val total = connection.contentLengthLong
            require(total in minimumBytes..maximumBytes) { "Unexpected model size: $total bytes" }
            val digest = MessageDigest.getInstance("SHA-256")
            var downloaded = 0L
            connection.inputStream.use { input ->
                temporary.outputStream().buffered().use { output ->
                    val buffer = ByteArray(64 * 1024)
                    while (true) {
                        val count = input.read(buffer)
                        if (count < 0) break
                        downloaded += count
                        require(downloaded <= maximumBytes) { "Model exceeds the permitted size" }
                        digest.update(buffer, 0, count)
                        output.write(buffer, 0, count)
                        onProgress(downloaded, total)
                    }
                }
            }
            require(downloaded == total && downloaded in minimumBytes..maximumBytes) {
                "Model download was incomplete"
            }
            val actualHash = digest.digest().joinToString("") { "%02x".format(it.toInt() and 0xff) }
            require(actualHash == expectedHash) { "Model checksum verification failed" }

            val backup = File(modelDirectory, "assistant-model.bak")
            if (backup.exists()) backup.delete()
            if (modelFile.exists() && !modelFile.renameTo(backup)) {
                error("Could not preserve the previous AI model")
            }
            if (!temporary.renameTo(modelFile)) {
                if (backup.exists()) backup.renameTo(modelFile)
                error("Could not activate the verified AI model")
            }
            preferences.edit().putInt("model_version", nextVersion).apply()
            backup.delete()
            return Result(
                modelFile,
                true,
                nextVersion,
                manifest.optString("release_notes", "AI model updated")
            )
        } catch (error: Exception) {
            temporary.delete()
            throw error
        } finally {
            connection.disconnect()
        }
    }

    private fun fetch(address: String, maximumBytes: Int): ByteArray {
        val connection = URL(address).openConnection() as HttpURLConnection
        connection.connectTimeout = 12_000
        connection.readTimeout = 15_000
        connection.instanceFollowRedirects = true
        connection.setRequestProperty("User-Agent", USER_AGENT)
        return try {
            require(connection.responseCode == HttpURLConnection.HTTP_OK) {
                "Update manifest server returned HTTP ${connection.responseCode}"
            }
            val host = connection.url.host.lowercase()
            require(host == "raw.githubusercontent.com" || host.endsWith(".githubusercontent.com")) {
                "Manifest redirected to an untrusted host"
            }
            val output = ByteArrayOutputStream()
            connection.inputStream.use { input ->
                val buffer = ByteArray(4096)
                while (true) {
                    val count = input.read(buffer)
                    if (count < 0) break
                    require(output.size() + count <= maximumBytes) { "Manifest is too large" }
                    output.write(buffer, 0, count)
                }
            }
            output.toByteArray()
        } finally {
            connection.disconnect()
        }
    }
}
