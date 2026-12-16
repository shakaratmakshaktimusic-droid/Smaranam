package com.smaranam.universalai.updates

import android.content.Context
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest

class KnowledgeUpdater(private val context: Context) {
    companion object {
        private const val MANIFEST_URL = "https://raw.githubusercontent.com/shakaratmakshaktimusic-droid/Smaranam/research/universal-on-device-intelligence/updates/manifest.json"
        private const val MAX_BYTES = 2 * 1024 * 1024
    }

    data class Result(val updated: Boolean, val message: String, val version: Int)

    fun checkAndInstall(currentVersion: Int): Result {
        val manifestBytes = fetch(MANIFEST_URL)
        val manifest = JSONObject(String(manifestBytes, Charsets.UTF_8))
        require(manifest.optInt("schema_version") == 1) { "Unsupported update manifest" }
        val nextVersion = manifest.getInt("knowledge_version")
        if (nextVersion <= currentVersion) return Result(false, "Knowledge is already up to date (v$currentVersion).", currentVersion)

        val minimumApp = manifest.optInt("minimum_app_version_code", 1)
        require(minimumApp <= 1) { "This update requires a newer app version." }
        val remote = URL(manifest.getString("knowledge_url"))
        require(remote.protocol == "https" && remote.host == "raw.githubusercontent.com") { "Untrusted update host" }
        require(remote.path.startsWith("/shakaratmakshaktimusic-droid/Smaranam/research/universal-on-device-intelligence/updates/")) { "Unexpected update path" }

        val bytes = fetch(remote.toString())
        val expected = manifest.getString("sha256").lowercase()
        val actual = MessageDigest.getInstance("SHA-256").digest(bytes).joinToString("") { "%02x".format(it.toInt() and 0xff) }
        require(actual == expected) { "Update checksum verification failed" }

        val pack = JSONObject(String(bytes, Charsets.UTF_8))
        require(pack.optInt("schema_version") == 1 && pack.optInt("version") == nextVersion) { "Knowledge pack version mismatch" }
        val entries = pack.optJSONArray("entries")
        require(entries != null && entries.length() in 1..5000) { "Invalid knowledge pack" }
        for (i in 0 until entries.length()) {
            val entry = entries.getJSONObject(i)
            require(entry.optString("title").isNotBlank() && entry.optString("answer").isNotBlank()) {
                "Invalid knowledge entry at index $i"
            }
        }

        val target = File(context.filesDir, "knowledge-pack.json")
        val temporary = File(context.filesDir, "knowledge-pack.json.tmp")
        val backup = File(context.filesDir, "knowledge-pack.json.bak")
        temporary.writeBytes(bytes)
        if (backup.exists()) backup.delete()
        if (target.exists() && !target.renameTo(backup)) {
            temporary.delete()
            error("Could not preserve previous knowledge pack")
        }
        if (!temporary.renameTo(target)) {
            if (backup.exists()) backup.renameTo(target)
            temporary.delete()
            error("Could not activate the downloaded knowledge pack")
        }
        return Result(true, manifest.optString("release_notes", "Knowledge updated."), nextVersion)
    }

    private fun fetch(address: String): ByteArray {
        val connection = URL(address).openConnection() as HttpURLConnection
        connection.connectTimeout = 10_000
        connection.readTimeout = 15_000
        connection.instanceFollowRedirects = false
        connection.setRequestProperty("User-Agent", "UniversalAI-Android/0.1")
        return try {
            require(connection.responseCode == HttpURLConnection.HTTP_OK) { "Update server returned HTTP ${connection.responseCode}" }
            val length = connection.contentLengthLong
            require(length <= MAX_BYTES) { "Update file is too large" }
            connection.inputStream.use { input ->
                val output = java.io.ByteArrayOutputStream()
                val buffer = ByteArray(8192)
                while (true) {
                    val count = input.read(buffer)
                    if (count < 0) break
                    require(output.size() + count <= MAX_BYTES) { "Update file exceeds size limit" }
                    output.write(buffer, 0, count)
                }
                output.toByteArray()
            }
        } finally {
            connection.disconnect()
        }
    }
}
