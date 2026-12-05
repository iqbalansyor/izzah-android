package com.iqbalansyori.izzah.presentation.dzikir

import androidx.annotation.StringRes
import com.iqbalansyori.izzah.R
import kotlinx.datetime.LocalTime

enum class DhikrSession { MORNING, EVENING }

data class DhikrItem(
    @StringRes val arabic: Int,
    @StringRes val translit: Int,
    @StringRes val meaning: Int,
    @StringRes val source: Int,
    val repeat: Int,
)

// Placeholder items reuse the existing tasbih strings so the flow can be built before the verified
// morning/evening texts exist (see docs/plans/dzikir-pagi-petang-sources.md). Swap this list, not the screens.
object DhikrCatalog {
    private val placeholder = listOf(
        DhikrItem(R.string.dzikir_1, R.string.dzikir_1_translit, R.string.dzikir_1_meaning, R.string.dhikr_source_placeholder, 3),
        DhikrItem(R.string.dzikir_2, R.string.dzikir_2_translit, R.string.dzikir_2_meaning, R.string.dhikr_source_placeholder, 2),
        DhikrItem(R.string.dzikir_3, R.string.dzikir_3_translit, R.string.dzikir_3_meaning, R.string.dhikr_source_placeholder, 1),
    )

    fun items(session: DhikrSession): List<DhikrItem> = placeholder

    // evening starts at Asr; without a location we assume 15:00
    fun suggested(now: LocalTime, asr: LocalTime?): DhikrSession =
        if (now < (asr ?: LocalTime(15, 0))) DhikrSession.MORNING else DhikrSession.EVENING
}
