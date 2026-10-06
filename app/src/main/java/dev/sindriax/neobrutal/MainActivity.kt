package dev.sindriax.neobrutal

import android.content.Context
import android.os.Bundle
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.items
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import org.xmlpull.v1.XmlPullParser

class MainActivity : ComponentActivity() {

    private val launcherState = mutableStateOf<LauncherState?>(null)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val icons = packIcons(this)
        setContent {
            Home(icons, launcherState.value)
        }
    }

    // The home app can change while we are in the background.
    override fun onResume() {
        super.onResume()
        launcherState.value = Launchers.state(this)
    }
}

class PackIcon(val label: String, val drawable: Int)

/** Every icon listed in drawable.xml, in catalogue order. */
fun packIcons(context: Context): List<PackIcon> {
    val icons = mutableListOf<PackIcon>()
    val parser = context.resources.getXml(R.xml.drawable)
    while (parser.next() != XmlPullParser.END_DOCUMENT) {
        if (parser.eventType != XmlPullParser.START_TAG || parser.name != "item") continue
        val name = parser.getAttributeValue(null, "drawable") ?: continue
        val id = context.resources.getIdentifier(name, "drawable", context.packageName)
        if (id != 0) icons += PackIcon(parser.getAttributeValue(null, "name") ?: name, id)
    }
    return icons
}

@Composable
private fun Home(icons: List<PackIcon>, state: LauncherState?) {
    LazyVerticalGrid(
        columns = GridCells.Adaptive(minSize = 76.dp),
        modifier = Modifier.fillMaxSize().background(Brutal.Ground).safeDrawingPadding(),
        contentPadding = PaddingValues(20.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        item(span = { GridItemSpan(maxLineSpan) }) {
            Column(Modifier.padding(top = 8.dp, bottom = 6.dp)) {
                BasicText(stringResource(R.string.app_name), style = Brutal.title)
                BasicText(stringResource(R.string.tagline), style = Brutal.body.copy(color = Brutal.InkSoft))
            }
        }
        item(span = { GridItemSpan(maxLineSpan) }) {
            state?.let { StatusCard(it) }
        }
        item(span = { GridItemSpan(maxLineSpan) }) {
            BasicText(
                stringResource(R.string.icon_count, icons.size),
                style = Brutal.heading,
                modifier = Modifier.padding(top = 12.dp),
            )
        }
        items(icons, key = { it.drawable }) { icon ->
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Image(
                    painterResource(icon.drawable),
                    contentDescription = icon.label,
                    modifier = Modifier.fillMaxWidth().aspectRatio(1f),
                )
                BasicText(
                    icon.label,
                    style = Brutal.body.copy(fontSize = Brutal.body.fontSize * 0.8f),
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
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
