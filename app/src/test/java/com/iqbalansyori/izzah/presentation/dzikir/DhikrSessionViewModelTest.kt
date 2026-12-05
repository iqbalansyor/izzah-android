package com.iqbalansyori.izzah.presentation.dzikir

import assertk.assertThat
import assertk.assertions.isEqualTo
import assertk.assertions.isFalse
import assertk.assertions.isTrue
import com.iqbalansyori.izzah.testing.FakeSettingsRepository
import com.iqbalansyori.izzah.testing.FakeTimeSource
import com.iqbalansyori.izzah.testing.MainDispatcherExtension
import kotlinx.coroutines.test.runTest
import kotlinx.datetime.Instant
import kotlinx.datetime.LocalDate
import kotlinx.datetime.LocalTime
import kotlinx.datetime.TimeZone
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.extension.RegisterExtension

class DhikrSessionViewModelTest {
    companion object {
        @JvmField
        @RegisterExtension
        val main = MainDispatcherExtension()
    }

    private val settings = FakeSettingsRepository()
    private val time = FakeTimeSource(Instant.parse("2026-12-05T08:00:00Z"), TimeZone.UTC)
    private val today = LocalDate(2026, 12, 5)
    private val vm = DhikrSessionViewModel(DhikrSession.MORNING, settings, time)
    private val repeats = DhikrCatalog.items(DhikrSession.MORNING).map { it.repeat }

    private val multi = repeats.indexOfFirst { it > 1 }

    private fun goToMulti() = repeat(multi) { vm.skip() }

    @Test
    fun `taps count up and advance after the item's repeat`() {
        goToMulti()
        repeat(repeats[multi] - 1) { vm.tap() }
        assertThat(vm.state.value.index).isEqualTo(multi)
        assertThat(vm.state.value.count).isEqualTo(repeats[multi] - 1)
        vm.tap()
        assertThat(vm.state.value.index).isEqualTo(multi + 1)
        assertThat(vm.state.value.count).isEqualTo(0)
    }

    @Test
    fun `skip moves on and resets the count`() {
        goToMulti()
        vm.tap()
        vm.skip()
        assertThat(vm.state.value.index).isEqualTo(multi + 1)
        assertThat(vm.state.value.count).isEqualTo(0)
    }

    @Test
    fun `finishing the last item ends the session and further taps do nothing`() {
        repeat(repeats.size) { vm.skip() }
        assertThat(vm.state.value.finished).isTrue()
        vm.tap()
        vm.skip()
        assertThat(vm.state.value.index).isEqualTo(repeats.size)
    }

    @Test
    fun `suggested session follows the hour`() {
        assertThat(DhikrCatalog.suggested(LocalTime(7, 0), LocalTime(15, 10))).isEqualTo(DhikrSession.MORNING)
        assertThat(DhikrCatalog.suggested(LocalTime(15, 30), LocalTime(15, 10))).isEqualTo(DhikrSession.EVENING)
        assertThat(DhikrCatalog.suggested(LocalTime(14, 30), null)).isEqualTo(DhikrSession.MORNING)
        assertThat(vm.state.value.finished).isFalse()
    }

    @Test
    fun `finishing by counting marks the session done today`() = runTest {
        repeat(repeats.sum()) { vm.tap() }
        assertThat(settings.current().dhikrMorningDone).isEqualTo(today)
        assertThat(settings.current().dhikrEveningDone).isEqualTo(null)
    }

    @Test
    fun `skipping everything does not mark the session done`() = runTest {
        repeat(repeats.size) { vm.skip() }
        assertThat(settings.current().dhikrMorningDone).isEqualTo(null)
    }

    @Test
    fun `reading a library category never touches the morning or evening done state`() = runTest {
        val category = DhikrCategory.WORRY
        val categoryVm = DhikrSessionViewModel(DhikrReading.of(category), settings, time)
        repeat(DhikrCatalog.items(category).sumOf { it.repeat }) { categoryVm.tap() }
        assertThat(categoryVm.state.value.finished).isTrue()
        assertThat(settings.current().dhikrMorningDone).isEqualTo(null)
        assertThat(settings.current().dhikrEveningDone).isEqualTo(null)
    }
}
