package com.iqbalansyori.izzah.presentation.paywall

import android.app.Activity
import com.iqbalansyori.izzah.domain.model.BillingError
import com.iqbalansyori.izzah.domain.model.PlanId
import com.iqbalansyori.izzah.domain.model.PlusProduct

data class PaywallState(
    val products: List<PlusProduct> = emptyList(),
    val selectedPlan: PlanId = PlanId.LIFETIME,
    val isLoading: Boolean = true,
    val isPurchasing: Boolean = false,
    val isPlus: Boolean = false,
)

sealed interface PaywallAction {
    data class SelectPlan(val plan: PlanId) : PaywallAction
    data class Subscribe(val activity: Activity) : PaywallAction
    data object Restore : PaywallAction
}

sealed interface PaywallEvent {
    data object Subscribed : PaywallEvent
    data object StillSubscribedToMonthly : PaywallEvent
    data object PurchasePending : PaywallEvent
    data object NothingToRestore : PaywallEvent
    data class PurchaseFailed(val error: BillingError) : PaywallEvent
}
