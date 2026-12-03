package com.iqbalansyori.izzah.designsystem.theme

import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.em
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R

object IzzahType {
    val Outfit = FontFamily(
        Font(R.font.outfit_regular, FontWeight.Normal),
        Font(R.font.outfit_medium, FontWeight.Medium),
        Font(R.font.outfit_semibold, FontWeight.SemiBold),
        Font(R.font.outfit_bold, FontWeight.Bold),
        Font(R.font.outfit_extrabold, FontWeight.ExtraBold),
    )

    val Amiri = FontFamily(
        Font(R.font.amiri_regular, FontWeight.Normal),
        Font(R.font.amiri_bold, FontWeight.Bold),
    )

    // Outfit 400 reads too thin on the dark surfaces, so regular text is rendered one step heavier
    fun outfit(size: TextUnit, weight: FontWeight, tracking: Float = 0f, lineHeight: Float? = null) = TextStyle(
        fontFamily = Outfit,
        fontSize = size,
        fontWeight = if (weight == FontWeight.Normal) FontWeight.Medium else weight,
        letterSpacing = tracking.em,
        lineHeight = lineHeight?.let { (size.value * it).sp } ?: TextUnit.Unspecified,
    )

    fun arabic(size: TextUnit, bold: Boolean = false) = TextStyle(
        fontFamily = Amiri,
        fontSize = size,
        fontWeight = if (bold) FontWeight.Bold else FontWeight.Normal,
        textDirection = TextDirection.Rtl,
        lineHeight = (size.value * 1.6f).sp,
    )

    val label = outfit(11.sp, FontWeight.SemiBold, tracking = .12f)
    val kicker = outfit(12.5.sp, FontWeight.SemiBold, tracking = .18f)
}
