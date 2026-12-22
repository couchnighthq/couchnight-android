# Branding assets

> **2026-12-21, owner's Figma slot exports:** every image slot below now holds the owner's
> per-slot Figma export (couchnight-brand `art/figma/slots/`), used as-is, uniformly downscaled,
> or converted without a visual change. Where a line below describes the earlier generated art
> (cutout fractions, stacked banner, traced flat path, rounded tile), this note overrides it:
> launcher icons = App icon export; adaptive foreground/background = the 432 adaptive exports
> (background is now `@mipmap/ic_launcher_background`); monochrome = the themed-icon export
> (432, white line art); `ic_stat_couchnight` = the notification icon export (96, white line
> art); `tv_banner.png` = the Android TV + Fire TV banner export (stacked logo inside the
> centre 180×180); `silo_wordmark.png` (phone) and TV
> `drawable-nodpi/silo_wordmark.png` (replaces `silo_wordmark.xml`) = 764×400 phone app logo
> export; TV `silo_mark.xml` = the owner's flat-mark SVG as a VectorDrawable;
> `silo_project_icon.png` / `assets/icon.png` = App icon at 256, square.

Status after the branding pass (2026-11-27), refreshed 2026-12-21 with the "Projectionist head"
mark (camera body, amber-ringed lens) and one-colour cream wordmark from couchnight-brand
`dist/assets`; the slot descriptions below that name the play mark, cushion or two-tone wordmark now
hold the new art at the same sizes (adaptive foreground: transparent camera body, 64.5/108 of the
canvas; TV vectors: flat camera path from `common/mark-flat.svg`). Every slot keeps upstream's path, file name, pixel size
and PNG mode (RGB vs RGBA); only the contents changed. Source art: `~/couchnight/brand/generated/`
(icon-master-1024, mark-cutout, mark silhouette, wordmark.svg, lockup-stacked). Paths are relative
to the repo root. **UNBUILT**: verified statically only (XML parses, PNG sizes/modes match upstream).

## Launcher icons (phone, `androidApp`) — DONE
- [x] `androidApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher.png` — 48–192 px opaque RGB square, from icon-master-1024.
- [x] `androidApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher_foreground.png` — 108–432 px RGBA, 3D mark cutout on transparent, ~62/108 of the canvas.
- [x] `androidApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher_monochrome.png` — NEW, themed-icon (Android 13+) silhouette.
- [x] `androidApp/src/androidMain/res/mipmap-anydpi-v26/ic_launcher.xml` — added `<monochrome>`; background still `@color/silo_icon_background`.
- Upstream has no `ic_launcher_round`; none added (adaptive icon covers API 26+).

## Launcher icons (TV, `androidTvApp`) — DONE
- [x] `androidTvApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher.png` — 80–320 px opaque RGB square (TV sizes), from icon-master-1024.
- [x] `androidTvApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher_foreground.png` — as phone.
- [x] `androidTvApp/src/androidMain/res/mipmap-{mdpi..xxxhdpi}/ic_launcher_monochrome.png` — NEW, as phone.
- [x] `androidTvApp/src/androidMain/res/mipmap-anydpi-v26/ic_launcher.xml` — added `<monochrome>`.

## Android TV banner — DONE
- [x] `androidTvApp/src/androidMain/res/drawable/tv_banner.png` — 320x180 RGB: stacked lockup (3D mark over cream/amber wordmark) on indigo, kept inside the centred 180 px square Fire TV crops to.

## Logos / wordmarks shown in the UI — DONE
- [x] `androidApp/src/androidMain/res/drawable/silo_wordmark.png` — 764x400 RGBA: stacked lockup (3D mark over two-tone wordmark), transparent.
- [x] `androidTvApp/src/androidMain/res/drawable/silo_wordmark.xml` — VectorDrawable on the same 764:400 canvas: flat amber play mark over the wordmark paths from `wordmark.svg`.
- [x] `androidTvApp/src/androidMain/res/drawable/silo_mark.xml` — VectorDrawable: flat amber play mark (brand silhouette geometry), padded so the 46dp app-icon picture shows it at the launcher icon's proportion.
- [x] `android-shared/src/androidMain/res/drawable-nodpi/silo_project_icon.png` — 256x256 RGBA rounded tile from icon-master-1024.
- [x] Accessibility labels: "CouchNight" (done in pass 2; other wordmark images use `app_name`).

## Notification icons — DONE
- [x] `androidApp/src/androidMain/res/drawable-{mdpi..xxxhdpi}/ic_stat_couchnight.png` — NEW, white silhouette 24–96 px.
- [x] `PushNotificationPresenter.kt` small icon `R.mipmap.ic_launcher` → `R.drawable.ic_stat_couchnight`.
- Downloads use the system `stat_sys_download` (not branded).

## Splash / window background and colours
- [x] `silo_icon_background` (phone + TV `colors.xml`) `#010D9F` → `#1B0C35` (render background, a hair darker than brand indigo). Used only by the adaptive icon and the TV app-icon picture.
- No dedicated splash image; the Android 12+ system splash shows the launcher icon, so it is CouchNight now.
- PENDING (theme pass): `silo_blue*`, `dark_background` etc. in `colors.xml`, `Theme.Silo` in `res/values/themes.xml`, Compose `SiloTheme` (`androidApp/.../ui/theme/{Color,Theme,Type}.kt`, `androidTvApp/.../ui/theme/{Theme,Type}.kt`). Brand: indigo #1D1238, cream #FFF1DC, amber #FFA62B, Nunito.

## Repository / store assets
- [x] `assets/icon.png` — 256x256 RGBA rounded tile, as `silo_project_icon.png`.
- PENDING: `docs/screenshots/` — upstream screenshots of Silo UI; retake after a build.
- PENDING: no Play/fastlane metadata in the repo. Ready art in `~/couchnight/brand/generated/android/play-store/` (icon-512, feature-graphic-1024x500, tv-banner-1280x720) for the Play listing.
