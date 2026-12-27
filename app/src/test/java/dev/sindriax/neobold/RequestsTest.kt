package dev.sindriax.neobold

import org.junit.Assert.assertTrue
import org.junit.Test

class RequestsTest {

    private fun apps(n: Int) = (1..n).map {
        AppRef("Some Long App Name $it", "ComponentInfo{com.example.app$it/com.example.app$it.ui.main.MainLauncherActivity}")
    }

    @Test
    fun `body lists every app with its component`() {
        val body = Requests.body(apps(2))
        assertTrue(body.contains("- Some Long App Name 1"))
        assertTrue(body.contains("`ComponentInfo{com.example.app2/com.example.app2.ui.main.MainLauncherActivity}`"))
    }
}
