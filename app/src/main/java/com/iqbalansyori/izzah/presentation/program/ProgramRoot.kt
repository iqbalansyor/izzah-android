package com.iqbalansyori.izzah.presentation.program

import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.iqbalansyori.izzah.presentation.dzikir.DhikrCategory
import org.koin.androidx.compose.koinViewModel

@Composable
fun ProgramRoot(onReading: (DhikrCategory) -> Unit, onPaywall: () -> Unit, onBack: () -> Unit, vm: ProgramViewModel = koinViewModel()) {
    val state by vm.state.collectAsStateWithLifecycle()
    ProgramScreen(state, vm::start, vm::toggleDone, onReading, onPaywall, onBack)
}
