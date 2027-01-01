# Release evidence

## v0.1.0 (experimental)

Evidence recorded on 2027-01-01. The results below apply to this exact published artifact, not to subsequent versions.

- [Published release](https://github.com/eXPerience83/tv-store-shortcut/releases/tag/v0.1.0) (pre-release, not a draft)
- [Source commit](https://github.com/eXPerience83/tv-store-shortcut/commit/45fc307c57fcff14cd1b9cfdad75feb1937712a2)
- [Release workflow](https://github.com/eXPerience83/tv-store-shortcut/actions/runs/53135703257)
- [Android CI](https://github.com/eXPerience83/tv-store-shortcut/actions/runs/53130548975) and [security CI](https://github.com/eXPerience83/tv-store-shortcut/actions/runs/53130549042)
- [Independent review](https://github.com/eXPerience83/tv-store-shortcut/pull/5#issuecomment-8279705110)
- [Public signing certificate fingerprint](https://github.com/eXPerience83/tv-store-shortcut/blob/v0.1.0/release/certificate.sha256): `8e7c595a8fe2b26878575fa8e595ba6851892bdedb22aaf9cc8c47341e943d0e`

### Release asset digests

SHA-256 digests as reported by GitHub's release asset metadata:

| File | SHA-256 |
| --- | --- |
| [APK](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/tv-store-shortcut.apk) | `64d6ec23e80dde4fda326253c9f3fc639c1ed573ec77915c896a0b802b275c99` |
| [SHA256SUMS](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/SHA256SUMS) | `bd49c3eeec036ce42473a8e1a428950d3f25584eb6b86b243ccd19adcdb312a1` |
| [runtime.cdx.json](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/runtime.cdx.json) | `bef82bbde97cf236ffa82c9cbaa431db90e562ea75ff8f91c923bbbbd1a96a80` |
| [build-info.json](https://github.com/eXPerience83/tv-store-shortcut/releases/download/v0.1.0/build-info.json) | `7a4db5ad140531cfd238534bdda66b3862e821fbc5996c0a109426caaf522fe5` |

The publication coordinator reported successful post-release byte comparison, APK signature, checksum and provenance verification. To verify independently, follow the [installation guide](installation.md).

### External malware scan

- Service: VirusTotal.
- Report: [exact APK SHA-256](https://www.virustotal.com/gui/file/64d6ec23e80dde4fda326253c9f3fc639c1ed573ec77915c896a0b802b275c99/detection).
- Observed on 2027-01-01: **0 of 67 security vendors flagged the file**. The report identified the same SHA-256 as GitHub's published APK. The result is a dated observation; the linked report may change over time.
- This is supplemental evidence, not proof of absence of malware or vulnerabilities, and not a substitute for source review, integrity verification or the required CI gates.

### Physical validation

| Device | Version | Date | Confirmed |
| --- | --- | --- | --- |
| TCL 65C645 (Google TV), firmware `V8-R51MT05-LF1V652` | v0.1.0 | 2027-01-01 | Owner confirmed successful installation, visible launcher tile/name/icon and opening Google Play Store. |

Android OS version, full Back/Home and restart behavior, offline behavior, missing-store handling on physical hardware and upgrade testing are not separately evidenced in this record. Other TV models remain unverified. Report device results in [community compatibility tracker #12](https://github.com/eXPerience83/tv-store-shortcut/issues/12) without personal data.

For each future public APK, record its SHA-256, signing identity, provenance link and a dated external malware scan when available. Review any detections rather than automatically treating them as false positives. Do not upload unpublished builds, credentials or private artifacts to public scanning services.
