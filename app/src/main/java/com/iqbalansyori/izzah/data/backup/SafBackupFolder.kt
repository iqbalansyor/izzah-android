package com.iqbalansyori.izzah.data.backup

import android.content.Context
import android.net.Uri
import androidx.documentfile.provider.DocumentFile
import com.iqbalansyori.izzah.domain.backup.BackupFolder
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

class SafBackupFolder(private val context: Context, private val dir: DocumentFile) : BackupFolder {
    override suspend fun list(): List<String> = withContext(Dispatchers.IO) { dir.listFiles().mapNotNull { it.name } }

    override suspend fun write(name: String, bytes: ByteArray): Boolean = withContext(Dispatchers.IO) {
        dir.findFile(name)?.delete()
        val file = dir.createFile("application/octet-stream", name) ?: return@withContext false
        context.contentResolver.openOutputStream(file.uri)?.use { it.write(bytes) } != null
    }

    override suspend fun delete(name: String) {
        withContext(Dispatchers.IO) { dir.findFile(name)?.delete() }
    }

    companion object {
        fun open(context: Context, uri: String): BackupFolder? =
            DocumentFile.fromTreeUri(context, Uri.parse(uri))?.takeIf { it.canWrite() }?.let { SafBackupFolder(context, it) }
    }
}
