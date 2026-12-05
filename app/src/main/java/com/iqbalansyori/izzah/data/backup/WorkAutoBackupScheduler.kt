package com.iqbalansyori.izzah.data.backup

import android.content.Context
import androidx.work.CoroutineWorker
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import com.iqbalansyori.izzah.domain.backup.AutoBackupOutcome
import com.iqbalansyori.izzah.domain.backup.AutoBackupRunner
import com.iqbalansyori.izzah.domain.backup.AutoBackupScheduler
import org.koin.core.component.KoinComponent
import org.koin.core.component.get
import java.util.concurrent.TimeUnit

private const val WORK_NAME = "izzah_auto_backup"

class WorkAutoBackupScheduler(private val context: Context) : AutoBackupScheduler {
    override fun schedule() {
        val request = PeriodicWorkRequestBuilder<AutoBackupWorker>(7, TimeUnit.DAYS).setInitialDelay(7, TimeUnit.DAYS).build()
        WorkManager.getInstance(context).enqueueUniquePeriodicWork(WORK_NAME, ExistingPeriodicWorkPolicy.CANCEL_AND_REENQUEUE, request)
    }

    override fun cancel() {
        WorkManager.getInstance(context).cancelUniqueWork(WORK_NAME)
    }
}

class AutoBackupWorker(context: Context, params: WorkerParameters) : CoroutineWorker(context, params), KoinComponent {
    // a periodic work that returns failure or throws is never run again, so every path ends in retry or success
    override suspend fun doWork(): Result = try {
        if (get<AutoBackupRunner>().run() == AutoBackupOutcome.FAILED) Result.retry() else Result.success()
    } catch (e: Exception) {
        Result.retry()
    }
}
