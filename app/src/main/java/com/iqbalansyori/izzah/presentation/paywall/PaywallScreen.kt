package com.iqbalansyori.izzah.presentation.paywall

import androidx.compose.foundation.background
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
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.component.RadioCard
import com.iqbalansyori.izzah.designsystem.component.TopToast
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.domain.BillingConfig
import com.iqbalansyori.izzah.domain.model.PlanId

@Composable
fun PaywallScreen(state: PaywallState, message: String?, onAction: (PaywallAction) -> Unit, onSubscribe: () -> Unit, onClose: () -> Unit) {
    Box(Modifier.fillMaxSize().background(IzzahColors.Bg)) {
        Column(
            Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState())
                .padding(start = 20.dp, end = 20.dp, top = 22.dp, bottom = 28.dp),
            verticalArrangement = Arrangement.spacedBy(22.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
                BackButton(onClose)
                Text(stringResource(R.string.paywall_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
            }
            Text(stringResource(R.string.paywall_subtitle), style = IzzahType.outfit(15.sp, FontWeight.Normal, lineHeight = 1.5f), color = IzzahColors.TextSecondary)

            Column(Modifier.fillMaxWidth().background(IzzahColors.Card, com.iqbalansyori.izzah.designsystem.theme.IzzahShapes.Group).padding(18.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
                Perk(R.string.paywall_perk_disguise, R.string.paywall_perk_disguise_sub)
                Perk(R.string.paywall_perk_insights, R.string.paywall_perk_insights_sub)
                Perk(R.string.paywall_perk_program, R.string.paywall_perk_program_sub)
                Perk(R.string.paywall_perk_library, R.string.paywall_perk_library_sub)
            }
            Text(stringResource(R.string.paywall_more_coming), style = IzzahType.outfit(13.sp, FontWeight.Normal, lineHeight = 1.45f), color = IzzahColors.Footnote)

            if (state.isPlus) {
                Text(stringResource(R.string.paywall_active), style = IzzahType.outfit(16.sp, FontWeight.SemiBold), color = IzzahColors.Lavender)
            } else if (BillingConfig.PLUS_ENABLED) {
                Plans(state, onAction, onSubscribe)
            }
            Text(
                stringResource(R.string.paywall_core_free),
                style = IzzahType.outfit(13.sp, FontWeight.Normal, lineHeight = 1.45f), color = IzzahColors.Footnote, textAlign = TextAlign.Center,
                modifier = Modifier.fillMaxWidth(),
            )
        }
        TopToast(message, Modifier.statusBarsPadding().padding(top = 8.dp))
    }
}

@Composable
private fun Plans(state: PaywallState, onAction: (PaywallAction) -> Unit, onSubscribe: () -> Unit) {
    if (state.products.isEmpty()) {
        Text(
            stringResource(if (state.isLoading) R.string.paywall_loading_prices else R.string.paywall_prices_unavailable),
            style = IzzahType.outfit(14.sp, FontWeight.Normal), color = IzzahColors.Meta,
        )
        return
    }
    state.products.sortedBy { it.planId.ordinal }.forEach { p ->
        val (name, sub) = when (p.planId) {
            PlanId.MONTHLY -> R.string.paywall_plan_monthly to R.string.paywall_plan_monthly_sub
            PlanId.LIFETIME -> R.string.paywall_plan_lifetime to R.string.paywall_plan_lifetime_sub
        }
        RadioCard(state.selectedPlan == p.planId, { onAction(PaywallAction.SelectPlan(p.planId)) }) {
            Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                Text(stringResource(name), style = IzzahType.outfit(16.sp, FontWeight.SemiBold))
                Text(stringResource(sub), style = IzzahType.outfit(13.sp, FontWeight.Normal), color = IzzahColors.Meta)
            }
            val price = if (p.planId == PlanId.MONTHLY) stringResource(R.string.paywall_price_month, p.formattedPrice) else p.formattedPrice
            Text(price, style = IzzahType.outfit(15.sp, FontWeight.SemiBold))
        }
    }
    PrimaryButton(stringResource(R.string.paywall_cta), onSubscribe, Modifier.fillMaxWidth(), enabled = !state.isPurchasing)
    Text(
        stringResource(R.string.paywall_restore),
        style = IzzahType.outfit(14.sp, FontWeight.SemiBold), color = IzzahColors.Meta, textAlign = TextAlign.Center,
        modifier = Modifier.fillMaxWidth().clickable(enabled = !state.isPurchasing) { onAction(PaywallAction.Restore) }.padding(vertical = 12.dp),
    )
}

@Composable
private fun Perk(@androidx.annotation.StringRes title: Int, @androidx.annotation.StringRes sub: Int) {
    Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
        Text(stringResource(title), style = IzzahType.outfit(16.sp, FontWeight.SemiBold))
        Text(stringResource(sub), style = IzzahType.outfit(14.sp, FontWeight.Normal, lineHeight = 1.45f), color = IzzahColors.Meta)
    }
}
