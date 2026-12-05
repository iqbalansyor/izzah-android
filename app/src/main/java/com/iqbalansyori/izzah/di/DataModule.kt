package com.iqbalansyori.izzah.di

import android.content.Context
import androidx.appcompat.app.AppCompatDelegate
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.preferencesDataStore
import com.iqbalansyori.izzah.data.DataWiper
import com.iqbalansyori.izzah.data.blocking.ServiceBlockingController
import com.iqbalansyori.izzah.data.notify.AlarmReminderScheduler
import com.iqbalansyori.izzah.BuildConfig
import com.iqbalansyori.izzah.data.backup.BackupRepositoryImpl
import com.iqbalansyori.izzah.data.backup.SafBackupFolder
import com.iqbalansyori.izzah.data.backup.WorkAutoBackupScheduler
import com.iqbalansyori.izzah.data.security.KeystorePinVault
import com.iqbalansyori.izzah.domain.backup.AutoBackupManager
import com.iqbalansyori.izzah.domain.backup.AutoBackupRunner
import com.iqbalansyori.izzah.domain.backup.AutoBackupScheduler
import com.iqbalansyori.izzah.domain.backup.PinVault
import com.iqbalansyori.izzah.data.billing.FakeBillingRepository
import com.iqbalansyori.izzah.data.billing.PlayBillingRepository
import com.iqbalansyori.izzah.domain.repository.BillingRepository
import com.iqbalansyori.izzah.domain.usecase.PlusEntitlementUseCase
import com.iqbalansyori.izzah.domain.usecase.SyncEntitlementUseCase
import com.iqbalansyori.izzah.data.disguise.DisguiseManager
import com.iqbalansyori.izzah.data.backup.BackupStore
import com.iqbalansyori.izzah.data.backup.DbBackupStore
import com.iqbalansyori.izzah.data.db.IzzahDatabase
import com.iqbalansyori.izzah.domain.repository.BackupRepository
import com.iqbalansyori.izzah.domain.repository.BlockingController
import com.iqbalansyori.izzah.domain.repository.ReminderScheduler
import com.iqbalansyori.izzah.data.locale.LocaleFormats
import com.iqbalansyori.izzah.data.prayer.CityCatalog
import com.iqbalansyori.izzah.data.prayer.LocationProvider
import com.iqbalansyori.izzah.data.prayer.PrayerTimesRepositoryImpl
import com.iqbalansyori.izzah.data.repository.DayLogStoreImpl
import com.iqbalansyori.izzah.data.repository.JedaRepositoryImpl
import com.iqbalansyori.izzah.data.repository.JourneyRepositoryImpl
import com.iqbalansyori.izzah.data.repository.JournalRepositoryImpl
import com.iqbalansyori.izzah.data.security.KeystorePassphraseProvider
import com.iqbalansyori.izzah.data.settings.SettingsRepositoryImpl
import com.iqbalansyori.izzah.domain.repository.DayLogStore
import com.iqbalansyori.izzah.domain.repository.JedaRepository
import com.iqbalansyori.izzah.domain.repository.JournalDayStore
import com.iqbalansyori.izzah.domain.repository.JournalRepository
import com.iqbalansyori.izzah.domain.repository.JourneyRepository
import com.iqbalansyori.izzah.domain.repository.PrayerTimesRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import kotlinx.coroutines.runBlocking
import org.koin.android.ext.koin.androidContext
import org.koin.dsl.binds
import org.koin.dsl.module
import java.util.Locale

private val Context.settingsStore: DataStore<Preferences> by preferencesDataStore(name = "izzah_settings")

val dataModule = module {
    single { KeystorePassphraseProvider(androidContext()) }
    // Room needs the key before it opens; the Keystore round-trip is a few ms, once per process
    single { IzzahDatabase.build(androidContext(), runBlocking { get<KeystorePassphraseProvider>().passphrase() }) }
    single { get<IzzahDatabase>().dayLog() }
    single { get<IzzahDatabase>().journal() }
    single { get<IzzahDatabase>().jeda() }

    single<BackupStore> { DbBackupStore(get()) }
    single<BackupRepository> { BackupRepositoryImpl(get(), get()) }
    single { AlarmReminderScheduler(androidContext(), get(), get(), get()) }
    single<ReminderScheduler> { get<AlarmReminderScheduler>() }
    single<BlockingController> { ServiceBlockingController(androidContext(), get(), get(), get()) }
    single<PinVault> { KeystorePinVault(androidContext()) }
    single<AutoBackupScheduler> { WorkAutoBackupScheduler(androidContext()) }
    single { AutoBackupManager(get(), get(), get()) }
    single { AutoBackupRunner(get(), get(), get(), get()) { SafBackupFolder.open(androidContext(), it) } }
    single { DataWiper(androidContext(), get(), get(), get(), get(), get(), get(), get()) }
    single<SettingsRepository> { SettingsRepositoryImpl(androidContext().settingsStore) }
    // debug builds run the fake so the paywall works without Play; release always talks to real Play Billing
    single<BillingRepository> { if (BuildConfig.DEBUG) FakeBillingRepository() else PlayBillingRepository(androidContext()) }
    single { PlusEntitlementUseCase(get(), { get<DisguiseManager>().apply(it) }) { get<AutoBackupManager>().disable() } }
    single { SyncEntitlementUseCase(get(), get(), get()) }
    single<DayLogStore> { DayLogStoreImpl(get()) }
    single { JournalRepositoryImpl(get(), get()) } binds arrayOf(JournalRepository::class, JournalDayStore::class)
    single<JourneyRepository> { JourneyRepositoryImpl(get(), get(), get(), get()) }
    single<JedaRepository> { JedaRepositoryImpl(get(), get()) }
    single<PrayerTimesRepository> { PrayerTimesRepositoryImpl(get(), get(), get()) }
    single { LocationProvider(androidContext()) }
    single { CityCatalog(androidContext().assets.open("cities.json").bufferedReader().use { it.readText() }) }
    single { LocaleFormats { AppCompatDelegate.getApplicationLocales()[0] ?: Locale.getDefault() } }
}
