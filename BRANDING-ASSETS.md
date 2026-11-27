# Branding assets (Silo branding still present)

Pass 1 did not replace any image, icon, logo or colour. Everything below still carries Silo
branding and needs a CouchNight replacement. Paths are relative to the repo root.

## Launcher icons (phone, `androidApp`)
- `androidApp/src/androidMain/res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png` — legacy (pre-API 26) launcher icon, 5 densities.
- `androidApp/src/androidMain/res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher_foreground.png` — adaptive-icon foreground layer, 5 densities.
- `androidApp/src/androidMain/res/mipmap-anydpi-v26/ic_launcher.xml` — adaptive icon definition (background `@color/silo_icon_background`, foreground above).

## Launcher icons (TV, `androidTvApp`)
- `androidTvApp/src/androidMain/res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png` — legacy launcher icon, 5 densities.
- `androidTvApp/src/androidMain/res/mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher_foreground.png` — adaptive-icon foreground layer, 5 densities.
- `androidTvApp/src/androidMain/res/mipmap-anydpi-v26/ic_launcher.xml` — adaptive icon definition.

## Android TV banner (leanback launcher)
- `androidTvApp/src/androidMain/res/drawable/tv_banner.png` — 320x180 TV home-screen banner (`android:banner` on `<application>` and the main activity).

## Logos / wordmarks shown in the UI
- `androidApp/src/androidMain/res/drawable/silo_wordmark.png` — 764x400 Silo wordmark; phone top bar (`MainAppTopBar.SiloWordmark`), sign-in/setup header (`AuthComponents`).
- `androidTvApp/src/androidMain/res/drawable/silo_wordmark.xml` — vector wordmark; TV top menu bar (`TvTopMenuBar`, aspect hard-coded as 764/400), TV change-account screen.
- `androidTvApp/src/androidMain/res/drawable/silo_mark.xml` — vector Silo mark; TV marquee setup steps (`TvMarqueeSetupSteps`).
- `android-shared/src/androidMain/res/drawable-nodpi/silo_project_icon.png` — 256x256 Silo project icon; marquee server mark (`MarqueeServerMark`), shared by both apps.
- Accessibility labels tied to the wordmark image: `contentDescription = "Silo"` in
  `androidApp/.../ui/screens/auth/AuthComponents.kt` and `androidTvApp/.../ui/screens/servers/TvChangeAccountScreen.kt`.
  Left as "Silo" because the image still shows the Silo wordmark; change to "CouchNight" together with the image.

## Notification icons
- `androidApp/.../push/PushNotificationPresenter.kt` uses `R.mipmap.ic_launcher` as the push notification small icon, so it changes with the phone launcher icon (a dedicated monochrome notification icon would be better).
- Downloads use the system `android.R.drawable.stat_sys_download` (not branded).

## Splash / window background and colours
- No dedicated splash image. `Theme.Silo` (`androidApp/.../res/values/themes.xml`, `androidTvApp/.../res/values/themes.xml`) uses plain `@color/dark_background`; the Android 12+ system splash shows the launcher icon.
- `androidApp/src/androidMain/res/values/colors.xml`, `androidTvApp/src/androidMain/res/values/colors.xml` — `silo_blue*` brand colours and `silo_icon_background` (#010D9F, adaptive icon background).
- Compose theme colours live in code (`SiloTheme`), not inventoried as assets.

## Repository / store assets
- `assets/icon.png` — 256x256 project icon (repository/README).
- `docs/screenshots/` — upstream screenshots showing Silo UI.
- No Play Store listing metadata (fastlane `metadata/`) is checked in; store graphics will need to be created.
