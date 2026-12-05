package com.iqbalansyori.izzah.presentation.insights

import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.iqbalansyori.izzah.domain.logic.InsightAction
import org.koin.androidx.compose.koinViewModel

@Composable
fun InsightsRoot(onAction: (InsightAction) -> Unit, onPaywall: () -> Unit, onBack: () -> Unit, vm: InsightsViewModel = koinViewModel()) {
    val state by vm.state.collectAsStateWithLifecycle()
    InsightsScreen(state, onAction, onPaywall, onBack)
}
