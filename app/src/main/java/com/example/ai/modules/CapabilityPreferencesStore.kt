package com.example.ai.modules

import android.content.Context

/**
 * Persists explicit user choices only. Installation state is always discovered
 * from PackageManager and must never be inferred from this preference store.
 */
class CapabilityPreferencesStore(context: Context) {
    private val preferences = context.applicationContext.getSharedPreferences(
        PREFERENCES_FILE,
        Context.MODE_PRIVATE
    )

    fun isEnabled(id: CapabilityId): Boolean {
        if (id == CapabilityId.LANGUAGE_CORE) return true
        return enabledIds().contains(id.name)
    }

    fun enabledCapabilities(): Set<CapabilityId> =
        enabledIds().mapNotNull { value ->
            runCatching { CapabilityId.valueOf(value) }.getOrNull()
        }.toSet() + CapabilityId.LANGUAGE_CORE

    fun setEnabled(id: CapabilityId, enabled: Boolean): Boolean {
        require(id != CapabilityId.LANGUAGE_CORE) {
            "The shared language core cannot be disabled independently."
        }
        val values = enabledIds().toMutableSet()
        if (enabled) values.add(id.name) else values.remove(id.name)
        return preferences.edit().putStringSet(KEY_ENABLED, values).commit()
    }

    private fun enabledIds(): Set<String> =
        preferences.getStringSet(KEY_ENABLED, emptySet())?.toSet().orEmpty()

    private companion object {
        const val PREFERENCES_FILE = "smaranam_capability_preferences"
        const val KEY_ENABLED = "enabled_capability_ids"
    }
}