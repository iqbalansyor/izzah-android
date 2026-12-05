package com.iqbalansyori.izzah.presentation.program

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.logic.ProgramDayStatus
import com.iqbalansyori.izzah.domain.logic.ProgramLogic
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.today
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class ProgramState(
    val isPlus: Boolean = false,
    val started: Boolean = false,
    val statuses: List<ProgramDayStatus> = List(ProgramLogic.DAYS) { ProgramDayStatus.LOCKED },
    val doneCount: Int = 0,
)

class ProgramViewModel(private val settings: SettingsRepository, private val time: TimeSource) : ViewModel() {
    val state: StateFlow<ProgramState> = settings.settings.map { s ->
        val started = s.programStart != null
        val unlocked = ProgramLogic.unlockedDay(s.programStart, time.today())
        ProgramState(
            isPlus = s.isPlus,
            started = started,
            statuses = (1..ProgramLogic.DAYS).map { ProgramLogic.status(it, unlocked, s.programDone, started) },
            doneCount = s.programDone.size,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), ProgramState())

    fun start() {
        viewModelScope.launch {
            if (!settings.current().isPlus) return@launch
            settings.update { if (it.programStart == null) it.copy(programStart = time.today()) else it }
        }
    }

    fun toggleDone(day: Int) {
        viewModelScope.launch {
            val s = settings.current()
            if (!s.isPlus || s.programStart == null) return@launch
            if (day > ProgramLogic.unlockedDay(s.programStart, time.today())) return@launch
            settings.update { it.copy(programDone = if (day in it.programDone) it.programDone - day else it.programDone + day) }
        }
    }
}
