package com.iqbalansyori.izzah.data.billing

import android.app.Activity
import android.content.Context
import android.util.Log
import com.android.billingclient.api.AcknowledgePurchaseParams
import com.android.billingclient.api.BillingClient
import com.android.billingclient.api.BillingClientStateListener
import com.android.billingclient.api.BillingFlowParams
import com.android.billingclient.api.BillingResult
import com.android.billingclient.api.PendingPurchasesParams
import com.android.billingclient.api.ProductDetails
import com.android.billingclient.api.Purchase
import com.android.billingclient.api.QueryProductDetailsParams
import com.android.billingclient.api.QueryPurchasesParams
import com.android.billingclient.api.acknowledgePurchase
import com.android.billingclient.api.queryProductDetails
import com.android.billingclient.api.queryPurchasesAsync
import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.model.PlanId
import com.iqbalansyori.izzah.domain.model.PlusProduct
import com.iqbalansyori.izzah.domain.model.PurchaseResult
import com.iqbalansyori.izzah.domain.repository.BillingRepository
import com.iqbalansyori.izzah.domain.model.BillingError
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

class PlayBillingRepository(context: Context) : BillingRepository {

    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

    private val products = MutableStateFlow<List<PlusProduct>>(emptyList())
    private val entitlement = MutableStateFlow<Entitlement>(Entitlement.Unknown)

    /** Completed by the PurchasesUpdatedListener so launchPurchase can await the result. */
    private var pendingPurchase: CompletableDeferred<PurchaseResult>? = null

    private val client = BillingClient.newBuilder(context)
        .setListener { result, purchases -> onPurchasesUpdated(result, purchases) }
        .enablePendingPurchases(
            PendingPurchasesParams.newBuilder().enableOneTimeProducts().build(),
        )
        .build()

    init {
        connect()
    }

    private fun connect() {
        client.startConnection(object : BillingClientStateListener {
            override fun onBillingSetupFinished(result: BillingResult) {
                if (result.responseCode == BillingClient.BillingResponseCode.OK) {
                    scope.launch { refresh() }
                }
            }

            override fun onBillingServiceDisconnected() {
                // Play can drop the connection at any time; reconnect on next use.
                Log.w(TAG, "billing service disconnected")
            }
        })
    }

    override fun observeProducts(): Flow<List<PlusProduct>> = products.asStateFlow()

    override fun observeEntitlement(): Flow<Entitlement> = entitlement.asStateFlow()

    override suspend fun refresh() {
        queryProducts()
        queryEntitlement()
    }

    private suspend fun queryProducts() {
        // Play rejects a query that mixes product types, so subscriptions and the one-time
        // product are fetched separately.
        val details = queryDetails(BillingClient.ProductType.SUBS, listOf(PRODUCT_MONTHLY)) +
            queryDetails(BillingClient.ProductType.INAPP, listOf(PRODUCT_LIFETIME))
        products.value = details.mapNotNull { it.toPlusProduct() }
    }

    private suspend fun queryDetails(type: String, ids: List<String>): List<ProductDetails> {
        val params = QueryProductDetailsParams.newBuilder()
            .setProductList(
                ids.map { id ->
                    QueryProductDetailsParams.Product.newBuilder()
                        .setProductId(id)
                        .setProductType(type)
                        .build()
                },
            )
            .build()
        return client.queryProductDetails(params).productDetailsList.orEmpty()
    }

    private fun ProductDetails.toPlusProduct(): PlusProduct? = when (productId) {
        PRODUCT_MONTHLY -> {
            val phase = subscriptionOfferDetails?.firstOrNull()
                ?.pricingPhases?.pricingPhaseList?.firstOrNull()
            phase?.let {
                PlusProduct(productId, PlanId.MONTHLY, it.formattedPrice, it.billingPeriod)
            }
        }
        PRODUCT_LIFETIME -> {
            oneTimePurchaseOfferDetailsList?.firstOrNull()?.let {
                PlusProduct(productId, PlanId.LIFETIME, it.formattedPrice, billingPeriod = null)
            }
        }
        else -> null
    }

    private suspend fun queryEntitlement() {
        // A failed query must not read as "owns nothing" — that would revoke a paying user.
        val subs = queryPurchases(BillingClient.ProductType.SUBS) ?: return
        val inApp = queryPurchases(BillingClient.ProductType.INAPP) ?: return
        val purchases = subs + inApp
        entitlement.value = purchases.toEntitlement()
        purchases.forEach { acknowledgeIfNeeded(it) }
    }

    private suspend fun queryPurchases(type: String): List<Purchase>? {
        val result = client.queryPurchasesAsync(
            QueryPurchasesParams.newBuilder().setProductType(type).build(),
        )
        return result.purchasesList.takeIf {
            result.billingResult.responseCode == BillingClient.BillingResponseCode.OK
        }
    }

    private fun List<Purchase>.toEntitlement(): Entitlement {
        val owned = filter { it.purchaseState == Purchase.PurchaseState.PURCHASED }
        return when {
            owned.isNotEmpty() -> Entitlement.Active(owned.flatMap { it.products }.mapNotNull(::planFor).toSet())
            any { it.purchaseState == Purchase.PurchaseState.PENDING } -> Entitlement.Pending
            else -> Entitlement.NotActive
        }
    }

    private fun Entitlement.mergedWith(other: Entitlement): Entitlement =
        if (this is Entitlement.Active && other is Entitlement.Active) {
            Entitlement.Active(plans + other.plans)
        } else {
            other
        }

    private fun planFor(productId: String): PlanId? = when (productId) {
        PRODUCT_MONTHLY -> PlanId.MONTHLY
        PRODUCT_LIFETIME -> PlanId.LIFETIME
        else -> null
    }

    override suspend fun launchPurchase(activity: Activity, productId: String): PurchaseResult {
        val type = if (productId == PRODUCT_LIFETIME) {
            BillingClient.ProductType.INAPP
        } else {
            BillingClient.ProductType.SUBS
        }
        val details = queryDetails(type, listOf(productId)).firstOrNull()
            ?: return PurchaseResult.Failed(BillingError.UNAVAILABLE)

        val offerToken = if (type == BillingClient.ProductType.INAPP) {
            details.oneTimePurchaseOfferDetailsList?.firstOrNull()?.offerToken
        } else {
            details.subscriptionOfferDetails?.firstOrNull()?.offerToken
        } ?: return PurchaseResult.Failed(BillingError.UNAVAILABLE)

        val deferred = CompletableDeferred<PurchaseResult>()
        pendingPurchase = deferred

        client.launchBillingFlow(
            activity,
            BillingFlowParams.newBuilder()
                .setProductDetailsParamsList(
                    listOf(
                        BillingFlowParams.ProductDetailsParams.newBuilder()
                            .setProductDetails(details)
                            .setOfferToken(offerToken)
                            .build(),
                    ),
                )
                .build(),
        )

        return deferred.await()
    }

    private fun onPurchasesUpdated(result: BillingResult, purchases: List<Purchase>?) {
        val outcome = when (result.responseCode) {
            BillingClient.BillingResponseCode.OK -> {
                val list = purchases.orEmpty()
                val bought = list.toEntitlement()
                // The callback only carries what was just bought, so fold it into what is
                // already held (a lifetime buyer may still have monthly running), then
                // re-query to settle on Play's own answer.
                entitlement.value = entitlement.value.mergedWith(bought)
                scope.launch {
                    list.forEach { acknowledgeIfNeeded(it) }
                    queryEntitlement()
                }
                if (bought == Entitlement.Pending) PurchaseResult.Pending else PurchaseResult.Success
            }
            BillingClient.BillingResponseCode.USER_CANCELED -> PurchaseResult.Cancelled
            BillingClient.BillingResponseCode.ITEM_ALREADY_OWNED -> PurchaseResult.AlreadyOwned
            BillingClient.BillingResponseCode.SERVICE_DISCONNECTED ->
                PurchaseResult.Failed(BillingError.SERVICE_DISCONNECTED)
            BillingClient.BillingResponseCode.NETWORK_ERROR ->
                PurchaseResult.Failed(BillingError.NETWORK)
            BillingClient.BillingResponseCode.BILLING_UNAVAILABLE ->
                PurchaseResult.Failed(BillingError.UNAVAILABLE)
            else -> PurchaseResult.Failed(BillingError.UNKNOWN)
        }
        pendingPurchase?.complete(outcome)
        pendingPurchase = null
    }

    /** Google auto-refunds unacknowledged purchases after 3 days. Never skip this. */
    private suspend fun acknowledgeIfNeeded(purchase: Purchase) {
        if (purchase.purchaseState != Purchase.PurchaseState.PURCHASED) return
        if (purchase.isAcknowledged) return
        client.acknowledgePurchase(
            AcknowledgePurchaseParams.newBuilder()
                .setPurchaseToken(purchase.purchaseToken)
                .build(),
        )
    }

    override suspend fun restorePurchases(): PurchaseResult {
        queryEntitlement()
        return when (entitlement.value) {
            is Entitlement.Active -> PurchaseResult.Success
            Entitlement.Pending -> PurchaseResult.Pending
            Entitlement.Unknown -> PurchaseResult.Failed(BillingError.UNAVAILABLE)
            Entitlement.NotActive -> PurchaseResult.NothingToRestore
        }
    }

    companion object {
        private const val TAG = "PlayBillingRepository"
        const val PRODUCT_MONTHLY = "izzah_plus_monthly"
        const val PRODUCT_LIFETIME = "izzah_plus_lifetime"
    }
}
