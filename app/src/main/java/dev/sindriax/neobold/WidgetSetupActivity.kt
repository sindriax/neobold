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
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.layout.windowInsetsPadding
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
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.colorResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/**
 * Picks the look of a widget. The launcher opens it when a widget is placed or edited;
 * the app opens it with [EXTRA_KIND] to choose a look first and then ask for the widget to be pinned.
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
        setContent {
            Setup(
                start = if (placed) WidgetLooks.of(this, id) else WidgetLook.Paper,
                confirm = stringResource(if (placed) R.string.setup_save else R.string.setup_add),
            ) { look -> if (placed) save(id, look) else pin(kind!!, look) }
        }
    }

    private fun save(id: Int, look: WidgetLook) {
        WidgetLooks.set(this, id, look)
        val manager = AppWidgetManager.getInstance(this)
        WidgetKind.entries.firstOrNull { it.provider.name == manager.getAppWidgetInfo(id)?.provider?.className }
            ?.let { NeoWidget.refresh(this, it.provider, intArrayOf(id)) }
        setResult(Activity.RESULT_OK, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id))
        finish()
    }

    private fun pin(kind: WidgetKind, look: WidgetLook) {
        WidgetLooks.setPending(this, kind, look)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            AppWidgetManager.getInstance(this).requestPinAppWidget(ComponentName(this, kind.provider), null, null)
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

@Composable
private fun Setup(start: WidgetLook, confirm: String, onConfirm: (WidgetLook) -> Unit) {
    var look by rememberSaveable { mutableStateOf(start) }
    Column(
        Modifier
            .fillMaxSize()
            .background(Brutal.Ground)
            .windowInsetsPadding(WindowInsets.safeDrawing)
            .padding(horizontal = 20.dp),
    ) {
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
