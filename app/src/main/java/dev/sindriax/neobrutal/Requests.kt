package dev.sindriax.neobrutal

import android.content.Context
import android.content.Intent
import android.net.Uri
import java.net.URLEncoder

class AppRef(val label: String, val component: String)

/** Asking for icons: a prefilled GitHub issue, or an email for people without an account. */
object Requests {
    private const val ISSUES = "https://github.com/sindriax/neobrutal/issues/new"
    private const val EMAIL = "hello@sindriax.dev"

    // GitHub refuses addresses much past 8 KB; stay well under.
    private const val MAX_URL = 7000

    fun body(apps: List<AppRef>) = buildString {
        appendLine("Icon request sent from the app:")
        appendLine()
        apps.forEach {
            appendLine("- ${it.label}")
            appendLine("  `${it.component}`")
        }
    }

    /** Longest prefix of [apps] that fits in an address; the rest is pointed at the email option. */
    fun githubUrl(apps: List<AppRef>): String {
        var shown = apps
        while (true) {
            val omitted = apps.size - shown.size
            val note = if (omitted > 0) "\n...and $omitted more apps. Send by email to include them all." else ""
            val url = ISSUES +
                "?title=" + enc("[icon] in-app request (${apps.size} apps)") +
                "&labels=icon-request&body=" + enc(body(shown) + note)
            if (url.length <= MAX_URL || shown.size <= 1) return url
            shown = shown.take(shown.size - 1 - shown.size / 10)
        }
    }

    fun openGithub(context: Context, apps: List<AppRef>) {
        context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(githubUrl(apps))))
    }

    fun sendEmail(context: Context, apps: List<AppRef>) {
        val send = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_EMAIL, arrayOf(EMAIL))
            putExtra(Intent.EXTRA_SUBJECT, "neobrutal icon request")
            putExtra(Intent.EXTRA_TEXT, body(apps))
        }
        context.startActivity(Intent.createChooser(send, null))
    }

    private fun enc(s: String) = URLEncoder.encode(s, "UTF-8")
}
