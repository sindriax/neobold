package dev.sindriax.neobold

import android.app.Activity
import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.graphics.Color as AndroidColor
import android.os.Build
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.saveable.listSaver
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.colorResource
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/**
 * Picks the look of a widget, and for the shortcuts widget the apps on it first.
 * The launcher opens it when a widget is placed or edited; the app opens it with [EXTRA_KIND]
 * to choose everything first and then ask for the widget to be pinned.
 */
class WidgetSetupActivity : ComponentActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        val bars = SystemBarStyle.light(AndroidColor.TRANSPARENT, AndroidColor.TRANSPARENT)
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(bars, bars)
        val id = intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, AppWidgetManager.INVALID_APPWIDGET_ID)
        val kind = intent.getStringExtra(EXTRA_KIND)?.let { name -> WidgetKind.entries.firstOrNull { it.name == name } }
        // Backing out of a new widget's setup tells the launcher not to place it.
        setResult(Activity.RESULT_CANCELED, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id))
        if (id == AppWidgetManager.INVALID_APPWIDGET_ID && kind == null) {
            finish()
            return
        }
        val placed = id != AppWidgetManager.INVALID_APPWIDGET_ID
        val shortcuts = (kind ?: kindOf(id)) == WidgetKind.Shortcuts
        setContent {
            var apps by rememberSaveable(stateSaver = Picked) { mutableStateOf(if (placed) WidgetLooks.apps(this, id) else emptyList()) }
            var pickingApps by rememberSaveable { mutableStateOf(shortcuts) }
            BackHandler(shortcuts && !pickingApps) { pickingApps = true }
            if (pickingApps) {
                AppPicker(apps, { apps = it }) { pickingApps = false }
            } else {
                Setup(
                    start = if (placed) WidgetLooks.of(this, id) else WidgetLook.Paper,
                    confirm = stringResource(if (placed) R.string.setup_save else R.string.setup_add),
                ) { look ->
                    if (shortcuts && placed) WidgetLooks.setApps(this, id, apps)
                    if (placed) save(id, look) else pin(kind!!, look, apps)
                }
            }
        }
    }

    private fun kindOf(id: Int): WidgetKind? {
        val provider = AppWidgetManager.getInstance(this).getAppWidgetInfo(id)?.provider?.className
        return WidgetKind.entries.firstOrNull { it.provider.name == provider }
    }

    private fun save(id: Int, look: WidgetLook) {
        WidgetLooks.set(this, id, look)
        kindOf(id)?.let { NeoWidget.refresh(this, it.provider, intArrayOf(id)) }
        setResult(Activity.RESULT_OK, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id))
        finish()
    }

    private fun pin(kind: WidgetKind, look: WidgetLook, apps: List<String>) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            AppWidgetManager.getInstance(this)
                .requestPinAppWidget(ComponentName(this, kind.provider), null, NeoWidget.pinned(this, kind, look, apps))
        }
        finish()
    }

    companion object {
        private const val EXTRA_KIND = "kind"

        fun canPin(context: Context) =
            Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && AppWidgetManager.getInstance(context).isRequestPinAppWidgetSupported

        fun pinIntent(context: Context, kind: WidgetKind): Intent =
            Intent(context, WidgetSetupActivity::class.java).putExtra(EXTRA_KIND, kind.name)
    }
}

private const val MAX_SHORTCUTS = 4
private val Picked = listSaver<List<String>, String>({ it }, { it })

private class Choice(val component: String, val label: String, val pack: PackIcon?, val icon: ImageBitmap)

@Composable
private fun Screen(content: @Composable ColumnScope.() -> Unit) = Column(
    Modifier
        .fillMaxSize()
        .background(Brutal.Ground)
        .windowInsetsPadding(WindowInsets.safeDrawing)
        .padding(horizontal = 20.dp),
    content = content,
)

/** Every app with a launcher entry, wearing its pack icon when it has one; up to four can be ticked. */
@Composable
private fun AppPicker(picked: List<String>, onPick: (List<String>) -> Unit, onNext: () -> Unit) {
    val context = LocalContext.current
    val apps by produceState<List<Choice>?>(null) {
        value = withContext(Dispatchers.Default) {
            val catalog = Catalog.load(context)
            val themed = catalog.themed.map { (icon, app) -> Choice("${app.packageName}/${app.activityName}", app.label, icon, app.icon) }
            val plain = catalog.unthemed.map { Choice("${it.packageName}/${it.activityName}", it.label, null, it.icon) }
            (themed + plain).sortedBy { it.label.lowercase() }
        }
    }
    Screen {
        ScreenTitle(stringResource(R.string.shortcuts_title), stringResource(R.string.shortcuts_text))
        if (apps == null) BasicText(stringResource(R.string.loading_apps), style = Brutal.body.copy(color = Brutal.InkSoft))
        LazyColumn(
            Modifier.weight(1f),
            contentPadding = PaddingValues(top = 4.dp, bottom = 16.dp, end = 4.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            items(apps.orEmpty(), key = { it.component }) { app ->
                val on = app.component in picked
                BrutalToggleRow(
                    on,
                    { onPick(if (it) picked + app.component else picked - app.component) },
                    enabled = on || picked.size < MAX_SHORTCUTS,
                ) {
                    if (app.pack != null) Image(painterResource(app.pack.resId), null, Modifier.size(38.dp))
                    else Image(app.icon, null, Modifier.size(38.dp))
                    BasicText(app.label, style = Brutal.body, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            }
        }
        BrutalButton(stringResource(R.string.setup_next), onNext, Modifier.padding(bottom = 16.dp), enabled = picked.isNotEmpty())
    }
}

@Composable
private fun Setup(start: WidgetLook, confirm: String, onConfirm: (WidgetLook) -> Unit) {
    var look by rememberSaveable { mutableStateOf(start) }
    Screen {
        ScreenTitle(
            stringResource(R.string.setup_title),
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) stringResource(R.string.setup_later) else null,
        )
        LazyVerticalGrid(
            GridCells.Fixed(2),
            Modifier.weight(1f).selectableGroup(),
            contentPadding = PaddingValues(bottom = 16.dp),
            horizontalArrangement = Arrangement.spacedBy(14.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            items(WidgetLook.entries) { LookSample(it, it == look) { look = it } }
        }
        BrutalButton(confirm, { onConfirm(look) }, Modifier.padding(bottom = 16.dp))
    }
}

/** A small stand-in for the widget; the clear looks sit on a wallpaper-ish backdrop so the text shows. */
@Composable
private fun LookSample(look: WidgetLook, selected: Boolean, onClick: () -> Unit) {
    val frame = RoundedCornerShape(20.dp)
    val tile = RoundedCornerShape(16.dp)
    val shadow = colorResource(R.color.shadow)
    val text = colorResource(look.text)
    val backdrop = when {
        look.tile != null -> Brutal.Paper
        look.lightText -> Brutal.Night
        else -> Brutal.Pink
    }
    Column(
        Modifier
            .clip(frame)
            .background(if (selected) Brutal.Green else Brutal.Raised)
            .border(2.5.dp, if (selected) Brutal.Ink else Brutal.Raised, frame)
            .selectable(selected, role = Role.RadioButton, onClick = onClick)
            .padding(10.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        Box(Modifier.fillMaxWidth().height(76.dp).clip(tile).background(backdrop).padding(start = 10.dp, top = 10.dp, end = 14.dp, bottom = 14.dp)) {
            val dressed = look.tile?.let { colorResource(it) }?.let { fill ->
                Modifier
                    .drawBehind { drawRoundRect(shadow, Offset(4.dp.toPx(), 4.dp.toPx()), size, CornerRadius(14.dp.toPx())) }
                    .background(fill, RoundedCornerShape(14.dp))
                    .border(2.5.dp, Brutal.Ink, RoundedCornerShape(14.dp))
            } ?: Modifier
            Box(Modifier.fillMaxSize().then(dressed), contentAlignment = Alignment.Center) {
                BasicText("12:30", style = TextStyle(color = text, fontSize = 26.sp, fontWeight = FontWeight.Black))
            }
        }
        BasicText(stringResource(look.label), style = Brutal.caption, maxLines = 1)
    }
}
