package com.iqbalansyori.izzah.domain.usecase

import assertk.assertThat
import assertk.assertions.containsExactly
import assertk.assertions.isEmpty
import assertk.assertions.isEqualTo
import assertk.assertions.isFalse
import assertk.assertions.isTrue
import com.iqbalansyori.izzah.domain.model.Disguise
import com.iqbalansyori.izzah.domain.model.Entitlement
import com.iqbalansyori.izzah.domain.model.PlanId
import com.iqbalansyori.izzah.domain.model.Settings
import com.iqbalansyori.izzah.testing.FakeBillingRepository
import com.iqbalansyori.izzah.testing.FakeSettingsRepository
import kotlinx.coroutines.test.runTest
import org.junit.jupiter.api.Test

class SyncEntitlementUseCaseTest {
    private val applied = mutableListOf<Disguise>()

    private suspend fun run(entitlement: Entitlement, settings: Settings): FakeSettingsRepository {
        val repo = FakeSettingsRepository(settings)
        val plus = PlusEntitlementUseCase(repo, { applied += it })
        SyncEntitlementUseCase(FakeBillingRepository(entitlement), repo, plus)()
        return repo
    }

    @Test
    fun `Active grants Plus`() = runTest {
        val repo = run(Entitlement.Active(setOf(PlanId.MONTHLY)), Settings())
        assertThat(repo.current().isPlus).isTrue()
    }

    @Test
    fun `NotActive revokes a cached Plus, resets the disguise and leaves a notice`() = runTest {
        val repo = run(Entitlement.NotActive, Settings(isPlus = true, disguise = Disguise.NOTES))
        val s = repo.current()
        assertThat(s.isPlus).isFalse()
        assertThat(s.disguise).isEqualTo(Disguise.IZZAH)
        assertThat(s.plusDowngradeNotice).isTrue()
        assertThat(applied).containsExactly(Disguise.IZZAH)
    }

    @Test
    fun `NotActive with the default icon downgrades quietly`() = runTest {
        val repo = run(Entitlement.NotActive, Settings(isPlus = true))
        assertThat(repo.current().isPlus).isFalse()
        assertThat(repo.current().plusDowngradeNotice).isFalse()
        assertThat(applied).isEmpty()
    }

    @Test
    fun `a restored disguise without Plus is reset`() = runTest {
        val repo = run(Entitlement.NotActive, Settings(isPlus = false, disguise = Disguise.FOCUS))
        assertThat(repo.current().disguise).isEqualTo(Disguise.IZZAH)
        assertThat(applied).containsExactly(Disguise.IZZAH)
    }

    @Test
    fun `Pending neither grants nor revokes`() = runTest {
        assertThat(run(Entitlement.Pending, Settings()).current().isPlus).isFalse()
        assertThat(run(Entitlement.Pending, Settings(isPlus = true, disguise = Disguise.NOTES)).current().disguise).isEqualTo(Disguise.NOTES)
    }

    @Test
    fun `Unknown leaves the cache untouched after the timeout`() = runTest {
        val repo = run(Entitlement.Unknown, Settings(isPlus = true, disguise = Disguise.NOTES))
        assertThat(repo.current().isPlus).isTrue()
        assertThat(repo.current().disguise).isEqualTo(Disguise.NOTES)
    }
}
