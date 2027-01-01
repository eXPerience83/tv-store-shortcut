<img src="artwork/source/logo.png" alt="TV Store Shortcut logo" width="104" align="right">

# TV Store Shortcut

A free, lightweight, open-source shortcut to Google Play Store on **Android TV and Google TV**. Select the app icon with your remote to open the store already installed on your TV.

[**Download the signed APK (v0.1.0)**](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/tv-store-shortcut.apk) · [Release notes and verification files](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0)

**Experimental release** · 66,911 bytes (~65 KiB) · [MIT license](LICENSE)

## Features

- Direct access to the existing Google Play Store from the TV launcher.
- No ads, trackers, requested Android permissions or external runtime dependencies.
- No background services, own network access or user-data collection.
- One universal English app name; error message localized in 20 languages.

This is an independent project, unaffiliated with Google or device manufacturers. It does not install or replace Google Play Store.

## Screenshots

Real, unmodified 1920 × 1080 screenshots of the signed v0.1.0 APK on an official Android TV API 36 emulator. The TV launcher varies by device; on this emulator the native Play Store is also exposed in the apps list.

![TV Store Shortcut selected in the Android TV favorite apps row](docs/screenshots/launcher-selected.png)

| Add the shortcut to favorites | Google Play opens after selecting the shortcut |
| --- | --- |
| ![TV Store Shortcut in the favorite app picker](docs/screenshots/picker-selected.png) | ![Google Play Store sign-in screen after opening TV Store Shortcut](docs/screenshots/opened-from-launcher.png) |

No Google account was used, so the store displays its own sign-in screen. These screenshots are emulator evidence, not screenshots of the TCL hardware. [Capture evidence and checksums](docs/screenshots/README.md).

## Installation and compatibility

1. Download the signed APK from the release link above.
2. Follow the [installation and verification guide](docs/installation.md).
3. Select **TV Store Shortcut** in the TV's app launcher.

Requires Android 5.0 (API 21) or later and an installed, accessible Google Play Store. Compatibility depends on the device and firmware.

| Device | Firmware | Result |
| --- | --- | --- |
| TCL 65C645 (Google TV) | `V8-R51MT05-LF1V652` | Owner-confirmed installation, launcher visibility and direct opening of Google Play Store on 2027-01-01. |

Tested on a different model? [Share your compatibility report](https://github.com/eXPerience83/tv-store-shortcut/issues/12), whether it works or not.

## Security and privacy

- [Release security evidence](docs/release-evidence.md): published checksum, signing identity, SBOM and provenance.
- [VirusTotal report](https://www.virustotal.com/gui/file/64d6ec23e80dde4fda326253c9f3fc639c1ed573ec77915c896a0b802b275c99/detection): 0/67 detections observed on 2027-01-01 (a point-in-time result, not a guarantee of safety).
- [Privacy policy](PRIVACY.md) · [Security policy](SECURITY.md).

The shortcut uses Android framework APIs. Google Play Store runs under its own identity and privacy terms.

## Languages

The name, icon and English banner are universal. Only the message shown when the store is unavailable follows the TV language. English is the default fallback.

| Language | Code | Language | Code |
| --- | --- | --- | --- |
| English | en | Dutch | nl |
| Spanish | es | Russian | ru |
| Catalan | ca | Polish | pl |
| Galician | gl | Turkish | tr |
| Basque | eu | Arabic | ar |
| French | fr | Hindi | hi |
| German | de | Simplified Chinese | zh-Hans |
| Italian | it | Traditional Chinese | zh-Hant |
| Portuguese | pt | Japanese | ja |
| Indonesian | id | Korean | ko |

One Spanish message covers Spain and Latin America. One Portuguese message covers Brazil and Portugal. Catalan includes Valencian. Android uses the legacy `in` resource qualifier for Indonesian. The base Chinese resource uses simplified characters. Taiwan and Hong Kong share the traditional text in separate regional resources for older Android versions.

These 20 choices are a subset of the languages available on TV devices. We checked the framework locale lists and translated system settings in Google's [Android TV](https://dl.google.com/android/repository/sys-img/android-tv/sys-img2-3.xml) and [Google TV](https://dl.google.com/android/repository/sys-img/google-tv/sys-img2-3.xml) API 36 x86_64 images, revision 4. We also consulted [Xiaomi TV A Pro 55 e system languages](https://www.mi.com/global/support/faq/details/KA-738264/) and [Android resource selection](https://developer.android.com/guide/topics/resources/localization). Available menu languages vary by device.

## Development and distribution

- [Development guide](docs/development.md)
- [Contribution guide](CONTRIBUTING.md)
- [Distribution roadmap: F-Droid and Google Play](docs/distribution-roadmap.md) · [Readiness tracker](https://github.com/eXPerience83/tv-store-shortcut/issues/15)

GitHub Releases is currently the only approved distribution channel. F-Droid and Google Play are planned evaluations, not currently available listing channels.
