package com.iqbalansyori.izzah.domain.model

enum class PlanId { MONTHLY, LIFETIME }

enum class BillingError { SERVICE_DISCONNECTED, NETWORK, UNAVAILABLE, UNKNOWN }

// formattedPrice is Play's own localized string: show it verbatim, never reformat or do currency math on it
data class PlusProduct(
    val id: String,
    val planId: PlanId,
    val formattedPrice: String,
    val billingPeriod: String?,
)

sealed interface Entitlement {
    // Play hasn't answered yet; says nothing about ownership, so it must never grant or revoke Plus
    data object Unknown : Entitlement
    data class Active(val plans: Set<PlanId>) : Entitlement
    data object NotActive : Entitlement
    // slow payment methods can sit here for days; must not grant Plus
    data object Pending : Entitlement
}

sealed interface PurchaseResult {
    data object Success : PurchaseResult
    data object Pending : PurchaseResult
    data object Cancelled : PurchaseResult
    data object AlreadyOwned : PurchaseResult
    data object NothingToRestore : PurchaseResult
    data class Failed(val error: BillingError) : PurchaseResult
}
