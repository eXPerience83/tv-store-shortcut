# Contributing

Open a focused issue with reproduction steps, TV model and Android version where relevant. Remove identifiers and account data from screenshots and logs. Report vulnerabilities privately.

Use a branch from current main and link the issue in the PR. Explain the behavior change and list actual checks and limitations. Keep the Java source formatted and the final APK audited. Review each finding against the implementation. Ordinary text-only changes and routine in-policy Renovate updates may use documented manual review. Preserve all technical gates and owner approval.

Renovate owns routine updates. Keep the three-day maturity window, pinned versions, integrity metadata, locks and license evidence together. Review security fixes promptly. A missing timestamp requires separate evidence before accepting the change.

## Toolchain updates

Renovate tracks GitHub Actions, runner labels, the JDK input, Gradle and the wrapper. It groups minor and patch proposals for Gradle, AGP and the Kotlin build plugin, and groups the three Bouncy Castle modules. Review major upgrades separately. Check the upstream compatibility matrix before accepting any group. Keep the application ID, SDK floor and empty runtime classpath.

For each Gradle update, verify the upstream distribution SHA-256 and wrapper JAR, both buildscript-gradle.lockfile and app/gradle.lockfile, and gradle/verification-metadata.xml. Hosted wrapper execution is conditional. A proposal with incomplete artifacts stays on hold. Regenerate affected inputs in an isolated maintenance checkout, verify new hashes against the original repositories and rerun strict resolution, Lint, the APK checks and both inventories. A version timestamp covers the proposal only. Review new transitive coordinates separately.

The regex manager pairs each GitHub release tag with its asset SHA-256 for Google Java Format, Actionlint, ShellCheck, Gitleaks and OSV-Scanner. Match the precise release asset, check its publication date and verify the checksum in CI. Reject a changed version with a stale hash. Zizmor uses the native action input with the GitHub release timestamp. Check that the pinned action contains a hash-locked file for the exact scanner version. Review the action and scanner together.

## Manual maintenance boundaries

Review Android platform and target levels, Build Tools, Command-line Tools and the TV image against Google's stable SDK repository. Its channel metadata lacks reliable per-release timestamps for the complete set. Check the exact archive, revision and age before changing the version, URL and hash together. Coordinate the signing and verification tools with Build Tools. Retain the TV image until Google publishes a compatible newer image. Recheck all publication jobs and the installation guide when build tools change.

GitHub controls hosted image revisions, preinstalled tools and CodeQL bundles. Check the image and bundle versions in run logs. Review the native actions and the source of each bundled tool. The Python inventory scripts use the standard library. The signing certificate is an owner-controlled identity and must stay outside routine updates.
