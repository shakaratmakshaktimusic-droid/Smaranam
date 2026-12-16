package com.smaranam.universalai.knowledge

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [28])
class LocalKnowledgeEngineTest {
    private val engine by lazy { LocalKnowledgeEngine(RuntimeEnvironment.getApplication()) }

    @Test
    fun retrievesPhotosynthesisWithSource() {
        val result = engine.answer("What is photosynthesis?")
        assertTrue(result.text.contains("green plants"))
        assertNotNull(result.source)
    }

    @Test
    fun retrievesGravityWithSource() {
        val result = engine.answer("Explain gravity")
        assertTrue(result.text.contains("attractive force"))
        assertEquals("Gravity", result.matchedTitle)
    }

    @Test
    fun retrievesNewtonLawsFromSpecificParaphrase() {
        val result = engine.answer("How does force affect motion according to Newton's laws?")
        assertEquals("Newton's laws of motion", result.matchedTitle)
        assertNotNull(result.source)
    }

    @Test
    fun abstainsWhenGenericQuestionMatchesMultipleTopics() {
        val result = engine.answer("Explain force")
        assertTrue(result.source == null)
        assertTrue(result.text.contains("don't have a sufficiently reliable"))
    }

    @Test
    fun doesNotInventAnswerWhenKnowledgeIsMissing() {
        val result = engine.answer("What is the capital of Atlantis?")
        assertTrue(result.source == null)
        assertTrue(result.text.contains("don't have a sufficiently reliable"))
    }

    @Test
    fun answersPrivacyQuestion() {
        val result = engine.answer("How does this assistant protect privacy?")
        assertNotNull(result.source)
        assertTrue(result.text.contains("on the device"))
    }
}
