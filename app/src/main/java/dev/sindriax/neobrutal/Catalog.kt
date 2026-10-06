package dev.sindriax.neobrutal

import android.annotation.SuppressLint
import android.content.Context
import android.content.Intent
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.core.graphics.drawable.toBitmap
import org.xmlpull.v1.XmlPullParser

class PackIcon(val drawable: String, val label: String, val resId: Int)

class InstalledApp(
    val label: String,
    val packageName: String,
    val activityName: String,
    val icon: ImageBitmap,
) {
    val component get() = "ComponentInfo{$packageName/$activityName}"
}

/** The pack, and which of this phone's apps it does and doesn't theme. */
class Catalog private constructor(
    val pack: IconPack,
    val icons: List<PackIcon>,
    val themed: List<Pair<PackIcon, InstalledApp>>,
    val unthemed: List<InstalledApp>,
) {
    val installedCount get() = themed.size + unthemed.size

    /** Pack icons for apps installed here, one each, in catalogue order. */
    val onThisPhone: List<PackIcon> by lazy {
        val mine = themed.map { it.first.drawable }.toSet()
        icons.filter { it.drawable in mine }
    }

    companion object {
        @SuppressLint("DiscouragedApi")
        fun load(context: Context): Catalog {
            val res = context.resources
            val mappings = mutableMapOf<String, String>()
            forEachItem(res.getXml(R.xml.appfilter)) { p ->
                val component = p.getAttributeValue(null, "component")
                val drawable = p.getAttributeValue(null, "drawable")
                if (component != null && drawable != null) mappings[component] = drawable
            }
            val pack = IconPack(mappings)

            val icons = mutableListOf<PackIcon>()
            forEachItem(res.getXml(R.xml.drawable)) { p ->
                val name = p.getAttributeValue(null, "drawable") ?: return@forEachItem
                val id = res.getIdentifier(name, "drawable", context.packageName)
                if (id != 0) icons += PackIcon(name, p.getAttributeValue(null, "name") ?: name, id)
            }
            val byName = icons.associateBy { it.drawable }

            val pm = context.packageManager
            val apps = pm.queryIntentActivities(Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0)
                .mapNotNull { info ->
                    val a = info.activityInfo ?: return@mapNotNull null
                    if (a.packageName == context.packageName) null
                    else InstalledApp(
                        info.loadLabel(pm).toString(),
                        a.packageName,
                        a.name,
                        info.loadIcon(pm).toBitmap(96, 96).asImageBitmap(),
                    )
                }
                .distinctBy { it.component }
                .sortedBy { it.label.lowercase() }

            val themed = mutableListOf<Pair<PackIcon, InstalledApp>>()
            val unthemed = mutableListOf<InstalledApp>()
            for (app in apps) {
                val icon = pack.drawableFor(app.packageName, app.activityName)?.let { byName[it] }
                if (icon != null) themed += icon to app else unthemed += app
            }
            return Catalog(pack, icons, themed, unthemed)
        }

        private fun forEachItem(parser: XmlPullParser, block: (XmlPullParser) -> Unit) {
            while (parser.next() != XmlPullParser.END_DOCUMENT) {
                if (parser.eventType == XmlPullParser.START_TAG && parser.name == "item") block(parser)
            }
        }
    }
}
