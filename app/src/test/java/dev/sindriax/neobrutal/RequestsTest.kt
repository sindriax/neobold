package dev.sindriax.neobrutal

import org.junit.Assert.assertFalse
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

    @Test
    fun `a short request goes through whole`() {
        val url = Requests.githubUrl(apps(5))
        assertTrue(url.contains("5+apps"))
        assertFalse(url.contains("more+apps"))
    }

    @Test
    fun `a long request is cut to fit an address and says so`() {
        val url = Requests.githubUrl(apps(200))
        assertTrue("url was ${url.length} long", url.length <= 7000)
        assertTrue(url.contains("more+apps"))
        assertTrue(url.contains("200+apps"))
    }

    @Test
    fun `one huge app still produces an address`() {
        val url = Requests.githubUrl(apps(1))
        assertTrue(url.startsWith("https://github.com/sindriax/neobrutal/issues/new"))
    }
}
