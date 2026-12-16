package com.example.ai.modules

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class CapabilityPreferencesStoreTest {
    @Test
    fun optionalModulesAreOffByDefaultAndPersistExplicitChoice() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        context.getSharedPreferences("smaranam_capability_preferences", Context.MODE_PRIVATE)
            .edit().clear().commit()

        val store = CapabilityPreferencesStore(context)
        assertFalse(store.isEnabled(CapabilityId.IMAGE_UNDERSTANDING))
        assertTrue(store.isEnabled(CapabilityId.LANGUAGE_CORE))

        assertTrue(store.setEnabled(CapabilityId.IMAGE_UNDERSTANDING, true))
        assertTrue(CapabilityPreferencesStore(context).isEnabled(CapabilityId.IMAGE_UNDERSTANDING))

        assertTrue(store.setEnabled(CapabilityId.IMAGE_UNDERSTANDING, false))
        assertFalse(CapabilityPreferencesStore(context).isEnabled(CapabilityId.IMAGE_UNDERSTANDING))
    }

    @Test
    fun coreCannotBeDisabled() {
        val store = CapabilityPreferencesStore(ApplicationProvider.getApplicationContext())
        val error = runCatching { store.setEnabled(CapabilityId.LANGUAGE_CORE, false) }.exceptionOrNull()
        assertTrue(error is IllegalArgumentException)
        assertTrue(store.isEnabled(CapabilityId.LANGUAGE_CORE))
    }

    @Test
    fun unknownPersistedIdsAreIgnored() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        context.getSharedPreferences("smaranam_capability_preferences", Context.MODE_PRIVATE)
            .edit().putStringSet("enabled_capability_ids", setOf("UNKNOWN_MODULE")).commit()

        val enabled = CapabilityPreferencesStore(context).enabledCapabilities()
        assertEquals(setOf(CapabilityId.LANGUAGE_CORE), enabled)
    }
}