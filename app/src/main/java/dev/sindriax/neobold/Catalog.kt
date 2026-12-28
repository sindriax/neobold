package dev.sindriax.neobold

import android.annotation.SuppressLint
import android.content.Context
import android.content.Intent
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.core.graphics.drawable.toBitmap
import org.xmlpull.v1.XmlPullParser

class PackIcon(val drawable: String, val label: String, val resId: Int, val category: IconCategory?)

/** The groups drawable.xml sorts the icons into. Launchers show [title] in their pickers; the app shows [label]. */
enum class IconCategory(val title: String, val label: Int) {
    System("System", R.string.cat_system),
    Google("Google", R.string.cat_google),
    Social("Social", R.string.cat_social),
    Media("Film & music", R.string.cat_media),
    Creative("Photo & creative", R.string.cat_creative),
    Games("Games", R.string.cat_games),
    Shopping("Shopping", R.string.cat_shopping),
    Food("Food", R.string.cat_food),
    Travel("Travel", R.string.cat_travel),
    Money("Money", R.string.cat_money),
    Work("Work & tools", R.string.cat_work),
    Ai("AI", R.string.cat_ai),
    Learning("Learning", R.string.cat_learning),
    Health("Health", R.string.cat_health),
    News("News & sport", R.string.cat_news),
}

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
            forEachTag(res.getXml(R.xml.appfilter)) { p ->
                val component = p.getAttributeValue(null, "component")
                val drawable = p.getAttributeValue(null, "drawable")
                if (p.name == "item" && component != null && drawable != null) mappings[component] = drawable
            }
            val pack = IconPack(mappings)

            val icons = mutableListOf<PackIcon>()
            var category: IconCategory? = null
            forEachTag(res.getXml(R.xml.drawable)) { p ->
                if (p.name == "category") {
                    val title = p.getAttributeValue(null, "title")
                    category = IconCategory.entries.firstOrNull { it.title == title }
                }
                val name = p.getAttributeValue(null, "drawable")?.takeIf { p.name == "item" } ?: return@forEachTag
                val id = res.getIdentifier(name, "drawable", context.packageName)
                if (id != 0) icons += PackIcon(name, p.getAttributeValue(null, "name") ?: name, id, category)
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

        private fun forEachTag(parser: XmlPullParser, block: (XmlPullParser) -> Unit) {
            while (parser.next() != XmlPullParser.END_DOCUMENT) {
                if (parser.eventType == XmlPullParser.START_TAG) block(parser)
            }
        }
    }
}
