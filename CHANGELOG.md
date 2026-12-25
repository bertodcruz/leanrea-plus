# Changelog

## Unreleased — runtime qualification and documentation, 2026-12-25

- Execute official checksum-verified Zword v0.2.4 on benign Linux ELF fixtures: 27 CLI invocations and 28 asserted observations, including genuine name-stripped address-based decompilation; original inputs unchanged.
- Add the fixture source and a scoped runtime report; document nested partial states, successful exits for missing/unsupported inspections, private-state writes and a reproduced DWARF naming collision. No downloaded tool, compiled target, raw log or store is bundled; Ghidra was not tested.

- Align the README and GitHub About/description with the modular LeanREA+ design, measured 11,624-byte core and optional platform/tool/workflow guidance.
- Distinguish core bytes from total repository size, token usage and the original upstream 8 KB/benchmark claims.
- Add a README-size regression check so future core changes require an updated measurement; local suite now has 20 tests.
- Preserve the published v0.1.0 tag and release assets unchanged; their recorded suite remains 19 tests.

## 0.1.0 — 2026-12-25

### Added

- One portable CLI-only core with progressively loaded Windows/Linux/macOS, Zword/Ghidra and targeted workflow modules.
- Public community-history audit, 64-tip disposition ledger and source attribution, including explicit inaccessible-repository coverage gaps.
- Optional Python 3.10+ standard-library target inspector with bounded reads, literal argv handling, symlink/reparse checks and JSON results.
- Benign regression fixtures, documentation/link/core-size checks and pinned offline CI workflow.
- Separate installation, contribution, status, release and verification documentation.

### Changed

- Replaced raw-table escaped shell pipes with fenced examples and module routing.
- Replaced fixed scratch/pre-delete recipes and implicit installs with run-owned output and explicit missing-tool behavior.
- Separated native PowerShell, Linux and macOS assumptions; corrected stripped-Go and version-sensitive bytecode claims.
- Preserved Electron adjacent unpacked files; clarified archive safety and live SQLite snapshot consistency.
- Corrected Ghidra's missing-exporter assumption and Zword's default persistent-state mismatch.
- Preserved the old `leanrea` entry as navigation to the canonical root; whole-repository installation is now required.
- Moved original benchmark material to historical archive; it is not supported active tooling and its numbers are not LeanREA+ claims.

### Verification and limitations

- Public native fork and repository-scoped deploy key established; source preserved and anonymous-clone restoration verified.
- Native CI exposed and reproduced Windows LF-checkout and `stat`/`fstat` ctime issues; fixed with regression tests and independent Pi-Pocket review.
- The 19-test helper/documentation suite passes Linux, Windows Server and Intel macOS checks on Python 3.10/3.13. Current Apple Silicon qualification remains availability-dependent and separate; earlier 16-test arm64 evidence is not mislabeled as the current-suite pass.
- External decompilers, Windows desktop and end-to-end harness behavior are not certified; no untested Java exporter is shipped.
- Comparative performance/token benchmarks are deferred. See PROJECT_STATUS.md for exact test evidence and remaining gates.
