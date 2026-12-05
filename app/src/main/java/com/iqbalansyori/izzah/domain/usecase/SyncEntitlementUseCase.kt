package com.iqbalansyori.izzah.domain.usecase

import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.repository.BillingRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.withTimeoutOrNull
import kotlin.time.Duration.Companion.seconds

// isPlus is only a cache so the app works offline and doesn't flash "free" before Play answers; Play is authoritative.
// Billing starts as Unknown and reading that as "not subscribed" would downgrade a paying user on every cold start,
// so this waits for the first real answer. Pending is inert both ways: it neither grants nor revokes.
class SyncEntitlementUseCase(
    private val billing: BillingRepository,
    private val settings: SettingsRepository,
    private val plus: PlusEntitlementUseCase,
) {
    suspend operator fun invoke() {
        val entitlement = withTimeoutOrNull(10.seconds) {
            billing.observeEntitlement().first { it != Entitlement.Unknown }
        } ?: return
        val cached = settings.current().isPlus
        when (entitlement) {
            is Entitlement.Active -> if (!cached) plus.subscribe()
            Entitlement.NotActive -> if (cached) plus.downgrade() else plus.enforceFreeLimits()
            Entitlement.Pending, Entitlement.Unknown -> Unit
        }
    }
}
