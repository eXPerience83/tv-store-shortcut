# Android TV emulator screenshots

Date: 2027-01-01. Captured at 1920 × 1080 on Android TV API 36, x86_64, using the official emulator image and the existing signed [v0.1.0 APK](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0).

- APK SHA-256 verified before installation: `64d6ec23e80dde4fda326253c9f3fc639c1ed573ec77915c896a0b802b275c99`.
- [Capture run](https://github.com/eXPerience83/tv-store-shortcut/actions/runs/53159017977) — selected the shortcut in the favorite-app picker using the virtual remote, selected its home tile and confirmed Google Play Store (`com.android.vending`) was the foreground activity.
- No Google account, private user data or real TV connection was used. The screenshots are unchanged PNGs; the displayed Android TV launcher and Google Play UI belong to their respective owners. They demonstrate interoperability, not project-owned artwork.
- No application, signing configuration, release asset or permanent workflow was changed. The capture job was isolated on a temporary branch.

| File | SHA-256 |
| --- | --- |
| [picker-selected.png](picker-selected.png) | `b85f0c2307abc09a3abdcc33aaceed3c1408eb46609816e4effb942293d6bb59` |
| [launcher-selected.png](launcher-selected.png) | `7bf8ec678b55794c2e04da6cff9f1c9438852764513413d6b9822af5cc94e5a6` |
| [opened-from-launcher.png](opened-from-launcher.png) | `df7f2f44b2048b08449405ea68e5f3809d9238cc268a5a8aeed70483315eac9f` |

Physical device reports are tracked separately in [#12](https://github.com/eXPerience83/tv-store-shortcut/issues/12).
