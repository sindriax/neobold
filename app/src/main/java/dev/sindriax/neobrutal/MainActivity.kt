package dev.sindriax.neobrutal

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier

enum class Screen { Home, Icons, Wallpapers, Request }

class MainActivity : ComponentActivity() {

    private val launcherState = mutableStateOf<LauncherState?>(null)
    private val catalog = mutableStateOf<Catalog?>(null)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { App(launcherState.value, catalog.value) }
    }

    // The home app and the installed apps can both change while we are in the background.
    override fun onResume() {
        super.onResume()
        launcherState.value = Launchers.state(this)
        Thread {
            val loaded = Catalog.load(this)
            runOnUiThread { catalog.value = loaded }
        }.start()
    }
}

@Composable
private fun App(state: LauncherState?, catalog: Catalog?) {
    var screen by rememberSaveable { mutableStateOf(Screen.Home) }
    var preselect by remember { mutableStateOf(emptySet<String>()) }
    BackHandler(enabled = screen != Screen.Home) { screen = Screen.Home }
    Box(Modifier.fillMaxSize().background(Brutal.Ground).safeDrawingPadding()) {
        when (screen) {
            Screen.Home -> HomeScreen(
                state, catalog,
                openIcons = { screen = Screen.Icons },
                openWallpapers = { screen = Screen.Wallpapers },
                openRequest = { preselect = emptySet(); screen = Screen.Request },
            )
            Screen.Icons -> IconsScreen(
                catalog,
                onBack = { screen = Screen.Home },
                onRequest = { preselect = setOf(it.component); screen = Screen.Request },
            )
            Screen.Wallpapers -> WallpapersScreen(onBack = { screen = Screen.Home })
            Screen.Request -> RequestScreen(catalog, preselect, onBack = { screen = Screen.Home })
        }
    }
}
