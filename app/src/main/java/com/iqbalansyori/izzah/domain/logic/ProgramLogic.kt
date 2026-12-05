package com.iqbalansyori.izzah.domain.logic

import kotlinx.datetime.LocalDate
import kotlinx.datetime.daysUntil

enum class ProgramDayStatus { DONE, TODAY, WAITING, LOCKED }

// A slip never feeds into any of this: the program only moves forward with the calendar and the person's own check-offs.
object ProgramLogic {
    const val DAYS = 30

    fun unlockedDay(start: LocalDate?, today: LocalDate): Int =
        if (start == null) 1 else (start.daysUntil(today) + 1).coerceIn(1, DAYS)

    fun status(day: Int, unlocked: Int, done: Set<Int>, started: Boolean): ProgramDayStatus = when {
        day in done -> ProgramDayStatus.DONE
        !started || day > unlocked -> ProgramDayStatus.LOCKED
        day == unlocked -> ProgramDayStatus.TODAY
        else -> ProgramDayStatus.WAITING
    }
}
