package dev.sindriax.neobold

import java.util.Calendar
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Test

class WidgetTimeTest {

    private fun at(hour: Int, minute: Int = 0): Calendar =
        Calendar.getInstance().apply { clear(); set(2026, Calendar.DECEMBER, 27, hour, minute) }

    private fun hourOf(millis: Long) = Calendar.getInstance().apply { timeInMillis = millis }.let { it[Calendar.DAY_OF_MONTH] to it[Calendar.HOUR_OF_DAY] }

    @Test
    fun `the day is split at five, noon, six and ten`() {
        assertEquals(DayPart.Night, WidgetTime.dayPart(4))
        assertEquals(DayPart.Morning, WidgetTime.dayPart(5))
        assertEquals(DayPart.Afternoon, WidgetTime.dayPart(12))
        assertEquals(DayPart.Evening, WidgetTime.dayPart(21))
        assertEquals(DayPart.Night, WidgetTime.dayPart(22))
    }

    @Test
    fun `the greeting is refreshed at the next turn of the day`() {
        assertEquals(27 to 18, hourOf(WidgetTime.nextTurn(at(17, 30))))
        assertEquals(27 to 5, hourOf(WidgetTime.nextTurn(at(0))))
    }

    @Test
    fun `late at night the next turn is midnight, when the weekday changes`() {
        assertEquals(28 to 0, hourOf(WidgetTime.nextTurn(at(23, 10))))
        assertEquals(28 to 0, hourOf(WidgetTime.nextMidnight(at(9))))
    }

    @Test
    fun `a month that starts midweek leaves the cells before it empty`() {
        val weeks = WidgetTime.monthGrid(2026, Calendar.DECEMBER, Calendar.MONDAY)
        assertEquals(5, weeks.size)
        assertArrayEquals(intArrayOf(0, 1, 2, 3, 4, 5, 6), weeks.first())
        assertArrayEquals(intArrayOf(28, 29, 30, 31, 0, 0, 0), weeks.last())
    }

    @Test
    fun `a four week month has no empty rows`() {
        val weeks = WidgetTime.monthGrid(2026, Calendar.FEBRUARY, Calendar.SUNDAY)
        assertEquals(4, weeks.size)
        assertArrayEquals(intArrayOf(1, 2, 3, 4, 5, 6, 7), weeks.first())
        assertArrayEquals(intArrayOf(22, 23, 24, 25, 26, 27, 28), weeks.last())
    }

    @Test
    fun `weekdays follow the locale's first day`() {
        assertEquals(listOf(2, 3, 4, 5, 6, 7, 1), WidgetTime.weekdays(Calendar.MONDAY))
        assertEquals(listOf(1, 2, 3, 4, 5, 6, 7), WidgetTime.weekdays(Calendar.SUNDAY))
    }
}
