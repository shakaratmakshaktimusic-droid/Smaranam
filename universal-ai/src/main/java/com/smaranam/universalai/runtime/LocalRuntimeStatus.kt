package com.smaranam.universalai.runtime

import android.content.res.AssetManager

/**
 * Fail-closed model discovery. Installing the APK never implies that inference is available.
 * Presence alone is insufficient: format, licence, parity and device resource gates must pass.
 */
object LocalRuntimeStatus {
    private const val MODEL_DIRECTORY = "models"
    private const val MODEL_ASSET = "assistant.tflite"

    data class State(
        val ready: Boolean,
        val detail: String
    )

    fun inspect(assets: AssetManager): State {
        val present = runCatching {
            assets.list(MODEL_DIRECTORY)?.contains(MODEL_ASSET) == true
        }.getOrDefault(false)

        return if (present) {
            State(
                ready = false,
                detail = "A model file is present, but tokenizer integration, runtime parity and Android resource checks are still required."
            )
        } else {
            State(
                ready = false,
                detail = "The project-owned model has not passed mobile conversion and physical-device tests. Chat remains disabled rather than returning pretend AI answers."
            )
        }
    }
}
