package com.example.ai.modules

/** Lightweight, model-agnostic capability planning. RAM tiers are admission hints, not guarantees. */
enum class CapabilityId { LANGUAGE_CORE, VOICE_IO, IMAGE_UNDERSTANDING, VIDEO_UNDERSTANDING, ANDROID_AGENT, IMAGE_GENERATION }
enum class CapabilityAvailability { READY, NOT_INSTALLED, DISABLED_BY_USER, DEVICE_BELOW_MINIMUM, INSUFFICIENT_MEMORY_HEADROOM, DEVICE_BENCHMARK_REQUIRED }
enum class RamTier { BELOW_4_GB, GB_4, GB_6, GB_8_OR_MORE }

data class DeviceResources(
    val totalRamMb: Int,
    val availableRamMb: Int,
    val appMemoryClassMb: Int,
    val freeStorageMb: Long,
    /** Android's low-RAM classification is a tuning signal, never a blanket capability ban. */
    val isLowRamDevice: Boolean,
    val hasNeuralAccelerator: Boolean = false
) {
    init {
        require(totalRamMb > 0)
        require(availableRamMb >= 0)
        require(appMemoryClassMb > 0)
        require(freeStorageMb >= 0)
    }

    val ramTier: RamTier
        get() = when {
            totalRamMb >= 8 * 1024 -> RamTier.GB_8_OR_MORE
            totalRamMb >= 6 * 1024 -> RamTier.GB_6
            totalRamMb >= 4 * 1024 -> RamTier.GB_4
            else -> RamTier.BELOW_4_GB
        }
}

data class CapabilitySpec(
    val id: CapabilityId,
    val minimumRamMb: Int,
    val estimatedPeakRamMb: Int,
    val minimumAppMemoryClassMb: Int,
    val minimumFreeStorageMb: Long,
    val requiresDeviceBenchmark: Boolean,
    val heavy: Boolean
)

data class CapabilityRequest(
    val installed: Set<CapabilityId>,
    val enabled: Set<CapabilityId>,
    val benchmarkPassed: Set<CapabilityId> = emptySet()
)

data class CapabilityDecision(
    val id: CapabilityId,
    val availability: CapabilityAvailability,
    val estimatedPeakRamMb: Int,
    val explanation: String
)

object CapabilityCatalog {
    val all: List<CapabilitySpec> = listOf(
        CapabilitySpec(CapabilityId.LANGUAGE_CORE, 4096, 700, 192, 250, true, false),
        CapabilitySpec(CapabilityId.VOICE_IO, 4096, 350, 192, 150, true, false),
        // Small quantised image models must be viable on 4 GB devices; NPU is optional.
        CapabilitySpec(CapabilityId.IMAGE_UNDERSTANDING, 4096, 450, 192, 250, true, true),
        // Video support begins with sequential, sparse-frame analysis, not continuous real-time video.
        CapabilitySpec(CapabilityId.VIDEO_UNDERSTANDING, 4096, 650, 192, 350, true, true),
        // Agent orchestration is lightweight; complex tasks may still require more capable models.
        CapabilitySpec(CapabilityId.ANDROID_AGENT, 4096, 350, 192, 200, true, false),
        CapabilitySpec(CapabilityId.IMAGE_GENERATION, 8192, 1800, 384, 1500, true, true)
    )

    fun get(id: CapabilityId): CapabilitySpec = all.first { it.id == id }
}

object CapabilityPlanner {
    private const val MEMORY_SAFETY_RESERVE_MB = 512

    fun plan(device: DeviceResources, request: CapabilityRequest): List<CapabilityDecision> =
        CapabilityCatalog.all.map { spec ->
            val status = when {
                spec.id !in request.installed -> CapabilityAvailability.NOT_INSTALLED
                spec.id !in request.enabled -> CapabilityAvailability.DISABLED_BY_USER
                device.totalRamMb < spec.minimumRamMb ||
                    device.appMemoryClassMb < spec.minimumAppMemoryClassMb ||
                    device.freeStorageMb < spec.minimumFreeStorageMb ->
                    CapabilityAvailability.DEVICE_BELOW_MINIMUM
                device.availableRamMb < spec.estimatedPeakRamMb + MEMORY_SAFETY_RESERVE_MB ->
                    CapabilityAvailability.INSUFFICIENT_MEMORY_HEADROOM
                spec.requiresDeviceBenchmark && spec.id !in request.benchmarkPassed ->
                    CapabilityAvailability.DEVICE_BENCHMARK_REQUIRED
                else -> CapabilityAvailability.READY
            }
            CapabilityDecision(spec.id, status, spec.estimatedPeakRamMb, explanation(status))
        }

    /** Heavy specialists are serialised by default. This never starts a model. */
    fun canActivateAlongside(requested: CapabilityId, currentlyActive: Set<CapabilityId>): Boolean {
        if (!CapabilityCatalog.get(requested).heavy) return true
        return currentlyActive.none { active ->
            active != requested && CapabilityCatalog.get(active).heavy
        }
    }

    private fun explanation(status: CapabilityAvailability): String = when (status) {
        CapabilityAvailability.READY -> "Device checks passed."
        CapabilityAvailability.NOT_INSTALLED -> "Install this optional module first."
        CapabilityAvailability.DISABLED_BY_USER -> "Disabled in capability settings."
        CapabilityAvailability.DEVICE_BELOW_MINIMUM -> "Device does not meet the current memory, app-memory or storage floor."
        CapabilityAvailability.INSUFFICIENT_MEMORY_HEADROOM -> "Not enough currently available memory; retry when memory is available."
        CapabilityAvailability.DEVICE_BENCHMARK_REQUIRED -> "A local device benchmark must pass before activation."
    }
}
