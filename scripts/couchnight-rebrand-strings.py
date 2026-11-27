#!/usr/bin/env python3
"""CouchNight fork: re-apply the product-name rename to the generated translation catalogs.

scripts/sync-translations overwrites android-shared/src/androidMain/res/values*/strings_catalog.xml
with the upstream silo-translations release, which says "Silo". Run this after every sync:

    python3 scripts/couchnight-rebrand-strings.py

It only touches the keys listed in KEYS (strings where "Silo" means the app), in every locale.
Strings where "Silo" means the server, SiloCast or Silo Diagnostics are left alone. Idempotent.
"""
import glob, os, re, sys

KEYS = set("""
android_settings_appLanguageFooter
app_name
diagnostics_capture_hostedFooter
diagnostics_capture_hostedFooterTv
diagnostics_prompt_privacyNotice
diagnostics_prompt_title
notifications_channel_description
notifications_push_episodeBody
notifications_push_genericBody
notifications_push_genericTitle
notifications_push_otherBody
player_subtitleSync_failureNoAudio
profiles_rememberOffer_body
remote_battery_message
search_initial
search_voiceMicPermissionTv
search_voicePrompt
servers_remove_failedToast
settingsManifest_catalog_metadata_language_description
settingsManifest_playback_audio_language_description
settingsManifest_playback_auto_skip_intro_description
settingsManifest_playback_auto_skip_recap_description
settingsManifest_playback_buffering_quality_mode_description
settingsManifest_playback_intro_skip_mode_description
settingsManifest_playback_max_bitrate_kbps_description
settingsManifest_playback_preferred_quality_description
settingsManifest_playback_show_marker_source_description
settingsManifest_playback_subtitle_language_description
settingsManifest_playback_subtitle_mode_description
settingsManifest_player_passout_threshold_description
settingsManifest_subtitle_matches_device_description
settingsManifest_ui_theme_description
settings_bufferingQuality_description
settings_episodes_footer
settings_homeSections_loadFailed
settings_notifications_inAppFooter
settings_profileLaunch_afterOneHour_detail
settings_profileLaunch_afterTwelveHours_detail
settings_profileLaunch_askEveryLaunch_detail
settings_profileSelection_footer
settings_streaming_footer
setup_step_open
shell_membership_notConfirmed_addFavorite
shell_membership_notConfirmed_addWatchlist
shell_membership_notConfirmed_removeFavorite
shell_membership_notConfirmed_removeWatchlist
signIn_passwordChange_unconfirmedLead
tvSetup_phoneDetail
tvSignIn_form_phoneCardPasswordOnly
tvSignIn_nearbyHint
tvSignIn_server_phoneCard
tvSignIn_signOut_localFailed
tvSignIn_signup_phoneCard
""".split())

# Inflected forms the generic rule cannot catch (word-initial "Silo" is replaced in every locale).
INFLECTED = {
    "values-hu": [("Silóból", "CouchNightból"), ("Silóhoz", "CouchNighthoz"), ("Silóban", "CouchNightban"),
                  ("Silóba", "CouchNightba"), ("Silót", "CouchNightot"), ("Silón", "CouchNighton")],
    "values-hr": [("Silu", "CouchNightu")],
}
WORD = re.compile(r"(?<![A-Za-z])Silo(?!Cast)")
ELEM = re.compile(r'(<(string|plurals) name="([^"]+)"[^>]*>)(.*?)(</\2>)', re.S)


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "android-shared", "src", "androidMain", "res")
    changed = 0
    for path in sorted(glob.glob(os.path.join(root, "values*", "strings_catalog.xml"))):
        locale = os.path.basename(os.path.dirname(path))
        with open(path, encoding="utf-8") as f:
            text = f.read()

        def rename(m):
            nonlocal changed
            if m.group(3) not in KEYS:
                return m.group(0)
            value = m.group(4)
            for old, new in INFLECTED.get(locale, []):
                value = re.sub(r"(?<![A-Za-z])" + old + r"(?![A-Za-z])", new, value)
            value = WORD.sub("CouchNight", value)
            if value != m.group(4):
                changed += 1
            return m.group(1) + value + m.group(5)

        new_text = ELEM.sub(rename, text)
        if new_text != text:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new_text)
    print(f"couchnight-rebrand-strings: {changed} string(s) updated")


if __name__ == "__main__":
    sys.exit(main())
