package com.example.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import com.example.domain.ThemeMode

@Immutable
data class FreedomGlassColors(
    val isDark: Boolean,
    val bgTop: Color,
    val bgBottom: Color,
    val orbGlow: Color,
    val glassSurface: Color,
    val glassSurfaceElevated: Color,
    val glassBorder: Color,
    val divider: Color,
    val navSurface: Color,
    val primaryAccent: Color,
    val onPrimaryAccent: Color,
    val primarySoft: Color,
    val devotionalGold: Color,
    val textPrimary: Color,
    val textSecondary: Color,
    val textMuted: Color,
    val shieldActive: Color,
    val lockedAmber: Color,
    val dangerCoral: Color
)

val LocalFreedomGlassColors = staticCompositionLocalOf { DarkGlassPalette }

private val DarkGlassPalette = FreedomGlassColors(
    isDark = true,
    bgTop = ForestDarkBgTop,
    bgBottom = ForestDarkBgBottom,
    orbGlow = ForestDarkOrbGlow,
    glassSurface = ForestDarkGlassSurface,
    glassSurfaceElevated = ForestDarkGlassSurfaceElevated,
    glassBorder = ForestDarkGlassBorder,
    divider = ForestDarkDivider,
    navSurface = ForestDarkNavSurface,
    primaryAccent = ForestDarkPrimary,
    onPrimaryAccent = ForestDarkOnPrimary,
    primarySoft = ForestDarkPrimarySoft,
    devotionalGold = DevotionalGoldDark,
    textPrimary = ForestDarkTextPrimary,
    textSecondary = ForestDarkTextSecondary,
    textMuted = ForestDarkTextMuted,
    shieldActive = ShieldActiveDark,
    lockedAmber = LockedAmberDark,
    dangerCoral = DangerCoralDark
)

private val LightGlassPalette = FreedomGlassColors(
    isDark = false,
    bgTop = ForestLightBgTop,
    bgBottom = ForestLightBgBottom,
    orbGlow = ForestLightOrbGlow,
    glassSurface = ForestLightGlassSurface,
    glassSurfaceElevated = ForestLightGlassSurfaceElevated,
    glassBorder = ForestLightGlassBorder,
    divider = ForestLightDivider,
    navSurface = ForestLightNavSurface,
    primaryAccent = ForestLightPrimary,
    onPrimaryAccent = ForestLightOnPrimary,
    primarySoft = ForestLightPrimarySoft,
    devotionalGold = DevotionalGoldLight,
    textPrimary = ForestLightTextPrimary,
    textSecondary = ForestLightTextSecondary,
    textMuted = ForestLightTextMuted,
    shieldActive = ShieldActiveLight,
    lockedAmber = LockedAmberLight,
    dangerCoral = DangerCoralLight
)

private val FreedomDarkColorScheme = darkColorScheme(
    primary = ForestDarkPrimary,
    onPrimary = ForestDarkOnPrimary,
    primaryContainer = Color(0xFF173154),
    onPrimaryContainer = ForestDarkTextPrimary,
    secondary = ShieldActiveDark,
    onSecondary = Color(0xFF061E1A),
    tertiary = DevotionalGoldDark,
    background = ForestDarkBgBottom,
    onBackground = ForestDarkTextPrimary,
    surface = Color(0xFF0A182D),
    onSurface = ForestDarkTextPrimary,
    surfaceVariant = Color(0xFF142A48),
    onSurfaceVariant = ForestDarkTextSecondary,
    outline = ForestDarkGlassBorder,
    error = DangerCoralDark
)

private val FreedomLightColorScheme = lightColorScheme(
    primary = ForestLightPrimary,
    onPrimary = ForestLightOnPrimary,
    primaryContainer = Color(0xFFD9E5F4),
    onPrimaryContainer = ForestLightTextPrimary,
    secondary = ShieldActiveLight,
    onSecondary = Color(0xFFFFFDF8),
    tertiary = DevotionalGoldLight,
    background = ForestLightBgTop,
    onBackground = ForestLightTextPrimary,
    surface = Color(0xFFFFFDF8),
    onSurface = ForestLightTextPrimary,
    surfaceVariant = Color(0xFFEFE5D2),
    onSurfaceVariant = ForestLightTextSecondary,
    outline = ForestLightGlassBorder,
    error = DangerCoralLight
)

object FreedomGlass {
    val colors: FreedomGlassColors
        @Composable get() = LocalFreedomGlassColors.current
}

@Composable
fun FreedomTheme(
    themeMode: ThemeMode = ThemeMode.SYSTEM,
    content: @Composable () -> Unit
) {
    val isDark = when (themeMode) {
        ThemeMode.DARK, ThemeMode.DIVINE_DUSK, ThemeMode.MIDNIGHT_BHAKTI,
        ThemeMode.SACRED_FOREST -> true
        ThemeMode.LIGHT, ThemeMode.VRINDAVAN_MORNING, ThemeMode.LOTUS_SERENITY,
        ThemeMode.VEDIC_HERITAGE -> false
        ThemeMode.SYSTEM -> isSystemInDarkTheme()
    }

    val base = if (isDark) DarkGlassPalette else LightGlassPalette
    val devotional = SmaranamTheme.fromId(themeMode.id).palette
    val usesDevotionalPalette = themeMode !in setOf(ThemeMode.SYSTEM, ThemeMode.DARK, ThemeMode.LIGHT)

    val glassPalette = if (usesDevotionalPalette) {
        base.copy(
            bgTop = devotional.background,
            bgBottom = devotional.elevatedBackground,
            orbGlow = devotional.secondaryAccent.copy(alpha = 0.34f),
            glassSurface = devotional.elevatedBackground.copy(alpha = 0.91f),
            glassSurfaceElevated = devotional.elevatedBackground.copy(alpha = 0.97f),
            glassBorder = devotional.accent.copy(alpha = 0.25f),
            divider = devotional.secondaryAccent.copy(alpha = 0.16f),
            navSurface = devotional.background.copy(alpha = 0.97f),
            primaryAccent = devotional.accent,
            onPrimaryAccent = if (isDark) Color(0xFF17131A) else Color(0xFFFFFDF8),
            primarySoft = devotional.accent.copy(alpha = 0.16f),
            devotionalGold = devotional.accent,
            textPrimary = devotional.textPrimary,
            textSecondary = devotional.textSecondary,
            textMuted = devotional.textSecondary.copy(alpha = 0.72f),
            shieldActive = devotional.secondaryAccent
        )
    } else base

    val baseScheme = if (isDark) FreedomDarkColorScheme else FreedomLightColorScheme
    val colorScheme = if (usesDevotionalPalette) {
        baseScheme.copy(
            primary = devotional.accent,
            onPrimary = glassPalette.onPrimaryAccent,
            primaryContainer = devotional.accent.copy(alpha = 0.22f),
            onPrimaryContainer = devotional.textPrimary,
            secondary = devotional.secondaryAccent,
            onSecondary = if (isDark) Color(0xFF071A15) else Color(0xFFFFFDF8),
            tertiary = devotional.accent,
            background = devotional.background,
            onBackground = devotional.textPrimary,
            surface = devotional.elevatedBackground,
            onSurface = devotional.textPrimary,
            surfaceVariant = devotional.elevatedBackground,
            onSurfaceVariant = devotional.textSecondary,
            outline = devotional.accent.copy(alpha = 0.32f)
        )
    } else baseScheme

    CompositionLocalProvider(LocalFreedomGlassColors provides glassPalette) {
        MaterialTheme(
            colorScheme = colorScheme,
            typography = FreedomTypography,
            content = content
        )
    }
}
