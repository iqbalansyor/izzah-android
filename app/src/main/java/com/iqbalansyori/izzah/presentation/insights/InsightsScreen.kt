package com.iqbalansyori.izzah.presentation.insights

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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.data.locale.LocaleFormats
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.domain.logic.Insight
import com.iqbalansyori.izzah.domain.logic.InsightAction
import com.iqbalansyori.izzah.domain.logic.InsightResult
import com.iqbalansyori.izzah.presentation.common.label
import org.koin.compose.koinInject

@Composable
fun InsightsScreen(state: InsightsState, onAction: (InsightAction) -> Unit, onPaywall: () -> Unit, onBack: () -> Unit) {
    val formats = koinInject<LocaleFormats>()
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState())
            .padding(start = 20.dp, end = 20.dp, top = 22.dp, bottom = 40.dp),
        verticalArrangement = Arrangement.spacedBy(18.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BackButton(onBack)
            Text(stringResource(R.string.insights_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
        }
        if (!state.isPlus) {
            Text(stringResource(R.string.insights_locked), style = IzzahType.outfit(15.sp, FontWeight.Normal, lineHeight = 1.5f), color = IzzahColors.TextSecondary)
            PrimaryButton(stringResource(R.string.insights_locked_cta), onPaywall, Modifier.fillMaxWidth())
            return@Column
        }
        Text(stringResource(R.string.insights_sub), style = IzzahType.outfit(14.sp, FontWeight.Normal, lineHeight = 1.5f), color = IzzahColors.TextSecondary)
        when (val r = state.result) {
            null -> Unit
            is InsightResult.NotEnough -> Note(stringResource(R.string.insights_not_enough, r.needed, r.days))
            is InsightResult.Ready -> if (r.insights.isEmpty()) Note(stringResource(R.string.insights_none)) else r.insights.forEach { Card(it, formats, onAction) }
        }
    }
}

@Composable
private fun Note(text: String) {
    Text(text, style = IzzahType.outfit(15.sp, FontWeight.Normal, lineHeight = 1.5f), color = IzzahColors.Text2)
}

@Composable
private fun Card(insight: Insight, formats: LocaleFormats, onAction: (InsightAction) -> Unit) {
    val text = when (insight) {
        is Insight.SlipWeekday -> stringResource(R.string.insight_weekday, formats.dayName(insight.day), insight.percent)
        is Insight.TopTrigger -> stringResource(R.string.insight_trigger, stringResource(insight.trigger.label), insight.count, insight.total)
        is Insight.MoodBeforeSlip -> stringResource(R.string.insight_mood, stringResource(insight.mood.label), insight.count, insight.total)
        is Insight.PrayerProtective -> stringResource(R.string.insight_prayer, insight.fullPercent, insight.otherPercent)
    }
    val actionLabel = when (insight.action) {
        InsightAction.JEDA -> R.string.insight_action_jeda
        InsightAction.SHOLAT -> R.string.insight_action_sholat
        InsightAction.JURNAL -> R.string.insight_action_jurnal
    }
    Column(
        Modifier.fillMaxWidth().clip(IzzahShapes.Card).background(IzzahColors.Card).padding(18.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(text, style = IzzahType.outfit(16.sp, FontWeight.Medium, lineHeight = 1.45f))
        Text(
            stringResource(actionLabel),
            Modifier.clickable { onAction(insight.action) }.padding(vertical = 6.dp),
            style = IzzahType.outfit(14.sp, FontWeight.SemiBold), color = IzzahColors.Lavender,
        )
    }
}
