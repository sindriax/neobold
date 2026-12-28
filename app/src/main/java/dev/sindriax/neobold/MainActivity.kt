package dev.sindriax.neobold

import android.content.Context
import android.graphics.Color as AndroidColor
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.WindowInsetsSides
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.ime
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.only
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import androidx.core.content.edit
import kotlinx.coroutines.delay

/** Whether the one-time hello has been shown. */
object Welcome {
    private fun prefs(context: Context) = context.getSharedPreferences("app", Context.MODE_PRIVATE)

    fun seen(context: Context) = prefs(context).getBoolean("welcomed", false)

    fun markSeen(context: Context) = prefs(context).edit { putBoolean("welcomed", true) }
}

enum class Tab(val label: Int, val color: Color) {
    Home(R.string.tab_home, Brutal.Green),
    Icons(R.string.tab_icons, Brutal.Orange),
    Wallpapers(R.string.tab_wallpapers, Brutal.Pink),
    Request(R.string.tab_request, Brutal.Ground),
}

class MainActivity : ComponentActivity() {

    private val launcherState = mutableStateOf<LauncherState?>(null)
    private val catalog = mutableStateOf<Catalog?>(null)

    override fun onCreate(savedInstanceState: Bundle?) {
        val bars = SystemBarStyle.light(AndroidColor.TRANSPARENT, AndroidColor.TRANSPARENT)
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(bars, bars)
        setContent { App(launcherState.value, catalog.value) }
    }

    // The home app and the installed apps can both change while we are in the background.
    override fun onResume() {
        super.onResume()
        launcherState.value = Launchers.state(this)
        Thread {
            val loaded = Catalog.load(this)
            runOnUiThread { catalog.value = loaded }
        }.start()
    }
}

@Composable
private fun App(state: LauncherState?, catalog: Catalog?) {
    val context = LocalContext.current
    var tab by rememberSaveable { mutableStateOf(Tab.Home) }
    var help by rememberSaveable { mutableStateOf(false) }
    var welcome by rememberSaveable { mutableStateOf(!Welcome.seen(context)) }
    var preselect by remember { mutableStateOf(emptySet<String>()) }
    var banner by remember { mutableStateOf<BannerMessage?>(null) }
    val sheets = remember { SheetHost() }
    val typing = WindowInsets.ime.getBottom(LocalDensity.current) > 0
    BackHandler(enabled = tab != Tab.Home) { tab = Tab.Home }
    BackHandler(enabled = help) { help = false }
    LaunchedEffect(banner) {
        if (banner != null) {
            delay(2600)
            banner = null
        }
    }
    CompositionLocalProvider(LocalBanner provides { banner = BannerMessage(it) }, LocalSheetHost provides sheets) {
        Box(Modifier.fillMaxSize().background(Brutal.Ground)) {
            Column(
                Modifier
                    .fillMaxSize()
                    .windowInsetsPadding(WindowInsets.safeDrawing.only(WindowInsetsSides.Top + WindowInsetsSides.Horizontal))
                    .imePadding()
                    // Nothing behind an open sheet is reachable, for TalkBack either.
                    .then(if (sheets.sheet != null) Modifier.clearAndSetSemantics { } else Modifier),
            ) {
                AnimatedContent(
                    if (help) null else tab,
                    Modifier.weight(1f),
                    transitionSpec = { fadeIn(tween(160)) togetherWith fadeOut(tween(90)) },
                    label = "tab",
                ) { current ->
                    when (current) {
                        null -> HelpScreen { help = false }
                        Tab.Home -> HomeScreen(state, catalog, { help = true }) { preselect = emptySet(); tab = it }
                        Tab.Icons -> IconsScreen(catalog) { preselect = setOf(it.component); tab = Tab.Request }
                        Tab.Wallpapers -> WallpapersScreen(catalog)
                        Tab.Request -> RequestScreen(catalog, preselect)
                    }
                }
                if (!typing) BottomBar(tab) { preselect = emptySet(); help = false; tab = it }
            }
            if (welcome) {
                val done = { Welcome.markSeen(context); welcome = false }
                BrutalSheet(done) {
                    BasicText(stringResource(R.string.welcome_title), Modifier.semantics { heading() }, style = Brutal.display)
                    listOf(R.string.welcome_icons, R.string.welcome_wallpaper, R.string.welcome_widgets).forEachIndexed { i, step ->
                        Row(horizontalArrangement = Arrangement.spacedBy(12.dp), verticalAlignment = Alignment.CenterVertically) {
                            Box(Modifier.size(32.dp).background(Tab.entries[i].color, CircleShape).border(2.5.dp, Brutal.Ink, CircleShape), Alignment.Center) {
                                BasicText("${i + 1}", style = Brutal.label)
                            }
                            BasicText(stringResource(step), Modifier.weight(1f), style = Brutal.body)
                        }
                    }
                    BrutalButton(stringResource(R.string.welcome_go), done)
                }
            }
            SheetLayer(sheets)
            Banner(banner, Modifier.align(Alignment.BottomCenter).navigationBarsPadding().padding(bottom = 90.dp))
        }
    }
}

@Composable
private fun BottomBar(current: Tab, onSelect: (Tab) -> Unit) {
    val shape = RoundedCornerShape(30.dp)
    Row(
        Modifier
            .navigationBarsPadding()
            .padding(start = 16.dp, end = 20.dp, top = 8.dp, bottom = 14.dp)
            .fillMaxWidth()
            .hardShadow(4.dp, 30.dp)
            .background(Brutal.Raised, shape)
            .border(2.5.dp, Brutal.Ink, shape)
            .padding(6.dp)
            .selectableGroup(),
        horizontalArrangement = Arrangement.spacedBy(4.dp),
    ) {
        Tab.entries.forEach { tab ->
            val selected = tab == current
            val pill = RoundedCornerShape(24.dp)
            val fill by animateColorAsState(if (selected) tab.color else Brutal.Raised, tween(160), label = "tab fill")
            val edge by animateColorAsState(if (selected) Brutal.Ink else Brutal.Raised, tween(160), label = "tab edge")
            Column(
                Modifier
                    .weight(1f)
                    .clip(pill)
                    .background(fill)
                    .border(2.dp, edge, pill)
                    .selectable(
                        selected = selected,
                        interactionSource = remember { MutableInteractionSource() },
                        indication = null,
                        role = Role.Tab,
                        onClick = { onSelect(tab) },
                    )
                    .padding(vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(2.dp),
            ) {
                TabGlyph(tab, Modifier.size(24.dp))
                BasicText(stringResource(tab.label), style = Brutal.caption, maxLines = 1)
            }
        }
    }
}

@Composable
private fun TabGlyph(tab: Tab, modifier: Modifier) = Canvas(modifier) {
    val s = size.minDimension
    val line = Stroke(s * 0.1f, cap = StrokeCap.Round, join = StrokeJoin.Round)
    fun at(x: Float, y: Float) = Offset(x * s, y * s)
    fun path(vararg points: Pair<Float, Float>) = Path().apply {
        moveTo(points[0].first * s, points[0].second * s)
        points.drop(1).forEach { lineTo(it.first * s, it.second * s) }
    }
    when (tab) {
        Tab.Home -> {
            drawPath(path(.1f to .5f, .5f to .13f, .9f to .5f), Brutal.Ink, style = line)
            drawPath(path(.22f to .44f, .22f to .87f, .78f to .87f, .78f to .44f), Brutal.Ink, style = line)
        }
        Tab.Icons -> for (x in listOf(.12f, .57f)) for (y in listOf(.12f, .57f)) {
            drawRoundRect(Brutal.Ink, at(x, y), Size(.31f * s, .31f * s), CornerRadius(.09f * s), style = line)
        }
        Tab.Wallpapers -> {
            drawRoundRect(Brutal.Ink, at(.1f, .15f), Size(.8f * s, .7f * s), CornerRadius(.13f * s), style = line)
            drawCircle(Brutal.Ink, .075f * s, at(.69f, .37f))
            drawPath(path(.13f to .74f, .4f to .5f, .57f to .68f, .68f to .6f, .87f to .74f), Brutal.Ink, style = line)
        }
        Tab.Request -> {
            drawCircle(Brutal.Ink, .39f * s, at(.5f, .5f), style = line)
            drawLine(Brutal.Ink, at(.5f, .32f), at(.5f, .68f), line.width, StrokeCap.Round)
            drawLine(Brutal.Ink, at(.32f, .5f), at(.68f, .5f), line.width, StrokeCap.Round)
        }
    }
}
