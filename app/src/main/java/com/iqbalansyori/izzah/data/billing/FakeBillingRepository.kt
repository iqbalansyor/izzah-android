package com.iqbalansyori.izzah.data.billing

import android.app.Activity
import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.model.PlanId
import com.iqbalansyori.izzah.domain.model.PlusProduct
import com.iqbalansyori.izzah.domain.model.PurchaseResult
import com.iqbalansyori.izzah.domain.repository.BillingRepository
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow

class FakeBillingRepository : BillingRepository {

    /** Set by the debug panel to force the next launchPurchase result. */
    var nextOutcome: PurchaseResult = PurchaseResult.Success

    private val entitlement = MutableStateFlow<Entitlement>(Entitlement.NotActive)
    private var owned = emptySet<PlanId>()

    private val products = listOf(
        PlusProduct(
            id = PRODUCT_MONTHLY,
            planId = PlanId.MONTHLY,
            formattedPrice = "Rp 29.000",
            billingPeriod = "P1M",
        ),
        PlusProduct(
            id = PRODUCT_LIFETIME,
            planId = PlanId.LIFETIME,
            formattedPrice = "Rp 349.000",
            billingPeriod = null,
        ),
    )

    override fun observeProducts(): Flow<List<PlusProduct>> = MutableStateFlow(products).asStateFlow()

    override fun observeEntitlement(): Flow<Entitlement> = entitlement.asStateFlow()

    override suspend fun launchPurchase(activity: Activity, productId: String): PurchaseResult {
        delay(400) // let the UI's loading state actually be visible
        val outcome = nextOutcome
        if (outcome == PurchaseResult.Success || outcome == PurchaseResult.AlreadyOwned) {
            owned = owned + products.first { it.id == productId }.planId
        }
        entitlement.value = when (outcome) {
            PurchaseResult.Success, PurchaseResult.AlreadyOwned -> Entitlement.Active(owned)
            PurchaseResult.Pending -> Entitlement.Pending
            else -> entitlement.value
        }
        return outcome
    }

    override suspend fun restorePurchases(): PurchaseResult {
        delay(400)
        return if (entitlement.value is Entitlement.Active) {
            PurchaseResult.Success
        } else {
            PurchaseResult.NothingToRestore
        }
    }

    override suspend fun refresh() = Unit

    /** Debug panel hook: drop back to a clean non-subscribed state. */
    fun reset() {
        owned = emptySet()
        entitlement.value = Entitlement.NotActive
        nextOutcome = PurchaseResult.Success
    }

    companion object {
        const val PRODUCT_MONTHLY = "izzah_plus_monthly"
        const val PRODUCT_LIFETIME = "izzah_plus_lifetime"
    }
}
