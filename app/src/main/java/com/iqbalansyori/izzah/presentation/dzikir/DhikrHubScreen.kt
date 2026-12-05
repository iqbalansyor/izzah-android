package com.iqbalansyori.izzah.presentation.dzikir

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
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
import com.iqbalansyori.izzah.designsystem.icons.IzzahGlyphs
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType

@Composable
fun DhikrHubScreen(
    suggested: DhikrSession,
    doneToday: Set<DhikrSession>,
    isPlus: Boolean,
    onSession: (DhikrSession) -> Unit,
    onAfterPrayer: () -> Unit,
    onCategory: (DhikrCategory) -> Unit,
    onPaywall: () -> Unit,
    onBack: () -> Unit,
) {
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState()).padding(horizontal = 20.dp, vertical = 22.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BackButton(onBack)
            Text(stringResource(R.string.dhikr_hub_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
        }
        Text(
            stringResource(R.string.dhikr_hub_subtitle),
            Modifier.padding(start = 4.dp, bottom = 6.dp),
            style = IzzahType.outfit(14.5.sp, FontWeight.Normal),
            color = IzzahColors.TextSecondary,
        )
        HubRow(R.string.dhikr_morning_title, R.string.dhikr_morning_desc, suggested == DhikrSession.MORNING, DhikrSession.MORNING in doneToday) { onSession(DhikrSession.MORNING) }
        HubRow(R.string.dhikr_evening_title, R.string.dhikr_evening_desc, suggested == DhikrSession.EVENING, DhikrSession.EVENING in doneToday) { onSession(DhikrSession.EVENING) }
        HubRow(R.string.dzikir_title, R.string.dhikr_after_prayer_desc, false, false, onClick = onAfterPrayer)
        Text(
            stringResource(R.string.dhikr_hub_more).uppercase(),
            Modifier.padding(start = 4.dp, top = 10.dp),
            style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .12f),
            color = IzzahColors.Meta,
        )
        DhikrCategory.entries.forEach { c ->
            HubRow(c.title, c.desc, false, false, locked = !isPlus) { if (isPlus) onCategory(c) else onPaywall() }
        }
    }
}

@Composable
private fun HubRow(title: Int, desc: Int, highlight: Boolean, done: Boolean, locked: Boolean = false, onClick: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().clip(IzzahShapes.R14).background(IzzahColors.Card)
            .border(1.dp, if (highlight) IzzahColors.Lavender.copy(alpha = .6f) else IzzahColors.Border, IzzahShapes.R14)
            .clickable(role = Role.Button, onClick = onClick).padding(horizontal = 18.dp, vertical = 18.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(4.dp)) {
            Text(stringResource(title), style = IzzahType.outfit(18.sp, FontWeight.Bold))
            Text(stringResource(desc), style = IzzahType.outfit(13.5.sp, FontWeight.Normal), color = IzzahColors.Meta)
        }
        if (locked) {
            Text(stringResource(R.string.plus_badge), style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .08f), color = IzzahColors.Lavender)
        } else if (done) {
            Row(
                Modifier.clip(IzzahShapes.R12).background(IzzahColors.Selected).padding(horizontal = 10.dp, vertical = 5.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(5.dp),
            ) {
                Icon(IzzahGlyphs.Check, null, Modifier.size(14.dp), tint = IzzahColors.Lavender)
                Text(stringResource(R.string.dhikr_done_today), style = IzzahType.outfit(12.sp, FontWeight.Bold), color = IzzahColors.Lavender)
            }
        } else if (highlight) {
            Box(Modifier.clip(IzzahShapes.R12).background(IzzahColors.Lavender).padding(horizontal = 10.dp, vertical = 5.dp)) {
                Text(stringResource(R.string.dhikr_now), style = IzzahType.outfit(12.sp, FontWeight.Bold), color = IzzahColors.Bg)
            }
        }
    }
}
