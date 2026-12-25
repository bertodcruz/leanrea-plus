# LeanREA+ v0.1.0 release notes

**Version: v0.1.0.** Public source and release downloads: [bertodcruz/leanrea-plus](https://github.com/bertodcruz/leanrea-plus).

LeanREA+ keeps LeanREA's direct-CLI approach while separating platform/tool detail from the core and making evidence, dependency failures and workspace behavior explicit. No MCP, required database, service, cloud provider or framework is added. Optional tools are never automatically installed.

## Highlights

- Progressive core, native platform guidance, targeted Electron/native/reporting workflows.
- Dated Zword v0.2.4 and Ghidra 12.2 interface guidance with state/prerequisite/export limitations.
- Optional bounded, read-only target identifier and benign regression tests.
- Reviewed community contributions with per-tip provenance and dispositions.

## Migration

Keep the entire repository directory together. The new canonical skill is root `SKILL.md`, named `leanrea-plus`. The old `leanrea/SKILL.md` is a compatibility navigation entry; copying only that old directory no longer installs the skill. Harness-specific slash-command behavior is not universally verified. No automatic migration or installer runs.

## Verification boundary

Linux container helper tests and a real existing ELF header inspection were exercised. Native CI checks qualify the documentation/optional-helper scope only; exact environments and outcomes are recorded in [verification](docs/VERIFICATION.md). External Zword/Ghidra execution, Windows 10/11 desktop behavior and end-to-end agent harness compatibility are not certified. Pseudocode is inferred semantics, never guaranteed original source. See [status](PROJECT_STATUS.md) and [audit](docs/COMMUNITY_AUDIT.md).

## Known gaps

Eight fork histories were inaccessible; GitHub's 914-record/906-counter discrepancy remains unresolved. No new benchmarks, Ghidra Java pseudocode exporter or automatic tool installer is shipped. The public native fork preserves upstream history, and future pushes use a dedicated project deploy key rather than the unrelated widget key.

MIT license and original upstream attribution are preserved. Optional third-party tools retain their own licenses. No private target files, API keys, unrelated fork binaries or raw audit outputs belong in release assets.
