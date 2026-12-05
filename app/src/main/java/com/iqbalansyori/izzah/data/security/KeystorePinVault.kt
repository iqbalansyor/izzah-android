package com.iqbalansyori.izzah.data.security

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import com.iqbalansyori.izzah.domain.backup.PinVault
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

class KeystorePinVault(private val context: Context) : PinVault {
    private val prefs get() = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    override suspend fun save(pin: String) = withContext(Dispatchers.IO) {
        val cipher = Cipher.getInstance(TRANSFORM).apply { init(Cipher.ENCRYPT_MODE, key()) }
        val blob = cipher.iv + cipher.doFinal(pin.toByteArray())
        prefs.edit().putString(ENTRY, Base64.encodeToString(blob, Base64.NO_WRAP)).commit()
        Unit
    }

    override suspend fun read(): String? = withContext(Dispatchers.IO) {
        val stored = prefs.getString(ENTRY, null) ?: return@withContext null
        runCatching {
            val blob = Base64.decode(stored, Base64.NO_WRAP)
            val cipher = Cipher.getInstance(TRANSFORM).apply {
                init(Cipher.DECRYPT_MODE, key(), GCMParameterSpec(128, blob.copyOfRange(0, IV_BYTES)))
            }
            String(cipher.doFinal(blob, IV_BYTES, blob.size - IV_BYTES))
        }.getOrNull()
    }

    override suspend fun clear() = withContext(Dispatchers.IO) {
        prefs.edit().remove(ENTRY).commit()
        KeyStore.getInstance(KEYSTORE).apply { load(null) }.deleteEntry(ALIAS)
    }

    private fun key(): SecretKey {
        val ks = KeyStore.getInstance(KEYSTORE).apply { load(null) }
        (ks.getKey(ALIAS, null) as? SecretKey)?.let { return it }
        val spec = KeyGenParameterSpec.Builder(ALIAS, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
            .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
            .setKeySize(256)
            .build()
        return KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE).apply { init(spec) }.generateKey()
    }

    private companion object {
        const val PREFS = "izzah_keys"
        const val ENTRY = "auto_backup_pin"
        const val KEYSTORE = "AndroidKeyStore"
        const val ALIAS = "izzah_pin_wrap"
        const val TRANSFORM = "AES/GCM/NoPadding"
        const val IV_BYTES = 12
    }
}
