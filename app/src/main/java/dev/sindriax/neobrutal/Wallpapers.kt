package dev.sindriax.neobrutal

import android.app.WallpaperManager
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.os.Handler
import android.os.Looper
import kotlin.math.roundToInt

class Wallpaper(val key: String, val label: Int, val resId: Int)

object Wallpapers {

    val all = listOf(
        Wallpaper("dots", R.string.wall_dots, R.drawable.wall_dots),
        Wallpaper("paper", R.string.wall_paper, R.drawable.wall_paper),
        Wallpaper("candy", R.string.wall_candy, R.drawable.wall_candy),
        Wallpaper("graph", R.string.wall_graph, R.drawable.wall_graph),
        Wallpaper("stickers", R.string.wall_stickers, R.drawable.wall_stickers),
        Wallpaper("sunrise", R.string.wall_sunrise, R.drawable.wall_sunrise),
    )

    /** Decodes a wallpaper at roughly [widthPx] wide; the full images are 1440px. */
    fun thumbnail(context: Context, resId: Int, widthPx: Int): Bitmap {
        val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
        BitmapFactory.decodeResource(context.resources, resId, bounds)
        var sample = 1
        while (bounds.outWidth / (sample * 2) >= widthPx) sample *= 2
        return BitmapFactory.decodeResource(context.resources, resId, BitmapFactory.Options().apply { inSampleSize = sample })
    }

    /** Sets the wallpaper off the main thread; [done] runs on the main thread. [flags] picks home, lock or both. */
    fun apply(context: Context, wallpaper: Wallpaper, flags: Int, done: (Boolean) -> Unit) {
        Thread {
            val ok = try {
                val manager = WallpaperManager.getInstance(context)
                val metrics = context.resources.displayMetrics
                // Fit the screen, not the launcher's desired width: some phones ask for a
                // wallpaper several screens wide, and filling that zooms the pattern in.
                val source = BitmapFactory.decodeResource(context.resources, wallpaper.resId)
                val fitted = scaleAndCrop(source, metrics.widthPixels, metrics.heightPixels)
                manager.setBitmap(fitted, null, true, flags)
                true
            } catch (_: Exception) {
                false
            }
            Handler(Looper.getMainLooper()).post { done(ok) }
        }.start()
    }

    private fun scaleAndCrop(source: Bitmap, targetWidth: Int, targetHeight: Int): Bitmap {
        val scale = maxOf(targetWidth.toFloat() / source.width, targetHeight.toFloat() / source.height)
        val scaled = Bitmap.createScaledBitmap(
            source,
            (source.width * scale).roundToInt().coerceAtLeast(targetWidth),
            (source.height * scale).roundToInt().coerceAtLeast(targetHeight),
            true,
        )
        return Bitmap.createBitmap(
            scaled, (scaled.width - targetWidth) / 2, (scaled.height - targetHeight) / 2, targetWidth, targetHeight,
        )
    }
}
