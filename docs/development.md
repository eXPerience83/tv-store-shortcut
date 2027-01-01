# Development

Use Temurin 27.0.1+1.4, Android SDK Platform 37.2 and Build Tools 37.0.0. Use the Gradle wrapper with its pinned distribution checksum. The Java-only project has no application dependencies. Compile Java 17 source and bytecode. Google Java Format 2.0.0 runs with the build JDK.

```sh
python3 tools/check-artwork.py
./gradlew --no-daemon :app:checkRuntime :app:assembleRelease :app:lintRelease
python3 tools/check-apk.py app/build/outputs/apk/release/app-release-unsigned.apk
```

Put the Android SDK command-line tools 24.0 on PATH for apkanalyzer. The debug build uses the .debug application ID and a development key. The unsigned release build is for verification only.

## Build inputs and licenses

The Gradle wrapper is Apache-2.0. The project's source is MIT. The approved artwork masters, source documentation and Montserrat OFL notice are in [artwork/source](../artwork/source/README.md). The banner lettering is outlined and the APK contains no font binary. Keep the five TV densities and original adaptive geometry.

Gradle locks the buildscript and Android Lint separately. Verification checks artifact and descriptor hashes. Security floors cover both classpaths. Inspect the resolved inputs before changing locks. Review direct and inherited Maven licenses, tool terms and any new packaged bytes. Build tools run separately from the APK. The build inventory covers verified JARs, while the runtime inventory follows the packaged manifest, DEX and resources. Keep these records separate.

The weekly security workflow scans the verified build inventory, workflow definitions and Git history. Check GitHub alerts and scanner results periodically, including during inactivity. GitHub may suspend scheduled runs after prolonged inactivity. Renovate manages supported updates. Review coupled version, lock and hash changes together. The Android emulator is a smoke test for launcher resolution and activity cleanup. Test the actual store and remote on hardware.
