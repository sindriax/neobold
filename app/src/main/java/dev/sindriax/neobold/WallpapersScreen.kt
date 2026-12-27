package dev.sindriax.neobold

import android.app.WallpaperManager
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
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
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
fun WallpapersScreen(catalog: Catalog?) {
    val context = LocalContext.current
    val banner = LocalBanner.current
    var picked by remember { mutableStateOf<Wallpaper?>(null) }
    var busy by remember { mutableStateOf(false) }
    // A dock of the phone's own icons on every preview, so the pair can be judged together.
    val dock = remember(catalog) {
        catalog?.let { (it.onThisPhone + it.icons).distinctBy { icon -> icon.drawable }.take(4) }.orEmpty()
    }
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp)) {
        ScreenTitle(stringResource(R.string.wallpapers_title), stringResource(R.string.wallpapers_subtitle, Wallpapers.all.size))
        LazyVerticalGrid(
            columns = GridCells.Fixed(3),
            contentPadding = PaddingValues(top = 2.dp, bottom = 24.dp, end = 5.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
            horizontalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            Wallpapers.sets.forEach { set ->
                item(key = set.title, span = { GridItemSpan(maxLineSpan) }) {
                    BasicText(stringResource(set.title), Modifier.padding(top = 6.dp).semantics { heading() }, style = Brutal.heading)
                }
                items(set.walls, key = { it.key }) { wall ->
                    Column(Modifier.press(Role.Button) { picked = wall }, verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        WallpaperThumb(wall, Modifier.fillMaxWidth()) {
                            Row(
                                Modifier.align(Alignment.BottomCenter).fillMaxWidth().padding(horizontal = 7.dp, vertical = 9.dp),
                                horizontalArrangement = Arrangement.spacedBy(2.dp),
                            ) {
                                dock.forEach { Image(painterResource(it.resId), null, Modifier.weight(1f).aspectRatio(1f)) }
                            }
                        }
                        BasicText(stringResource(wall.label), style = Brutal.label, maxLines = 1, overflow = TextOverflow.Ellipsis)
                    }
                }
            }
        }
    }
    picked?.let { wall ->
        fun set(flags: Int) {
            busy = true
            Wallpapers.apply(context, wall, flags) { ok ->
                busy = false
                picked = null
                banner(context.getString(if (ok) R.string.wallpaper_set else R.string.wallpaper_failed))
            }
        }
        BrutalSheet({ if (!busy) picked = null }) {
            Row(horizontalArrangement = Arrangement.spacedBy(16.dp), verticalAlignment = Alignment.CenterVertically) {
                WallpaperThumb(wall, Modifier.width(120.dp))
                Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    BasicText(stringResource(wall.label), Modifier.semantics { heading() }, style = Brutal.display)
                    BasicText(
                        stringResource(if (busy) R.string.wallpaper_setting else R.string.wallpaper_where),
                        style = Brutal.body,
                    )
                }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                BrutalButton(stringResource(R.string.wp_home), { set(WallpaperManager.FLAG_SYSTEM) }, Modifier.weight(1f), Brutal.Green, !busy)
                BrutalButton(stringResource(R.string.wp_lock), { set(WallpaperManager.FLAG_LOCK) }, Modifier.weight(1f), Brutal.Pink, !busy)
            }
            BrutalButton(
                stringResource(R.string.wp_both),
                { set(WallpaperManager.FLAG_SYSTEM or WallpaperManager.FLAG_LOCK) },
                enabled = !busy,
            )
        }
    }
}

/** A wallpaper at phone proportions; [overlay] draws on top of it, inside the frame. */
@Composable
fun WallpaperThumb(
    wall: Wallpaper,
    modifier: Modifier = Modifier,
    shadow: Dp = 4.dp,
    overlay: @Composable BoxScope.() -> Unit = {},
) {
    val context = LocalContext.current
    val thumb by produceState<ImageBitmap?>(null, wall) {
        value = withContext(Dispatchers.Default) { Wallpapers.thumbnail(context, wall.resId, 480).asImageBitmap() }
    }
    val shape = RoundedCornerShape(18.dp)
    Box(
        modifier
            .aspectRatio(9f / 16f)
            .hardShadow(shadow, 18.dp)
            .background(Brutal.Paper, shape)
            .clip(shape)
            .border(2.5.dp, Brutal.Ink, shape),
    ) {
        thumb?.let {
            Image(
                it, null, Modifier.fillMaxSize(),
                // Pixel art is cropped from the top like the wallpaper itself, and never smoothed.
                alignment = if (wall.pixel) Alignment.BottomCenter else Alignment.Center,
                contentScale = ContentScale.Crop,
                filterQuality = if (wall.pixel) FilterQuality.None else FilterQuality.Low,
            )
        }
        overlay()
    }
}
