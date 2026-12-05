package com.iqbalansyori.izzah.presentation.data

import android.content.Intent
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.platform.LocalContext
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.iqbalansyori.izzah.presentation.common.ObserveAsEvents
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import org.koin.androidx.compose.koinViewModel

@Composable
fun DataRoot(onBack: () -> Unit, onPaywall: () -> Unit, vm: DataViewModel = koinViewModel()) {
    val state by vm.state.collectAsStateWithLifecycle()
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("application/octet-stream")) { uri ->
        if (uri == null) vm.discardPending() else scope.launch { vm.writePending { context.contentResolver.openOutputStream(uri) } }
    }
    val folderLauncher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocumentTree()) { uri ->
        if (uri != null) {
            context.contentResolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION)
        }
        vm.onAction(DataAction.FolderPicked(uri?.toString()))
    }
    ObserveAsEvents(vm.events) {
        when (it) {
            is DataEvent.CreateFile -> launcher.launch(it.name)
            DataEvent.PickFolder -> folderLauncher.launch(null)
            DataEvent.OpenPaywall -> onPaywall()
        }
    }
    LaunchedEffect(state.exportDone) {
        if (state.exportDone) {
            delay(1800)
            vm.onAction(DataAction.ToastShown)
        }
    }
    DataScreen(state, vm::onAction, onBack)
}
