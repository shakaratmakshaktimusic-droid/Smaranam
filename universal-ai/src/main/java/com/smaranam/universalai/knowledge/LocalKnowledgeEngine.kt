package com.smaranam.universalai.knowledge

import android.content.Context
import org.json.JSONObject
import java.io.File
import java.util.Locale

data class LocalAnswer(
    val text: String,
    val source: String?,
    val matchedTitle: String?,
    val confidence: Double
)

/** Small, deterministic, offline retrieval engine. It does not pretend to be a generative model. */
class LocalKnowledgeEngine(private val context: Context) {
    private val activeFile = File(context.filesDir, "knowledge-pack.json")
    @Volatile private var entries: List<Entry> = emptyList()
    @Volatile var version: Int = 0
        private set

    private data class Entry(
        val title: String,
        val keywords: List<String>,
        val answer: String,
        val source: String
    )

    private data class ScoredEntry(val entry: Entry, val score: Double)

    init { reload() }

    @Synchronized
    fun reload() {
        val json = if (activeFile.isFile) {
            activeFile.readText()
        } else {
            context.assets.open("knowledge/knowledge-pack.json").bufferedReader().use { it.readText() }
        }
        val root = JSONObject(json)
        require(root.optInt("schema_version") == 1) { "Unsupported knowledge schema" }
        val parsed = root.getJSONArray("entries")
        require(parsed.length() in 1..5000) { "Invalid knowledge entry count" }
        val loaded = ArrayList<Entry>(parsed.length())
        for (i in 0 until parsed.length()) {
            val item = parsed.getJSONObject(i)
            val title = item.getString("title").take(160)
            val answer = item.getString("answer").take(5000)
            val source = item.optString("source", "Source not supplied").take(300)
            val words = item.getJSONArray("keywords")
            val keywords = (0 until words.length()).map { words.getString(it).lowercase(Locale.ROOT) }
            require(title.isNotBlank() && answer.isNotBlank() && keywords.isNotEmpty()) { "Invalid knowledge entry" }
            loaded += Entry(title, keywords, answer, source)
        }
        entries = loaded
        version = root.optInt("version", 0)
    }

    fun answer(question: String): LocalAnswer {
        val query = tokens(question).distinct()
        if (query.isEmpty()) return LocalAnswer("Please enter a question with a little more detail.", null, null, 0.0)

        val ranked = entries.map { entry ->
            val titleTokens = tokens(entry.title).toSet()
            val keywordTokens = entry.keywords.flatMap(::tokens).toSet()
            val matched = query.count { term ->
                term in keywordTokens || term in titleTokens || (term == "law" && "laws" in keywordTokens)
            }
            val coverage = matched.toDouble() / query.size
            val titleCoverage = query.count { it in titleTokens }.toDouble() / query.size
            val normalizedQuery = query.joinToString(" ")
            val normalizedTitle = tokens(entry.title).joinToString(" ")
            val phraseBonus = if (normalizedQuery.isNotEmpty() && normalizedTitle.contains(normalizedQuery)) 0.20 else 0.0
            val score = (coverage * 0.80 + titleCoverage * 0.20 + phraseBonus).coerceAtMost(1.0)
            ScoredEntry(entry, score)
        }.sortedByDescending { it.score }

        val best = ranked.firstOrNull() ?: return unknown()
        if (best.score < 0.50) return unknown()
        val runnerUp = ranked.getOrNull(1)
        // A generic query that fits multiple entries is not safe to answer by list order.
        if (runnerUp != null && runnerUp.score >= 0.50 && best.score - runnerUp.score < 0.08) return unknown()

        return LocalAnswer(best.entry.answer, best.entry.source, best.entry.title, best.score)
    }

    private fun unknown() = LocalAnswer(
        "I don't have a sufficiently reliable local source for that question yet. Try a more specific question, or update the knowledge pack. I won't invent an answer.",
        null, null, 0.0
    )

    private fun tokens(value: String): List<String> {
        val ignored = setOf("the", "is", "a", "an", "of", "to", "for", "in", "on", "and", "or", "what", "why", "how", "does", "do", "are", "was", "were", "tell", "me", "about", "explain", "please", "can", "you", "assistant", "protect", "second")
        return Regex("[\\p{L}\\p{N}]+").findAll(value.lowercase(Locale.ROOT))
            .map { it.value }.filter { it.length > 1 && it !in ignored }.toList()
    }
}
