package dev.sindriax.neobold

import android.content.Context
import android.content.Intent
import android.widget.Toast
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.core.net.toUri

private const val SOURCE = "https://github.com/sindriax/neobold"

@Composable
fun HomeScreen(state: LauncherState?, catalog: Catalog?, onHelp: () -> Unit, open: (Tab) -> Unit) {
    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 20.dp, end = 20.dp, top = 12.dp, bottom = 20.dp),
        verticalArrangement = Arrangement.spacedBy(18.dp),
    ) {
        item { Masthead() }
        state?.let { item { StatusCard(it) } }
        item { PhoneCard(catalog, open) }
        item { WallpaperCard(open) }
        item { WidgetsCard() }
        item { BrutalButton(stringResource(R.string.help_open), onHelp, color = Brutal.Raised) }
        item { Colophon() }
    }
}

@Composable
private fun Masthead() {
    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            BasicText(stringResource(R.string.app_name), Modifier.semantics { heading() }, style = Brutal.title)
            BasicText(stringResource(R.string.tagline), style = Brutal.body.copy(color = Brutal.InkSoft))
        }
        Box(Modifier.size(width = 104.dp, height = 84.dp)) {
            Image(painterResource(R.drawable.ic_camera), null, Modifier.size(60.dp).rotate(-10f))
            Image(painterResource(R.drawable.ic_spotify), null, Modifier.size(60.dp).align(Alignment.BottomEnd).rotate(8f))
        }
    }
}

@Composable
private fun StatusCard(state: LauncherState) {
    val context = LocalContext.current
    when (state) {
        is LauncherState.Ready -> BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Green) {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                BasicText(stringResource(R.string.ready_title, state.target.label), style = Brutal.heading)
                BasicText(stringResource(R.string.ready_text), style = Brutal.body)
                BrutalButton(stringResource(R.string.apply), { apply(context, state.target) })
            }
        }
        is LauncherState.NotHome -> BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Pink) {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                BasicText(stringResource(R.string.not_home_title), style = Brutal.heading)
                BasicText(stringResource(R.string.not_home_text), style = Brutal.body)
                BrutalButton(stringResource(R.string.home_settings), { Launchers.openHomeSettings(context) })
                state.installed.forEach { target ->
                    BrutalButton(
                        stringResource(R.string.apply_in, target.label),
                        { apply(context, target) },
                        color = Brutal.Raised,
                    )
                }
            }
        }
        is LauncherState.Unsupported -> BrutalCard(Modifier.fillMaxWidth()) {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                BasicText(stringResource(R.string.unsupported_title), style = Brutal.heading)
                BasicText(stringResource(R.string.unsupported_text), style = Brutal.body)
                Launchers.recommended.forEachIndexed { i, (label, pkg) ->
                    BrutalButton(
                        stringResource(R.string.get_launcher, label),
                        { Launchers.openStore(context, pkg) },
                        color = if (i == 0) Brutal.Orange else Brutal.Raised,
                    )
                }
            }
        }
    }
}

/** Launchers with an apply intent take the pack straight away; the rest are opened with a hint. */
private fun apply(context: Context, target: LauncherTarget) {
    if (Launchers.applyDirect(context, target)) {
        Toast.makeText(context, context.getString(R.string.applied, target.label), Toast.LENGTH_SHORT).show()
        return
    }
    Toast.makeText(context, context.getString(R.string.pick_pack, target.label), Toast.LENGTH_LONG).show()
    Launchers.open(context, target)
}

@Composable
private fun CardHeading(title: String, onSeeAll: () -> Unit) {
    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        BasicText(title, Modifier.weight(1f).semantics { heading() }, style = Brutal.heading)
        BasicText(
            stringResource(R.string.see_all),
            Modifier.press(Role.Button, onClick = onSeeAll).padding(vertical = 12.dp),
            style = Brutal.label.copy(textDecoration = TextDecoration.Underline),
        )
    }
}

@Composable
private fun PhoneCard(catalog: Catalog?, open: (Tab) -> Unit) {
    BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Raised) {
        Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
            CardHeading(stringResource(R.string.your_phone)) { open(Tab.Icons) }
            if (catalog == null) {
                BasicText(stringResource(R.string.loading_apps), style = Brutal.body.copy(color = Brutal.InkSoft))
                return@Column
            }
            BrutalMeter(if (catalog.installedCount == 0) 0f else catalog.themed.size.toFloat() / catalog.installedCount)
            BasicText(stringResource(R.string.coverage, catalog.themed.size, catalog.installedCount), style = Brutal.body)
            if (catalog.onThisPhone.isNotEmpty()) {
                // Bleeds to the card's edges so the row reads as scrollable.
                LazyRow(
                    Modifier.fillMaxWidth().offset(x = (-8).dp),
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                ) {
                    items(catalog.onThisPhone, key = { it.drawable }) {
                        Image(painterResource(it.resId), it.label, Modifier.size(56.dp))
                    }
                }
            }
            if (catalog.unthemed.isNotEmpty()) {
                BrutalButton(
                    pluralStringResource(R.plurals.request_others, catalog.unthemed.size, catalog.unthemed.size),
                    { open(Tab.Request) },
                    color = Brutal.Pink,
                )
            }
        }
    }
}

@Composable
private fun WallpaperCard(open: (Tab) -> Unit) {
    BrutalCard(Modifier.fillMaxWidth()) {
        Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
            CardHeading(stringResource(R.string.wallpapers)) { open(Tab.Wallpapers) }
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Wallpapers.featured.forEach { wall ->
                    WallpaperThumb(wall, Modifier.weight(1f).press(Role.Button) { open(Tab.Wallpapers) }, shadow = 3.dp)
                }
            }
        }
    }
}

@Composable
private fun WidgetsCard() {
    val context = LocalContext.current
    val canPin = remember { WidgetSetupActivity.canPin(context) }
    BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Raised) {
        Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
            BasicText(stringResource(R.string.widgets), Modifier.semantics { heading() }, style = Brutal.heading)
            BasicText(stringResource(if (canPin) R.string.widgets_text else R.string.widgets_manual), style = Brutal.body)
            if (canPin) {
                WidgetKind.entries.chunked(2).forEach { pair ->
                    Row(Modifier.fillMaxWidth().padding(end = 3.dp, bottom = 3.dp), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        pair.forEach { kind ->
                            BrutalChip(
                                stringResource(kind.label),
                                selected = false,
                                onClick = { context.startActivity(WidgetSetupActivity.pinIntent(context, kind)) },
                                modifier = Modifier.weight(1f),
                            )
                        }
                        if (pair.size == 1) Spacer(Modifier.weight(1f))
                    }
                }
            }
        }
    }
}

@Composable
private fun Colophon() {
    val context = LocalContext.current
    val version = remember {
        runCatching { context.packageManager.getPackageInfo(context.packageName, 0).versionName }.getOrNull().orEmpty()
    }
    Column(Modifier.fillMaxWidth().padding(top = 4.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        BasicText(stringResource(R.string.colophon, version), style = Brutal.small.copy(textAlign = TextAlign.Center))
        BasicText(
            stringResource(R.string.source),
            Modifier
                .press(Role.Button) { runCatching { context.startActivity(Intent(Intent.ACTION_VIEW, SOURCE.toUri())) } }
                .padding(vertical = 12.dp),
            style = Brutal.label.copy(fontSize = Brutal.small.fontSize, textDecoration = TextDecoration.Underline),
        )
    }
}
