package com.iqbalansyori.izzah.designsystem.theme

import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color

object IzzahColors {
    val Bg = Color(0xFF171A27)
    val Card = Color(0xFF222639)
    val Tile = Color(0xFF282C42)
    val Selected = Color(0xFF2F344D)
    val Inner = Color(0xFF363C58)
    val SwitchOff = Color(0xFF424967)

    val Text = Color(0xFFF7F6F3)
    val Text2 = Color(0xFFDDDBD5)
    val TextSecondary = Color(0xFFCAC8C2)
    val Meta = Color(0xFFB5B3AD)
    val Footnote = Color(0xFFA5A39D)

    val Border = Text.copy(alpha = .14f)
    val Divider = Text.copy(alpha = .1f)
    val ChipOutline = Text.copy(alpha = .3f)

    val Lavender = Color(0xFFC3BBFB)
    val Blue = Color(0xFF7ED2ED)
    val Star = Color(0xFFCCC7F9)
    val StarB = Color(0xFF9AD9EE)
    val BarKept = Color(0xFFBCB4F4)
    val BarToday = Color(0xFFB2E8FA)
    val TodayGlow = Color(0xFF6CCDEA).copy(alpha = .7f)
    val TagFg = Color(0xFFD6D2FD)
    val SplashCenter = Color(0xFF1B1C36)
    val InsightA = Color(0xFF242136)
    val InsightB = Color(0xFF07232F)
    val Destructive = Color(0xFFDF7F78)
    val JedaShadow = Color(0xFF5480C7).copy(alpha = .4f)
    val BarSlip = Color(0xFFE48C9E).copy(alpha = .75f)
    val BarFuture = Text.copy(alpha = .14f)

    val PrimaryGradient get() = Brush.linearGradient(listOf(Lavender, Blue))
}
