package com.iqbalansyori.izzah.presentation.dzikir

import androidx.lifecycle.ViewModel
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

class DhikrSessionViewModel(session: DhikrSession) : ViewModel() {
    private val _state = MutableStateFlow(DhikrSessionState(DhikrCatalog.items(session)))
    val state: StateFlow<DhikrSessionState> = _state.asStateFlow()

    private val _haptic = MutableSharedFlow<Unit>(extraBufferCapacity = 4)
    val haptic: SharedFlow<Unit> = _haptic.asSharedFlow()

    fun tap() {
        val s = _state.value
        val item = s.current ?: return
        if (s.count + 1 >= item.repeat) {
            _state.update { it.copy(index = it.index + 1, count = 0) }
            _haptic.tryEmit(Unit)
        } else {
            _state.update { it.copy(count = it.count + 1) }
        }
    }

    fun skip() {
        if (_state.value.finished) return
        _state.update { it.copy(index = it.index + 1, count = 0) }
    }
}
