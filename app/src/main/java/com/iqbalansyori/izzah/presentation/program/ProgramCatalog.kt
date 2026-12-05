package com.iqbalansyori.izzah.presentation.program

import androidx.annotation.StringRes
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.presentation.dzikir.DhikrCategory

data class ProgramDay(@StringRes val prompt: Int, @StringRes val action: Int, val reading: DhikrCategory?)

object ProgramCatalog {
    val days = listOf(
        ProgramDay(R.string.program_d1_prompt, R.string.program_d1_action, null),
        ProgramDay(R.string.program_d2_prompt, R.string.program_d2_action, null),
        ProgramDay(R.string.program_d3_prompt, R.string.program_d3_action, null),
        ProgramDay(R.string.program_d4_prompt, R.string.program_d4_action, null),
        ProgramDay(R.string.program_d5_prompt, R.string.program_d5_action, null),
        ProgramDay(R.string.program_d6_prompt, R.string.program_d6_action, null),
        ProgramDay(R.string.program_d7_prompt, R.string.program_d7_action, null),
        ProgramDay(R.string.program_d8_prompt, R.string.program_d8_action, null),
        ProgramDay(R.string.program_d9_prompt, R.string.program_d9_action, DhikrCategory.SLEEP_WAKE),
        ProgramDay(R.string.program_d10_prompt, R.string.program_d10_action, null),
        ProgramDay(R.string.program_d11_prompt, R.string.program_d11_action, null),
        ProgramDay(R.string.program_d12_prompt, R.string.program_d12_action, null),
        ProgramDay(R.string.program_d13_prompt, R.string.program_d13_action, null),
        ProgramDay(R.string.program_d14_prompt, R.string.program_d14_action, null),
        ProgramDay(R.string.program_d15_prompt, R.string.program_d15_action, DhikrCategory.WORRY),
        ProgramDay(R.string.program_d16_prompt, R.string.program_d16_action, null),
        ProgramDay(R.string.program_d17_prompt, R.string.program_d17_action, null),
        ProgramDay(R.string.program_d18_prompt, R.string.program_d18_action, DhikrCategory.FORGIVENESS),
        ProgramDay(R.string.program_d19_prompt, R.string.program_d19_action, null),
        ProgramDay(R.string.program_d20_prompt, R.string.program_d20_action, null),
        ProgramDay(R.string.program_d21_prompt, R.string.program_d21_action, null),
        ProgramDay(R.string.program_d22_prompt, R.string.program_d22_action, null),
        ProgramDay(R.string.program_d23_prompt, R.string.program_d23_action, null),
        ProgramDay(R.string.program_d24_prompt, R.string.program_d24_action, null),
        ProgramDay(R.string.program_d25_prompt, R.string.program_d25_action, null),
        ProgramDay(R.string.program_d26_prompt, R.string.program_d26_action, null),
        ProgramDay(R.string.program_d27_prompt, R.string.program_d27_action, DhikrCategory.PROTECTION),
        ProgramDay(R.string.program_d28_prompt, R.string.program_d28_action, null),
        ProgramDay(R.string.program_d29_prompt, R.string.program_d29_action, null),
        ProgramDay(R.string.program_d30_prompt, R.string.program_d30_action, null),
    )

    @StringRes
    fun weekTitle(day: Int): Int = when ((day - 1) / 7) {
        0 -> R.string.program_week_1
        1 -> R.string.program_week_2
        2 -> R.string.program_week_3
        else -> R.string.program_week_4
    }
}
