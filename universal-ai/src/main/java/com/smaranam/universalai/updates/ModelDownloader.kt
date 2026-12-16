package com.smaranam.universalai.updates

import android.content.Context
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest

/**
 * Downloads the pinned, Apache-2.0 Qwen3-0.6B LiteRT-LM artifact into private app storage.
 * Model weights are deliberately kept out of the APK and are activated only after SHA-256 verification.
 */
class ModelDownloader(context: Context) {
    companion object {
        const val MODEL_NAME = "Qwen3 0.6B (on-device)"
        const val EXPECTED_BYTES_APPROX = 614L * 1024L * 1024L
        private const val MAX_BYTES = 700L * 1024L * 1024L
        private const val MIN_BYTES = 500L * 1024L * 1024L
        private const val EXPECTED_SHA256 = "c5f39b4191926786c3e6668b62af4d6eb15248dfc7a5348252a9b406f33f2108"
        private const val MODEL_URL = "https://huggingface.co/litert-community/Qwen3-0.6B/resolve/e6687177e00897731e7716267eebd4eba0dde7c2/Qwen3-0.6B.litertlm"
    }

    private val modelDirectory = File(context.filesDir, "models")
    val modelFile = File(modelDirectory, "qwen3-0.6b.litertlm")

    fun isInstalled(): Boolean = modelFile.isFile && modelFile.length() in MIN_BYTES..MAX_BYTES

    fun download(onProgress: (downloaded: Long, total: Long) -> Unit): File {
        modelDirectory.mkdirs()
        val temporary = File(modelDirectory, "qwen3-0.6b.litertlm.part")
        if (temporary.exists()) temporary.delete()

        val connection = URL(MODEL_URL).openConnection() as HttpURLConnection
        connection.connectTimeout = 20_000
        connection.readTimeout = 60_000
        connection.instanceFollowRedirects = true
        connection.setRequestProperty("User-Agent", "UniversalAI-Android/0.2")
        try {
            require(connection.responseCode == HttpURLConnection.HTTP_OK) {
                "Model server returned HTTP ${connection.responseCode}"
            }
            val finalHost = connection.url.host.lowercase()
            require(finalHost == "huggingface.co" ||
                finalHost.endsWith(".huggingface.co") ||
                finalHost.endsWith(".hf.co")) { "Model download redirected to an untrusted host" }

            val total = connection.contentLengthLong
            require(total in MIN_BYTES..MAX_BYTES) { "Unexpected model size: $total bytes" }
            val digest = MessageDigest.getInstance("SHA-256")
            var downloaded = 0L
            connection.inputStream.use { input ->
                temporary.outputStream().buffered().use { output ->
                    val buffer = ByteArray(64 * 1024)
                    while (true) {
                        val count = input.read(buffer)
                        if (count < 0) break
                        downloaded += count
                        require(downloaded <= MAX_BYTES) { "Model exceeds the permitted size" }
                        digest.update(buffer, 0, count)
                        output.write(buffer, 0, count)
                        onProgress(downloaded, total)
                    }
                }
            }
            require(downloaded == total && downloaded in MIN_BYTES..MAX_BYTES) {
                "Model download was incomplete"
            }
            val actualHash = digest.digest().joinToString("") { "%02x".format(it.toInt() and 0xff) }
            require(actualHash == EXPECTED_SHA256) { "Model checksum verification failed" }

            val backup = File(modelDirectory, "qwen3-0.6b.litertlm.bak")
            if (backup.exists()) backup.delete()
            if (modelFile.exists() && !modelFile.renameTo(backup)) {
                error("Could not preserve the previous model")
            }
            if (!temporary.renameTo(modelFile)) {
                if (backup.exists()) backup.renameTo(modelFile)
                error("Could not activate the verified model")
            }
            backup.delete()
            return modelFile
        } catch (error: Exception) {
            temporary.delete()
            throw error
        } finally {
            connection.disconnect()
        }
    }
}
