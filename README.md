# LeanREA+

A **modular, CLI-only reverse-engineering skill for AI agents**, focused on authorized software analysis, interoperability and documentation. LeanREA+ builds on [aicodeking/leanrea](https://github.com/aicodeking/leanrea) with an approximately **12 KB core**, progressively loaded platform/tool guidance, community fixes and evidence-focused reporting. It is **not a single-file distribution**.

**v0.1.0** — see [project status](PROJECT_STATUS.md) and [releases](https://github.com/bertodcruz/leanrea-plus/releases) for verification scope and downloads. No comparative speed, cost or token-efficiency claim is made.

## What it does

- Starts from format/architecture and inexpensive metadata before selective decompilation.
- Covers Electron/JavaScript, ELF/PE/Mach-O, Go/Rust, managed assemblies, Android and other formats with disclosed limits.
- Uses one portable [core skill](SKILL.md), loading only the relevant platform, tool and workflow guidance.
- Separates **seen**, **inferred** and **unknown** evidence.
- Provides optional standard-library Python target identification; the skill itself needs no Python runtime.

No MCP dependency, daemon, required database, telemetry, automatic installer, mandatory cloud service or required agent framework. Analysis tools remain separate optional installations. The skill is stateless by default; tools can write run-owned output only when the task authorizes it.

## Size and progressive loading

**Core size:** 11,624 bytes (11.6 KB / 11.4 KiB).

That measurement is for the root `SKILL.md` only—not the whole repository, all documentation or a measured token count. The core routes an agent to just the relevant modules:

- `platforms/`: native Linux, Windows PowerShell and macOS guidance.
- `tools/`: optional Zword and Ghidra interfaces, prerequisites and limitations.
- `workflows/`: focused Electron, native-analysis and evidence-reporting procedures.
- `scripts/`: an optional standard-library Python inspector; not a core requirement.

Human documentation, audit records and tests remain separate from the agent's normal task context. Install the whole tree so relative links work, but do not load every module at once. The original LeanREA's roughly 8 KB single-file description and benchmark results do **not** describe LeanREA+.

## Install manually

Clone the public repository, or obtain a reviewed source archive from its releases. Keep the **whole repository directory** together so relative module links resolve.

```sh
git clone https://github.com/bertodcruz/leanrea-plus.git
```

For a pinned installation, select a reviewed release tag or commit rather than assuming the moving `main` branch is immutable.

1. Review [SKILL.md](SKILL.md) and the authorization boundaries.
2. Place the complete folder in your agent's supported skill location, or point the agent at the root `SKILL.md` in its existing local checkout.
3. Ask the agent to read only the relevant linked modules.
4. Install optional analysis tools separately only if you want them; this project never installs them for you.

A model-independent prompt works without a skill manager:

```text
Read the local leanrea-plus/SKILL.md and follow its linked platform guidance.
Analyze my authorized local sample to identify its format and dependencies.
Do not execute it, install tools or modify the original. Cite evidence and unknowns.
```

Do not copy only the root file or only the legacy `leanrea/` folder: module paths would break. The [legacy entry](leanrea/SKILL.md) retains navigation for the old name, not guaranteed universal slash-command behavior. Agent-specific installation paths and discovery rules must be checked against the installed harness rather than guessed.

## Dependencies

| Task | Existing optional tools |
|---|---|
| Format/metadata | OS tools such as `file`, `readelf`, `otool`, `dumpbin`, or LLVM equivalents |
| Text/manifest search | ripgrep, jq or equivalent local tools |
| Native pseudocode | Supported installed Zword or Ghidra; see tool modules |
| Go build metadata | Go toolchain |
| Managed/Android/WASM | ilspycmd, jadx/apktool, WABT as applicable |
| Helper and offline checks | Python 3.10+ standard library |

Availability is not compatibility: check installed version/help and supported target format. Missing tools yield a fallback or explicit limitation, never a download or automatic installation. No tool is mandatory for unrelated tasks.

**Zword runtime check:** v0.2.4 was exercised on Linux x86-64 using benign ELF fixtures, including a nameless stripped function. Basic execution works, with partial-analysis and pseudocode-rendering caveats; see the [runtime report](docs/ZWORD_RUNTIME_TEST.md). This is not a Windows/macOS, all-format or compilable-C guarantee. Ghidra execution remains untested.

## Platform and agent compatibility

Dedicated native guidance exists for [Linux](platforms/linux.md), [Windows](platforms/windows.md) and [macOS](platforms/macos.md). **Guidance is not platform certification.** The helper/documentation suite has separate native-run evidence in [PROJECT_STATUS.md](PROJECT_STATUS.md). Hosted-runner checks do not certify every external tool, Windows 10/11 desktop behavior or a full agent workflow.

Hermes, Pi/Pi Durable, Claude Code, Codex, OpenCode, Cursor and other CLI-capable agents are design targets. They share one text definition, not separate implementations. Each harness's loading, relative-link access and tool behavior needs its own verification. Development participation by Hermes or Pi is not an end-to-end skill compatibility test.

## Use and validation

```sh
python3 scripts/inspect_target.py --pretty '/absolute/path/to/authorized sample'
python3 -m unittest discover -s tests -v
```

On Windows use the appropriate existing Python launcher, for example `py -3`, and native PowerShell quoting. The helper does not execute the target. Synthetic headers in tests are benign identification fixtures, not functional executables. Checks cover documentation structure, relative links, size budget and helper regressions; they do not certify a decompiler or all documented CLI recipes.

## Scope and safety

Only authorized analysis. No protection bypass, cryptanalysis, credential harvesting or unscoped live tracing. Analysis is static by default, and these instructions are **not a sandbox**. Unknown binaries and archive tools need appropriate isolation. See the core for evidence and stopping rules.

## Project documents

- [Project status and roadmap](PROJECT_STATUS.md)
- [Changelog](CHANGELOG.md) and [release notes](RELEASE_NOTES.md)
- [Community attribution](ATTRIBUTION.md)
- [Contributing](CONTRIBUTING.md)
- [Reporting workflow](workflows/reporting.md)
- [MIT license](LICENSE)

The original upstream skill is retained under `archive/upstream/` for attribution and comparison; the original README and benchmark material remain in Git history (local working archival copies are not release files). Their scripts and measurements are historical, not supported LeanREA+ tooling or results. Do not run historical scripts without an independent review.
