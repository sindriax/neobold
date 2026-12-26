package dev.sindriax.neobold

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.defaultMinSize
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.listSaver
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp

private val Chosen = listSaver<Set<String>, String>({ it.toList() }, { it.toSet() })

@Composable
fun RequestScreen(catalog: Catalog?, preselect: Set<String>) {
    val context = LocalContext.current
    var chosen by rememberSaveable(preselect, stateSaver = Chosen) { mutableStateOf(preselect) }
    val apps = catalog?.unthemed.orEmpty()
    val picked = remember(apps, chosen) { apps.filter { it.component in chosen } }
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp)) {
        ScreenTitle(stringResource(R.string.request_title), stringResource(R.string.request_text))
        if (catalog == null) {
            BasicText(stringResource(R.string.loading_apps), style = Brutal.body.copy(color = Brutal.InkSoft))
            return@Column
        }
        if (apps.isEmpty()) {
            BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Green) {
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    BasicText(stringResource(R.string.request_all_themed_title), style = Brutal.heading)
                    BasicText(stringResource(R.string.request_all_themed), style = Brutal.body)
                }
            }
            return@Column
        }
        val all = picked.size == apps.size
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
            BrutalChip(stringResource(if (all) R.string.select_none else R.string.select_all), all, {
                chosen = if (all) emptySet() else apps.map { it.component }.toSet()
            })
            BasicText(stringResource(R.string.selected_count, picked.size, apps.size), style = Brutal.small)
        }
        LazyColumn(
            Modifier.weight(1f).padding(top = 6.dp),
            contentPadding = PaddingValues(top = 8.dp, bottom = 12.dp, end = 4.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            items(apps, key = { it.component }) { app ->
                val on = app.component in chosen
                val shape = RoundedCornerShape(16.dp)
                Row(
                    Modifier
                        .fillMaxWidth()
                        .hardShadow(3.dp, 16.dp)
                        .background(if (on) Brutal.Paper else Brutal.Raised, shape)
                        .border(2.5.dp, Brutal.Ink, shape)
                        .clip(shape)
                        .toggleable(
                            value = on,
                            interactionSource = remember { MutableInteractionSource() },
                            indication = null,
                            role = Role.Checkbox,
                            onValueChange = { chosen = if (it) chosen + app.component else chosen - app.component },
                        )
                        .defaultMinSize(minHeight = 60.dp)
                        .padding(horizontal = 14.dp, vertical = 10.dp),
                    verticalAlignment = Alignment.CenterVertically,
                    horizontalArrangement = Arrangement.spacedBy(14.dp),
                ) {
                    BrutalCheck(on)
                    Image(app.icon, null, Modifier.size(38.dp))
                    BasicText(app.label, style = Brutal.body, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            }
        }
        Column(Modifier.fillMaxWidth().padding(top = 4.dp, bottom = 4.dp), verticalArrangement = Arrangement.spacedBy(2.dp)) {
            val refs = picked.map { AppRef(it.label, it.component) }
            BrutalButton(
                if (refs.isEmpty()) stringResource(R.string.request_pick_first)
                else pluralStringResource(R.plurals.request_github, refs.size, refs.size),
                { Requests.openGithub(context, refs) },
                enabled = refs.isNotEmpty(),
            )
            if (refs.isNotEmpty()) {
                BasicText(
                    stringResource(R.string.request_email),
                    Modifier
                        .align(Alignment.CenterHorizontally)
                        .press(Role.Button) { Requests.sendEmail(context, refs) }
                        .padding(horizontal = 16.dp, vertical = 10.dp),
                    style = Brutal.label.copy(textDecoration = TextDecoration.Underline),
                )
            }
        }
    }
}
