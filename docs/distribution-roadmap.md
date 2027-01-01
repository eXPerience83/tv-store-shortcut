# Distribution roadmap

Status: planning only; updated 2027-01-01. The [signed v0.1.0 experimental GitHub release](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0) remains the sole approved distribution channel. Track work in [#15](https://github.com/eXPerience83/tv-store-shortcut/issues/15). Neither store submission nor a new app version is authorized by this roadmap.

## 1. Community and stable release

- [x] Publish signed experimental APK, checksum, SBOM and provenance; [release evidence](release-evidence.md).
- [x] Confirm installation, launcher and opening of Play Store on TCL 65C645, firmware V8-R51MT05-LF1V652.
- [ ] Collect independent model/firmware and Android version reports in [#12](https://github.com/eXPerience83/tv-store-shortcut/issues/12). Include newer Android TV and Google TV devices where available.
- [ ] Verify normal Back/Home and restart behavior on representative hardware; check unavailable-store handling on a disposable device, not by modifying a user's primary TV.
- [ ] Test upgrading from v0.1.0 to the next authorized signed version. Keep application ID, existing signing identity, increasing versionCode, minSdk 21, zero permissions and zero external runtime dependencies.
- [ ] Reassess blockers, security evidence and compatibility before the owner authorizes a stable release. Do not generate an artificial release merely to demonstrate a channel.

## 2. F-Droid readiness

Priority: first additional channel. No guarantee of admission.

- [ ] Review the [inclusion policy](https://f-droid.org/en/docs/Inclusion_Policy/) at submission time. As checked 2027-01-01, the general active-public-development expectation is at least six months. Exceptions may apply if the app has demonstrated users, the author already maintains other apps on F-Droid, or the app is developed only for an event. Assuming continued public development from 2027-01-01, reassess around July 2027; a calendar date is not itself eligibility. Assess any applicable exception using actual evidence.
- [ ] Disclose that the shortcut requires an existing Google Play Store installation. Ask maintainers about the [NonFreeDep anti-feature](https://f-droid.org/en/docs/Anti-Features/) and suitability of this utility; do not hide the dependency or change the purpose simply to qualify.
- [x] Capture [real Android TV emulator screenshots](screenshots/README.md) from the signed v0.1.0 APK. Keep emulator and physical evidence separate.
- [ ] Prepare public Fastlane metadata: title, short/full descriptions, license, privacy/security links, icon, TV screenshots and versionCode changelog. Reuse existing original artwork and verified captures; review font/resource licenses and the supported TV screenshot layout. Follow the [submission guide](https://f-droid.org/en/docs/Submitting_to_F-Droid_Quick_Start_Guide/).
- [ ] Validate an isolated F-Droid-style build against the current supported SDK/JDK/AGP environment, exact source tag and verified inputs. Local CI's repeated unsigned build is evidence, not proof of independent F-Droid reproducibility. If differences arise, investigate rather than weakening verification.
- [ ] Prefer [upstream developer-signed reproducible APKs](https://f-droid.org/en/docs/Reproducible_Builds/): prepare an fdroiddata recipe with Binaries (or per-build binary) and AllowedAPKSigningKeys only after independently demonstrating a match to the signed published APK and its public certificate fingerprint. Never expose the private key to F-Droid. A different signing identity is not interchangeable with GitHub installations; any separate channel requires owner approval.
- [ ] Before opening an inclusion request: obtain owner GO, review licensing, verify metadata and clean build, and document remaining limitations. Submit only when authorized; respond respectfully to maintainer review.

## 3. Google Play / Android TV readiness

Priority: evaluate after community feedback; may run preparation in parallel. Functional-minimum rejection remains a material risk.

- [ ] Recheck [Google Play functionality policy](https://support.google.com/googleplay/android-developer/answer/9898783), [TV app quality](https://developer.android.com/docs/quality-guidelines/tv-app-quality) and [target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878). Describe the real, single-purpose shortcut honestly; don't add artificial functionality to pass review.
- [ ] Assess developer registration and verification requirements, including external distribution where applicable. Owner creates/verifies any account and approves any fees; no payment or registration now.
- [ ] Prepare TV-only store listing, icon, feature graphic, screenshots, support contact, content classifications and privacy policy. Verify Data Safety and the [privacy requirements](https://support.google.com/googleplay/android-developer/answer/10144311) against the actual no-data app. Resolve any in-app accessibility requirement for privacy information separately before submission, without inventing features.
- [ ] Build and validate an Android App Bundle from the reviewed source only after authorized. Test TV eligibility and APKs generated from the bundle; audit the actual distributed packages and permissions.
- [ ] Plan [Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756) before any rollout or key choice. Existing GitHub installations use the project's current certificate. Do not accept default newly generated keys without explicitly evaluating backwards-compatible signing identity, Google key options, export/custody implications and cross-channel upgrade tests. Use a separate upload key if approved. Never put keys or secrets in Git or chat.
- [ ] If the account is subject to the [new personal account testing policy](https://support.google.com/googleplay/android-developer/answer/14151465), recruit at least 12 real testers continuously opted in for 14 days; aim for a buffer and collect actual TV feedback. Recheck requirements before applying for production access.
- [ ] Obtain explicit owner GO for account, fee, key custody, upload, tests and production rollout in the applicable sequence. Preserve free distribution and no ads, trackers, permissions or external runtime dependencies. If rejected, document reasons and reassess; no fake features or repeated submissions to bypass policy.

## 4. Maintenance and decisions

- GitHub distribution stays available regardless of store decisions. Keep existing protected signing/publication gates, exact-candidate CI, CodeQL/OSV/secret checks, verified dependencies and periodic audits.
- Recheck current official requirements for each store at implementation and before submission; this document is a plan, not a finding of compliance.
- Donations are deferred. No funding configuration, payment library or prompt inside the app is authorized.
- Close each readiness item only with actual evidence. Store admission, signing-identity compatibility, independent reproducibility and physical coverage are pending.
