# LeanREA+ Project Status

## Current Version

v0.1.0, 2026-12-25. Public native fork: [bertodcruz/leanrea-plus](https://github.com/bertodcruz/leanrea-plus), preserving the AICodeKing parent/history. Repository-specific write access and a fresh anonymous clone were verified. Release artifacts and exact CI outcomes are linked in the verification record; optional-tool/harness gaps remain explicit. No credentials are bundled.

## Main-branch documentation update — 2026-12-25

The README and GitHub About/description now describe the modular design and the measured 11,624-byte core (11.6 KB / 11.4 KiB), not an 8 KB single-file distribution. A new size-claim regression brings the main-branch suite to 20 tests. The v0.1.0 tag, release assets and their historical 19-test evidence remain unchanged.

## Zword runtime qualification — 2026-12-25

Zword 0.2.4 CLI execution was tested on Linux x86-64/glibc 2.41 using project-owned ELF fixtures: 27 invocations and 28 asserted observations, including named/nameless decompilation, references, error statuses, bounds, pagination and workspace writes. **Partial qualification:** the engine runs and recovers the known operations, but discovery/call inference can be partial and DWARF naming produced a reproducible invalid-C declaration. See [the runtime report](docs/ZWORD_RUNTIME_TEST.md). Original input bytes were unchanged. No global tool installation or service was added. Ghidra remains untested, as requested; Windows/macOS Zword execution and broader formats are not certified.

## Project Overview

CLI-only, agent-independent guidance for authorized software analysis, interoperability and documentation. Frozen foundation: AICodeKing LeanREA `09ba4aa0217f82cd880f855a60b877f59f39b22b`. Original MIT history/notice preserved. No tool/framework/service is silently installed.

## Design Principles

Reliability, capability, cross-platform compatibility, token efficiency, speed, maintainability, simplicity—in that order. One core with progressive loading. No MCP, mandatory background service, required database, cloud dependency or telemetry. Stateless skill by default; explicitly authorized analysis tools may create run-owned output and have their own persistence limits.

## Architectural Decisions

- Root `SKILL.md` is canonical; legacy `leanrea/SKILL.md` redirects to it. Install the complete tree.
- Platform/tool/workflow modules are loaded only when relevant.
- Optional Python inspector is justified by portable bounded format/dependency discovery without launching analysis tools. Core use requires no Python.
- Zword is preferred only for supported installed static tasks, with explicit store/state handling. Ghidra is optional fallback; analysis alone is not pseudocode export.
- No untested Java exporter, installer framework, privileged filesystem shim or live benchmark runner added.
- Community ideas independently consolidated; unrelated fork code/assets and frameworks excluded.

## Completed Work

- Available community histories audited and contributions assigned dispositions.
- Modular core and Windows/Linux/macOS guidance, Zword/Ghidra modules and targeted workflows written.
- Raw pipe, scratch cleanup, shell distinction, missing-tool, Electron unpacked adjacency and evidence-reporting issues addressed in guidance.
- Optional helper regression suite completed; parent independently reran it and added native Windows metadata regressions.
- Documentation/link/size/legacy-entry checks implemented; final aggregate result recorded in verification after integration.
- Native Linux ELF header inspection completed using an existing trusted host tool without executing the inspected target through the helper.
- Human documentation, attribution, roadmap, release notes and pinned offline CI prepared.

## Work in Progress

Independent final review passed with no security concerns or logic errors. After native Windows CI findings, LF checkout normalization and platform-specific metadata handling gained regression tests; Pi-Pocket independently approved the fix. The current local main-branch aggregate suite passes all 20 tests, no skips; the published v0.1.0 suite and native evidence remain 19 tests. Exact-index/reachable-history named-pattern scans found no matches; Gitleaks was unavailable and this limited scan is not a guarantee. Remaining work is broader external-tool, desktop-OS and harness qualification, not a claim that all such behavior is verified.

## Community Audit Status

[Audit](docs/COMMUNITY_AUDIT.md) and [tip ledger](docs/AUDIT_TIPS.md): 914 distinct fork records; 906 public ref queries succeeded, eight inaccessible after retries. All 64 advertised groups compared: 61 distinct peeled commits, 58 trees. Seven PRs and eight standalone issues reviewed; no PR merged in the snapshot. Independent derivatives and current REA/tool docs examined.

Coverage gaps: unavailable histories, unadvertised/private refs, non-atomic inventory/fetch timing, private communities and undiscovered derivatives. GitHub's 914-record/906-counter difference is numerically consistent with eight unavailable repos but its cause is unproven. Do not claim every possible community contribution was found.

## Known Issues

- GitHub CI exposed Windows LF-checkout and `lstat`/`fstat` ctime differences; both were reproduced and fixed. Native Windows Server checks pass for the helper/documentation scope, not Windows 10/11 desktop certification.
- Ghidra automated pseudocode export requires a real reviewed/tested script; none is shipped. Version-specific loader behavior remains unverified.
- Linux Zword smoke checks observed both store artifacts and private-state writes; a DWARF naming collision and partial analyses remain documented limits. Other platforms/formats and OS-enforced write containment still need qualification; see docs/ZWORD_RUNTIME_TEST.md.
- Helper path race checks are not a secure snapshot/sandbox; Windows lacks portable `O_NOFOLLOW` protection. See scripts/README.md.
- Original benchmark files are historical archive only and can contain obsolete/unsafe recipes. They are excluded from the lean install bundle; original history preserves provenance.

## Compatibility Matrix

| Platform | Status | Actual evidence |
|---|---|---|
| Linux x86-64 | Partial | Python 3.10/3.13 native hosted CI: 19 tests; local Python 3.14.9 suite and ELF smoke; not every external CLI |
| Windows 10/11 desktop | Unverified | Native PowerShell guidance; hosted Server tests are not desktop certification |
| Windows Server 2025 x86-64 | Partial | Native hosted CI with Python 3.10/3.13: 19 tests |
| macOS Intel | Partial | macOS 15.8.3 x86-64 hosted CI with Python 3.10/3.13: 19 tests |
| macOS Apple Silicon | Partial | Earlier 16-test revision passed on macOS 26.7.3 arm64; current 19-test qualification remains pending runner availability |

| Agent | Status |
|---|---|
| Hermes Agent | Development host exercised; end-to-end installed-skill workflow unverified |
| Pi Agent / Pi-Pocket | Native CLI bounded development reviews passed with DeepSeek Flash; installed-skill workflow unverified |
| Pi Durable browser harness | Unverified |
| Claude Code, Codex, OpenCode, Cursor | Portable text design targets; end-to-end loading/tool behavior unverified |
| Other CLI-capable agents | Unverified |

No platform/harness becomes Verified merely because documentation exists. Optional-tool supported packages are not LeanREA+ runtime certification.

## Testing Status

See [verification record](docs/VERIFICATION.md). The main-branch aggregate suite has 20 tests; published v0.1.0 and its recorded native checks have 19. Benign signature/path/error/missing-tool fixtures, bounded reads, mutation checks, temporary-environment behavior and documentation regressions are covered. Native CI runs record OS/architecture/Python separately; a hosted Server runner is not Windows desktop certification, and offline checks do not validate external decompilers or complete agent workflows.

## Deferred Improvements

Broader decompiler-format/platform, agent and desktop-OS qualification, a targeted Ghidra exporter if justified, optional mobile deep workflows, non-Tier-1 platforms, vendor installation adapters and comparative benchmarking. No deferred item is presented as delivered.

## Benchmark Plan

Future matched REA/LeanREA/LeanREA+ runs must record target correctness keys, environment, versions, model/context policy, repetitions, time/tokens/cost/resources and failures. Preserve unknown usage rather than substituting zero. Historical upstream measurements are not LeanREA+ results.

## Technical Debt

Documentation syntax checks are deliberately limited rather than a full Markdown parser; external links are dated sources, not continuously checked. Native platform and third-party runtime gaps remain. No guaranteed hard cost-metering integration exists; development uses bounded assignments and pragmatic existing subscriptions/APIs.

## Next Steps

1. Retain reviewed source/history, release artifacts and checksum/restore evidence.
2. Keep future upstream synchronization manual and reviewed; use only the project-specific deploy key for pushes.
3. Verify exact remote SHA, CI and release assets after every publication.
4. Expand native desktop, decompiler and harness tests as environments become available; update exact labels.

## Development Roadmap

- v0.1.0: community consolidation, modular guidance, initial cross-platform/Zword documentation.
- v0.2.0: compatibility refinements and expanded qualification.
- v0.3.0: comparative benchmarks with evidence-backed optimization.
- v1.0.0: stable verified release. Later versions remain provisional.
