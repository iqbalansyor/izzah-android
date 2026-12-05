package com.iqbalansyori.izzah.presentation.program

import assertk.assertThat
import assertk.assertions.isEmpty
import assertk.assertions.isEqualTo
import assertk.assertions.isNull
import com.iqbalansyori.izzah.domain.model.Settings
import com.iqbalansyori.izzah.testing.FakeSettingsRepository
import com.iqbalansyori.izzah.testing.FakeTimeSource
import com.iqbalansyori.izzah.testing.MainDispatcherExtension
import kotlinx.coroutines.test.runTest
import kotlinx.datetime.Instant
import kotlinx.datetime.LocalDate
import kotlinx.datetime.TimeZone
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.extension.RegisterExtension

class ProgramViewModelTest {
    companion object {
        @JvmField
        @RegisterExtension
        val main = MainDispatcherExtension()
    }

    private val time = FakeTimeSource(Instant.parse("2026-12-05T08:00:00Z"), TimeZone.UTC)

    private fun vm(s: Settings) = FakeSettingsRepository(s).let { it to ProgramViewModel(it, time) }

    @Test
    fun `free users cannot start or check off days`() = runTest {
        val (repo, vm) = vm(Settings(isPlus = false))
        vm.start()
        vm.toggleDone(1)
        assertThat(repo.current().programStart).isNull()
        assertThat(repo.current().programDone).isEmpty()
    }

    @Test
    fun `starting records today and is not overwritten`() = runTest {
        val (repo, vm) = vm(Settings(isPlus = true))
        vm.start()
        assertThat(repo.current().programStart).isEqualTo(LocalDate(2026, 12, 5))
        repo.update { it.copy(programStart = LocalDate(2026, 11, 1)) }
        vm.start()
        assertThat(repo.current().programStart).isEqualTo(LocalDate(2026, 11, 1))
    }

    @Test
    fun `a day can be checked and unchecked only once it is unlocked`() = runTest {
        val (repo, vm) = vm(Settings(isPlus = true, programStart = LocalDate(2026, 12, 3)))
        vm.toggleDone(2)
        assertThat(repo.current().programDone).isEqualTo(setOf(2))
        vm.toggleDone(2)
        assertThat(repo.current().programDone).isEmpty()
        vm.toggleDone(9)
        assertThat(repo.current().programDone).isEmpty()
    }
}
