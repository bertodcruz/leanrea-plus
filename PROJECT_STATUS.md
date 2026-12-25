# LeanREA+ Project Status

## Current Version

v0.1.0 local release candidate, 2026-12-25. **Not a public GitHub release.** Public native fork, push and remote CI are blocked on new-repository authorization. No project credentials are bundled.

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
- Optional helper and nine regression tests completed; parent independently reran the suite.
- Documentation/link/size/legacy-entry checks implemented; final aggregate result recorded in verification after integration.
- Native Linux ELF header inspection completed using an existing trusted host tool without executing the inspected target through the helper.
- Human documentation, attribution, roadmap, release notes and pinned offline CI prepared.

## Work in Progress

Independent final review passed with no security concerns or logic errors. The aggregate Linux suite passes all 16 tests with no skips; fixture-only portability refinements were applied after the review. Exact staged-content and reachable-history named-pattern scans found no matches (27 index files, 15 historical blobs at the initial scan); Gitleaks is unavailable, and this limited scan is not a guarantee. Public publication, remote CI and broader runtime qualification remain separate gates. Export verification is recorded alongside the produced artifacts.

## Community Audit Status

[Audit](docs/COMMUNITY_AUDIT.md) and [tip ledger](docs/AUDIT_TIPS.md): 914 distinct fork records; 906 public ref queries succeeded, eight inaccessible after retries. All 64 advertised groups compared: 61 distinct peeled commits, 58 trees. Seven PRs and eight standalone issues reviewed; no PR merged in the snapshot. Independent derivatives and current REA/tool docs examined.

Coverage gaps: unavailable histories, unadvertised/private refs, non-atomic inventory/fetch timing, private communities and undiscovered derivatives. GitHub's 914-record/906-counter difference is numerically consistent with eight unavailable repos but its cause is unproven. Do not claim every possible community contribution was found.

## Known Issues

- Existing deploy key is widget-repository-specific; no new-fork creation credential is available. Saved GitHub web login was rejected once; no retries/recovery attempted.
- Ghidra automated pseudocode export requires a real reviewed/tested script; none is shipped. Version-specific loader behavior remains unverified.
- Zword state containment, runtime results and tool/platform minimum-version details need actual host testing.
- Helper path race checks are not a secure snapshot/sandbox; Windows lacks portable `O_NOFOLLOW` protection. See scripts/README.md.
- Original benchmark files are historical archive only and can contain obsolete/unsafe recipes. They are excluded from the lean install bundle; original history preserves provenance.

## Compatibility Matrix

| Platform | Status | Actual evidence |
|---|---|---|
| Linux x86-64 | Partial | Available Linux container, Python 3.14.9 helper suite and existing ELF header smoke test; not every external CLI |
| Windows 10/11 | Unverified | Native PowerShell guidance and CI prepared; no native run |
| macOS Intel | Unverified | Native guidance; no native run |
| macOS Apple Silicon | Unverified | Native guidance; no native run |

| Agent | Status |
|---|---|
| Hermes Agent | Development host exercised; end-to-end installed-skill workflow unverified |
| Pi Agent / Pi-Pocket | Native CLI bounded development reviews passed with DeepSeek Flash; installed-skill workflow unverified |
| Pi Durable browser harness | Unverified |
| Claude Code, Codex, OpenCode, Cursor | Portable text design targets; end-to-end loading/tool behavior unverified |
| Other CLI-capable agents | Unverified |

No platform/harness becomes Verified merely because documentation exists. Optional-tool supported packages are not LeanREA+ runtime certification.

## Testing Status

See [verification record](docs/VERIFICATION.md). Benign signature/path/error/missing-tool fixtures, bounded reads, mutation checks, temporary-environment behavior and documentation regressions are covered by offline tests. Python 3.10+ syntax is a design/check target, not a local Python 3.10 execution pass. CI covers Python 3.10/3.13 only when actually run.

## Deferred Improvements

Real decompiler/agent/OS qualification, a targeted Ghidra exporter if justified, optional mobile deep workflows, non-Tier-1 platforms, vendor installation adapters and comparative benchmarking. No deferred item is presented as delivered.

## Benchmark Plan

Future matched REA/LeanREA/LeanREA+ runs must record target correctness keys, environment, versions, model/context policy, repetitions, time/tokens/cost/resources and failures. Preserve unknown usage rather than substituting zero. Historical upstream measurements are not LeanREA+ results.

## Technical Debt

Documentation syntax checks are deliberately limited rather than a full Markdown parser; external links are dated sources, not continuously checked. Native platform and third-party runtime gaps remain. No guaranteed hard cost-metering integration exists; development uses bounded assignments and pragmatic existing subscriptions/APIs.

## Next Steps

1. Preserve reviewed local source/history and export reproducible release-candidate artifacts; verify restoration from the exported history separately.
2. Establish authorized public native fork `bertodcruz/leanrea-plus`, repository-scoped write access and push only reviewed files/history.
3. Verify remote SHA, fresh clone recovery, CI and release metadata before claiming publication.
4. Run native platform and optional decompiler/harness tests as environments become available; update exact labels.

## Development Roadmap

- v0.1.0: community consolidation, modular guidance, initial cross-platform/Zword documentation.
- v0.2.0: compatibility refinements and expanded qualification.
- v0.3.0: comparative benchmarks with evidence-backed optimization.
- v1.0.0: stable verified release. Later versions remain provisional.
