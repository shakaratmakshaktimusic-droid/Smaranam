package com.example.ai.modules

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class CapabilityPlannerTest {
    private fun device(
        ramMb: Int = 4096,
        availableMb: Int = 2048,
        memoryClassMb: Int = 256,
        storageMb: Long = 8000,
        lowRam: Boolean = false
    ) = DeviceResources(ramMb, availableMb, memoryClassMb, storageMb, lowRam)

    @Test fun fourGbKeepsAdvancedModulesUnavailable() {
        val all = CapabilityId.values().toSet()
        val request = CapabilityRequest(all, all, all)
        val result = CapabilityPlanner.plan(device(), request).associateBy { it.id }
        assertEquals(CapabilityAvailability.READY, result.getValue(CapabilityId.LANGUAGE_CORE).availability)
        assertEquals(CapabilityAvailability.DEVICE_BELOW_MINIMUM, result.getValue(CapabilityId.IMAGE_UNDERSTANDING).availability)
        assertEquals(CapabilityAvailability.DEVICE_BELOW_MINIMUM, result.getValue(CapabilityId.VIDEO_UNDERSTANDING).availability)
        assertEquals(CapabilityAvailability.DEVICE_BELOW_MINIMUM, result.getValue(CapabilityId.ANDROID_AGENT).availability)
    }

    @Test fun sixGbCanQualifyForVisionAndAgentAfterBenchmark() {
        val all = CapabilityId.values().toSet()
        val result = CapabilityPlanner.plan(
            device(6144, 3072, 384),
            CapabilityRequest(all, all, all)
        ).associateBy { it.id }
        assertEquals(CapabilityAvailability.READY, result.getValue(CapabilityId.IMAGE_UNDERSTANDING).availability)
        assertEquals(CapabilityAvailability.READY, result.getValue(CapabilityId.ANDROID_AGENT).availability)
        assertEquals(CapabilityAvailability.DEVICE_BELOW_MINIMUM, result.getValue(CapabilityId.VIDEO_UNDERSTANDING).availability)
    }

    @Test fun eightGbStillRequiresBenchmarkForVideo() {
        val all = CapabilityId.values().toSet()
        val result = CapabilityPlanner.plan(
            device(8192, 4096, 512),
            CapabilityRequest(all, all)
        ).associateBy { it.id }
        assertEquals(CapabilityAvailability.DEVICE_BENCHMARK_REQUIRED, result.getValue(CapabilityId.VIDEO_UNDERSTANDING).availability)
    }

    @Test fun userDisabledModuleStaysDisabled() {
        val request = CapabilityRequest(
            installed = setOf(CapabilityId.IMAGE_UNDERSTANDING),
            enabled = emptySet(),
            benchmarkPassed = setOf(CapabilityId.IMAGE_UNDERSTANDING)
        )
        val result = CapabilityPlanner.plan(device(6144, 3072, 384), request).first()
        assertEquals(CapabilityAvailability.DISABLED_BY_USER, result.availability)
    }

    @Test fun heavyModulesCannotRunTogetherByDefault() {
        assertFalse(CapabilityPlanner.canActivateAlongside(
            CapabilityId.VIDEO_UNDERSTANDING, setOf(CapabilityId.IMAGE_UNDERSTANDING)
        ))
        assertTrue(CapabilityPlanner.canActivateAlongside(
            CapabilityId.ANDROID_AGENT, setOf(CapabilityId.IMAGE_UNDERSTANDING)
        ))
    }

    @Test fun lowRamDeviceIsRejectedEvenWithLargeReportedRam() {
        val request = CapabilityRequest(
            setOf(CapabilityId.LANGUAGE_CORE),
            setOf(CapabilityId.LANGUAGE_CORE),
            setOf(CapabilityId.LANGUAGE_CORE)
        )
        val result = CapabilityPlanner.plan(device(ramMb = 8192, lowRam = true), request).first()
        assertEquals(CapabilityAvailability.DEVICE_BELOW_MINIMUM, result.availability)
    }

    @Test fun insufficientMemoryHeadroomPreventsActivation() {
        val request = CapabilityRequest(
            setOf(CapabilityId.IMAGE_UNDERSTANDING),
            setOf(CapabilityId.IMAGE_UNDERSTANDING),
            setOf(CapabilityId.IMAGE_UNDERSTANDING)
        )
        val result = CapabilityPlanner.plan(device(6144, 1000, 384), request).first()
        assertEquals(CapabilityAvailability.INSUFFICIENT_MEMORY_HEADROOM, result.availability)
    }
}