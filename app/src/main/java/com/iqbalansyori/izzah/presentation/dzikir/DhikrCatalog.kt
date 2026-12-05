package com.iqbalansyori.izzah.presentation.dzikir

import androidx.annotation.StringRes
import com.iqbalansyori.izzah.R
import kotlinx.datetime.LocalTime

enum class DhikrSession { MORNING, EVENING }

data class DhikrItem(
    @StringRes val arabic: Int,
    @StringRes val translit: Int?,
    @StringRes val meaning: Int,
    @StringRes val source: Int,
    val repeat: Int,
)

// Texts follow rumaysho.com's morning/evening dhikr (weak narrations already filtered out there); pending ustadz verification.
object DhikrCatalog {
    private val morning = listOf(
        DhikrItem(R.string.dhikr_ayat_kursi, null, R.string.dhikr_ayat_kursi_meaning, R.string.dhikr_src_ayat_kursi, 1),
        DhikrItem(R.string.dhikr_ikhlas, null, R.string.dhikr_ikhlas_meaning, R.string.dhikr_src_ikhlas, 3),
        DhikrItem(R.string.dhikr_falaq, null, R.string.dhikr_falaq_meaning, R.string.dhikr_src_falaq, 3),
        DhikrItem(R.string.dhikr_nas, null, R.string.dhikr_nas_meaning, R.string.dhikr_src_nas, 3),
        DhikrItem(R.string.dhikr_mulku_m, R.string.dhikr_mulku_m_translit, R.string.dhikr_mulku_m_meaning, R.string.dhikr_src_mulku, 1),
        DhikrItem(R.string.dhikr_bika_m, R.string.dhikr_bika_m_translit, R.string.dhikr_bika_m_meaning, R.string.dhikr_src_bika, 1),
        DhikrItem(R.string.dhikr_istighfar, R.string.dhikr_istighfar_translit, R.string.dhikr_istighfar_meaning, R.string.dhikr_src_istighfar, 1),
        DhikrItem(R.string.dhikr_saksi_m, R.string.dhikr_saksi_m_translit, R.string.dhikr_saksi_m_meaning, R.string.dhikr_src_saksi, 4),
        DhikrItem(R.string.dhikr_bismillah, R.string.dhikr_bismillah_translit, R.string.dhikr_bismillah_meaning, R.string.dhikr_src_bismillah, 3),
        DhikrItem(R.string.dhikr_radhitu, R.string.dhikr_radhitu_translit, R.string.dhikr_radhitu_meaning, R.string.dhikr_src_radhitu, 3),
        DhikrItem(R.string.dhikr_yahayyu, R.string.dhikr_yahayyu_translit, R.string.dhikr_yahayyu_meaning, R.string.dhikr_src_yahayyu, 1),
        DhikrItem(R.string.dhikr_tasbih100, R.string.dhikr_tasbih100_translit, R.string.dhikr_tasbih100_meaning, R.string.dhikr_src_tasbih100, 100),
    )

    private val evening = listOf(
        DhikrItem(R.string.dhikr_ayat_kursi, null, R.string.dhikr_ayat_kursi_meaning, R.string.dhikr_src_ayat_kursi, 1),
        DhikrItem(R.string.dhikr_ikhlas, null, R.string.dhikr_ikhlas_meaning, R.string.dhikr_src_ikhlas, 3),
        DhikrItem(R.string.dhikr_falaq, null, R.string.dhikr_falaq_meaning, R.string.dhikr_src_falaq, 3),
        DhikrItem(R.string.dhikr_nas, null, R.string.dhikr_nas_meaning, R.string.dhikr_src_nas, 3),
        DhikrItem(R.string.dhikr_mulku_e, R.string.dhikr_mulku_e_translit, R.string.dhikr_mulku_e_meaning, R.string.dhikr_src_mulku, 1),
        DhikrItem(R.string.dhikr_bika_e, R.string.dhikr_bika_e_translit, R.string.dhikr_bika_e_meaning, R.string.dhikr_src_bika, 1),
        DhikrItem(R.string.dhikr_istighfar, R.string.dhikr_istighfar_translit, R.string.dhikr_istighfar_meaning, R.string.dhikr_src_istighfar, 1),
        DhikrItem(R.string.dhikr_saksi_e, R.string.dhikr_saksi_e_translit, R.string.dhikr_saksi_e_meaning, R.string.dhikr_src_saksi, 4),
        DhikrItem(R.string.dhikr_bismillah, R.string.dhikr_bismillah_translit, R.string.dhikr_bismillah_meaning, R.string.dhikr_src_bismillah, 3),
        DhikrItem(R.string.dhikr_radhitu, R.string.dhikr_radhitu_translit, R.string.dhikr_radhitu_meaning, R.string.dhikr_src_radhitu, 3),
        DhikrItem(R.string.dhikr_yahayyu, R.string.dhikr_yahayyu_translit, R.string.dhikr_yahayyu_meaning, R.string.dhikr_src_yahayyu, 1),
        DhikrItem(R.string.dhikr_tasbih100, R.string.dhikr_tasbih100_translit, R.string.dhikr_tasbih100_meaning, R.string.dhikr_src_tasbih100, 100),
        DhikrItem(R.string.dhikr_kalimat, R.string.dhikr_kalimat_translit, R.string.dhikr_kalimat_meaning, R.string.dhikr_src_kalimat, 3),
    )

    fun items(session: DhikrSession): List<DhikrItem> = if (session == DhikrSession.MORNING) morning else evening

    // evening starts at Asr; without a location we assume 15:00
    fun suggested(now: LocalTime, asr: LocalTime?): DhikrSession =
        if (now < (asr ?: LocalTime(15, 0))) DhikrSession.MORNING else DhikrSession.EVENING
}
