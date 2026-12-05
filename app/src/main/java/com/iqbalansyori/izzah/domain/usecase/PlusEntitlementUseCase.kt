package com.iqbalansyori.izzah.domain.usecase

import com.iqbalansyori.izzah.domain.model.Disguise
import com.iqbalansyori.izzah.domain.repository.SettingsRepository

class PlusEntitlementUseCase(
    private val settings: SettingsRepository,
    private val applyDisguise: (Disguise) -> Unit,
    private val stopAutoBackup: suspend () -> Unit = {},
) {
    suspend fun subscribe() {
        settings.update { it.copy(isPlus = true, plusDowngradeNotice = false) }
    }

    // a lapsed subscriber must not keep Plus-only state: the launcher goes back to the default icon
    suspend fun downgrade() {
        stopAutoBackup()
        val hadDisguise = settings.current().disguise != Disguise.IZZAH
        if (hadDisguise) applyDisguise(Disguise.IZZAH)
        settings.update { it.copy(isPlus = false, disguise = Disguise.IZZAH, plusDowngradeNotice = hadDisguise || it.plusDowngradeNotice) }
    }

    // also covers a restored backup that carries a disguise but never had Plus on this install
    suspend fun enforceFreeLimits() {
        if (settings.current().isPlus) return
        if (settings.current().disguise == Disguise.IZZAH) return
        applyDisguise(Disguise.IZZAH)
        settings.update { it.copy(disguise = Disguise.IZZAH, plusDowngradeNotice = true) }
    }

    suspend fun dismissDowngradeNotice() {
        settings.update { it.copy(plusDowngradeNotice = false) }
    }
}
