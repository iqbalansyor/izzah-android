package com.iqbalansyori.izzah.presentation.settings

import app.cash.turbine.test
import assertk.assertThat
import assertk.assertions.containsExactly
import assertk.assertions.isEmpty
import assertk.assertions.isEqualTo
import assertk.assertions.isFalse
import assertk.assertions.isTrue
import com.iqbalansyori.izzah.domain.model.Disguise
import com.iqbalansyori.izzah.domain.model.Settings
import com.iqbalansyori.izzah.testing.FakeLocaleSetter
import com.iqbalansyori.izzah.testing.FakeSettingsRepository
import com.iqbalansyori.izzah.testing.MainDispatcherExtension
import kotlinx.coroutines.test.runTest
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.extension.RegisterExtension

class SettingsViewModelTest {
    companion object {
        @JvmField
        @RegisterExtension
        val main = MainDispatcherExtension()
    }

    private val settings = FakeSettingsRepository(Settings(onboardingDone = true))
    private val locale = FakeLocaleSetter()
    private val applied = mutableListOf<Disguise>()
    private fun vm(biometricAvailable: Boolean = true) = SettingsViewModel(settings, locale, "1.0", { biometricAvailable }, { applied += it })

    @Test
    fun `state mirrors settings and exposes version and availability`() = runTest {
        vm().state.test {
            val s = expectMostRecentItem()
            assertThat(s.versionName).isEqualTo("1.0")
            assertThat(s.biometricAvailable).isTrue()
            assertThat(s.target).isEqualTo(90)
        }
    }

    @Test
    fun `biometric can only be enabled when available`() = runTest {
        vm(biometricAvailable = false).onAction(SettingsAction.SetBiometric(true))
        assertThat(settings.current().biometric).isFalse()
        vm().onAction(SettingsAction.SetBiometric(true))
        assertThat(settings.current().biometric).isTrue()
    }

    @Test
    fun `hide in recents and target persist`() = runTest {
        val v = vm()
        v.onAction(SettingsAction.SetHideInRecents(true))
        v.onAction(SettingsAction.SetTarget(40))
        assertThat(settings.current().hideInRecents).isTrue()
        assertThat(settings.current().target).isEqualTo(40)
    }

    @Test
    fun `notification toggles change only what is given`() = runTest {
        vm().onAction(SettingsAction.SetNotif(dzikir = false))
        val s = settings.current()
        assertThat(s.notifDzikir).isFalse()
        assertThat(s.notifPrayer).isTrue()
        assertThat(s.notifCheckin).isTrue()
    }

    @Test
    fun `disguise is applied and stored for Plus`() = runTest {
        settings.update { it.copy(isPlus = true) }
        vm().onAction(SettingsAction.SetDisguise(Disguise.NOTES))
        assertThat(applied).containsExactly(Disguise.NOTES)
        assertThat(settings.current().disguise).isEqualTo(Disguise.NOTES)
    }

    @Test
    fun `non-default disguise is refused without Plus and opens the paywall`() = runTest {
        val v = vm()
        v.events.test {
            v.onAction(SettingsAction.SetDisguise(Disguise.NOTES))
            assertThat(awaitItem()).isEqualTo(SettingsEvent.OpenPaywall)
        }
        assertThat(applied).isEmpty()
        assertThat(settings.current().disguise).isEqualTo(Disguise.IZZAH)
    }

    @Test
    fun `default icon can always be chosen`() = runTest {
        settings.update { it.copy(disguise = Disguise.NOTES) }
        vm().onAction(SettingsAction.SetDisguise(Disguise.IZZAH))
        assertThat(applied).containsExactly(Disguise.IZZAH)
        assertThat(settings.current().disguise).isEqualTo(Disguise.IZZAH)
    }

    @Test
    fun `language goes through the locale setter`() = runTest {
        val v = vm()
        v.onAction(SettingsAction.SetLanguage("in"))
        v.onAction(SettingsAction.SetLanguage(null))
        assertThat(locale.calls).containsExactly("in", null)
    }

    @Test
    fun `the language tag in state follows the setter`() = runTest {
        locale.tag = "en"
        vm().state.test { assertThat(expectMostRecentItem().languageTag).isEqualTo("en") }
    }
}
