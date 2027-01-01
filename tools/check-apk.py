"""Inspect the built release APK using the Android SDK, including its binary manifest."""

import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

apk = Path(sys.argv[1])
package = "io.github.experience83.tvstoreshortcut"
android = "{http://schemas.android.com/apk/res/android}"


def analyze(*args):
    return subprocess.check_output(["apkanalyzer", *args, str(apk)], text=True)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


manifest = ET.fromstring(analyze("manifest", "print"))
require(manifest.get("package") == package, "Wrong application ID")
require(not analyze("manifest", "permissions").strip(), "Unexpected permissions")
require(not any("permission" in child.tag for child in manifest), "Permission declaration")
sdk = manifest.find("uses-sdk")
require(sdk.get(android + "minSdkVersion") == "21", "Wrong SDK floor")
require(sdk.get(android + "targetSdkVersion") == "37", "Wrong target SDK")
features = {node.get(android + "name"): node.get(android + "required")
            for node in manifest.findall("uses-feature")}
require(features == {"android.software.leanback": "true",
                     "android.hardware.touchscreen": "false"}, "Wrong TV features")
queries = manifest.find("queries")
require(len(queries) == 1 and queries[0].tag == "package"
        and queries[0].get(android + "name") == "com.android.vending", "Unexpected queries")
app = manifest.find("application")
require(app.get(android + "allowBackup") == "false" and app.get(android + "debuggable") != "true",
        "Unexpected backup or debug configuration")
require(app.get(android + "banner") and app.get(android + "icon"), "Missing artwork")
require([node.tag for node in app] == ["activity"], "Unexpected application components")
activity = app[0]
require(activity.get(android + "name") == package + ".ShortcutActivity", "Wrong activity")
for attr in ("exported", "excludeFromRecents", "noHistory"):
    require(activity.get(android + attr) == "true", f"Wrong {attr}")
require(len(activity) == 1 and activity[0].tag == "intent-filter", "Unexpected intent filter")
require([(node.tag, node.get(android + "name")) for node in activity[0]] == [
    ("action", "android.intent.action.MAIN"),
    ("category", "android.intent.category.LEANBACK_LAUNCHER"),
], "Wrong launch contract")

with ZipFile(apk) as archive:
    entries = archive.namelist()
    print("APK entries:", sorted(entries))
    require(len(entries) == len(set(entries)), "Duplicate ZIP entries")
    for entry in entries:
        require(entry in {"AndroidManifest.xml", "classes.dex", "resources.arsc",
                          "META-INF/version-control-info.textproto"}
                or re.fullmatch(r"res/(?:[^/]+/)?[^/]+\.(?:png|xml)", entry)
                or re.fullmatch(r"META-INF/(?:MANIFEST\.MF|[A-Z0-9_-]+\.(?:SF|RSA)|com/android/build/gradle/app-metadata\.properties)", entry),
                f"Unexpected APK file: {entry}")
    require(sum(name.endswith(".png") for name in entries) == 10, "Wrong artwork count")

# Check the compiled table, including the English fallback and the universal label.
configs = set(analyze("resources", "configs", "--type", "string").splitlines())
expected = set("default ar ca de es eu fr gl hi in it ja ko nl pl pt ru tr zh zh-rHK zh-rTW".split())
require(configs == expected, f"Unexpected string configurations: {configs ^ expected}")
for name, text in (("app_name", "TV Store Shortcut"),
                   ("store_unavailable", "Google Play Store is unavailable.")):
    value = analyze("resources", "value", "--config", "default", "--type", "string", "--name", name)
    require(value.strip() == text, f"Wrong default for {name}")
print(f"Verified {len(configs)} string configurations and English fallback. APK bytes: {apk.stat().st_size}")

dex = analyze("dex", "packages", "--defined-only")
print(dex)
classes = {line.split()[-1] for line in dex.splitlines()
           if line.startswith("C ")}
require(package + ".ShortcutActivity" in classes, "Missing shortcut class")
require(all(name == package + ".ShortcutActivity" or name == package + ".R"
            or name.startswith(package + ".R$") for name in classes), "Unexpected DEX classes")
print("Verified zero permissions, one TV activity, artwork and DEX:", sorted(classes))

# The runtime classpath and packaged classes have both been checked above.
version = manifest.get(android + "versionName")
component = {"type": "application", "name": package, "version": version, "bom-ref": package,
             "licenses": [{"license": {"id": "MIT"}}]}
bom = {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
       "metadata": {"component": component}, "components": [],
       "dependencies": [{"ref": package, "dependsOn": []}]}
apk.with_name("runtime.cdx.json").write_text(json.dumps(bom, indent=2) + "\n")
