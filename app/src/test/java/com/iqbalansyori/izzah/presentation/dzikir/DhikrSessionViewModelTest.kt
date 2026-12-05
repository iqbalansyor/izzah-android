package com.iqbalansyori.izzah.presentation.dzikir

import assertk.assertThat
import assertk.assertions.isEqualTo
import assertk.assertions.isFalse
import assertk.assertions.isTrue
import org.junit.jupiter.api.Test

class DhikrSessionViewModelTest {
    private val vm = DhikrSessionViewModel(DhikrSession.MORNING)
    private val repeats = DhikrCatalog.items(DhikrSession.MORNING).map { it.repeat }

    @Test
    fun `taps count up and advance after the item's repeat`() {
        repeat(repeats[0] - 1) { vm.tap() }
        assertThat(vm.state.value.index).isEqualTo(0)
        assertThat(vm.state.value.count).isEqualTo(repeats[0] - 1)
        vm.tap()
        assertThat(vm.state.value.index).isEqualTo(1)
        assertThat(vm.state.value.count).isEqualTo(0)
    }

    @Test
    fun `skip moves on and resets the count`() {
        vm.tap()
        vm.skip()
        assertThat(vm.state.value.index).isEqualTo(1)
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
        assertThat(DhikrCatalog.suggested(7)).isEqualTo(DhikrSession.MORNING)
        assertThat(DhikrCatalog.suggested(16)).isEqualTo(DhikrSession.EVENING)
        assertThat(DhikrCatalog.suggested(1)).isEqualTo(DhikrSession.EVENING)
        assertThat(vm.state.value.finished).isFalse()
    }
}
