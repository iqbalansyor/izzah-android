package com.iqbalansyori.izzah.domain.logic

import assertk.assertThat
import assertk.assertions.hasSize
import assertk.assertions.isEmpty
import assertk.assertions.isEqualTo
import assertk.assertions.isInstanceOf
import assertk.assertions.isNotNull
import com.iqbalansyori.izzah.domain.model.DayLog
import com.iqbalansyori.izzah.domain.model.JournalEntry
import com.iqbalansyori.izzah.domain.model.Mood
import com.iqbalansyori.izzah.domain.model.Prayer
import com.iqbalansyori.izzah.domain.model.Trigger
import kotlinx.datetime.DateTimeUnit
import kotlinx.datetime.DayOfWeek
import kotlinx.datetime.LocalDate
import kotlinx.datetime.LocalDateTime
import kotlinx.datetime.TimeZone
import kotlinx.datetime.plus
import kotlinx.datetime.toInstant
import org.junit.jupiter.api.Test

class InsightEngineTest {
    private val zone = TimeZone.UTC
    private val start = LocalDate(2026, 11, 2) // a Monday

    private fun days(n: Int, slipOffsets: Set<Int> = emptySet(), prayers: (Int) -> Int = { 3 }): List<DayStat> =
        (0 until n).map { i ->
            DayStat(
                date = start.plus(i, DateTimeUnit.DAY), number = i + 1, prayersDone = prayers(i),
                prayers = Prayer.entries.take(prayers(i)).toSet(), checkin = true, slip = i in slipOffsets, isToday = i == n - 1,
            )
        }

    private fun ready(r: InsightResult) = (r as InsightResult.Ready).insights

    @Test
    fun `fewer than 14 days is not enough`() {
        val r = InsightEngine.compute(days(10), emptyList(), emptyList(), zone)
        assertThat(r).isEqualTo(InsightResult.NotEnough(10, 14))
    }

    @Test
    fun `a clean log has no patterns`() {
        assertThat(ready(InsightEngine.compute(days(20), emptyList(), emptyList(), zone))).isEmpty()
    }

    @Test
    fun `slips clustered on one weekday are reported`() {
        // offsets 5,12,19 are Saturdays
        val r = ready(InsightEngine.compute(days(21, setOf(5, 12, 19)), emptyList(), emptyList(), zone))
        val w = r.filterIsInstance<Insight.SlipWeekday>().single()
        assertThat(w.day).isEqualTo(DayOfWeek.SATURDAY)
        assertThat(w.percent).isEqualTo(100)
    }

    @Test
    fun `slips spread over weekdays report no weekday`() {
        val r = ready(InsightEngine.compute(days(21, setOf(1, 3, 6, 11)), emptyList(), emptyList(), zone))
        assertThat(r.filterIsInstance<Insight.SlipWeekday>()).isEmpty()
    }

    @Test
    fun `most common trigger on slip days is reported`() {
        val ds = days(21, setOf(2, 8, 15))
        val logs = listOf(2, 8, 15).mapIndexed { i, off ->
            DayLog(start.plus(off, DateTimeUnit.DAY), slip = true, triggers = if (i < 2) setOf(Trigger.BORED, Trigger.TIRED) else setOf(Trigger.BORED))
        }
        val t = ready(InsightEngine.compute(ds, logs, emptyList(), zone)).filterIsInstance<Insight.TopTrigger>().single()
        assertThat(t.trigger).isEqualTo(Trigger.BORED)
        assertThat(t.count).isEqualTo(3)
        assertThat(t.total).isEqualTo(3)
    }

    @Test
    fun `a shaky mood the day before slips is reported`() {
        val ds = days(21, setOf(4, 9, 16))
        val entries = listOf(3, 8, 15).map {
            JournalEntry(createdAt = LocalDateTime(start.plus(it, DateTimeUnit.DAY), kotlinx.datetime.LocalTime(21, 0)).toInstant(zone), mood = Mood.SHAKY, note = "")
        }
        val m = ready(InsightEngine.compute(ds, emptyList(), entries, zone)).filterIsInstance<Insight.MoodBeforeSlip>().single()
        assertThat(m.mood).isEqualTo(Mood.SHAKY)
        assertThat(m.count).isEqualTo(3)
    }

    @Test
    fun `a strong mood before slips is not reported`() {
        val ds = days(21, setOf(4, 9, 16))
        val entries = listOf(3, 8, 15).map {
            JournalEntry(createdAt = LocalDateTime(start.plus(it, DateTimeUnit.DAY), kotlinx.datetime.LocalTime(21, 0)).toInstant(zone), mood = Mood.STRONG, note = "")
        }
        assertThat(ready(InsightEngine.compute(ds, emptyList(), entries, zone)).filterIsInstance<Insight.MoodBeforeSlip>()).isEmpty()
    }

    @Test
    fun `slips only on incomplete prayer days report the protective pattern`() {
        // even days log all five prayers and are clean; odd days log fewer and some slip
        val slipDays = setOf(1, 5, 9, 13)
        val ds = days(21, slipDays) { if (it % 2 == 0) 5 else 2 }
        val p = ready(InsightEngine.compute(ds, emptyList(), emptyList(), zone)).filterIsInstance<Insight.PrayerProtective>().single()
        assertThat(p.fullPercent).isEqualTo(0)
        assertThat(p.otherPercent).isEqualTo(40)
    }

    @Test
    fun `no more than five cards and strongest first`() {
        val r = ready(InsightEngine.compute(days(21, setOf(5, 12, 19)), emptyList(), emptyList(), zone))
        assertThat(r.size <= 5).isEqualTo(true)
        assertThat(r.zipWithNext().all { (a, b) -> a.strength >= b.strength }).isEqualTo(true)
    }
}
