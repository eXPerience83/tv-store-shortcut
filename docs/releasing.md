# Experimental publication

## One-time setup by the owner

Use a trusted local machine with a JDK and a private directory outside the repository. Generate one exclusive, persistent signing identity. Let keytool prompt for the password and store it in a password manager.

```sh
umask 077
keytool -genkeypair -storetype PKCS12 -keystore tv-store-shortcut.p12 \
  -alias tv-store-shortcut -keyalg RSA -keysize 4096 -validity 12784
keytool -list -v -keystore tv-store-shortcut.p12 -alias tv-store-shortcut
```

Use a public project name for the certificate identity. Make an independently encrypted backup under owner custody outside GitHub. Test restoration in a separate location and compare the SHA-256 fingerprint. Keep the password separately. Record the public certificate fingerprint alone as 64 lowercase hexadecimal characters in release/certificate.sha256 via a reviewed PR. Never commit the keystore or password.

Check the protected release-signing environment. Only main may deploy, the owner must review and admin bypass must be disabled. The owner can approve their own dispatch. Verify the approved workflow before populating the environment. Store the base64-encoded PKCS12 as ANDROID_KEYSTORE_BASE64 and the password as ANDROID_KEYSTORE_PASSWORD. Use the private GitHub settings form or a local GitHub CLI with values supplied via standard input. Base64 is reversible. Keep credentials out of chat, issue text, shell history, PRs and logs.

## Each release

Review the exact main commit, CI, security alerts, licenses, artwork, independent review and version code. Use a disposable key and isolated test procedure to exercise signing and rejection paths before adding real credentials. Confirm the previous signer for every subsequent APK.

Run Experimental release from main with the reviewed SHA and the publication checkbox clear to test the unsigned build. For an expressly authorized publication, dispatch again with the checkbox selected. Review the commit, unsigned digest, workflow and environment request before approval. The signing job receives only the same-run unsigned artifact. A separate job verifies the signature and prepares the checksum and runtime SBOM. The workflow attests the APK digest, verifies provenance and checks the draft assets before making the pre-release public.

If interrupted after tag creation, stop and inspect the tag, draft, workflow run and artifact identities before recovery. Never move a published tag or replace an APK in place. Record the result and link the [device test](installation.md).

## Future distribution

Keep the same application ID, signing certificate and monotonic version codes across channels. For Google Play App Signing, arrange import of the existing app signing key via Google's supported transfer and use a separate upload key. Confirm the active certificate before distributing through Play. For F-Droid, evaluate reproducible builds with the developer signature. A different signing certificate prevents in-place updates between channels.
