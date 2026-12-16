package com.smaranam.universalai.runtime

import android.content.res.AssetManager

/**
 * Fail-closed model discovery. A UI must not claim inference is available merely because
 * the application installed successfully. The model bundle is intentionally absent until
 * its format, licence, parity and Android-device resource gates have passed.
 */
object LocalRuntimeStatus {
    private const val MODEL_ASSET = "models/assistant.tflite"

    data class State(
        val ready: Boolean,
        val detail: String
    )

    fun inspect(assets: AssetManager): State {
        val present = runCatching { assets.open(MODEL_ASSET).use { it.read() } }.isSuccess
        return if (present) {
            State(
                ready = false,
                detail = "A model file is present, but runtime validation and compatibility checks are still required."
            )
        } else {
            State(
                ready = false,
                detail = "The own-model candidates have not yet passed mobile conversion and device tests. Chat is disabled rather than returning pretend AI answers."
            )
        }
    }
}
