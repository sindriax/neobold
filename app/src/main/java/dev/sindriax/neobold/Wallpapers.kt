package dev.sindriax.neobold

import android.app.WallpaperManager
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.os.Handler
import android.os.Looper
import kotlin.math.ceil
import kotlin.math.roundToInt

/** [pixel] wallpapers are pixel art stored at the size they were drawn, 240 pixels wide. */
class Wallpaper(val key: String, val label: Int, val resId: Int, val pixel: Boolean = false)

class WallpaperSet(val title: Int, val walls: List<Wallpaper>)

object Wallpapers {

    val sets = listOf(
        WallpaperSet(
            R.string.walls_scenes,
            listOf(
                Wallpaper("crossing", R.string.wall_crossing, R.drawable.wall_crossing, pixel = true),
                Wallpaper("night_shop", R.string.wall_night_shop, R.drawable.wall_night_shop, pixel = true),
                Wallpaper("rooftops", R.string.wall_rooftops, R.drawable.wall_rooftops, pixel = true),
                Wallpaper("mountain", R.string.wall_mountain, R.drawable.wall_mountain, pixel = true),
                Wallpaper("poolside", R.string.wall_poolside, R.drawable.wall_poolside, pixel = true),
                Wallpaper("coast_road", R.string.wall_coast_road, R.drawable.wall_coast_road, pixel = true),
                Wallpaper("gate", R.string.wall_gate, R.drawable.wall_gate, pixel = true),
                Wallpaper("saigon_day", R.string.wall_saigon_day, R.drawable.wall_saigon_day, pixel = true),
                Wallpaper("saigon_night", R.string.wall_saigon_night, R.drawable.wall_saigon_night, pixel = true),
            ),
        ),
        WallpaperSet(
            R.string.walls_noir,
            listOf(
                Wallpaper("noir_vending", R.string.wall_noir_vending, R.drawable.wall_noir_vending, pixel = true),
                Wallpaper("noir_ramen", R.string.wall_noir_ramen, R.drawable.wall_noir_ramen, pixel = true),
                Wallpaper("noir_last_bus", R.string.wall_noir_last_bus, R.drawable.wall_noir_last_bus, pixel = true),
                Wallpaper("noir_lighthouse", R.string.wall_noir_lighthouse, R.drawable.wall_noir_lighthouse, pixel = true),
                Wallpaper("noir_overlook", R.string.wall_noir_overlook, R.drawable.wall_noir_overlook, pixel = true),
                Wallpaper("noir_big_wheel", R.string.wall_noir_big_wheel, R.drawable.wall_noir_big_wheel, pixel = true),
                Wallpaper("noir_last_train", R.string.wall_noir_last_train, R.drawable.wall_noir_last_train, pixel = true),
                Wallpaper("noir_green_light", R.string.wall_noir_green_light, R.drawable.wall_noir_green_light, pixel = true),
                Wallpaper("noir_phone_booth", R.string.wall_noir_phone_booth, R.drawable.wall_noir_phone_booth, pixel = true),
                Wallpaper("noir_cable_car", R.string.wall_noir_cable_car, R.drawable.wall_noir_cable_car, pixel = true),
                Wallpaper("noir_still_awake", R.string.wall_noir_still_awake, R.drawable.wall_noir_still_awake, pixel = true),
            ),
        ),
        WallpaperSet(
            R.string.walls_shapes,
            listOf(
                Wallpaper("warp", R.string.wall_warp, R.drawable.wall_warp, pixel = true),
                Wallpaper("warp_dark", R.string.wall_warp_dark, R.drawable.wall_warp_dark, pixel = true),
                Wallpaper("warp_neon", R.string.wall_warp_neon, R.drawable.wall_warp_neon, pixel = true),
                Wallpaper("warp_dusk", R.string.wall_warp_dusk, R.drawable.wall_warp_dusk, pixel = true),
                Wallpaper("warp_deep", R.string.wall_warp_deep, R.drawable.wall_warp_deep, pixel = true),
                Wallpaper("glyphs", R.string.wall_glyphs, R.drawable.wall_glyphs, pixel = true),
                Wallpaper("grid_room", R.string.wall_grid_room, R.drawable.wall_grid_room, pixel = true),
            ),
        ),
        WallpaperSet(
            R.string.walls_classics,
            listOf(
                Wallpaper("dots", R.string.wall_dots, R.drawable.wall_dots),
                Wallpaper("paper", R.string.wall_paper, R.drawable.wall_paper),
                Wallpaper("candy", R.string.wall_candy, R.drawable.wall_candy),
                Wallpaper("graph", R.string.wall_graph, R.drawable.wall_graph),
                Wallpaper("stickers", R.string.wall_stickers, R.drawable.wall_stickers),
                Wallpaper("sunrise", R.string.wall_sunrise, R.drawable.wall_sunrise),
            ),
        ),
    )

    val all = sets.flatMap { it.walls }

    /** One from each of the first three sets, for the Home tab. */
    val featured = sets.take(3).map { it.walls.first() }

    /** Decodes a wallpaper at roughly [widthPx] wide; the classic ones are 1440px, far more than a thumbnail needs. */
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
                val fitted = if (wallpaper.pixel) fitPixelArt(source, metrics.widthPixels, metrics.heightPixels)
                else scaleAndCrop(source, metrics.widthPixels, metrics.heightPixels)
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

    /**
     * Pixel art is enlarged by a whole number first, so every pixel stays a clean square, and only then
     * eased down to the exact size. What doesn't fit is cut from the top: the scenes sit at the bottom.
     */
    private fun fitPixelArt(source: Bitmap, targetWidth: Int, targetHeight: Int): Bitmap {
        val scale = maxOf(targetWidth.toFloat() / source.width, targetHeight.toFloat() / source.height)
        val width = (source.width * scale).roundToInt().coerceAtLeast(targetWidth)
        val height = (source.height * scale).roundToInt().coerceAtLeast(targetHeight)
        val whole = ceil(scale).toInt()
        // A screen much wider than the art would need an enormous intermediate; skip the clean step there.
        val roomy = source.width.toLong() * whole * source.height * whole <= MAX_PIXELS
        val blown = if (roomy) Bitmap.createScaledBitmap(source, source.width * whole, source.height * whole, false) else source
        val sized = if (blown.width == width && blown.height == height) blown else Bitmap.createScaledBitmap(blown, width, height, roomy)
        return Bitmap.createBitmap(sized, (sized.width - targetWidth) / 2, sized.height - targetHeight, targetWidth, targetHeight)
    }

    private const val MAX_PIXELS = 12_000_000L
}
