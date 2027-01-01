# TV Store Shortcut

An independent, MIT-licensed shortcut to Google Play Store on Android TV and Google TV. Select the tile with the remote to open the store already installed on the TV. The project is unaffiliated with Google and device manufacturers.

## Download

[**Download the signed APK (v0.1.0)**](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/tv-store-shortcut.apk) · [Release and verification files](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0)

**Status:** experimental pre-release. The owner confirmed installation, launcher visibility and direct opening of Google Play Store on a physical TCL 65C645 (firmware `V8-R51MT05-LF1V652`) on 2027-01-01. See the community tracker for compatibility with additional models and firmware versions. See the [installation and device test guide](docs/installation.md) and [report your device results](https://github.com/eXPerience83/tv-store-shortcut/issues/12).

[Security evidence for v0.1.0](docs/release-evidence.md) · [VirusTotal report (0/67 detections observed on 2027-01-01)](https://www.virustotal.com/gui/file/64d6ec23e80dde4fda326253c9f3fc639c1ed573ec77915c896a0b802b275c99/detection).

The app uses the Android framework, requests zero permissions and has no ads, trackers, services or network access. The store runs under its own identity. See the [development guide](docs/development.md), [privacy policy](PRIVACY.md), [contribution guide](CONTRIBUTING.md) and [security policy](SECURITY.md).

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
