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
import androidx.compose.foundation.layout.statusBarsPadding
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
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType

@Composable
fun DhikrHubScreen(suggested: DhikrSession, onSession: (DhikrSession) -> Unit, onAfterPrayer: () -> Unit, onBack: () -> Unit) {
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().padding(horizontal = 20.dp, vertical = 22.dp),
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
        HubRow(R.string.dhikr_morning_title, R.string.dhikr_morning_desc, suggested == DhikrSession.MORNING) { onSession(DhikrSession.MORNING) }
        HubRow(R.string.dhikr_evening_title, R.string.dhikr_evening_desc, suggested == DhikrSession.EVENING) { onSession(DhikrSession.EVENING) }
        HubRow(R.string.dzikir_title, R.string.dhikr_after_prayer_desc, false, onAfterPrayer)
    }
}

@Composable
private fun HubRow(title: Int, desc: Int, highlight: Boolean, onClick: () -> Unit) {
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
        if (highlight) {
            Box(Modifier.clip(IzzahShapes.R12).background(IzzahColors.Lavender).padding(horizontal = 10.dp, vertical = 5.dp)) {
                Text(stringResource(R.string.dhikr_now), style = IzzahType.outfit(12.sp, FontWeight.Bold), color = IzzahColors.Bg)
            }
        }
    }
}
