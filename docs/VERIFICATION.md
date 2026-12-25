# Local verification record

## 2026-12-25

- Helper author observed incremental RED→GREEN cycles; details retained in the private project audit workspace rather than raw logs in this release.
- Parent independently reran `python -m unittest discover -s tests -p test_inspect_target.py -v`: nine tests passed on the available Linux container.
- Pi-Pocket/DeepSeek Flash independently reviewed the helper source and returned `passed: true`, no security concerns or logic errors. Suggestions were optional short-read accumulation and JSON errors; the documented error contract intentionally uses stderr/exit 2, and magic identification is best-effort.
- Documentation contract tests were exercised before completing missing release documents and failed for expected missing files, links and the old entry point; final results must be recorded after integration.
- CI workflow is prepared for Ubuntu, Windows and macOS with Python 3.10/3.13, read-only repository permissions, pinned actions and no stored checkout credentials. It is not a successful CI run or full native-tool verification. Actual runner architecture is printed rather than inferred from an OS label.

## Final integration checks — 2026-12-25

- Independent final reviewer returned `passed: true`, no security concerns or logic errors after reviewing core/platform/tool/workflow/helper/tests/CI. It suggested canonicalizing macOS test fixture paths; that change was applied without weakening helper path checks.
- Windows symlink-privilege-dependent tests are isolated and explicitly skip only when native error 1314 makes fixture creation unavailable; invalid-file tests still run.
- Parent aggregate run after fixture refinements: **16 tests passed, no skips**, using `python -B -m unittest discover -s tests -v` on Linux/Python 3.14.9. Python 3.10 grammar parsing passed for the helper and tests; this is not Python 3.10 runtime verification.
- Exact staged-content/reachable-history named-pattern scan found no matches across 27 index files and 15 historical blobs at the initial scan. Gitleaks was unavailable; this limited scanner is not proof that no secret exists. Final diff whitespace check passed after removing one extra blank line.
- Actual Linux smoke: existing `/usr/bin/x86_64-linux-gnu-readelf` identified as ELF; GNU readelf 2.44 independently reported ELF64 little-endian x86-64. No decompiler was installed or run. Core measured 11,624 UTF-8 bytes.

## Native CI and public-source verification — 2026-12-25

The public repository is a verified native fork of `aicodeking/leanrea`; remote SHA,
anonymous fresh clone, tracked-byte comparison, Git integrity and tests were checked.
The project has its own write-enabled deploy key; no credentials are committed.

Initial Windows CI identified two real defects. Git checkout converted skill line
endings to CRLF; `.gitattributes` now keeps text LF and a regression checks that rule.
Native benign-fixture diagnostics also showed Windows `lstat` ctime retaining creation
time while `fstat` ctime changed after a rewrite, with all other identity fields equal.
The fix excludes ctime only from Windows cross-API comparisons while preserving
same-descriptor mutation checks and POSIX ctime checks. Both new regression tests
were observed failing before the fix and passing after it. Pi-Pocket/DeepSeek Flash
independently reviewed that change and returned no concerns or logic errors.

The updated aggregate suite passes **19 tests, no skips**, locally. Six native jobs
at code revision `382dd8451fcd0f163f6264b7cd8bebb71cf760e3` also passed all 19:

| Host | Architecture | Python versions observed | Evidence |
|---|---|---|---|
| Ubuntu hosted Linux | x86-64 | 3.10.22, 3.13.18 | [3.10 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330397), [3.13 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330376) |
| Windows Server 2025 | AMD64 | 3.10, 3.13.17 | [3.10 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330091), [3.13 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330373) |
| macOS 15.8.3 | x86-64 | 3.10.22, 3.13.17 | [3.10 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330527), [3.13 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51711135412/job/159855330375) |

That parent run was superseded/cancelled because its Apple Silicon job stayed queued;
the six successful jobs are evidence, **not a claim that the parent workflow passed**.
The current required workflow covers Linux/Windows Server/Intel macOS on Python
3.10/3.13. Apple Silicon has a separate, explicitly availability-dependent manual
qualification workflow rather than silently declaring its queued job successful.

An earlier **16-test** revision passed on macOS 26.7.3 arm64/Python 3.13.17:
[initial arm64 job](https://github.com/bertodcruz/leanrea-plus/actions/runs/51710320352/job/159852683802).
Repeated current-suite ARM requests using documented macOS labels stayed queued
without an assigned runner during bounded waits; the cause was not established.
No current 19-test Apple Silicon pass is claimed. Check [required CI](https://github.com/bertodcruz/leanrea-plus/actions/workflows/checks.yml)
and [manual ARM qualification](https://github.com/bertodcruz/leanrea-plus/actions/workflows/apple-silicon.yml)
for subsequent exact revisions and outcomes. This separation is a disclosed coverage
limit, not removal of a failing test or evidence of ARM incompatibility.

Windows Server is not Windows 10/11 desktop validation. Neither helper/documentation
checks nor a platform's presence establish external decompiler or installed-agent
workflow correctness. Source archives and Git bundles are verified against their
exported commit; downloadable verification/checksum files identify the exact build.

## Zword runtime qualification — subsequent main-branch check, 2026-12-25

The [Zword runtime report](ZWORD_RUNTIME_TEST.md) records 27 real CLI invocations
and 28 asserted observations against known-source Linux ELF fixtures, including a
function whose names/debug info were stripped. Identification, native decompilation,
references, path handling, error cases, bounds and pagination worked within that
scope; original input hashes were unchanged. Default-store and extra private-state
writes, nested partial statuses and a DWARF naming collision are explicit limits.
Only fixture source and curated documentation are committed—not tool binaries,
compiled samples, keys, raw logs or analysis stores. This does not change the
historical v0.1.0 release assets or certify other tool platforms/formats. Ghidra was
not executed and retains its prior unverified status.

This record does not certify external tools or agent harnesses beyond explicitly scoped observations. No benchmark was performed.
