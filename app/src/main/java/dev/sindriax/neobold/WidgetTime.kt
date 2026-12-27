package dev.sindriax.neobold

import java.util.Calendar

enum class DayPart { Morning, Afternoon, Evening, Night }

/** The clock arithmetic behind the widgets, kept free of Android so it can be tested. */
object WidgetTime {

    // Midnight is a turn too: the greeting stays, but the day it names changes.
    private val turns = listOf(0 to DayPart.Night, 5 to DayPart.Morning, 12 to DayPart.Afternoon, 18 to DayPart.Evening, 22 to DayPart.Night)

    fun dayPart(hour: Int): DayPart = turns.last { hour >= it.first }.second

    /** When the greeting next goes stale. */
    fun nextTurn(now: Calendar): Long {
        val hour = turns.map { it.first }.firstOrNull { it > now[Calendar.HOUR_OF_DAY] }
        return startOfHour(now, hour ?: 24)
    }

    fun nextMidnight(now: Calendar): Long = startOfHour(now, 24)

    private fun startOfHour(now: Calendar, hour: Int): Long = (now.clone() as Calendar).apply {
        set(Calendar.HOUR_OF_DAY, 0)
        set(Calendar.MINUTE, 0)
        set(Calendar.SECOND, 0)
        set(Calendar.MILLISECOND, 0)
        add(Calendar.HOUR_OF_DAY, hour)
    }.timeInMillis

    /** A month as weeks of day numbers, with 0 where the cell belongs to another month. [month] is zero-based. */
    fun monthGrid(year: Int, month: Int, firstDayOfWeek: Int): List<IntArray> {
        val first = Calendar.getInstance().apply { clear(); set(year, month, 1) }
        val lead = (first[Calendar.DAY_OF_WEEK] - firstDayOfWeek + 7) % 7
        val days = first.getActualMaximum(Calendar.DAY_OF_MONTH)
        return List((lead + days + 6) / 7) { week ->
            IntArray(7) { cell -> (week * 7 + cell - lead + 1).takeIf { it in 1..days } ?: 0 }
        }
    }

    /** The seven weekdays in the order a calendar starting on [firstDayOfWeek] shows them. */
    fun weekdays(firstDayOfWeek: Int): List<Int> = List(7) { (firstDayOfWeek - 1 + it) % 7 + 1 }
}
