# LeanREA+ v0.1.0 release notes

**Status: local release candidate; not a published GitHub release.**

LeanREA+ keeps LeanREA's direct-CLI approach while separating platform/tool detail from the core and making evidence, dependency failures and workspace behavior explicit. No MCP, required database, service, cloud provider or framework is added. Optional tools are never automatically installed.

## Highlights

- Progressive core, native platform guidance, targeted Electron/native/reporting workflows.
- Dated Zword v0.2.4 and Ghidra 12.2 interface guidance with state/prerequisite/export limitations.
- Optional bounded, read-only target identifier and benign regression tests.
- Reviewed community contributions with per-tip provenance and dispositions.

## Migration

Keep the entire repository directory together. The new canonical skill is root `SKILL.md`, named `leanrea-plus`. The old `leanrea/SKILL.md` is a compatibility navigation entry; copying only that old directory no longer installs the skill. Harness-specific slash-command behavior is not universally verified. No automatic migration or installer runs.

## Verification boundary

Linux container helper tests and a real existing ELF header inspection were exercised. Native Windows/macOS, external Zword/Ghidra and end-to-end agent harness compatibility are not certified. CI is prepared, not run remotely. Pseudocode is inferred semantics, never a guaranteed reconstruction of original source. See [status](PROJECT_STATUS.md), [verification](docs/VERIFICATION.md) and [audit](docs/COMMUNITY_AUDIT.md).

## Known gaps

Eight fork histories were inaccessible; GitHub's 914-record/906-counter discrepancy remains unresolved. No new benchmarks, Ghidra Java pseudocode exporter or automatic tool installer is shipped. Publishing needs a separately authorized new GitHub fork; the existing widget deploy key does not grant this access.

MIT license and original upstream attribution are preserved. Optional third-party tools retain their own licenses. No private target files, API keys, unrelated fork binaries or raw audit outputs belong in release assets.
