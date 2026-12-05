package com.iqbalansyori.izzah.presentation.paywall

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.model.PlanId
import com.iqbalansyori.izzah.domain.model.PurchaseResult
import com.iqbalansyori.izzah.domain.repository.BillingRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.usecase.SyncEntitlementUseCase
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.receiveAsFlow
import kotlinx.coroutines.launch

// Entitlement is not written here: Play is authoritative and SyncEntitlementUseCase reconciles it. A purchase or restore
// may not cause an app resume in time, so it also runs here before reporting success.
class PaywallViewModel(
    private val billing: BillingRepository,
    private val sync: SyncEntitlementUseCase,
    settings: SettingsRepository,
) : ViewModel() {
    private val _state = MutableStateFlow(PaywallState())
    val state: StateFlow<PaywallState> = _state.asStateFlow()

    private val _events = Channel<PaywallEvent>(Channel.BUFFERED)
    val events: Flow<PaywallEvent> = _events.receiveAsFlow()

    init {
        viewModelScope.launch { billing.refresh() }
        viewModelScope.launch {
            billing.observeProducts().collect { products ->
                _state.value = _state.value.copy(products = products, isLoading = products.isEmpty() && _state.value.isLoading)
            }
        }
        viewModelScope.launch {
            settings.settings.collect { _state.value = _state.value.copy(isPlus = it.isPlus) }
        }
    }

    fun onAction(a: PaywallAction) {
        when (a) {
            is PaywallAction.SelectPlan -> _state.value = _state.value.copy(selectedPlan = a.plan)
            is PaywallAction.Subscribe -> {
                val plan = _state.value.selectedPlan
                val productId = _state.value.products.firstOrNull { it.planId == plan }?.id ?: return
                viewModelScope.launch {
                    _state.value = _state.value.copy(isPurchasing = true)
                    val result = billing.launchPurchase(a.activity, productId)
                    _state.value = _state.value.copy(isPurchasing = false)
                    emitFor(result, bought = plan)
                }
            }
            PaywallAction.Restore -> viewModelScope.launch {
                _state.value = _state.value.copy(isPurchasing = true)
                val result = billing.restorePurchases()
                _state.value = _state.value.copy(isPurchasing = false)
                emitFor(result)
            }
        }
    }

    // Cancelled is silent: the user chose it
    private suspend fun emitFor(result: PurchaseResult, bought: PlanId? = null) {
        when (result) {
            PurchaseResult.Success, PurchaseResult.AlreadyOwned -> {
                sync()
                val needsCancelPrompt = bought == PlanId.LIFETIME && stillOnMonthly()
                _events.send(if (needsCancelPrompt) PaywallEvent.StillSubscribedToMonthly else PaywallEvent.Subscribed)
            }
            PurchaseResult.Pending -> _events.send(PaywallEvent.PurchasePending)
            PurchaseResult.NothingToRestore -> _events.send(PaywallEvent.NothingToRestore)
            is PurchaseResult.Failed -> _events.send(PaywallEvent.PurchaseFailed(result.error))
            PurchaseResult.Cancelled -> Unit
        }
    }

    private suspend fun stillOnMonthly(): Boolean {
        val e = billing.observeEntitlement().first()
        return e is Entitlement.Active && PlanId.MONTHLY in e.plans
    }
}
