package com.iqbalansyori.izzah.presentation.insights

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.logic.InsightEngine
import com.iqbalansyori.izzah.domain.logic.InsightResult
import com.iqbalansyori.izzah.domain.repository.DayLogStore
import com.iqbalansyori.izzah.domain.repository.JournalRepository
import com.iqbalansyori.izzah.domain.repository.JourneyRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn

data class InsightsState(val isPlus: Boolean = false, val result: InsightResult? = null)

class InsightsViewModel(
    journey: JourneyRepository,
    logs: DayLogStore,
    journal: JournalRepository,
    settings: SettingsRepository,
    time: TimeSource,
) : ViewModel() {
    val state: StateFlow<InsightsState> = combine(
        journey.observeJourney(), logs.observeAll(), journal.observeEntries(), settings.settings,
    ) { j, dayLogs, entries, s ->
        InsightsState(s.isPlus, if (s.isPlus) InsightEngine.compute(j.days, dayLogs, entries, time.zone) else null)
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), InsightsState())
}
