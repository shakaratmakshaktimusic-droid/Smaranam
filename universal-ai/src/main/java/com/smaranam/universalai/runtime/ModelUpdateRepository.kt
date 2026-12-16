package com.smaranam.universalai.runtime

import android.content.Context
import org.json.JSONObject
import java.io.BufferedInputStream
import java.io.File
import java.io.FileOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest

/**
 * Downloads model packages only. It never performs inference or uploads user data.
 *
 * The app accepts only HTTPS URLs from the project manifest and known model-host domains.
 * A package is staged, length/hash checked, then atomically moved into place. The current
 * installed model is never overwritten by an incomplete or corrupt download.
 */
class ModelUpdateRepository(
    context: Context,
    private val manifestUrl: String = DEFAULT_MANIFEST_URL
) {
    private val appContext = context.applicationContext
    private val modelDirectory = File(appContext.filesDir, "models")

    data class ModelRelease(
        val version: Int,
        val fileName: String,
        val downloadUrl: String,
        val sha256: String,
        val sizeBytes: Long,
        val minimumAppVersion: Int
    )

    sealed interface CheckResult {
        data class Available(val release: ModelRelease) : CheckResult
        data class NoRelease(val message: String) : CheckResult
        data class Failed(val reason: String) : CheckResult
    }

    fun checkForUpdate(installedVersion: Int): CheckResult = try {
        val root = JSONObject(readHttpsText(manifestUrl, MAX_MANIFEST_BYTES))
        require(root.optInt("schemaVersion") == 1) { "Unsupported model manifest schema" }
        val model = root.optJSONObject("latestModel")
        if (model == null) {
            CheckResult.NoRelease(root.optString("message", "No model release is published yet."))
        } else {
            val release = ModelRelease(
                version = model.getInt("version"),
                fileName = model.getString("fileName"),
                downloadUrl = model.getString("downloadUrl"),
                sha256 = model.getString("sha256").lowercase(),
                sizeBytes = model.getLong("sizeBytes"),
                minimumAppVersion = model.optInt("minimumAppVersion", 1)
            )
            require(release.version > 0) { "Invalid model version" }
            require(release.version > installedVersion) { "No newer model version is available" }
            require(release.fileName.matches(Regex("[A-Za-z0-9._-]{1,100}\\.gguf"))) { "Invalid model filename" }
            require(release.sha256.matches(Regex("[a-f0-9]{64}"))) { "Invalid SHA-256 digest" }
            require(release.sizeBytes in 1..MAX_MODEL_BYTES) { "Model package exceeds the allowed size" }
            validateHttpsUrl(release.downloadUrl)
            CheckResult.Available(release)
        }
    } catch (error: Exception) {
        CheckResult.Failed(error.message ?: "Could not check for model updates")
    }

    fun downloadAndVerify(release: ModelRelease, onProgress: (Long, Long) -> Unit = { _, _ -> }): File {
        validateHttpsUrl(release.downloadUrl)
        require(release.sizeBytes in 1..MAX_MODEL_BYTES)
        require(release.sha256.matches(Regex("[a-f0-9]{64}")))
        require(release.fileName.matches(Regex("[A-Za-z0-9._-]{1,100}\\.gguf")))

        if (!modelDirectory.exists() && !modelDirectory.mkdirs()) {
            error("Could not create private model directory")
        }
        val staging = File(modelDirectory, "${release.fileName}.part")
        val installed = File(modelDirectory, release.fileName)
        staging.delete()

        try {
            val connection = openHttpsConnection(release.downloadUrl)
            try {
                val advertisedLength = connection.contentLengthLong
                if (advertisedLength > 0 && advertisedLength != release.sizeBytes) {
                    error("Download size does not match the update manifest")
                }
                BufferedInputStream(connection.inputStream).use { input ->
                    FileOutputStream(staging).use { output ->
                        val digest = MessageDigest.getInstance("SHA-256")
                        val buffer = ByteArray(DEFAULT_BUFFER_SIZE)
                        var total = 0L
                        while (true) {
                            val count = input.read(buffer)
                            if (count < 0) break
                            total += count
                            if (total > release.sizeBytes || total > MAX_MODEL_BYTES) {
                                error("Model download exceeded its declared size")
                            }
                            digest.update(buffer, 0, count)
                            output.write(buffer, 0, count)
                            onProgress(total, release.sizeBytes)
                        }
                        output.fd.sync()
                        require(total == release.sizeBytes) { "Model download was incomplete" }
                        val actualHash = digest.digest().joinToString("") { "%02x".format(it) }
                        require(actualHash == release.sha256) { "Model SHA-256 verification failed" }
                    }
                }
            } finally {
                connection.disconnect()
            }

            if (installed.exists() && !installed.delete()) {
                error("Could not replace previous model package")
            }
            if (!staging.renameTo(installed)) {
                error("Could not activate verified model package")
            }
            installed
        } catch (error: Exception) {
            staging.delete()
            throw error
        }
    }

    private fun readHttpsText(url: String, maxBytes: Int): String {
        val connection = openHttpsConnection(url)
        try {
            val bytes = connection.inputStream.use { input ->
                val output = java.io.ByteArrayOutputStream()
                val buffer = ByteArray(4096)
                var total = 0
                while (true) {
                    val count = input.read(buffer)
                    if (count < 0) break
                    total += count
                    require(total <= maxBytes) { "Manifest is too large" }
                    output.write(buffer, 0, count)
                }
                output.toByteArray()
            }
            return bytes.toString(Charsets.UTF_8)
        } finally {
            connection.disconnect()
        }
    }

    private fun openHttpsConnection(rawUrl: String): HttpURLConnection {
        var current = URL(rawUrl)
        repeat(MAX_REDIRECTS + 1) { redirect ->
            validateHttpsUrl(current.toString())
            val connection = (current.openConnection() as HttpURLConnection).apply {
                connectTimeout = CONNECT_TIMEOUT_MS
                readTimeout = READ_TIMEOUT_MS
                instanceFollowRedirects = false
                requestMethod = "GET"
                setRequestProperty("Accept", "application/octet-stream, application/json")
                setRequestProperty("User-Agent", "UniversalAI-Android")
            }
            val status = connection.responseCode
            if (status in 200..299) return connection
            if (status in 300..399 && redirect < MAX_REDIRECTS) {
                val location = connection.getHeaderField("Location")
                connection.disconnect()
                require(!location.isNullOrBlank()) { "Update server returned an invalid redirect" }
                current = URL(current, location)
            } else {
                connection.disconnect()
                error("Update server returned HTTP $status")
            }
        }
        error("Too many update redirects")
    }

    private fun validateHttpsUrl(rawUrl: String) {
        val url = URL(rawUrl)
        require(url.protocol.equals("https", ignoreCase = true)) { "Only HTTPS update sources are permitted" }
        val host = url.host.lowercase()
        val allowed = ALLOWED_HOSTS.any { host == it || host.endsWith(".$it") }
        require(allowed) { "Update host is not on the allowlist" }
    }

    companion object {
        const val DEFAULT_MANIFEST_URL =
            "https://raw.githubusercontent.com/shakaratmakshaktimusic-droid/Smaranam/research/universal-on-device-intelligence/universal-ai/model-manifest.json"
        private const val CONNECT_TIMEOUT_MS = 15_000
        private const val READ_TIMEOUT_MS = 60_000
        private const val MAX_REDIRECTS = 5
        private const val MAX_MANIFEST_BYTES = 64 * 1024
        private const val MAX_MODEL_BYTES = 1_500_000_000L
        private val ALLOWED_HOSTS = setOf(
            "raw.githubusercontent.com",
            "github.com",
            "huggingface.co",
            "hf.co",
            "xethub.hf.co"
        )
    }
}
