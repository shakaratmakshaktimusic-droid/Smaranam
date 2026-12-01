package com.example.ui.theme

import androidx.compose.ui.graphics.Color

/**
 * Visual identities for the six Smaranam devotional themes.
 *
 * Each theme owns its palette and artwork resource key. Artwork is intentionally
 * referenced by resource name so the app can ship optimized local WebP files rather
 * than loading remote images at runtime.
 */
enum class SmaranamTheme(
    val id: String,
    val displayName: String,
    val subtitle: String,
    val artworkResource: String,
    val palette: SmaranamThemePalette
) {
    DIVINE_DUSK(
        "divine_dusk", "Divine Dusk", "Krishna beneath a Vrindavan sunset",
        "theme_divine_dusk",
        SmaranamThemePalette(Color(0xFF100F2B), Color(0xFF241746), Color(0xFFE9BD72), Color(0xFF75A6B5), Color(0xFFFFF4E7), Color(0xFFD5C7E4))
    ),
    VRINDAVAN_MORNING(
        "vrindavan_morning", "Vrindavan Morning", "Golden light through sacred gardens",
        "theme_vrindavan_morning",
        SmaranamThemePalette(Color(0xFF10291F), Color(0xFF1B4936), Color(0xFFE9C77D), Color(0xFF78B59A), Color(0xFFFFF7E8), Color(0xFFD3E4D6))
    ),
    LOTUS_SERENITY(
        "lotus_serenity", "Lotus Serenity", "Lotus lakes and a peaceful dawn",
        "theme_lotus_serenity",
        SmaranamThemePalette(Color(0xFF241B35), Color(0xFF49304E), Color(0xFFE9B9C8), Color(0xFFB9A7D8), Color(0xFFFFF3F4), Color(0xFFE5D3E2))
    ),
    VEDIC_HERITAGE(
        "vedic_heritage", "Vedic Heritage", "Temple stone, saffron and bronze",
        "theme_vedic_heritage",
        SmaranamThemePalette(Color(0xFF2B1B13), Color(0xFF54331F), Color(0xFFE2A84F), Color(0xFFB77A45), Color(0xFFFFF0D8), Color(0xFFE5C9A8))
    ),
    MIDNIGHT_BHAKTI(
        "midnight_bhakti", "Midnight Bhakti", "Moonlit temples beneath a starry sky",
        "theme_midnight_bhakti",
        SmaranamThemePalette(Color(0xFF07152B), Color(0xFF102B4D), Color(0xFFD9C58E), Color(0xFF719BCB), Color(0xFFF1F5FF), Color(0xFFB9C8DF))
    ),
    SACRED_FOREST(
        "sacred_forest", "Sacred Forest", "Emerald woods touched by sunlight",
        "theme_sacred_forest",
        SmaranamThemePalette(Color(0xFF10251D), Color(0xFF1B3D2D), Color(0xFFD9B96F), Color(0xFF6EAA82), Color(0xFFF5F5E8), Color(0xFFC8D9C5))
    );

    companion object {
        fun fromId(id: String?): SmaranamTheme =
            entries.firstOrNull { it.id == id } ?: DIVINE_DUSK
    }
}

data class SmaranamThemePalette(
    val background: Color,
    val elevatedBackground: Color,
    val accent: Color,
    val secondaryAccent: Color,
    val textPrimary: Color,
    val textSecondary: Color
)
