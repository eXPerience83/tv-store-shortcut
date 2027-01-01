#!/usr/bin/env bash
set -euo pipefail

app=io.github.experience83.tvstoreshortcut.debug
adb install -r app/build/outputs/apk/debug/app-debug.apk
adb shell pm list features | grep -F 'android.software.leanback'
adb shell cmd package resolve-activity --brief -a android.intent.action.MAIN \
  -c android.intent.category.LEANBACK_LAUNCHER "$app" | grep -F "$app/"
adb shell input keyevent KEYCODE_HOME
adb shell am start -W -a android.intent.action.MAIN \
  -c android.intent.category.LEANBACK_LAUNCHER -p "$app" | grep -F 'Status: ok'
adb shell input keyevent KEYCODE_BACK
adb shell input keyevent KEYCODE_HOME
adb shell dumpsys activity activities >"$RUNNER_TEMP/activities.txt"
if grep -F "$app" "$RUNNER_TEMP/activities.txt"; then
  echo 'Shortcut remained in the activity stack' >&2
  exit 1
fi
adb shell dumpsys activity recents >"$RUNNER_TEMP/recents.txt"
if grep -F "$app" "$RUNNER_TEMP/recents.txt"; then
  echo 'Unexpected recent task' >&2
  exit 1
fi
