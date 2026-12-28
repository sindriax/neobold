package dev.sindriax.neobold

import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.defaultMinSize
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** The slog and Atomica palette, so the three apps read as siblings. */
object Brutal {
    val Ground = Color(0xFFB7A6EF)
    val Paper = Color(0xFFFBF4E2)
    val Raised = Color(0xFFFFFDF6)
    val Ink = Color(0xFF241C31)
    // Opaque, and dark enough for small text on Ground (4.8:1).
    val InkSoft = Color(0xFF453A5E)
    val Night = Color(0xFF15121C)
    val Green = Color(0xFFB8DD6A)
    val Pink = Color(0xFFF6AED3)
    val Orange = Color(0xFFF09A5E)

    val Baloo = FontFamily(Font(R.font.baloo2_extrabold, FontWeight.ExtraBold))
    val Karla = FontFamily(
        Font(R.font.karla_regular, FontWeight.Normal),
        Font(R.font.karla_bold, FontWeight.Bold),
    )

    val title = TextStyle(fontFamily = Baloo, fontWeight = FontWeight.ExtraBold, fontSize = 40.sp, lineHeight = 42.sp, color = Ink)
    val display = TextStyle(fontFamily = Baloo, fontWeight = FontWeight.ExtraBold, fontSize = 32.sp, lineHeight = 36.sp, color = Ink)
    val heading = TextStyle(fontFamily = Baloo, fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, lineHeight = 26.sp, color = Ink)
    val body = TextStyle(fontFamily = Karla, fontSize = 16.sp, lineHeight = 23.sp, color = Ink)
    val label = TextStyle(fontFamily = Karla, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = Ink)
    val small = TextStyle(fontFamily = Karla, fontSize = 14.sp, lineHeight = 19.sp, color = InkSoft)
    val caption = TextStyle(fontFamily = Karla, fontWeight = FontWeight.Bold, fontSize = 12.sp, lineHeight = 15.sp, color = Ink)
}

/** Short confirmations shown just above the tabs; hints that must outlive the app stay toasts. */
val LocalBanner = staticCompositionLocalOf<(String) -> Unit> { {} }

/** A hard offset shadow, no blur, drawn behind whatever wears it. */
fun Modifier.hardShadow(offset: Dp, radius: Dp) = drawBehind {
    val o = offset.toPx()
    drawRoundRect(
        color = Brutal.Ink,
        topLeft = Offset(o, o),
        size = size,
        cornerRadius = CornerRadius(radius.toPx()),
    )
}

/** Clickable without a ripple: the content shrinks a little under the finger. */
@Composable
fun Modifier.press(role: Role? = null, enabled: Boolean = true, onClick: () -> Unit): Modifier {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(if (pressed) 0.95f else 1f, tween(90), label = "press")
    return graphicsLayer { scaleX = scale; scaleY = scale }
        .clickable(interaction, indication = null, enabled = enabled, role = role, onClick = onClick)
}

@Composable
fun ScreenTitle(title: String, subtitle: String? = null) {
    Column(Modifier.fillMaxWidth().padding(top = 12.dp, bottom = 14.dp)) {
        BasicText(title, Modifier.semantics { heading() }, style = Brutal.display)
        subtitle?.let { BasicText(it, style = Brutal.body.copy(color = Brutal.InkSoft)) }
    }
}

@Composable
fun BrutalCard(
    modifier: Modifier = Modifier,
    color: Color = Brutal.Paper,
    content: @Composable BoxScope.() -> Unit,
) {
    val shape = RoundedCornerShape(20.dp)
    Box(
        modifier
            .padding(end = 5.dp, bottom = 5.dp)
            .hardShadow(5.dp, 20.dp)
            .background(color, shape)
            .border(2.5.dp, Brutal.Ink, shape)
            .padding(20.dp),
        content = content,
    )
}

/** Pressing sinks the button into its own shadow. */
@Composable
fun BrutalButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    color: Color = Brutal.Orange,
    enabled: Boolean = true,
) {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val shadow = 4.dp
    val sunk = pressed || !enabled
    val shape: Shape = RoundedCornerShape(percent = 50)
    Box(modifier.fillMaxWidth().padding(end = shadow, bottom = shadow)) {
        Box(
            Modifier
                .fillMaxWidth()
                .offset(x = if (pressed) shadow else 0.dp, y = if (pressed) shadow else 0.dp)
                .then(if (sunk) Modifier else Modifier.hardShadow(shadow, 999.dp))
                .background(if (enabled) color else Brutal.Paper, shape)
                .border(2.5.dp, if (enabled) Brutal.Ink else Brutal.InkSoft, shape)
                .clip(shape)
                .clickable(interaction, indication = null, enabled = enabled, role = Role.Button, onClick = onClick)
                .defaultMinSize(minHeight = 52.dp)
                .padding(horizontal = 18.dp, vertical = 12.dp),
            contentAlignment = Alignment.Center,
        ) {
            BasicText(
                text,
                style = Brutal.label.copy(color = if (enabled) Brutal.Ink else Brutal.InkSoft, textAlign = TextAlign.Center),
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
            )
        }
    }
}

@Composable
fun BrutalChip(text: String, selected: Boolean, onClick: () -> Unit, modifier: Modifier = Modifier) {
    val shape = RoundedCornerShape(percent = 50)
    Box(
        modifier
            .hardShadow(3.dp, 999.dp)
            .background(if (selected) Brutal.Green else Brutal.Raised, shape)
            .border(2.5.dp, Brutal.Ink, shape)
            .clip(shape)
            .press(Role.Button, onClick = onClick)
            .defaultMinSize(minHeight = 44.dp)
            .padding(horizontal = 18.dp, vertical = 10.dp),
        contentAlignment = Alignment.Center,
    ) { BasicText(text, style = Brutal.label) }
}

@Composable
fun BrutalField(value: String, onChange: (String) -> Unit, hint: String, modifier: Modifier = Modifier) {
    val shape: Shape = RoundedCornerShape(percent = 50)
    Box(modifier.fillMaxWidth().padding(end = 4.dp, bottom = 4.dp)) {
        Row(
            Modifier
                .fillMaxWidth()
                .hardShadow(4.dp, 999.dp)
                .background(Brutal.Raised, shape)
                .border(2.5.dp, Brutal.Ink, shape)
                .defaultMinSize(minHeight = 52.dp)
                .padding(start = 20.dp, end = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(Modifier.weight(1f)) {
                if (value.isEmpty()) BasicText(hint, style = Brutal.body.copy(color = Brutal.InkSoft))
                BasicTextField(
                    value = value,
                    onValueChange = onChange,
                    singleLine = true,
                    textStyle = Brutal.body,
                    cursorBrush = SolidColor(Brutal.Ink),
                    keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            if (value.isNotEmpty()) {
                val clear = stringResource(R.string.clear_search)
                Box(
                    Modifier.size(40.dp).clip(RoundedCornerShape(percent = 50)).clickable(onClickLabel = clear, role = Role.Button) { onChange("") },
                    contentAlignment = Alignment.Center,
                ) {
                    Canvas(Modifier.size(14.dp)) {
                        val w = 2.5.dp.toPx()
                        drawLine(Brutal.Ink, Offset.Zero, Offset(size.width, size.height), w, StrokeCap.Round)
                        drawLine(Brutal.Ink, Offset(size.width, 0f), Offset(0f, size.height), w, StrokeCap.Round)
                    }
                }
            }
        }
    }
}

@Composable
fun BrutalCheck(checked: Boolean, modifier: Modifier = Modifier) {
    val shape = RoundedCornerShape(8.dp)
    Box(
        modifier
            .size(28.dp)
            .background(if (checked) Brutal.Orange else Brutal.Raised, shape)
            .border(2.5.dp, Brutal.Ink, shape),
        contentAlignment = Alignment.Center,
    ) {
        if (checked) {
            Canvas(Modifier.size(16.dp)) {
                val path = Path().apply {
                    moveTo(size.width * 0.08f, size.height * 0.55f)
                    lineTo(size.width * 0.4f, size.height * 0.88f)
                    lineTo(size.width * 0.95f, size.height * 0.12f)
                }
                drawPath(path, Brutal.Ink, style = Stroke(3.dp.toPx(), cap = StrokeCap.Round, join = StrokeJoin.Round))
            }
        }
    }
}

/** A full-width row that is on or off: a check box, then whatever it stands for. */
@Composable
fun BrutalToggleRow(
    on: Boolean,
    onChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    content: @Composable RowScope.() -> Unit,
) {
    val shape = RoundedCornerShape(16.dp)
    Row(
        modifier
            .fillMaxWidth()
            .hardShadow(3.dp, 16.dp)
            .background(if (on) Brutal.Paper else Brutal.Raised, shape)
            .border(2.5.dp, Brutal.Ink, shape)
            .clip(shape)
            .toggleable(
                value = on,
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                enabled = enabled,
                role = Role.Checkbox,
                onValueChange = onChange,
            )
            .defaultMinSize(minHeight = 60.dp)
            .padding(horizontal = 14.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        BrutalCheck(on)
        content()
    }
}

/** How much of something is done, as a filled bar. */
@Composable
fun BrutalMeter(fraction: Float, modifier: Modifier = Modifier, color: Color = Brutal.Green) {
    val shape = RoundedCornerShape(percent = 50)
    val shown by animateFloatAsState(fraction.coerceIn(0f, 1f), tween(500), label = "meter")
    Box(modifier.fillMaxWidth().height(18.dp).background(Brutal.Paper, shape).border(2.5.dp, Brutal.Ink, shape).clip(shape)) {
        Box(Modifier.fillMaxWidth(shown).height(18.dp).background(color).border(2.5.dp, Brutal.Ink, shape))
    }
}

class Sheet(val onDismiss: () -> Unit, val content: @Composable ColumnScope.() -> Unit)

/** Where the open sheet lives, so it can be drawn over the whole app, bottom bar included. */
class SheetHost {
    var sheet by mutableStateOf<Sheet?>(null)
}

val LocalSheetHost = staticCompositionLocalOf { SheetHost() }

/** A card that rises from the bottom over a dimmed screen; back or a tap outside closes it. */
@Composable
fun BrutalSheet(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val host = LocalSheetHost.current
    val sheet = Sheet(onDismiss, content)
    SideEffect { host.sheet = sheet }
    DisposableEffect(host) { onDispose { host.sheet = null } }
}

@Composable
fun BoxScope.SheetLayer(host: SheetHost) {
    val sheet = host.sheet
    // Keeps the last sheet's content on screen while it slides away.
    val last = remember { arrayOfNulls<Sheet>(1) }
    if (sheet != null) last[0] = sheet
    BackHandler(enabled = sheet != null) { host.sheet?.onDismiss?.invoke() }
    AnimatedVisibility(sheet != null, enter = fadeIn(tween(160)), exit = fadeOut(tween(160))) {
        Box(
            Modifier
                .fillMaxSize()
                .background(Brutal.Night.copy(alpha = 0.55f))
                .pointerInput(Unit) { detectTapGestures { host.sheet?.onDismiss?.invoke() } },
        )
    }
    AnimatedVisibility(
        sheet != null,
        Modifier.align(Alignment.BottomCenter),
        enter = slideInVertically(tween(220)) { it } + fadeIn(tween(140)),
        exit = slideOutVertically(tween(180)) { it } + fadeOut(tween(140)),
    ) {
        val shape = RoundedCornerShape(28.dp)
        Column(
            Modifier
                .navigationBarsPadding()
                .padding(start = 14.dp, end = 19.dp, bottom = 19.dp)
                .fillMaxWidth()
                .hardShadow(5.dp, 28.dp)
                .background(Brutal.Raised, shape)
                .border(2.5.dp, Brutal.Ink, shape)
                .pointerInput(Unit) { detectTapGestures { } }
                .padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) { last[0]?.content?.invoke(this) }
    }
}

class BannerMessage(val text: String)

@Composable
fun Banner(message: BannerMessage?, modifier: Modifier = Modifier) {
    val last = remember { arrayOf("") }
    if (message != null) last[0] = message.text
    AnimatedVisibility(
        message != null,
        modifier,
        enter = slideInVertically(tween(200)) { it } + fadeIn(tween(120)),
        exit = slideOutVertically(tween(160)) { it } + fadeOut(tween(120)),
    ) {
        val shape = RoundedCornerShape(percent = 50)
        Box(
            Modifier
                .padding(horizontal = 20.dp, vertical = 10.dp)
                .background(Brutal.Ink, shape)
                .padding(horizontal = 22.dp, vertical = 12.dp)
                .semantics { liveRegion = LiveRegionMode.Polite },
        ) { BasicText(last[0], style = Brutal.label.copy(color = Brutal.Raised)) }
    }
}
