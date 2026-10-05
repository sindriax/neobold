package dev.sindriax.neobrutal

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** The slog and Atomica palette, so the three apps read as siblings. */
object Brutal {
    val Ground = Color(0xFFB7A6EF)
    val Paper = Color(0xFFFBF4E2)
    val Raised = Color(0xFFFFFDF6)
    val Ink = Color(0xFF241C31)
    val InkSoft = Color(0x99241C31)
    val Green = Color(0xFFB8DD6A)
    val Pink = Color(0xFFF6AED3)
    val Orange = Color(0xFFF09A5E)

    val Baloo = FontFamily(Font(R.font.baloo2_extrabold, FontWeight.ExtraBold))
    val Karla = FontFamily(
        Font(R.font.karla_regular, FontWeight.Normal),
        Font(R.font.karla_bold, FontWeight.Bold),
    )

    val title = TextStyle(fontFamily = Baloo, fontWeight = FontWeight.ExtraBold, fontSize = 40.sp, lineHeight = 42.sp, color = Ink)
    val heading = TextStyle(fontFamily = Baloo, fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, lineHeight = 26.sp, color = Ink)
    val body = TextStyle(fontFamily = Karla, fontSize = 16.sp, lineHeight = 23.sp, color = Ink)
    val label = TextStyle(fontFamily = Karla, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = Ink)
}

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

@Composable
fun BrutalCard(
    modifier: Modifier = Modifier,
    color: Color = Brutal.Paper,
    content: @Composable BoxScope.() -> Unit,
) {
    val shape = RoundedCornerShape(20.dp)
    Box(
        modifier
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
) {
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val shadow = 4.dp
    val shape: Shape = RoundedCornerShape(percent = 50)
    Box(modifier.fillMaxWidth().padding(end = shadow, bottom = shadow)) {
        Box(
            Modifier
                .fillMaxWidth()
                .offset(x = if (pressed) shadow else 0.dp, y = if (pressed) shadow else 0.dp)
                .then(if (pressed) Modifier else Modifier.hardShadow(shadow, 999.dp))
                .background(color, shape)
                .border(2.5.dp, Brutal.Ink, shape)
                .clickable(interactionSource = interaction, indication = null, onClick = onClick)
                .padding(vertical = 14.dp),
            contentAlignment = Alignment.Center,
        ) {
            BasicText(text, style = Brutal.label)
        }
    }
}
