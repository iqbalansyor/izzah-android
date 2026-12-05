package com.iqbalansyori.izzah.domain.backup

import com.iqbalansyori.izzah.data.security.BackupError
import com.iqbalansyori.izzah.domain.TimeSource
import com.iqbalansyori.izzah.domain.repository.BackupRepository
import com.iqbalansyori.izzah.domain.repository.SettingsRepository
import com.iqbalansyori.izzah.domain.today
import kotlinx.datetime.LocalDate

interface BackupFolder {
    suspend fun list(): List<String>
    suspend fun write(name: String, bytes: ByteArray): Boolean
    suspend fun delete(name: String)
}

interface PinVault {
    suspend fun save(pin: String)
    suspend fun read(): String?
    suspend fun clear()
}

interface AutoBackupScheduler {
    fun schedule()
    fun cancel()
}

object BackupRetention {
    const val KEEP = 5
    private val pattern = Regex("izzah-backup-\\d{8}\\.bin")

    fun fileName(d: LocalDate) = "izzah-backup-%04d%02d%02d.bin".format(d.year, d.monthNumber, d.dayOfMonth)

    fun toDelete(names: List<String>, keep: Int = KEEP): List<String> =
        names.filter { pattern.matches(it) }.sorted().dropLast(keep)
}

enum class AutoBackupOutcome { SKIPPED, DONE, FAILED }

class AutoBackupRunner(
    private val settings: SettingsRepository,
    private val backup: BackupRepository,
    private val vault: PinVault,
    private val time: TimeSource,
    private val folderFor: (String) -> BackupFolder?,
) {
    suspend fun run(): AutoBackupOutcome {
        val s = settings.current()
        val uri = s.autoBackupFolder
        if (!s.isPlus || uri == null) return AutoBackupOutcome.SKIPPED
        val pin = vault.read() ?: return AutoBackupOutcome.FAILED
        val folder = folderFor(uri) ?: return AutoBackupOutcome.FAILED
        val bytes = try {
            backup.export(pin)
        } catch (e: BackupError) {
            return AutoBackupOutcome.FAILED
        }
        if (!folder.write(BackupRetention.fileName(time.today()), bytes)) return AutoBackupOutcome.FAILED
        BackupRetention.toDelete(folder.list()).forEach { folder.delete(it) }
        settings.update { it.copy(autoBackupLast = time.now()) }
        return AutoBackupOutcome.DONE
    }
}

class AutoBackupManager(
    private val settings: SettingsRepository,
    private val vault: PinVault,
    private val scheduler: AutoBackupScheduler,
) {
    suspend fun enable(pin: String, folderUri: String) {
        vault.save(pin)
        settings.update { it.copy(autoBackupFolder = folderUri, autoBackupLast = null) }
        scheduler.schedule()
    }

    suspend fun disable() {
        scheduler.cancel()
        vault.clear()
        settings.update { it.copy(autoBackupFolder = null, autoBackupLast = null) }
    }
}
