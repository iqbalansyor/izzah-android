package com.iqbalansyori.izzah.presentation.home

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.logic.BarKind
import com.iqbalansyori.izzah.domain.logic.DayMath
import com.iqbalansyori.izzah.domain.localNow
import com.iqbalansyori.izzah.domain.model.Prayer
import com.iqbalansyori.izzah.domain.repository.JournalRepository
import com.iqbalansyori.izzah.domain.repository.JourneyRepository
import com.iqbalansyori.izzah.domain.repository.PrayerTimesRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.today
import com.iqbalansyori.izzah.presentation.dzikir.DhikrCatalog
import com.iqbalansyori.izzah.presentation.dzikir.DhikrSession
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.update
import kotlinx.datetime.LocalTime

class HomeViewModel(
    journey: JourneyRepository,
    journal: JournalRepository,
    prayers: PrayerTimesRepository,
    settings: SettingsRepository,
    private val time: TimeSource,
) : ViewModel() {
    private val selected = MutableStateFlow<Int?>(null)

    // the morning/evening dhikr label flips at Asr, so re-evaluate it while the screen is visible
    private val minute = flow {
        while (true) {
            emit(Unit)
            delay(60_000)
        }
    }

    private val base = combine(journey.observeJourney(), journey.observeToday(), prayers.observeToday(), settings.settings, minute) { j, today, times, s, _ ->
        val done = today.prayers
        val next = Prayer.entries.firstOrNull { it !in done }?.let { it to times?.get(it) }
        val session = DhikrCatalog.suggested(time.localNow().time, times?.get(Prayer.ASR))
        val doneOn = if (session == DhikrSession.MORNING) s.dhikrMorningDone else s.dhikrEveningDone
        HomeState(
            today = j.days.lastOrNull()?.date,
            kept = j.kept,
            streak = j.streak,
            longest = j.longest,
            slippedToday = j.slippedToday,
            target = j.target,
            bars = DayMath.homeBars(j),
            prayersToday = done,
            nextPrayer = next,
            dhikrSession = session,
            dhikrDone = doneOn == time.today(),
        )
    }

    val state: StateFlow<HomeState> = combine(base, selected, journal.observeEntries()) { s, sel, entries ->
        val bar = sel?.let { s.bars.getOrNull(it) }
        val day = bar?.day
        s.copy(
            selected = if (day != null) sel else null,
            sheetDay = day?.toUi(bar.kind, entries, time.zone),
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), HomeState())

    fun onAction(a: HomeAction) {
        when (a) {
            is HomeAction.TapBar -> {
                val bar = state.value.bars.getOrNull(a.index)
                if (bar == null || bar.kind == BarKind.FUTURE) return
                selected.update { if (it == a.index) null else a.index }
            }
            HomeAction.CloseSheet -> selected.value = null
        }
    }
}
