package com.iqbalansyori.izzah.presentation.protect

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListScope
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.border
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.iqbalansyori.izzah.R
import com.iqbalansyori.izzah.designsystem.component.BackButton
import com.iqbalansyori.izzah.designsystem.component.PrimaryButton
import com.iqbalansyori.izzah.designsystem.icons.IzzahGlyphs
import com.iqbalansyori.izzah.designsystem.theme.IzzahColors
import com.iqbalansyori.izzah.designsystem.theme.IzzahShapes
import com.iqbalansyori.izzah.designsystem.theme.IzzahType
import com.iqbalansyori.izzah.domain.repository.InstalledApp
import com.iqbalansyori.izzah.domain.repository.SUGGESTED_PACKAGES

@Composable
fun AppPickerScreen(
    apps: List<InstalledApp>,
    initial: Set<String>,
    icon: (String) -> ImageBitmap?,
    onSave: (Set<String>) -> Unit,
    onBack: () -> Unit,
) {
    var query by remember { mutableStateOf("") }
    var selected by remember(initial) { mutableStateOf(initial) }
    var othersOpen by remember { mutableStateOf(false) }
    val filtered = remember(apps, query) { apps.filter { it.label.contains(query.trim(), ignoreCase = true) } }
    val suggested = filtered.filter { it.packageName in SUGGESTED_PACKAGES }.sortedBy { SUGGESTED_PACKAGES.indexOf(it.packageName) }
    val rest = filtered.filter { it.packageName !in SUGGESTED_PACKAGES }
    val allSuggestedOn = suggested.isNotEmpty() && suggested.all { it.packageName in selected }
    val showRest = othersOpen || query.isNotBlank()

    Column(
        Modifier.fillMaxSize().background(IzzahColors.Bg).statusBarsPadding().navigationBarsPadding().padding(top = 22.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        Row(Modifier.padding(horizontal = 20.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BackButton(onBack)
            Text(stringResource(R.string.apppicker_title), style = IzzahType.outfit(22.sp, FontWeight.Bold))
        }
        Text(
            stringResource(R.string.apppicker_subtitle),
            Modifier.padding(horizontal = 20.dp),
            style = IzzahType.outfit(14.sp, FontWeight.Normal, lineHeight = 1.45f),
            color = IzzahColors.TextSecondary,
        )
        Box(Modifier.padding(horizontal = 20.dp).fillMaxWidth().clip(IzzahShapes.R14).background(IzzahColors.Inner).padding(horizontal = 16.dp, vertical = 14.dp)) {
            if (query.isEmpty()) Text(stringResource(R.string.apppicker_search), style = IzzahType.outfit(16.sp, FontWeight.Normal), color = IzzahColors.Footnote)
            BasicTextField(
                value = query,
                onValueChange = { query = it },
                singleLine = true,
                textStyle = IzzahType.outfit(16.sp, FontWeight.Normal).copy(color = IzzahColors.Text),
                cursorBrush = SolidColor(IzzahColors.Lavender),
                modifier = Modifier.fillMaxWidth(),
            )
        }
        LazyColumn(Modifier.weight(1f), contentPadding = PaddingValues(horizontal = 20.dp)) {
            // headers only exist with content: an empty first frame would otherwise anchor the list on a later header and push Recommended off screen
            if (suggested.isNotEmpty()) {
                item("h-suggested") { Header(stringResource(R.string.apppicker_suggested)) }
                appGroup("s-", suggested, selected, icon) { selected = toggle(selected, it) }
                item("select-all") {
                    SelectAllRow(allSuggestedOn) {
                        val names = suggested.map { it.packageName }.toSet()
                        selected = if (allSuggestedOn) selected - names else selected + names
                    }
                }
            }
            if (rest.isNotEmpty()) {
                item("h-all") { OthersHeader(stringResource(R.string.apppicker_all, rest.size), showRest, query.isBlank()) { othersOpen = !othersOpen } }
                if (showRest) appGroup("r-", rest, selected, icon) { selected = toggle(selected, it) }
            }
        }
        PrimaryButton(
            stringResource(R.string.apppicker_save_count, selected.size), { onSave(selected) },
            Modifier.padding(start = 20.dp, end = 20.dp, bottom = 20.dp),
        )
    }
}

private val GroupRadius = 20.dp

private fun groupShape(index: Int, size: Int) = RoundedCornerShape(
    topStart = if (index == 0) GroupRadius else 0.dp, topEnd = if (index == 0) GroupRadius else 0.dp,
    bottomStart = if (index == size - 1) GroupRadius else 0.dp, bottomEnd = if (index == size - 1) GroupRadius else 0.dp,
)

private fun LazyListScope.appGroup(
    prefix: String,
    apps: List<InstalledApp>,
    selected: Set<String>,
    icon: (String) -> ImageBitmap?,
    onToggle: (String) -> Unit,
) {
    itemsIndexed(apps, key = { _, app -> prefix + app.packageName }) { index, app ->
        AppRow(app, icon(app.packageName), app.packageName in selected, groupShape(index, apps.size), divider = index != apps.lastIndex) { onToggle(app.packageName) }
    }
}

private fun toggle(set: Set<String>, pkg: String) = if (pkg in set) set - pkg else set + pkg

@Composable
private fun Header(text: String) {
    Text(
        text.uppercase(),
        Modifier.padding(top = 6.dp, bottom = 10.dp),
        style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .12f),
        color = IzzahColors.Meta,
    )
}

@Composable
private fun SelectAllRow(allOn: Boolean, onClick: () -> Unit) {
    Box(
        Modifier.padding(top = 12.dp, bottom = 6.dp).fillMaxWidth().clip(IzzahShapes.Button)
            .border(1.dp, IzzahColors.ChipOutline, IzzahShapes.Button)
            .clickable(role = Role.Button, onClick = onClick).padding(vertical = 14.dp),
        contentAlignment = Alignment.Center,
    ) {
        Text(
            stringResource(if (allOn) R.string.apppicker_clear_all else R.string.apppicker_select_all),
            style = IzzahType.outfit(15.sp, FontWeight.SemiBold),
        )
    }
}

@Composable
private fun OthersHeader(text: String, open: Boolean, toggleable: Boolean, onClick: () -> Unit) {
    Row(
        Modifier.padding(top = 14.dp, bottom = 8.dp).fillMaxWidth().clip(IzzahShapes.R14)
            .then(if (toggleable) Modifier.clickable(role = Role.Button, onClick = onClick) else Modifier)
            .padding(vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.SpaceBetween,
    ) {
        Text(text.uppercase(), style = IzzahType.outfit(12.sp, FontWeight.SemiBold, tracking = .12f), color = IzzahColors.Meta)
        if (toggleable) Text(if (open) "▴" else "▾", style = IzzahType.outfit(14.sp, FontWeight.SemiBold), color = IzzahColors.Meta)
    }
}

@Composable
private fun AppRow(app: InstalledApp, icon: ImageBitmap?, checked: Boolean, shape: Shape, divider: Boolean, onClick: () -> Unit) {
    Column(Modifier.fillMaxWidth().clip(shape).background(if (checked) IzzahColors.Selected else IzzahColors.Card)) {
        Row(
            Modifier.fillMaxWidth().clickable(role = Role.Checkbox, onClick = onClick).padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            if (icon != null) Image(icon, null, Modifier.size(40.dp)) else Box(Modifier.size(40.dp).clip(RoundedCornerShape(11.dp)).background(IzzahColors.Inner))
            Text(app.label, Modifier.weight(1f), style = IzzahType.outfit(16.sp, FontWeight.Medium))
            Box(
                Modifier.size(26.dp).clip(CircleShape)
                    .then(if (checked) Modifier.background(IzzahColors.Lavender) else Modifier.border(2.dp, IzzahColors.Text.copy(alpha = .4f), CircleShape)),
                contentAlignment = Alignment.Center,
            ) { if (checked) Icon(IzzahGlyphs.Check, null, Modifier.size(15.dp), tint = IzzahColors.Bg) }
        }
        if (divider) Box(Modifier.padding(start = 70.dp).fillMaxWidth().height(1.dp).background(IzzahColors.Divider))
    }
}
