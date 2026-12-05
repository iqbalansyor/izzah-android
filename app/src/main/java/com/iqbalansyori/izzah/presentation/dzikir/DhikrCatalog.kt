package com.iqbalansyori.izzah.presentation.dzikir

import androidx.annotation.StringRes
import com.iqbalansyori.izzah.R
import kotlinx.datetime.LocalTime

enum class DhikrSession { MORNING, EVENING }

enum class DhikrCategory(@StringRes val title: Int, @StringRes val desc: Int) {
    SLEEP_WAKE(R.string.dhikr_cat_sleep_title, R.string.dhikr_cat_sleep_desc),
    WORRY(R.string.dhikr_cat_worry_title, R.string.dhikr_cat_worry_desc),
    FORGIVENESS(R.string.dhikr_cat_forgive_title, R.string.dhikr_cat_forgive_desc),
    PROTECTION(R.string.dhikr_cat_protect_title, R.string.dhikr_cat_protect_desc),
}

data class DhikrItem(
    @StringRes val arabic: Int,
    @StringRes val topic: Int,
    @StringRes val source: Int,
    val repeat: Int,
)

// Arabic only, compiled from rumaysho.com's morning/evening dhikr (weak narrations already filtered out there); pending ustadz verification.
object DhikrCatalog {
    private val morning = listOf(
        DhikrItem(R.string.dhikr_ayat_kursi, R.string.dhikr_ayat_kursi_meaning, R.string.dhikr_src_ayat_kursi, 1),
        DhikrItem(R.string.dhikr_ikhlas, R.string.dhikr_ikhlas_meaning, R.string.dhikr_src_ikhlas, 3),
        DhikrItem(R.string.dhikr_falaq, R.string.dhikr_falaq_meaning, R.string.dhikr_src_falaq, 3),
        DhikrItem(R.string.dhikr_nas, R.string.dhikr_nas_meaning, R.string.dhikr_src_nas, 3),
        DhikrItem(R.string.dhikr_mulku_m, R.string.dhikr_mulku_m_meaning, R.string.dhikr_src_mulku, 1),
        DhikrItem(R.string.dhikr_bika_m, R.string.dhikr_bika_m_meaning, R.string.dhikr_src_bika, 1),
        DhikrItem(R.string.dhikr_istighfar, R.string.dhikr_istighfar_meaning, R.string.dhikr_src_istighfar, 1),
        DhikrItem(R.string.dhikr_saksi_m, R.string.dhikr_saksi_m_meaning, R.string.dhikr_src_saksi, 4),
        DhikrItem(R.string.dhikr_bismillah, R.string.dhikr_bismillah_meaning, R.string.dhikr_src_bismillah, 3),
        DhikrItem(R.string.dhikr_radhitu, R.string.dhikr_radhitu_meaning, R.string.dhikr_src_radhitu, 3),
        DhikrItem(R.string.dhikr_yahayyu, R.string.dhikr_yahayyu_meaning, R.string.dhikr_src_yahayyu, 1),
        DhikrItem(R.string.dhikr_tasbih100, R.string.dhikr_tasbih100_meaning, R.string.dhikr_src_tasbih100, 100),
    )

    private val evening = listOf(
        DhikrItem(R.string.dhikr_ayat_kursi, R.string.dhikr_ayat_kursi_meaning, R.string.dhikr_src_ayat_kursi, 1),
        DhikrItem(R.string.dhikr_ikhlas, R.string.dhikr_ikhlas_meaning, R.string.dhikr_src_ikhlas, 3),
        DhikrItem(R.string.dhikr_falaq, R.string.dhikr_falaq_meaning, R.string.dhikr_src_falaq, 3),
        DhikrItem(R.string.dhikr_nas, R.string.dhikr_nas_meaning, R.string.dhikr_src_nas, 3),
        DhikrItem(R.string.dhikr_mulku_e, R.string.dhikr_mulku_e_meaning, R.string.dhikr_src_mulku, 1),
        DhikrItem(R.string.dhikr_bika_e, R.string.dhikr_bika_e_meaning, R.string.dhikr_src_bika, 1),
        DhikrItem(R.string.dhikr_istighfar, R.string.dhikr_istighfar_meaning, R.string.dhikr_src_istighfar, 1),
        DhikrItem(R.string.dhikr_saksi_e, R.string.dhikr_saksi_e_meaning, R.string.dhikr_src_saksi, 4),
        DhikrItem(R.string.dhikr_bismillah, R.string.dhikr_bismillah_meaning, R.string.dhikr_src_bismillah, 3),
        DhikrItem(R.string.dhikr_radhitu, R.string.dhikr_radhitu_meaning, R.string.dhikr_src_radhitu, 3),
        DhikrItem(R.string.dhikr_yahayyu, R.string.dhikr_yahayyu_meaning, R.string.dhikr_src_yahayyu, 1),
        DhikrItem(R.string.dhikr_tasbih100, R.string.dhikr_tasbih100_meaning, R.string.dhikr_src_tasbih100, 100),
        DhikrItem(R.string.dhikr_kalimat, R.string.dhikr_kalimat_meaning, R.string.dhikr_src_kalimat, 3),
    )

    private val sleepWake = listOf(
        DhikrItem(R.string.lib_bismika_amut, R.string.lib_bismika_amut_meaning, R.string.lib_bismika_amut_src, 1),
        DhikrItem(R.string.lib_bismika_rabbi, R.string.lib_bismika_rabbi_meaning, R.string.lib_bismika_rabbi_src, 1),
        DhikrItem(R.string.lib_qini, R.string.lib_qini_meaning, R.string.lib_qini_src, 1),
        DhikrItem(R.string.lib_atamana, R.string.lib_atamana_meaning, R.string.lib_atamana_src, 1),
        DhikrItem(R.string.lib_ahyana, R.string.lib_ahyana_meaning, R.string.lib_ahyana_src, 1),
        DhikrItem(R.string.lib_afani, R.string.lib_afani_meaning, R.string.lib_afani_src, 1),
    )

    private val worry = listOf(
        DhikrItem(R.string.lib_abduka, R.string.lib_abduka_meaning, R.string.lib_abduka_src, 1),
        DhikrItem(R.string.lib_hamm, R.string.lib_hamm_meaning, R.string.lib_hamm_src, 1),
        DhikrItem(R.string.lib_adzim_halim, R.string.lib_adzim_halim_meaning, R.string.lib_adzim_halim_src, 1),
        DhikrItem(R.string.lib_rahmataka, R.string.lib_rahmataka_meaning, R.string.lib_rahmataka_src, 1),
        DhikrItem(R.string.lib_yunus, R.string.lib_yunus_meaning, R.string.lib_yunus_src, 1),
        DhikrItem(R.string.lib_allah_rabbi, R.string.lib_allah_rabbi_meaning, R.string.lib_allah_rabbi_src, 1),
        DhikrItem(R.string.lib_sahl, R.string.lib_sahl_meaning, R.string.lib_sahl_src, 1),
        DhikrItem(R.string.lib_qadar, R.string.lib_qadar_meaning, R.string.lib_qadar_src, 1),
    )

    private val forgiveness = listOf(
        DhikrItem(R.string.lib_zalamna, R.string.lib_zalamna_meaning, R.string.lib_zalamna_src, 1),
        DhikrItem(R.string.dhikr_istighfar, R.string.dhikr_istighfar_meaning, R.string.dhikr_src_istighfar, 1),
        DhikrItem(R.string.lib_astaghfirullah, R.string.lib_astaghfirullah_meaning, R.string.lib_astaghfirullah_src, 3),
        DhikrItem(R.string.lib_astaghfir_azim, R.string.lib_astaghfir_azim_meaning, R.string.lib_astaghfir_azim_src, 1),
    )

    private val protection = listOf(
        DhikrItem(R.string.lib_audzu, R.string.lib_audzu_meaning, R.string.lib_audzu_src, 1),
        DhikrItem(R.string.lib_amantu, R.string.lib_amantu_meaning, R.string.lib_amantu_src, 1),
        DhikrItem(R.string.lib_awwal, R.string.lib_awwal_meaning, R.string.lib_awwal_src, 1),
        DhikrItem(R.string.lib_kalimat_ghadab, R.string.lib_kalimat_ghadab_meaning, R.string.lib_kalimat_ghadab_src, 1),
    )

    fun items(category: DhikrCategory): List<DhikrItem> = when (category) {
        DhikrCategory.SLEEP_WAKE -> sleepWake
        DhikrCategory.WORRY -> worry
        DhikrCategory.FORGIVENESS -> forgiveness
        DhikrCategory.PROTECTION -> protection
    }

    fun items(session: DhikrSession): List<DhikrItem> = if (session == DhikrSession.MORNING) morning else evening

    // evening starts at Asr; without a location we assume 15:00
    fun suggested(now: LocalTime, asr: LocalTime?): DhikrSession =
        if (now < (asr ?: LocalTime(15, 0))) DhikrSession.MORNING else DhikrSession.EVENING
}
