package dev.sindriax.neobrutal

import android.app.WallpaperManager
import android.content.Context
import android.widget.Toast
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
fun ScreenHeader(title: String, onBack: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().padding(bottom = 14.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        val shape = RoundedCornerShape(percent = 50)
        Box(
            Modifier
                .hardShadow(3.dp, 999.dp)
                .background(Brutal.Raised, shape)
                .border(2.5.dp, Brutal.Ink, shape)
                .clickable(onClick = onBack)
                .padding(horizontal = 16.dp, vertical = 8.dp),
        ) { BasicText(stringResource(R.string.back), style = Brutal.label) }
        BasicText(title, style = Brutal.heading)
    }
}

@Composable
fun HomeScreen(
    state: LauncherState?,
    catalog: Catalog?,
    openIcons: () -> Unit,
    openWallpapers: () -> Unit,
    openRequest: () -> Unit,
) {
    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(20.dp),
        verticalArrangement = Arrangement.spacedBy(18.dp),
    ) {
        item {
            Column(Modifier.padding(top = 8.dp)) {
                BasicText(stringResource(R.string.app_name), style = Brutal.title)
                BasicText(stringResource(R.string.tagline), style = Brutal.body.copy(color = Brutal.InkSoft))
            }
        }
        state?.let { item { StatusCard(it) } }
        catalog?.let {
            item {
                BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Raised) {
                    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        BasicText(stringResource(R.string.your_phone), style = Brutal.heading)
                        BasicText(
                            stringResource(R.string.coverage, it.themed.size, it.installedCount),
                            style = Brutal.body,
                        )
                        BrutalButton(stringResource(R.string.browse_icons, it.icons.size), openIcons, color = Brutal.Green)
                        BrutalButton(stringResource(R.string.wallpapers), openWallpapers, color = Brutal.Orange)
                        if (it.unthemed.isNotEmpty()) {
                            BrutalButton(
                                pluralStringResource(R.plurals.request_others, it.unthemed.size, it.unthemed.size),
                                openRequest,
                                color = Brutal.Pink,
                            )
                        }
                    }
                }
            }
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
fun IconsScreen(catalog: Catalog?, onBack: () -> Unit, onRequest: (InstalledApp) -> Unit) {
    var query by rememberSaveable { mutableStateOf("") }
    val q = query.trim()
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp).padding(top = 20.dp)) {
        ScreenHeader(stringResource(R.string.icons_title), onBack)
        BrutalField(query, { query = it }, stringResource(R.string.search_hint))
        if (catalog == null) return@Column
        val matches = if (q.isEmpty()) catalog.icons else catalog.icons.filter { it.label.contains(q, ignoreCase = true) }
        val missing = if (q.isEmpty()) emptyList() else catalog.unthemed.filter { it.label.contains(q, ignoreCase = true) }
        val mine = catalog.onThisPhone.map { it.drawable }.toSet()
        LazyVerticalGrid(
            columns = GridCells.Adaptive(minSize = 76.dp),
            contentPadding = PaddingValues(top = 16.dp, bottom = 20.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            if (q.isEmpty()) {
                sectionTitle(R.string.on_this_phone, catalog.onThisPhone.size)
                items(catalog.onThisPhone, key = { "m" + it.drawable }) { IconCell(it) }
                sectionTitle(R.string.all_icons, catalog.icons.size - catalog.onThisPhone.size)
                items(catalog.icons.filter { it.drawable !in mine }, key = { "a" + it.drawable }) { IconCell(it) }
            } else {
                items(matches, key = { it.drawable }) { IconCell(it) }
                if (missing.isNotEmpty()) {
                    sectionTitle(R.string.not_themed_yet, missing.size)
                    items(missing, key = { it.component }, span = { GridItemSpan(maxLineSpan) }) { app ->
                        Row(
                            Modifier.fillMaxWidth(),
                            verticalAlignment = Alignment.CenterVertically,
                            horizontalArrangement = Arrangement.spacedBy(12.dp),
                        ) {
                            Image(app.icon, app.label, Modifier.size(40.dp))
                            BasicText(app.label, style = Brutal.body, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
                            BrutalButton(stringResource(R.string.request), { onRequest(app) }, Modifier.width(120.dp), Brutal.Pink)
                        }
                    }
                }
                if (matches.isEmpty() && missing.isEmpty()) {
                    item(span = { GridItemSpan(maxLineSpan) }) {
                        BasicText(stringResource(R.string.search_none, q), style = Brutal.body.copy(color = Brutal.InkSoft))
                    }
                }
            }
        }
    }
}

private fun androidx.compose.foundation.lazy.grid.LazyGridScope.sectionTitle(title: Int, count: Int) {
    if (count == 0) return
    item(key = "h$title", span = { GridItemSpan(maxLineSpan) }) {
        BasicText(
            stringResource(R.string.section_count, stringResource(title), count),
            style = Brutal.heading,
            modifier = Modifier.padding(top = 4.dp),
        )
    }
}

@Composable
private fun IconCell(icon: PackIcon) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Image(painterResource(icon.resId), icon.label, Modifier.fillMaxWidth().aspectRatio(1f))
        BasicText(
            icon.label,
            style = Brutal.body.copy(fontSize = Brutal.body.fontSize * 0.8f),
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
        )
    }
}

@Composable
fun RequestScreen(catalog: Catalog?, preselect: Set<String>, onBack: () -> Unit) {
    val context = LocalContext.current
    var chosen by remember { mutableStateOf(preselect) }
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp).padding(top = 20.dp)) {
        ScreenHeader(stringResource(R.string.request_title), onBack)
        val apps = catalog?.unthemed.orEmpty()
        if (catalog != null && apps.isEmpty()) {
            BasicText(stringResource(R.string.request_all_themed), style = Brutal.body)
            return@Column
        }
        BasicText(stringResource(R.string.request_text), style = Brutal.body)
        Row(
            Modifier
                .fillMaxWidth()
                .clickable { chosen = if (chosen.size == apps.size) emptySet() else apps.map { it.component }.toSet() }
                .padding(vertical = 14.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            BrutalCheck(apps.isNotEmpty() && chosen.size == apps.size)
            BasicText(stringResource(R.string.select_all), style = Brutal.label)
        }
        LazyColumn(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(4.dp)) {
            items(apps, key = { it.component }) { app ->
                val on = app.component in chosen
                Row(
                    Modifier
                        .fillMaxWidth()
                        .clickable { chosen = if (on) chosen - app.component else chosen + app.component }
                        .padding(vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(14.dp),
                ) {
                    BrutalCheck(on)
                    Image(app.icon, null, Modifier.size(36.dp))
                    BasicText(app.label, style = Brutal.body, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            }
        }
        Column(Modifier.padding(top = 14.dp, bottom = 12.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            fun send(block: (List<AppRef>) -> Unit) {
                val picked = apps.filter { it.component in chosen }.map { AppRef(it.label, it.component) }
                if (picked.isEmpty()) {
                    Toast.makeText(context, context.getString(R.string.request_none_selected), Toast.LENGTH_SHORT).show()
                } else block(picked)
            }
            BrutalButton(stringResource(R.string.request_github, chosen.size), { send { Requests.openGithub(context, it) } })
            BrutalButton(stringResource(R.string.request_email), { send { Requests.sendEmail(context, it) } }, color = Brutal.Raised)
        }
    }
}

@Composable
fun WallpapersScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    var picked by remember { mutableStateOf<Wallpaper?>(null) }
    var busy by remember { mutableStateOf(false) }
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp).padding(top = 20.dp)) {
        ScreenHeader(stringResource(R.string.wallpapers_title), onBack)
        LazyVerticalGrid(
            columns = GridCells.Fixed(3),
            modifier = Modifier.weight(1f),
            contentPadding = PaddingValues(bottom = 16.dp, end = 6.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
            horizontalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            items(Wallpapers.all, key = { it.key }) { wall ->
                val thumb by produceState<androidx.compose.ui.graphics.ImageBitmap?>(null, wall) {
                    value = withContext(Dispatchers.Default) { Wallpapers.thumbnail(context, wall.resId, 360).asImageBitmap() }
                }
                val shape = RoundedCornerShape(16.dp)
                Column(Modifier.clickable { picked = wall }, verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Box(
                        Modifier
                            .fillMaxWidth()
                            .aspectRatio(9f / 20f)
                            .hardShadow(4.dp, 16.dp)
                            .background(Brutal.Paper, shape)
                            .clip(shape)
                            .border(if (picked == wall) 5.dp else 2.5.dp, if (picked == wall) Brutal.Orange else Brutal.Ink, shape),
                    ) {
                        thumb?.let { Image(it, stringResource(wall.label), Modifier.fillMaxSize(), contentScale = ContentScale.Crop) }
                    }
                    BasicText(stringResource(wall.label), style = Brutal.label.copy(fontSize = 14.sp))
                }
            }
        }
        picked?.let { wall ->
            BrutalCard(Modifier.fillMaxWidth().padding(bottom = 12.dp), color = Brutal.Raised) {
                Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    BasicText(stringResource(R.string.set_wallpaper, stringResource(wall.label)), style = Brutal.heading)
                    fun set(flags: Int) {
                        if (busy) return
                        busy = true
                        Wallpapers.apply(context, wall, flags) { ok ->
                            busy = false
                            Toast.makeText(context, context.getString(if (ok) R.string.wallpaper_set else R.string.wallpaper_failed), Toast.LENGTH_SHORT).show()
                        }
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        BrutalButton(stringResource(R.string.wp_home), { set(WallpaperManager.FLAG_SYSTEM) }, Modifier.weight(1f), Brutal.Green)
                        BrutalButton(stringResource(R.string.wp_lock), { set(WallpaperManager.FLAG_LOCK) }, Modifier.weight(1f), Brutal.Pink)
                    }
                    BrutalButton(stringResource(R.string.wp_both), { set(WallpaperManager.FLAG_SYSTEM or WallpaperManager.FLAG_LOCK) })
                }
            }
        }
    }
}
