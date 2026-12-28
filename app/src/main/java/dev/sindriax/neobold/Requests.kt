package dev.sindriax.neobold

import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import androidx.core.net.toUri

class AppRef(val label: String, val component: String)

/** Writing to the maker: icon requests arrive already filled in with the apps. */
object Requests {
    private const val EMAIL = "hello@sindriax.dev"
    private const val SUBJECT = "Neo Bold icon request"

    fun body(apps: List<AppRef>) = buildString {
        appendLine("Icon request sent from the app:")
        appendLine()
        apps.forEach {
            appendLine("- ${it.label}")
            appendLine("  `${it.component}`")
        }
    }

    fun sendEmail(context: Context, apps: List<AppRef>) = email(context, SUBJECT, body(apps))

    /** A blank message to the maker, for anything that isn't an icon request. */
    fun write(context: Context) = email(context, "Neo Bold", "")

    private fun email(context: Context, subject: String, text: String) {
        fun Intent.filled() = putExtra(Intent.EXTRA_EMAIL, arrayOf(EMAIL))
            .putExtra(Intent.EXTRA_SUBJECT, subject)
            .putExtra(Intent.EXTRA_TEXT, text)
        try {
            // Only mail apps answer a mailto, so there is no chooser full of unrelated share targets.
            context.startActivity(Intent(Intent.ACTION_SENDTO, "mailto:".toUri()).filled())
        } catch (_: ActivityNotFoundException) {
            context.startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("text/plain").filled(), null))
        }
    }
}
