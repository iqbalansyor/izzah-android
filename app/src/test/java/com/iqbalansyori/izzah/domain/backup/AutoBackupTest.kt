package com.iqbalansyori.izzah.domain.backup

import assertk.assertThat
import assertk.assertions.containsExactly
import assertk.assertions.isEqualTo
import assertk.assertions.isNotNull
import assertk.assertions.isNull
import com.iqbalansyori.izzah.data.security.BackupError
import com.iqbalansyori.izzah.domain.model.Settings
import com.iqbalansyori.izzah.domain.repository.BackupRepository
import com.iqbalansyori.izzah.testing.FakeSettingsRepository
import com.iqbalansyori.izzah.testing.FakeTimeSource
import kotlinx.coroutines.test.runTest
import kotlinx.datetime.Instant
import kotlinx.datetime.LocalDate
import kotlinx.datetime.TimeZone
import org.junit.jupiter.api.Test

class AutoBackupTest {
    private class FakeFolder(names: List<String> = emptyList(), val writable: Boolean = true) : BackupFolder {
        val files = names.associateWith { ByteArray(0) }.toMutableMap()
        override suspend fun list() = files.keys.toList()
        override suspend fun write(name: String, bytes: ByteArray): Boolean {
            if (writable) files[name] = bytes
            return writable
        }
        override suspend fun delete(name: String) { files.remove(name) }
    }

    private class FakeVault(var pin: String? = "1111") : PinVault {
        override suspend fun save(pin: String) { this.pin = pin }
        override suspend fun read() = pin
        override suspend fun clear() { pin = null }
    }

    private class FakeScheduler : AutoBackupScheduler {
        var scheduled = false
        override fun schedule() { scheduled = true }
        override fun cancel() { scheduled = false }
    }

    private class FakeBackup(val goodPin: String = "1111") : BackupRepository {
        override suspend fun export(pin: String): ByteArray = if (pin == goodPin) byteArrayOf(1) else throw BackupError.WrongPin
        override suspend fun restore(blob: ByteArray, pin: String) = Result.success(Unit)
    }

    private val now = Instant.parse("2026-12-05T10:00:00Z")
    private val time = FakeTimeSource(now, TimeZone.UTC)

    @Test
    fun `keeps the five newest and ignores foreign files`() {
        val names = listOf("izzah-backup-20261101.bin", "izzah-backup-20261108.bin", "izzah-backup-20261115.bin", "izzah-backup-20261122.bin", "izzah-backup-20261129.bin", "izzah-backup-20261205.bin", "notes.txt")
        assertThat(BackupRetention.toDelete(names)).containsExactly("izzah-backup-20261101.bin")
    }

    @Test
    fun `file name uses the local date`() {
        assertThat(BackupRetention.fileName(LocalDate(2026, 3, 7))).isEqualTo("izzah-backup-20260307.bin")
    }

    @Test
    fun `writes a backup, prunes old ones and stamps the time`() = runTest {
        val settings = FakeSettingsRepository(Settings(isPlus = true, autoBackupFolder = "content://x"))
        val folder = FakeFolder(listOf("izzah-backup-20261101.bin", "izzah-backup-20261108.bin", "izzah-backup-20261115.bin", "izzah-backup-20261122.bin", "izzah-backup-20261129.bin"))
        val out = AutoBackupRunner(settings, FakeBackup(), FakeVault(), time) { folder }.run()
        assertThat(out).isEqualTo(AutoBackupOutcome.DONE)
        assertThat(folder.files.keys.sorted()).containsExactly("izzah-backup-20261108.bin", "izzah-backup-20261115.bin", "izzah-backup-20261122.bin", "izzah-backup-20261129.bin", "izzah-backup-20261205.bin")
        assertThat(settings.current().autoBackupLast).isEqualTo(now)
    }

    @Test
    fun `skips when not Plus or no folder`() = runTest {
        val folder = FakeFolder()
        assertThat(AutoBackupRunner(FakeSettingsRepository(Settings(isPlus = false, autoBackupFolder = "u")), FakeBackup(), FakeVault(), time) { folder }.run()).isEqualTo(AutoBackupOutcome.SKIPPED)
        assertThat(AutoBackupRunner(FakeSettingsRepository(Settings(isPlus = true)), FakeBackup(), FakeVault(), time) { folder }.run()).isEqualTo(AutoBackupOutcome.SKIPPED)
        assertThat(folder.files.size).isEqualTo(0)
    }

    @Test
    fun `fails without touching the stamp when the pin no longer matches or the folder is gone`() = runTest {
        val settings = FakeSettingsRepository(Settings(isPlus = true, autoBackupFolder = "u"))
        assertThat(AutoBackupRunner(settings, FakeBackup("2222"), FakeVault(), time) { FakeFolder() }.run()).isEqualTo(AutoBackupOutcome.FAILED)
        assertThat(AutoBackupRunner(settings, FakeBackup(), FakeVault(), time) { null }.run()).isEqualTo(AutoBackupOutcome.FAILED)
        assertThat(AutoBackupRunner(settings, FakeBackup(), FakeVault(), time) { FakeFolder(writable = false) }.run()).isEqualTo(AutoBackupOutcome.FAILED)
        assertThat(settings.current().autoBackupLast).isNull()
    }

    @Test
    fun `enable stores pin and schedules, disable undoes all of it`() = runTest {
        val settings = FakeSettingsRepository(Settings(isPlus = true))
        val vault = FakeVault(null)
        val scheduler = FakeScheduler()
        val manager = AutoBackupManager(settings, vault, scheduler)
        manager.enable("1111", "content://x")
        assertThat(vault.pin).isEqualTo("1111")
        assertThat(scheduler.scheduled).isEqualTo(true)
        assertThat(settings.current().autoBackupFolder).isNotNull()
        manager.disable()
        assertThat(vault.pin).isNull()
        assertThat(scheduler.scheduled).isEqualTo(false)
        assertThat(settings.current().autoBackupFolder).isNull()
    }
}
