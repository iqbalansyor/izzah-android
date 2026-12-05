package com.iqbalansyori.izzah.presentation.program

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.GhostButton
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.domain.logic.ProgramDayStatus
import com.iqbalansyori.izzah.presentation.dzikir.DhikrCategory

@Composable
fun ProgramScreen(
    state: ProgramState,
    onStart: () -> Unit,
    onToggleDone: (Int) -> Unit,
    onReading: (DhikrCategory) -> Unit,
    onPaywall: () -> Unit,
    onBack: () -> Unit,
) {
    var open by rememberSaveable { mutableStateOf<Int?>(null) }
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState())
            .padding(start = 20.dp, end = 20.dp, top = 22.dp, bottom = 40.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BackButton(onBack)
            Text(stringResource(R.string.program_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
        }
        Text(stringResource(R.string.program_sub), style = IzzahType.outfit(14.sp, FontWeight.Normal, lineHeight = 1.5f), color = IzzahColors.TextSecondary)
        if (state.started) {
            Text(stringResource(R.string.program_progress, state.doneCount), style = IzzahType.outfit(15.sp, FontWeight.SemiBold), color = IzzahColors.Lavender)
        } else if (state.isPlus) {
            PrimaryButton(stringResource(R.string.program_start), onStart, Modifier.fillMaxWidth())
        } else {
            Text(stringResource(R.string.program_locked_plus), style = IzzahType.outfit(14.sp, FontWeight.SemiBold), color = IzzahColors.Lavender)
        }
        ProgramCatalog.days.forEachIndexed { i, day ->
            val n = i + 1
            if (i % 7 == 0) {
                Text(
                    stringResource(ProgramCatalog.weekTitle(n)).uppercase(),
                    Modifier.padding(start = 4.dp, top = 12.dp),
                    style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .12f), color = IzzahColors.Meta,
                )
            }
            val status = state.statuses[i]
            // free users can read day 1 only; everything else sends them to the paywall
            val readable = if (state.isPlus) status != ProgramDayStatus.LOCKED || !state.started else n == 1
            DayCard(n, day, status, expanded = open == n && readable, plusLocked = !state.isPlus && n > 1,
                canMark = state.isPlus && state.started && status != ProgramDayStatus.LOCKED,
                onClick = { if (!state.isPlus && n > 1) onPaywall() else if (readable) open = if (open == n) null else n },
                onToggleDone = { onToggleDone(n) },
                onReading = { c -> if (state.isPlus) onReading(c) else onPaywall() },
            )
        }
    }
}

@Composable
private fun DayCard(
    n: Int, day: ProgramDay, status: ProgramDayStatus, expanded: Boolean, plusLocked: Boolean, canMark: Boolean,
    onClick: () -> Unit, onToggleDone: () -> Unit, onReading: (DhikrCategory) -> Unit,
) {
    Column(
        Modifier.fillMaxWidth().clip(IzzahShapes.Button).background(IzzahColors.Card).clickable(role = Role.Button, onClick = onClick).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Text(stringResource(R.string.program_day, n), Modifier.weight(1f), style = IzzahType.outfit(16.sp, FontWeight.SemiBold))
            val (label, color) = when {
                plusLocked -> R.string.plus_badge to IzzahColors.Lavender
                status == ProgramDayStatus.DONE -> R.string.program_status_done to IzzahColors.Lavender
                status == ProgramDayStatus.TODAY -> R.string.program_status_today to IzzahColors.BarKept
                status == ProgramDayStatus.WAITING -> R.string.program_status_waiting to IzzahColors.Meta
                else -> R.string.program_status_locked to IzzahColors.Meta
            }
            Text(stringResource(label), style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .06f), color = color)
        }
        if (expanded) {
            Text(stringResource(R.string.program_reflect).uppercase(), style = IzzahType.outfit(11.sp, FontWeight.SemiBold, tracking = .12f), color = IzzahColors.Meta)
            Text(stringResource(day.prompt), style = IzzahType.outfit(15.sp, FontWeight.Normal, lineHeight = 1.5f))
            Text(stringResource(R.string.program_do).uppercase(), style = IzzahType.outfit(11.sp, FontWeight.SemiBold, tracking = .12f), color = IzzahColors.Meta)
            Text(stringResource(day.action), style = IzzahType.outfit(15.sp, FontWeight.Normal, lineHeight = 1.5f))
            day.reading?.let { GhostButton(stringResource(R.string.program_read), { onReading(it) }, Modifier.fillMaxWidth()) }
            if (canMark) {
                GhostButton(
                    if (status == ProgramDayStatus.DONE) stringResource(R.string.program_status_done) else stringResource(R.string.program_mark_done),
                    onToggleDone, Modifier.fillMaxWidth(),
                )
            }
        }
    }
}
