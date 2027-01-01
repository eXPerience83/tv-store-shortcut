#!/usr/bin/env bash
set -euo pipefail

curl -fsSL https://dl.google.com/android/repository/commandlinetools-linux-17093898_latest.zip -o "$RUNNER_TEMP/cli.zip"
echo "c71a5ad028f8cd0ed744b0876beb0007f93d082a7ba3e215685bb2b6420da9d3  $RUNNER_TEMP/cli.zip" | sha256sum -c
unzip -q "$RUNNER_TEMP/cli.zip" -d "$RUNNER_TEMP"
# apkanalyzer resolves its SDK root from the versioned cmdline-tools directory.
cli="$RUNNER_TEMP/sdk/cmdline-tools/24.0"
mkdir -p "$(dirname "$cli")"
ln -s "$ANDROID_HOME/build-tools" "$RUNNER_TEMP/sdk/build-tools"
mv -T "$RUNNER_TEMP/cmdline-tools" "$cli"
echo "$cli/bin" >> "$GITHUB_PATH"
