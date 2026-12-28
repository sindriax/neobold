package dev.sindriax.neobold

import org.junit.Assert.assertTrue
import org.junit.Test
import org.w3c.dom.Element
import java.io.File
import javax.xml.parsers.DocumentBuilderFactory

/**
 * Validates the generated icon pack resources: every drawable they name must
 * exist, every icon must theme something, and no launcher component may be
 * mapped twice (launchers pick one arbitrarily, hiding the conflict).
 */
class IconPackResourcesTest {

    private val resDir: File = run {
        var dir = File(System.getProperty("user.dir")!!)
        while (!File(dir, "src/main/res").isDirectory) {
            dir = dir.parentFile ?: error("could not locate src/main/res from ${System.getProperty("user.dir")}")
        }
        File(dir, "src/main/res")
    }

    private fun items(xmlFile: String): List<Element> {
        val doc = DocumentBuilderFactory.newInstance().newDocumentBuilder()
            .parse(File(resDir, "xml/$xmlFile"))
        val nodes = doc.getElementsByTagName("item")
        return (0 until nodes.length).map { nodes.item(it) as Element }
    }

    private fun drawableExists(name: String) = File(resDir, "drawable-nodpi/$name.png").isFile

    @Test
    fun `appfilter drawables all exist`() {
        val missing = items("appfilter.xml").map { it.getAttribute("drawable") }.filterNot(::drawableExists)
        assertTrue("appfilter.xml references missing drawables: $missing", missing.isEmpty())
    }

    @Test
    fun `drawable list entries all exist`() {
        val missing = items("drawable.xml").map { it.getAttribute("drawable") }.filterNot(::drawableExists)
        assertTrue("drawable.xml references missing drawables: $missing", missing.isEmpty())
    }

    @Test
    fun `appfilter has no duplicate component mappings`() {
        val duplicates = items("appfilter.xml")
            .map { it.getAttribute("component") }
            .groupBy { it }
            .filterValues { it.size > 1 }
            .keys
        assertTrue("appfilter.xml maps components more than once: $duplicates", duplicates.isEmpty())
    }

    @Test
    fun `drawable list categories are ones the app can name`() {
        val doc = DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(File(resDir, "xml/drawable.xml"))
        val nodes = doc.getElementsByTagName("category")
        val titles = (0 until nodes.length).map { (nodes.item(it) as Element).getAttribute("title") }
        val unknown = titles - IconCategory.entries.map { it.title }.toSet()
        assertTrue("drawable.xml has categories the app doesn't know: $unknown", titles.isNotEmpty() && unknown.isEmpty())
    }

    @Test
    fun `a dated calendar icon exists for every day of the month`() {
        val doc = DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(File(resDir, "xml/appfilter.xml"))
        val nodes = doc.getElementsByTagName("calendar")
        val prefixes = (0 until nodes.length).map { (nodes.item(it) as Element).getAttribute("prefix") }.toSet()
        val missing = prefixes.flatMap { prefix -> (1..31).map { "$prefix$it" } }.filterNot(::drawableExists)
        assertTrue("calendar days without a drawable: $missing", prefixes.isNotEmpty() && missing.isEmpty())
    }

    @Test
    fun `every pack icon themes at least one app`() {
        val mapped = items("appfilter.xml").map { it.getAttribute("drawable") }.toSet()
        val unmapped = items("drawable.xml").map { it.getAttribute("drawable") }.filterNot { it in mapped }
        assertTrue("icons with no app in appfilter.xml: $unmapped", unmapped.isEmpty())
    }
}
