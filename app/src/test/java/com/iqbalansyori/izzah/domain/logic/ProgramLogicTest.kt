package com.iqbalansyori.izzah.domain.logic

import assertk.assertThat
import assertk.assertions.isEqualTo
import kotlinx.datetime.LocalDate
import org.junit.jupiter.api.Test

class ProgramLogicTest {
    private val start = LocalDate(2026, 12, 1)

    @Test
    fun `day one on the start date and never before`() {
        assertThat(ProgramLogic.unlockedDay(start, start)).isEqualTo(1)
        assertThat(ProgramLogic.unlockedDay(start, LocalDate(2026, 11, 20))).isEqualTo(1)
        assertThat(ProgramLogic.unlockedDay(null, start)).isEqualTo(1)
    }

    @Test
    fun `unlocks one day per calendar day and stops at 30`() {
        assertThat(ProgramLogic.unlockedDay(start, LocalDate(2026, 12, 5))).isEqualTo(5)
        assertThat(ProgramLogic.unlockedDay(start, LocalDate(2027, 3, 1))).isEqualTo(30)
    }

    @Test
    fun `missed days wait instead of disappearing`() {
        val s = { d: Int -> ProgramLogic.status(d, unlocked = 5, done = setOf(1, 2), started = true) }
        assertThat(s(1)).isEqualTo(ProgramDayStatus.DONE)
        assertThat(s(3)).isEqualTo(ProgramDayStatus.WAITING)
        assertThat(s(5)).isEqualTo(ProgramDayStatus.TODAY)
        assertThat(s(6)).isEqualTo(ProgramDayStatus.LOCKED)
    }

    @Test
    fun `nothing is open before the program is started`() {
        assertThat(ProgramLogic.status(1, 1, emptySet(), started = false)).isEqualTo(ProgramDayStatus.LOCKED)
    }
}
