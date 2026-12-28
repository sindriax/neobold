package dev.sindriax.neobold

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.os.Build
import android.provider.AlarmClock
import android.view.View
import android.widget.RemoteViews
import androidx.core.content.ContextCompat
import androidx.core.content.edit
import java.text.DateFormatSymbols
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Locale

/** How a widget is dressed: a tile from the pack's palette, or nothing but the text. */
enum class WidgetLook(val label: Int, val background: Int, val tile: Int?, val text: Int, val soft: Int, val analog: Int) {
    Paper(R.string.look_paper, R.drawable.widget_paper, R.color.raised, R.color.ink, R.color.ink_soft, R.layout.widget_analog_paper),
    Lavender(R.string.look_lavender, R.drawable.widget_lavender, R.color.tile_lavender, R.color.ink, R.color.ink_soft, R.layout.widget_analog_lavender),
    Pink(R.string.look_pink, R.drawable.widget_pink, R.color.tile_pink, R.color.ink, R.color.ink_soft, R.layout.widget_analog_pink),
    Green(R.string.look_green, R.drawable.widget_green, R.color.tile_green, R.color.ink, R.color.ink_soft, R.layout.widget_analog_green),
    Yellow(R.string.look_yellow, R.drawable.widget_yellow, R.color.tile_yellow, R.color.ink, R.color.ink_soft, R.layout.widget_analog_yellow),
    Ink(R.string.look_ink, R.drawable.widget_ink, R.color.ink, R.color.raised, R.color.tile_lavender, R.layout.widget_analog_ink),
    Clear(R.string.look_clear, 0, null, R.color.raised, R.color.tile_lavender, R.layout.widget_analog_clear),
    ClearInk(R.string.look_clear_ink, 0, null, R.color.ink, R.color.ink_soft, R.layout.widget_analog_clear_ink);

    val lightText get() = text == R.color.raised
}

enum class WidgetKind(val provider: Class<out NeoWidget>, val label: Int) {
    Clock(ClockWidget::class.java, R.string.widget_clock),
    Analog(AnalogWidget::class.java, R.string.widget_analog),
    Greeting(GreetingWidget::class.java, R.string.widget_greeting),
    Calendar(CalendarWidget::class.java, R.string.widget_calendar),
    Shortcuts(ShortcutsWidget::class.java, R.string.widget_shortcuts),
}

/** Which look each placed widget wears, and which apps a shortcuts widget lists. */
object WidgetLooks {

    private fun prefs(context: Context) = context.getSharedPreferences("widgets", Context.MODE_PRIVATE)

    private fun read(context: Context, key: String) =
        prefs(context).getString(key, null)?.let { name -> WidgetLook.entries.firstOrNull { it.name == name } }

    fun of(context: Context, id: Int): WidgetLook = read(context, "look_$id") ?: WidgetLook.Paper

    fun set(context: Context, id: Int, look: WidgetLook) = prefs(context).edit { putString("look_$id", look.name) }

    fun forget(context: Context, ids: IntArray) = prefs(context).edit { ids.forEach { remove("look_$it").remove("apps_$it") } }

    /** Launcher activities as flattened component names, in the order they were picked. */
    fun apps(context: Context, id: Int): List<String> = prefs(context).getString("apps_$id", null)?.lines()?.filter { it.isNotEmpty() }.orEmpty()

    fun setApps(context: Context, id: Int, apps: List<String>) = prefs(context).edit { putString("apps_$id", apps.joinToString("\n")) }
}

abstract class NeoWidget : AppWidgetProvider() {

    protected abstract fun render(context: Context, id: Int, look: WidgetLook): RemoteViews

    /** When the content next goes stale, or null for a widget that keeps itself current. */
    protected open fun nextChange(now: Calendar): Long? = null

    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) {
        ids.forEach { id ->
            manager.updateAppWidget(id, render(context, id, WidgetLooks.of(context, id)))
        }
        nextChange(Calendar.getInstance())?.let { alarms(context).set(AlarmManager.RTC, it, tick(context)) }
    }

    override fun onReceive(context: Context, intent: Intent) {
        super.onReceive(context, intent)
        if (intent.action in STALE) refresh(context, javaClass)
        if (intent.action == ACTION_PINNED) dress(context, intent)
    }

    /** The launcher has placed a widget the app asked for: give it the look, and the apps, picked beforehand. */
    private fun dress(context: Context, intent: Intent) {
        val id = intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, AppWidgetManager.INVALID_APPWIDGET_ID)
        val look = WidgetLook.entries.firstOrNull { it.name == intent.getStringExtra(EXTRA_LOOK) }
        if (id == AppWidgetManager.INVALID_APPWIDGET_ID || look == null) return
        WidgetLooks.set(context, id, look)
        intent.getStringArrayListExtra(EXTRA_APPS)?.let { WidgetLooks.setApps(context, id, it) }
        refresh(context, javaClass, intArrayOf(id))
    }

    override fun onDeleted(context: Context, ids: IntArray) = WidgetLooks.forget(context, ids)

    override fun onDisabled(context: Context) = alarms(context).cancel(tick(context))

    private fun alarms(context: Context) = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager

    private fun tick(context: Context) = PendingIntent.getBroadcast(
        context, 0, Intent(context, javaClass).setAction(ACTION_TICK), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )

    protected fun RemoteViews.wear(context: Context, look: WidgetLook, big: Int, vararg small: Int) {
        setInt(R.id.widget_root, "setBackgroundResource", look.background)
        setTextColor(big, ContextCompat.getColor(context, look.text))
        small.forEach { setTextColor(it, ContextCompat.getColor(context, look.soft)) }
    }

    protected fun RemoteViews.opens(context: Context, intent: Intent) = setOnClickPendingIntent(
        R.id.widget_root,
        PendingIntent.getActivity(
            context, 0, intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        ),
    )

    companion object {
        private const val ACTION_TICK = "dev.sindriax.neobold.widget.TICK"
        private const val ACTION_PINNED = "dev.sindriax.neobold.widget.PINNED"
        private const val EXTRA_LOOK = "look"
        private const val EXTRA_APPS = "apps"

        /** What the launcher sends back once a requested widget is on the home screen; it adds the new widget's id. */
        fun pinned(context: Context, kind: WidgetKind, look: WidgetLook, apps: List<String>): PendingIntent {
            val intent = Intent(context, kind.provider).setAction(ACTION_PINNED)
                .putExtra(EXTRA_LOOK, look.name)
                .putStringArrayListExtra(EXTRA_APPS, ArrayList(apps))
            // The id is filled in by the launcher, so this one cannot be immutable.
            val mutable = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) PendingIntent.FLAG_MUTABLE else 0
            return PendingIntent.getBroadcast(context, kind.ordinal, intent, mutable or PendingIntent.FLAG_UPDATE_CURRENT)
        }
        private val STALE = setOf(ACTION_TICK, Intent.ACTION_TIME_CHANGED, Intent.ACTION_TIMEZONE_CHANGED, Intent.ACTION_LOCALE_CHANGED)

        val calendarApp: Intent get() = Intent.makeMainSelectorActivity(Intent.ACTION_MAIN, Intent.CATEGORY_APP_CALENDAR)

        fun refresh(context: Context, provider: Class<out NeoWidget>, ids: IntArray? = null) {
            val all = ids ?: AppWidgetManager.getInstance(context).getAppWidgetIds(ComponentName(context, provider))
            if (all.isEmpty()) return
            context.sendBroadcast(
                Intent(context, provider).setAction(AppWidgetManager.ACTION_APPWIDGET_UPDATE).putExtra(AppWidgetManager.EXTRA_APPWIDGET_IDS, all),
            )
        }

        fun locale(context: Context): Locale = context.resources.configuration.locales[0]
    }
}

/** The time and the date. Both are TextClocks, so the launcher keeps them ticking. */
class ClockWidget : NeoWidget() {
    override fun render(context: Context, id: Int, look: WidgetLook) = RemoteViews(context.packageName, R.layout.widget_clock).apply {
        wear(context, look, R.id.widget_time, R.id.widget_date)
        opens(context, Intent(AlarmClock.ACTION_SHOW_ALARMS))
    }
}

/**
 * A dial and two hands; AnalogClock turns them without any help from us.
 * It only ever shrinks its dial to fit, so the drawables are sized larger than any widget.
 */
class AnalogWidget : NeoWidget() {
    override fun render(context: Context, id: Int, look: WidgetLook) = RemoteViews(context.packageName, look.analog).apply {
        opens(context, Intent(AlarmClock.ACTION_SHOW_ALARMS))
    }
}

class GreetingWidget : NeoWidget() {

    override fun nextChange(now: Calendar) = WidgetTime.nextTurn(now)

    override fun render(context: Context, id: Int, look: WidgetLook): RemoteViews {
        val now = Calendar.getInstance()
        val hello = when (WidgetTime.dayPart(now[Calendar.HOUR_OF_DAY])) {
            DayPart.Morning -> R.string.greet_morning
            DayPart.Afternoon -> R.string.greet_afternoon
            DayPart.Evening -> R.string.greet_evening
            DayPart.Night -> R.string.greet_night
        }
        val weekday = SimpleDateFormat("EEEE", locale(context)).format(now.time)
        return RemoteViews(context.packageName, R.layout.widget_greeting).apply {
            wear(context, look, R.id.widget_hello, R.id.widget_day)
            setTextViewText(R.id.widget_hello, context.getString(hello))
            setTextViewText(R.id.widget_day, context.getString(R.string.greet_day, weekday))
            opens(context, calendarApp)
        }
    }
}

class CalendarWidget : NeoWidget() {

    override fun nextChange(now: Calendar) = WidgetTime.nextMidnight(now)

    override fun render(context: Context, id: Int, look: WidgetLook): RemoteViews {
        val locale = locale(context)
        val now = Calendar.getInstance(locale)
        val today = now[Calendar.DAY_OF_MONTH]
        val text = ContextCompat.getColor(context, look.text)
        val onToday = ContextCompat.getColor(context, if (look.lightText) R.color.ink else R.color.raised)
        val names = DateFormatSymbols(locale).shortWeekdays
        return RemoteViews(context.packageName, R.layout.widget_calendar).apply {
            wear(context, look, R.id.widget_month, *WEEKDAYS)
            val month = SimpleDateFormat("LLLL", locale).format(now.time)
            setTextViewText(R.id.widget_month, month.replaceFirstChar { it.titlecase(locale) })
            WidgetTime.weekdays(now.firstDayOfWeek).forEachIndexed { i, day ->
                setTextViewText(WEEKDAYS[i], names[day].take(1).uppercase(locale))
            }
            removeAllViews(R.id.widget_weeks)
            WidgetTime.monthGrid(now[Calendar.YEAR], now[Calendar.MONTH], now.firstDayOfWeek).forEach { week ->
                val row = RemoteViews(context.packageName, R.layout.widget_calendar_week)
                week.forEachIndexed { i, day ->
                    row.setTextViewText(DAYS[i], if (day == 0) "" else day.toString())
                    row.setTextColor(DAYS[i], if (day == today) onToday else text)
                    if (day == today) {
                        row.setInt(DAYS[i], "setBackgroundResource", if (look.lightText) R.drawable.widget_today_paper else R.drawable.widget_today_ink)
                    }
                }
                addView(R.id.widget_weeks, row)
            }
            opens(context, calendarApp)
        }
    }

    private companion object {
        val WEEKDAYS = intArrayOf(
            R.id.widget_w0, R.id.widget_w1, R.id.widget_w2, R.id.widget_w3, R.id.widget_w4, R.id.widget_w5, R.id.widget_w6,
        )
        val DAYS = intArrayOf(
            R.id.widget_d0, R.id.widget_d1, R.id.widget_d2, R.id.widget_d3, R.id.widget_d4, R.id.widget_d5, R.id.widget_d6,
        )
    }
}

/** A short list of apps, by name. Each row opens its app. */
class ShortcutsWidget : NeoWidget() {

    override fun render(context: Context, id: Int, look: WidgetLook) = RemoteViews(context.packageName, R.layout.widget_shortcuts).apply {
        setInt(R.id.widget_root, "setBackgroundResource", look.background)
        val pm = context.packageManager
        val apps = WidgetLooks.apps(context, id).mapNotNull { name ->
            val component = ComponentName.unflattenFromString(name) ?: return@mapNotNull null
            runCatching { pm.getActivityInfo(component, 0).loadLabel(pm).toString() }.getOrNull()?.let { component to it }
        }
        ROWS.forEachIndexed { i, row ->
            val app = apps.getOrNull(i)
            setViewVisibility(row, if (app == null && (i > 0 || apps.isNotEmpty())) View.GONE else View.VISIBLE)
            setTextColor(row, ContextCompat.getColor(context, look.text))
            // With nothing picked, the first row asks for it and opens the setup screen.
            setTextViewText(row, app?.second ?: context.getString(R.string.shortcuts_empty))
            val intent = app?.let { Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setComponent(it.first) }
                ?: Intent(context, WidgetSetupActivity::class.java).putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id)
            setOnClickPendingIntent(
                row,
                PendingIntent.getActivity(
                    context, id * ROWS.size + i, intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
                    PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
                ),
            )
        }
    }

    companion object {
        val ROWS = intArrayOf(R.id.widget_s0, R.id.widget_s1, R.id.widget_s2, R.id.widget_s3)
    }
}
