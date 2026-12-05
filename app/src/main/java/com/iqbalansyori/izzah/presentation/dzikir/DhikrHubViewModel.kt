package com.iqbalansyori.izzah.presentation.dzikir

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.localNow
import com.iqbalansyori.izzah.domain.model.Prayer
import com.iqbalansyori.izzah.domain.repository.PrayerTimesRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.today
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn

data class DhikrHubState(val suggested: DhikrSession = DhikrSession.MORNING, val doneToday: Set<DhikrSession> = emptySet(), val isPlus: Boolean = false)

class DhikrHubViewModel(prayers: PrayerTimesRepository, settings: SettingsRepository, time: TimeSource) : ViewModel() {
    val state: StateFlow<DhikrHubState> = combine(prayers.observeToday(), settings.settings) { times, s ->
        val today = time.today()
        DhikrHubState(
            suggested = DhikrCatalog.suggested(time.localNow().time, times?.get(Prayer.ASR)),
            doneToday = setOfNotNull(
                DhikrSession.MORNING.takeIf { s.dhikrMorningDone == today },
                DhikrSession.EVENING.takeIf { s.dhikrEveningDone == today },
            ),
            isPlus = s.isPlus,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), DhikrHubState())
}
