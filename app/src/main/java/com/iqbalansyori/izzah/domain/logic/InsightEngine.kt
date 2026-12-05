package com.iqbalansyori.izzah.domain.logic

import com.iqbalansyori.izzah.domain.model.DayLog
import com.iqbalansyori.izzah.domain.model.JournalEntry
import com.iqbalansyori.izzah.domain.model.Mood
import com.iqbalansyori.izzah.domain.model.Trigger
import kotlinx.datetime.DateTimeUnit
import kotlinx.datetime.DayOfWeek
import kotlinx.datetime.LocalDate
import kotlinx.datetime.TimeZone
import kotlinx.datetime.minus
import kotlinx.datetime.toLocalDateTime
import kotlin.math.roundToInt

enum class InsightAction { JEDA, SHOLAT, JURNAL }

sealed interface Insight {
    val strength: Double
    val action: InsightAction

    data class SlipWeekday(val day: DayOfWeek, val percent: Int, override val strength: Double) : Insight {
        override val action = InsightAction.JEDA
    }

    data class TopTrigger(val trigger: Trigger, val count: Int, val total: Int, override val strength: Double) : Insight {
        override val action = InsightAction.JEDA
    }

    data class MoodBeforeSlip(val mood: Mood, val count: Int, val total: Int, override val strength: Double) : Insight {
        override val action = InsightAction.JURNAL
    }

    data class PrayerProtective(val fullPercent: Int, val otherPercent: Int, override val strength: Double) : Insight {
        override val action = InsightAction.SHOLAT
    }
}

sealed interface InsightResult {
    data class NotEnough(val days: Int, val needed: Int) : InsightResult
    data class Ready(val insights: List<Insight>) : InsightResult
}

// Descriptive only: each rule needs a minimum sample and a clear margin, so a thin log yields no card rather than a wrong one.
object InsightEngine {
    const val MIN_DAYS = 14
    private const val MAX_CARDS = 5

    fun compute(days: List<DayStat>, logs: List<DayLog>, entries: List<JournalEntry>, zone: TimeZone): InsightResult {
        if (days.size < MIN_DAYS) return InsightResult.NotEnough(days.size, MIN_DAYS)
        val found = listOfNotNull(
            slipWeekday(days),
            topTrigger(days, logs),
            moodBeforeSlip(days, entries, zone),
            prayerProtective(days),
        )
        return InsightResult.Ready(found.sortedByDescending { it.strength }.take(MAX_CARDS))
    }

    private fun slipWeekday(days: List<DayStat>): Insight? {
        val slips = days.filter { it.slip }
        if (slips.size < 3) return null
        val (day, count) = slips.groupingBy { it.date.dayOfWeek }.eachCount().entries
            .sortedWith(compareByDescending<Map.Entry<DayOfWeek, Int>> { it.value }.thenBy { it.key.ordinal })
            .first().let { it.key to it.value }
        val share = count.toDouble() / slips.size
        if (count < 2 || share < .4) return null
        return Insight.SlipWeekday(day, (share * 100).roundToInt(), share)
    }

    private fun topTrigger(days: List<DayStat>, logs: List<DayLog>): Insight? {
        val slipDates = days.filter { it.slip }.map { it.date }.toSet()
        val withTriggers = logs.filter { it.date in slipDates && it.triggers.isNotEmpty() }
        if (withTriggers.size < 3) return null
        val (trigger, count) = withTriggers.flatMap { it.triggers }.groupingBy { it }.eachCount().entries
            .sortedWith(compareByDescending<Map.Entry<Trigger, Int>> { it.value }.thenBy { it.key.ordinal })
            .first().let { it.key to it.value }
        val share = count.toDouble() / withTriggers.size
        if (count < 2 || share < .4) return null
        return Insight.TopTrigger(trigger, count, withTriggers.size, share)
    }

    private fun moodBeforeSlip(days: List<DayStat>, entries: List<JournalEntry>, zone: TimeZone): Insight? {
        val moodByDay: Map<LocalDate, Mood> = entries.filter { it.mood != null }
            .sortedBy { it.createdAt }
            .associate { it.createdAt.toLocalDateTime(zone).date to it.mood!! }
        val before = days.filter { it.slip }.mapNotNull { moodByDay[it.date.minus(1, DateTimeUnit.DAY)] }
        if (before.size < 3) return null
        val (mood, count) = before.groupingBy { it }.eachCount().entries
            .sortedWith(compareByDescending<Map.Entry<Mood, Int>> { it.value }.thenBy { it.key.ordinal })
            .first().let { it.key to it.value }
        val share = count.toDouble() / before.size
        if (mood != Mood.SHAKY && mood != Mood.HEAVY) return null
        if (count < 2 || share < .5) return null
        return Insight.MoodBeforeSlip(mood, count, before.size, share)
    }

    // today is left out: its prayers are still being logged, so it would always look like an "incomplete" day
    private fun prayerProtective(days: List<DayStat>): Insight? {
        val past = days.filter { !it.isToday }
        val full = past.filter { it.prayersDone == 5 }
        val other = past.filter { it.prayersDone < 5 }
        if (full.size < 5 || other.size < 5) return null
        val otherSlips = other.count { it.slip }
        if (otherSlips < 2) return null
        val fullRate = full.count { it.slip }.toDouble() / full.size
        val otherRate = otherSlips.toDouble() / other.size
        val diff = otherRate - fullRate
        if (diff < .15) return null
        return Insight.PrayerProtective((fullRate * 100).roundToInt(), (otherRate * 100).roundToInt(), diff)
    }
}
