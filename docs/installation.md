# Install and test the experimental APK

Download the signed APK and accompanying verification files from the same [GitHub pre-release](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0). See the [security evidence](release-evidence.md) for v0.1.0. Installation, launcher visibility and store opening were confirmed on the TCL 65C645 (firmware `V8-R51MT05-LF1V652`); further device results are welcome.

## Verify the download

From the download directory, use Android SDK Build Tools 37.0.0 and GitHub CLI. Replace COMMIT with the full source SHA shown in the release and check that it matches the tag and build-info.json.

```sh
sha256sum -c SHA256SUMS
apksigner verify --verbose --print-certs tv-store-shortcut.apk
gh attestation verify tv-store-shortcut.apk --repo eXPerience83/tv-store-shortcut \
  --signer-workflow eXPerience83/tv-store-shortcut/.github/workflows/release.yml \
  --source-ref refs/heads/main --source-digest COMMIT --deny-self-hosted-runners
```

Confirm one signer and compare the V3.0 signer’s SHA-256 certificate digest with release/certificate.sha256 at the reviewed commit. Stop if any check fails.

## Install on the TV

Transfer the verified APK to the TV, for example on a USB drive. Open it with a trusted file manager. If prompted, allow that installer to install unknown apps temporarily and revoke its permission afterwards. The shortcut itself requests zero permissions. An existing installation can be updated in place with a higher version code and the same signing identity.

## Validate with the remote

1. Record the TV model, Android version, launcher version and locale. Check the tile in the full apps list and its label, banner and icon.
2. Select the tile with the D-pad and press OK. Confirm that the installed Google Play Store opens directly. Press Back and verify that the shortcut does not reappear. Check for flashes and unexpected recent tasks.
3. Repeat with English, Spanish and Catalan settings when offered. Check the adaptive mask and text at normal viewing distance.
4. On a disposable test device, check the missing or disabled store path. Expect a short localized message and a return to the launcher. Keep the primary TV's store enabled.
5. For a subsequent signed build, install over the earlier version and repeat the launch check. Record the versions and matching certificate fingerprints.

Report the result in [the community compatibility tracker](https://github.com/eXPerience83/tv-store-shortcut/issues/12). Omit account details, identifiers and personal data.
