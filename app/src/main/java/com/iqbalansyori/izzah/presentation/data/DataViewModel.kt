package com.iqbalansyori.izzah.presentation.data

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.data.DataWiper
import com.iqbalansyori.izzah.data.security.BackupError
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.backup.AutoBackupManager
import com.iqbalansyori.izzah.domain.backup.AutoBackupOutcome
import com.iqbalansyori.izzah.domain.backup.AutoBackupRunner
import com.iqbalansyori.izzah.domain.repository.BackupRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.datetime.Instant
import com.iqbalansyori.izzah.domain.today
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.receiveAsFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.OutputStream

data class DataState(
    val pinSheet: Boolean = false,
    val entry: String = "",
    val pinError: Boolean = false,
    val confirmDelete: Boolean = false,
    val exportDone: Boolean = false,
    val isPlus: Boolean = false,
    val autoOn: Boolean = false,
    val autoLast: Instant? = null,
    val autoFailed: Boolean = false,
)

sealed interface DataAction {
    data object StartExport : DataAction
    data class Digit(val d: Char) : DataAction
    data object Delete : DataAction
    data object DismissPin : DataAction
    data object AskDelete : DataAction
    data object DismissDelete : DataAction
    data object ConfirmDelete : DataAction
    data object ToastShown : DataAction
    data object ToggleAuto : DataAction
    data class FolderPicked(val uri: String?) : DataAction
}

sealed interface DataEvent {
    data class CreateFile(val name: String) : DataEvent
    data object PickFolder : DataEvent
    data object OpenPaywall : DataEvent
}

class DataViewModel(
    private val backup: BackupRepository,
    private val wiper: DataWiper,
    private val time: TimeSource,
    private val settings: SettingsRepository,
    private val autoBackup: AutoBackupManager,
    private val runner: AutoBackupRunner,
) : ViewModel() {
    private val _state = MutableStateFlow(DataState())
    val state: StateFlow<DataState> = combine(_state, settings.settings) { l, s ->
        l.copy(isPlus = s.isPlus, autoOn = s.autoBackupFolder != null, autoLast = s.autoBackupLast)
    }.stateIn(viewModelScope, SharingStarted.Eagerly, DataState())

    private val _events = Channel<DataEvent>(Channel.BUFFERED)
    val events: Flow<DataEvent> = _events.receiveAsFlow()

    private var pending: ByteArray? = null
    private var autoPurpose = false
    private var pendingPin: String? = null

    fun onAction(a: DataAction) {
        when (a) {
            DataAction.StartExport -> { autoPurpose = false; _state.update { it.copy(pinSheet = true, entry = "", pinError = false) } }
            DataAction.ToggleAuto -> toggleAuto()
            is DataAction.FolderPicked -> folderPicked(a.uri)
            DataAction.DismissPin -> _state.update { it.copy(pinSheet = false, entry = "", pinError = false) }
            DataAction.Delete -> _state.update { it.copy(entry = it.entry.dropLast(1), pinError = false) }
            is DataAction.Digit -> digit(a.d)
            DataAction.AskDelete -> _state.update { it.copy(confirmDelete = true) }
            DataAction.DismissDelete -> _state.update { it.copy(confirmDelete = false) }
            DataAction.ConfirmDelete -> viewModelScope.launch { wiper.wipeAll() }
            DataAction.ToastShown -> _state.update { it.copy(exportDone = false) }
        }
    }

    private fun digit(d: Char) {
        val s = _state.value
        if (!d.isDigit() || s.entry.length >= 4) return
        val entry = s.entry + d
        _state.update { it.copy(entry = entry, pinError = false) }
        if (entry.length < 4) return
        viewModelScope.launch {
            try {
                val bytes = backup.export(entry)
                if (autoPurpose) {
                    pendingPin = entry
                    _state.update { it.copy(pinSheet = false, entry = "") }
                    _events.send(DataEvent.PickFolder)
                    return@launch
                }
                pending = bytes
                _state.update { it.copy(pinSheet = false, entry = "") }
                val c = time.today()
                _events.send(DataEvent.CreateFile("backup-%04d%02d%02d.bin".format(c.year, c.monthNumber, c.dayOfMonth)))
            } catch (e: BackupError) {
                _state.update { it.copy(entry = "", pinError = true) }
            }
        }
    }

    // called once the user picked a file; the bytes only leave memory through this stream
    suspend fun writePending(open: () -> OutputStream?) {
        val bytes = pending ?: return
        val ok = withContext(Dispatchers.IO) { open()?.use { it.write(bytes) } != null }
        pending = null
        if (ok) _state.update { it.copy(exportDone = true) }
    }

    private fun toggleAuto() {
        val s = state.value
        when {
            s.autoOn -> viewModelScope.launch { autoBackup.disable() }
            !s.isPlus -> viewModelScope.launch { _events.send(DataEvent.OpenPaywall) }
            else -> { autoPurpose = true; _state.update { it.copy(pinSheet = true, entry = "", pinError = false) } }
        }
    }

    private fun folderPicked(uri: String?) {
        val pin = pendingPin
        pendingPin = null
        if (uri == null || pin == null) return
        viewModelScope.launch {
            autoBackup.enable(pin, uri)
            val ok = runner.run() == AutoBackupOutcome.DONE
            _state.update { it.copy(autoFailed = !ok) }
        }
    }

    fun discardPending() {
        pending = null
    }
}
