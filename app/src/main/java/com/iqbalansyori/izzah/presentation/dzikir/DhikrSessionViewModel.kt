package com.iqbalansyori.izzah.presentation.dzikir

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.today
import kotlinx.coroutines.launch
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update

data class DhikrSessionState(val items: List<DhikrItem>, val index: Int = 0, val count: Int = 0) {
    val finished get() = index >= items.size
    val current get() = items.getOrNull(index)
    val progress get() = current?.let { count / it.repeat.toFloat() } ?: 1f
}

class DhikrSessionViewModel(
    private val session: DhikrSession,
    private val settings: SettingsRepository,
    private val time: TimeSource,
) : ViewModel() {
    private var completedAny = false

    private val _state = MutableStateFlow(DhikrSessionState(DhikrCatalog.items(session)))
    val state: StateFlow<DhikrSessionState> = _state.asStateFlow()

    private val _haptic = MutableSharedFlow<Unit>(extraBufferCapacity = 4)
    val haptic: SharedFlow<Unit> = _haptic.asSharedFlow()

    fun tap() {
        val s = _state.value
        val item = s.current ?: return
        if (s.count + 1 >= item.repeat) {
            completedAny = true
            advance()
            _haptic.tryEmit(Unit)
        } else {
            _state.update { it.copy(count = it.count + 1) }
        }
    }

    fun skip() {
        if (_state.value.finished) return
        advance()
    }

    private fun advance() {
        _state.update { it.copy(index = it.index + 1, count = 0) }
        if (_state.value.finished && completedAny) markDone()
    }

    private fun markDone() {
        val today = time.today()
        viewModelScope.launch {
            settings.update {
                if (session == DhikrSession.MORNING) it.copy(dhikrMorningDone = today) else it.copy(dhikrEveningDone = today)
            }
        }
    }
}
