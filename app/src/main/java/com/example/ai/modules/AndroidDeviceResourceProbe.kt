package com.example.ai.modules

import android.app.ActivityManager
import android.content.Context
import android.os.Build
import android.os.StatFs
import java.io.File

/** Reads device admission signals without starting or loading any model. */
class AndroidDeviceResourceProbe(context: Context) {
    private val appContext = context.applicationContext

    fun snapshot(): DeviceResources {
        val activityManager = appContext.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
        val memory = ActivityManager.MemoryInfo()
        activityManager.getMemoryInfo(memory)

        val storage = StatFs(appContext.filesDir.absolutePath)
        val mib = 1024L * 1024L

        return DeviceResources(
            totalRamMb = (memory.totalMem / mib).coerceAtMost(Int.MAX_VALUE.toLong()).toInt(),
            availableRamMb = (memory.availMem / mib).coerceAtMost(Int.MAX_VALUE.toLong()).toInt(),
            appMemoryClassMb = activityManager.memoryClass,
            freeStorageMb = storage.availableBytes / mib,
            isLowRamDevice = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.KITKAT) {
                activityManager.isLowRamDevice
            } else {
                false
            }
        )
    }
}