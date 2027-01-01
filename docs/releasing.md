# Experimental publication

## Signing identity

The owner commissioned a dedicated RSA-4096 signing key for this application. The public [certificate](../release/certificate.pem) and [SHA-256 fingerprint](../release/certificate.sha256) are the reference for every update. The fingerprint covers the DER certificate. Keep the same signing identity and increase versionCode for each update.

The owner controls encrypted backups and separate recovery material outside GitHub. The signing environment holds the base64-encoded PKCS12 as ANDROID_KEYSTORE_BASE64 and the password as ANDROID_KEYSTORE_PASSWORD. Never commit credentials or include them in logs. The key alias is tv-store-shortcut.

Check both protected environments. Only main may deploy, the owner must review and admin bypass must be disabled. Keep release-publication free of secrets. The owner can approve their own dispatch. Recovery and local signing were tested before configuring the environment.

## Each release

Review the exact main commit, CI, security alerts, licenses, artwork, independent review and version code. Confirm the previous signer for every subsequent APK.

Run Experimental release from main with the reviewed SHA and the publication checkbox clear to test the unsigned build. For an expressly authorized publication, dispatch again with the checkbox selected. Review the commit, unsigned digest, workflow and environment request before approval. The signing job receives only the same-run unsigned artifact. A separate job verifies the signature and prepares the checksum and runtime SBOM. The workflow attests the APK digest. Check the signed digest, certificate, source and attestation before approving release-publication. That job verifies provenance and checks draft assets before making the pre-release public.

If interrupted after tag creation, stop and inspect the tag, draft, workflow run and artifact identities before recovery. Never move a published tag or replace an APK in place. Record the result and link the [device test](installation.md).

## Future distribution

Keep the same application ID, signing certificate and monotonic version codes across channels. For Google Play App Signing, arrange import of the existing app signing key via Google's supported transfer and use a separate upload key. Confirm the active certificate before distributing through Play. For F-Droid, evaluate reproducible builds with the developer signature. A different signing certificate prevents in-place updates between channels.
