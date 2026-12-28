package dev.sindriax.neobold

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyGridScope
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.layout
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp

@Composable
fun IconsScreen(catalog: Catalog?, onRequest: (InstalledApp) -> Unit) {
    var query by rememberSaveable { mutableStateOf("") }
    var category by rememberSaveable { mutableStateOf<IconCategory?>(null) }
    var opened by remember { mutableStateOf<PackIcon?>(null) }
    val q = query.trim()
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp)) {
        ScreenTitle(
            stringResource(R.string.icons_title),
            catalog?.let { stringResource(R.string.icons_subtitle, it.icons.size, it.onThisPhone.size) },
        )
        BrutalField(query, { query = it }, stringResource(R.string.search_hint))
        if (catalog == null) {
            BasicText(stringResource(R.string.loading_apps), Modifier.padding(top = 20.dp), style = Brutal.body.copy(color = Brutal.InkSoft))
            return@Column
        }
        val others = remember(catalog) {
            val mine = catalog.onThisPhone.map { it.drawable }.toSet()
            catalog.icons.filter { it.drawable !in mine }
        }
        val matches = remember(catalog, q) { catalog.icons.filter { it.label.contains(q, ignoreCase = true) } }
        val categories = remember(catalog) { IconCategory.entries.filter { c -> catalog.icons.any { it.category == c } } }
        val inCategory = remember(catalog, category) { catalog.icons.filter { it.category == category } }
        if (q.isEmpty()) {
            // Bleeds to the screen edges so the row reads as scrollable.
            LazyRow(
                Modifier.layout { measurable, constraints ->
                    val bleed = 20.dp.roundToPx()
                    val placeable = measurable.measure(constraints.copy(maxWidth = constraints.maxWidth + bleed * 2))
                    layout(constraints.maxWidth, placeable.height) { placeable.place(-bleed, 0) }
                }.selectableGroup(),
                contentPadding = PaddingValues(start = 20.dp, end = 24.dp, top = 14.dp, bottom = 4.dp),
                horizontalArrangement = Arrangement.spacedBy(10.dp),
            ) {
                item(key = "all") { BrutalChip(stringResource(R.string.cat_all), category == null, { category = null }) }
                items(categories, key = { it.name }) { c -> BrutalChip(stringResource(c.label), category == c, { category = c }) }
            }
        }
        val missing = remember(catalog, q) { catalog.unthemed.filter { it.label.contains(q, ignoreCase = true) } }
        LazyVerticalGrid(
            columns = GridCells.Adaptive(minSize = 80.dp),
            contentPadding = PaddingValues(top = 12.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            if (q.isEmpty() && category != null) {
                sectionTitle(category!!.label, inCategory.size)
                items(inCategory, key = { "c" + it.drawable }) { IconCell(it) { opened = it } }
            } else if (q.isEmpty()) {
                sectionTitle(R.string.on_this_phone, catalog.onThisPhone.size)
                items(catalog.onThisPhone, key = { "m" + it.drawable }) { IconCell(it) { opened = it } }
                sectionTitle(R.string.all_icons, others.size)
                items(others, key = { "a" + it.drawable }) { IconCell(it) { opened = it } }
            } else {
                items(matches, key = { it.drawable }) { IconCell(it) { opened = it } }
                if (missing.isNotEmpty()) {
                    sectionTitle(R.string.not_themed_yet, missing.size)
                    items(missing, key = { it.component }, span = { GridItemSpan(maxLineSpan) }) { app ->
                        Row(
                            Modifier.fillMaxWidth(),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(12.dp),
                        ) {
                            Image(app.icon, null, Modifier.size(44.dp))
                            BasicText(app.label, Modifier.weight(1f), style = Brutal.body, maxLines = 1, overflow = TextOverflow.Ellipsis)
                            BrutalButton(stringResource(R.string.request), { onRequest(app) }, Modifier.width(124.dp), Brutal.Pink)
                        }
                    }
                }
                if (matches.isEmpty() && missing.isEmpty()) {
                    item(span = { GridItemSpan(maxLineSpan) }) {
                        BrutalCard(Modifier.fillMaxWidth()) {
                            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                                BasicText(stringResource(R.string.search_none, q), style = Brutal.heading)
                                BasicText(stringResource(R.string.search_none_hint), style = Brutal.body)
                            }
                        }
                    }
                }
            }
        }
    }
    opened?.let { icon -> catalog?.let { IconSheet(icon, it) { opened = null } } }
}

private fun LazyGridScope.sectionTitle(title: Int, count: Int) {
    if (count == 0) return
    item(key = "h$title", span = { GridItemSpan(maxLineSpan) }) {
        BasicText(
            stringResource(R.string.section_count, stringResource(title), count),
            Modifier.padding(top = 4.dp).semantics { heading() },
            style = Brutal.heading,
        )
    }
}

@Composable
private fun IconCell(icon: PackIcon, onClick: () -> Unit) {
    Column(Modifier.press(Role.Button, onClick = onClick), horizontalAlignment = Alignment.CenterHorizontally) {
        Image(painterResource(icon.resId), null, Modifier.fillMaxWidth().aspectRatio(1f))
        BasicText(
            icon.label,
            style = Brutal.small.copy(color = Brutal.Ink, textAlign = TextAlign.Center),
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

/** The icon on the three kinds of wallpaper it has to survive, and which apps here wear it. */
@Composable
private fun IconSheet(icon: PackIcon, catalog: Catalog, onDismiss: () -> Unit) {
    val apps = remember(icon, catalog) {
        catalog.themed.filter { it.first.drawable == icon.drawable }.map { it.second.label }.distinct()
    }
    BrutalSheet(onDismiss) {
        BasicText(icon.label, Modifier.semantics { heading() }, style = Brutal.display)
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            for (ground in listOf(Brutal.Ground, Brutal.Paper, Brutal.Night)) Swatch(icon, ground, Modifier.weight(1f))
        }
        BasicText(
            if (apps.isEmpty()) stringResource(R.string.icon_not_installed)
            else stringResource(R.string.icon_themes, apps.joinToString(", ")),
            style = Brutal.body,
        )
        BrutalButton(stringResource(R.string.close), onDismiss, color = Brutal.Paper)
    }
}

@Composable
private fun Swatch(icon: PackIcon, ground: Color, modifier: Modifier) {
    val shape = RoundedCornerShape(16.dp)
    Box(
        modifier.aspectRatio(1f).background(ground, shape).border(2.5.dp, Brutal.Ink, shape).padding(12.dp),
        contentAlignment = Alignment.Center,
    ) { Image(painterResource(icon.resId), null, Modifier.fillMaxSize()) }
}
