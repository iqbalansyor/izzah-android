package com.iqbalansyori.izzah.presentation.sholat

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.data.locale.LocaleFormats
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.GhostButton
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.icons.IzzahGlyphs
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.domain.model.Prayer
import com.iqbalansyori.izzah.presentation.common.hijriLabel
import com.iqbalansyori.izzah.presentation.common.label
import org.koin.compose.koinInject

@Composable
fun SholatScreen(state: SholatState, onAction: (SholatAction) -> Unit, onBack: () -> Unit, onUseLocation: () -> Unit) {
    val formats = koinInject<LocaleFormats>()
    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState())
            .padding(start = 20.dp, end = 20.dp, top = 22.dp, bottom = 40.dp),
        verticalArrangement = Arrangement.spacedBy(20.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BackButton(onBack)
            Text(stringResource(R.string.sholat_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
        }
        Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
            Row(verticalAlignment = Alignment.Bottom) {
                Text("${state.done.size}", style = IzzahType.outfit(48.sp, FontWeight.ExtraBold, tracking = -.04f, lineHeight = 1f))
                Text(" " + stringResource(R.string.sholat_of_five), Modifier.padding(bottom = 6.dp), style = IzzahType.outfit(22.sp, FontWeight.SemiBold), color = IzzahColors.Meta)
            }
            val today = state.today
            if (state.city != null && today != null) {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text(
                        stringResource(R.string.sholat_location, state.city, hijriLabel(today)),
                        Modifier.weight(1f, fill = false),
                        style = IzzahType.outfit(14.sp, FontWeight.Normal),
                        color = IzzahColors.TextSecondary,
                    )
                    Text(
                        stringResource(R.string.sholat_change_location),
                        Modifier.clip(IzzahShapes.R14).clickable(role = Role.Button) { onAction(SholatAction.PickCity) }.padding(horizontal = 8.dp, vertical = 4.dp),
                        style = IzzahType.outfit(14.sp, FontWeight.SemiBold),
                        color = IzzahColors.Lavender,
                    )
                }
            }
        }
        if (state.city == null) {
            Column(
                Modifier.fillMaxWidth().clip(IzzahShapes.Card).background(IzzahColors.Card).border(1.dp, IzzahColors.Border, IzzahShapes.Card).padding(18.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp),
            ) {
                Text(stringResource(R.string.sholat_set_location_title), style = IzzahType.outfit(17.sp, FontWeight.SemiBold))
                Text(
                    stringResource(R.string.sholat_set_location_body),
                    style = IzzahType.outfit(14.sp, FontWeight.Normal, lineHeight = 1.5f),
                    color = IzzahColors.TextSecondary,
                )
                PrimaryButton(stringResource(R.string.sholat_use_location), onUseLocation)
                GhostButton(stringResource(R.string.sholat_location_pick), { onAction(SholatAction.PickCity) })
            }
        }
        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Prayer.entries.forEach { p ->
                val done = p in state.done
                Row(
                    Modifier.fillMaxWidth().clip(IzzahShapes.Button).background(IzzahColors.Card)
                        .border(1.dp, if (done) IzzahColors.Lavender.copy(alpha = .5f) else IzzahColors.Border, IzzahShapes.Button)
                        .clickable(role = Role.Checkbox) { onAction(SholatAction.Toggle(p)) }
                        .padding(16.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(14.dp),
                ) {
                    Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                        Text(stringResource(p.label), style = IzzahType.outfit(17.sp, FontWeight.SemiBold))
                        state.times?.get(p)?.let { Text(formats.time(it), style = IzzahType.outfit(14.sp, FontWeight.Medium), color = IzzahColors.Meta) }
                    }
                    Box(
                        Modifier.size(30.dp).clip(CircleShape)
                            .then(if (done) Modifier.background(IzzahColors.Lavender) else Modifier.border(2.dp, IzzahColors.Text.copy(alpha = .4f), CircleShape)),
                        contentAlignment = Alignment.Center,
                    ) { if (done) Icon(IzzahGlyphs.Check, null, Modifier.size(17.dp), tint = IzzahColors.Bg) }
                }
            }
        }
        Text(
            stringResource(R.string.sholat_footer),
            style = IzzahType.outfit(13.sp, FontWeight.Normal, lineHeight = 1.45f),
            color = IzzahColors.Footnote,
        )
    }
    if (state.showCityPicker) {
        CityPickerSheet(state.cities, { onAction(SholatAction.CityChosen(it)) }, { onAction(SholatAction.DismissPicker) }, onUseLocation)
    }
}
