# Project rules

Read the live base, owning issue and relevant files first. Keep each PR focused. Reserve direct pushes to main for the owner-authorized initial documentation bootstrap. Check the exact head, current base, required checks and review threads before an explicitly authorized squash merge. Recheck main afterwards. Never auto-merge.

Keep one native Android activity, zero permissions and zero external runtime dependencies. Preserve the package ID, signing identity, SDK floor and distribution channel. Keep credentials and private context out of the repository, logs and artifacts.

Use the project's pinned tools. Separate local, CI, emulator and physical evidence. Apply [contribution](CONTRIBUTING.md) and [security](SECURITY.md) rules. Require CodeRabbit on material changes and an independent exact-head security review for publication, permissions, supply-chain and licensing risks. Record review scope and unresolved evidence. A skipped check or review requires investigation.

Only the owner can authorize signing, tags and publication. Keep publication credentials in the protected release environment. Never supply them to PR jobs.
