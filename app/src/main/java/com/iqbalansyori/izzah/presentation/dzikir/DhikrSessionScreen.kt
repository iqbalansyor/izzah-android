package com.iqbalansyori.izzah.presentation.dzikir

import android.content.Context
import android.os.VibrationEffect
import android.os.Vibrator
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.graphics.BlendMode
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.CompositingStrategy
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.ConicRing
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.component.pressScale
import com.iqbalansyori.izzah.designsystem.icons.IzzahGlyphs
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.presentation.navigation.VolumeKeyBus
import org.koin.androidx.compose.koinViewModel
import org.koin.core.parameter.parametersOf

@Composable
fun DhikrSessionRoot(session: DhikrSession, onBack: () -> Unit, vm: DhikrSessionViewModel = koinViewModel(parameters = { parametersOf(session) })) {
    val state by vm.state.collectAsStateWithLifecycle()
    val context = LocalContext.current
    DisposableEffect(Unit) {
        VolumeKeyBus.listening = true
        onDispose { VolumeKeyBus.listening = false }
    }
    LaunchedEffect(Unit) { VolumeKeyBus.events.collect { vm.tap() } }
    LaunchedEffect(Unit) {
        val vibrator = context.getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
        vm.haptic.collect { vibrator.vibrate(VibrationEffect.createOneShot(40, VibrationEffect.DEFAULT_AMPLITUDE)) }
    }
    DhikrSessionScreen(session, state, onTap = vm::tap, onSkip = vm::skip, onBack = onBack)
}

@Composable
fun DhikrSessionScreen(session: DhikrSession, state: DhikrSessionState, onTap: () -> Unit, onSkip: () -> Unit, onBack: () -> Unit) {
    val title = if (session == DhikrSession.MORNING) R.string.dhikr_morning_title else R.string.dhikr_evening_title
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding()
            .padding(start = 24.dp, end = 24.dp, top = 22.dp, bottom = 28.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(18.dp),
    ) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween, verticalAlignment = Alignment.CenterVertically) {
            BackButton(onBack)
            Text(stringResource(title), style = IzzahType.outfit(18.sp, FontWeight.Bold))
            Box(Modifier.size(40.dp))
        }
        SegmentBar(state)
        val item = state.current
        if (item == null) DoneContent(onBack, Modifier.weight(1f)) else ItemContent(state, item, onTap, onSkip, Modifier.weight(1f))
    }
}

@Composable
private fun SegmentBar(state: DhikrSessionState) {
    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(5.dp)) {
        state.items.forEachIndexed { i, _ ->
            Box(
                Modifier.weight(1f).height(4.dp).clip(CircleShape)
                    .background(if (i < state.index) IzzahColors.Lavender else if (i == state.index) IzzahColors.Text else IzzahColors.Selected),
            )
        }
    }
}

@Composable
private fun ItemContent(state: DhikrSessionState, item: DhikrItem, onTap: () -> Unit, onSkip: () -> Unit, modifier: Modifier) {
    Column(modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.SpaceBetween) {
        Column(
            Modifier.weight(1f)
                .graphicsLayer(compositingStrategy = CompositingStrategy.Offscreen)
                .drawWithContent {
                    drawContent()
                    drawRect(Brush.verticalGradient(0.9f to Color.Black, 1f to Color.Transparent), blendMode = BlendMode.DstIn)
                }
                .verticalScroll(rememberScrollState()),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(22.dp, Alignment.CenterVertically),
        ) {
            Text(
                stringResource(R.string.dhikr_progress, state.index + 1, state.items.size) +
                    if (item.repeat > 1) " · " + stringResource(R.string.dhikr_repeat, item.repeat) else "",
                style = IzzahType.outfit(13.sp, FontWeight.SemiBold, tracking = .06f),
                color = IzzahColors.TextSecondary,
            )
            val arabic = stringResource(item.arabic)
            val size = arabicSize(arabic.length)
            Text(arabic, Modifier.padding(top = 14.dp), style = IzzahType.arabic(size).copy(lineHeight = (size.value * 1.9f).sp), textAlign = TextAlign.Center)
            item.translit?.let { Text(stringResource(it), style = IzzahType.outfit(16.sp, FontWeight.SemiBold, lineHeight = 1.6f), textAlign = TextAlign.Center) }
            Text(stringResource(item.meaning), style = IzzahType.outfit(14.5.sp, FontWeight.Normal, lineHeight = 1.65f), color = IzzahColors.Meta, textAlign = TextAlign.Center)
        }
        Text(
            stringResource(item.source),
            Modifier.padding(top = 10.dp),
            style = IzzahType.outfit(12.5.sp, FontWeight.Medium),
            color = IzzahColors.TextSecondary,
            textAlign = TextAlign.Center,
        )
        if (item.repeat == 1) {
            PrimaryButton(stringResource(R.string.dhikr_next), onTap, Modifier.fillMaxWidth().padding(top = 18.dp))
        } else {
            val interaction = remember { MutableInteractionSource() }
            ConicRing(
                state.progress,
                Modifier.padding(vertical = 14.dp).pressScale(interaction, .97f).clip(CircleShape).clickable(interaction, null, role = Role.Button, onClick = onTap),
            ) {
                Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text("${state.count}", style = IzzahType.outfit(72.sp, FontWeight.ExtraBold, tracking = -.04f, lineHeight = 1f))
                    Text(stringResource(R.string.dhikr_count_hint, item.repeat), style = IzzahType.outfit(14.sp, FontWeight.Normal), color = IzzahColors.Meta)
                }
            }
            Text(
                stringResource(R.string.dhikr_skip),
                Modifier.clip(CircleShape).clickable(role = Role.Button, onClick = onSkip).padding(horizontal = 20.dp, vertical = 10.dp),
                style = IzzahType.outfit(15.sp, FontWeight.SemiBold),
                color = IzzahColors.TextSecondary,
            )
        }
    }
}

@Composable
private fun DoneContent(onBack: () -> Unit, modifier: Modifier) {
    Column(modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
        Box(Modifier.size(84.dp).clip(CircleShape).background(IzzahColors.Lavender), contentAlignment = Alignment.Center) {
            Icon(IzzahGlyphs.Check, null, Modifier.size(40.dp), tint = IzzahColors.Bg)
        }
        Text(
            stringResource(R.string.dhikr_done_title),
            Modifier.padding(top = 22.dp, bottom = 32.dp, start = 12.dp, end = 12.dp),
            style = IzzahType.outfit(24.sp, FontWeight.Bold, lineHeight = 1.25f),
            textAlign = TextAlign.Center,
        )
        PrimaryButton(stringResource(R.string.dhikr_done_cta), onBack, Modifier.fillMaxWidth())
    }
}

private fun arabicSize(length: Int) = when {
    length > 250 -> 24.sp
    length > 120 -> 28.sp
    length > 50 -> 34.sp
    else -> 40.sp
}
