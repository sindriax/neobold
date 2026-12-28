package dev.sindriax.neobold

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp

/** The questions people ask about any icon pack, answered for this one. */
private val topics = listOf(
    R.string.help_apply_q to R.string.help_apply_a,
    R.string.help_missing_q to R.string.help_missing_a,
    R.string.help_stale_q to R.string.help_stale_a,
    R.string.help_single_q to R.string.help_single_a,
    R.string.help_widgets_q to R.string.help_widgets_a,
    R.string.help_calendar_q to R.string.help_calendar_a,
    R.string.help_launchers_q to R.string.help_launchers_a,
)

@Composable
fun HelpScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    Column(Modifier.fillMaxSize().padding(horizontal = 20.dp)) {
        ScreenTitle(stringResource(R.string.help_title), stringResource(R.string.help_subtitle))
        LazyColumn(
            contentPadding = PaddingValues(top = 2.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            items(topics, key = { it.first }) { (question, answer) ->
                BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Raised) {
                    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        BasicText(stringResource(question), Modifier.semantics { heading() }, style = Brutal.heading)
                        BasicText(stringResource(answer), style = Brutal.body)
                    }
                }
            }
            item {
                BrutalCard(Modifier.fillMaxWidth(), color = Brutal.Pink) {
                    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                        BasicText(stringResource(R.string.help_contact_q), Modifier.semantics { heading() }, style = Brutal.heading)
                        BrutalButton(stringResource(R.string.help_contact), { Requests.write(context) }, color = Brutal.Raised)
                    }
                }
            }
            item { BrutalButton(stringResource(R.string.help_back), onBack, color = Brutal.Paper) }
        }
    }
}
