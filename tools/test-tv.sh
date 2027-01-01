#!/usr/bin/env bash
set -euo pipefail

app=io.github.experience83.tvstoreshortcut.debug
activity=io.github.experience83.tvstoreshortcut.ShortcutActivity
adb install -r app/build/outputs/apk/debug/app-debug.apk
adb shell pm list features | grep -Fx 'feature:android.software.leanback'
adb shell cmd package resolve-activity --brief -a android.intent.action.MAIN \
  -c android.intent.category.LEANBACK_LAUNCHER "$app" | grep -Fx "$app/$activity"
adb shell input keyevent KEYCODE_HOME
adb logcat -b events -c
# Theme.NoDisplay finishes in onCreate, so observe lifecycle events instead of waiting for a window.
adb shell am start -a android.intent.action.MAIN \
  -c android.intent.category.LEANBACK_LAUNCHER -n "$app/$activity"
events="$RUNNER_TEMP/lifecycle.txt"
for _ in {1..15}; do
  adb logcat -b events -d -s wm_on_create_called wm_on_destroy_called >"$events"
  if grep -F 'wm_on_destroy_called' "$events" | grep -F "$activity" >/dev/null; then
    break
  fi
  sleep 1
done
grep -F 'wm_on_create_called' "$events" | grep -F "$activity"
grep -F 'wm_on_destroy_called' "$events" | grep -F "$activity"
adb shell input keyevent KEYCODE_BACK
adb shell input keyevent KEYCODE_HOME
adb shell dumpsys activity activities >"$RUNNER_TEMP/activities.txt"
if grep -F "$app/" "$RUNNER_TEMP/activities.txt"; then
  echo 'Shortcut remained in the activity stack' >&2
  exit 1
fi
adb shell dumpsys activity recents >"$RUNNER_TEMP/recents.txt"
if grep -F "$app/" "$RUNNER_TEMP/recents.txt"; then
  echo 'Unexpected recent task' >&2
  exit 1
fi
