# Ghidra: optional headless fallback

**Reference:** [Ghidra 12.2](https://github.com/NationalSecurityAgency/ghidra/tree/Ghidra_12.2_build), official documentation/source inspected 2026-12-25. **No LeanREA+ runtime decompiler verification.** Use CLI/headless only in this skill; a separately authorized human GUI review is optional, never required or launched automatically.

## Prerequisites

Use an existing official extracted release and supported **64-bit JDK 25 for 12.2**. Older releases differ; do not reuse historical JDK requirements blindly. Confirm installed version/help and native decompiler availability. The 12.2 [Getting Started guide](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/GhidraDocs/GettingStarted.md) identifies user-built native-component requirements for macOS Intel/ARM64 and Linux ARM64. A Java launcher starting is not proof that native decompilation works.

No automatic JDK/build-tool/Python/PyGhidra installation. An optional Java-script workflow does not require PyGhidra. If prerequisites are missing, return platform inventory and a disclosed limit. Ghidra is not mandatory for unrelated tasks.

## Analysis-only CLI

Read the installed [headless reference](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/Ghidra/RuntimeScripts/support/analyzeHeadlessREADME.md) before use. This POSIX example is source-documented, not a runtime-tested LeanREA+ recipe. Define an existing Ghidra installation, authorized target and fresh private writable run directory first:

```sh
"$GHIDRA_HOME/support/analyzeHeadless" "$RUN/projects" LeanREA_Run \
  -import "$TARGET" -readOnly \
  -analysisTimeoutPerFile 60 -max-cpu 1 \
  -log "$RUN/analysis.log" -scriptlog "$RUN/scripts.log"
```

Create the run-owned project-location parent deliberately. On Windows invoke `support\analyzeHeadless.bat` using PowerShell's call operator and separate arguments; do not translate POSIX assignments verbatim. Quote paths containing spaces and use absolute target paths.

`-readOnly` prevents saving imported programs and a newly created import project is implicitly deleted, but **does not prevent logs/caches or arbitrary script side effects**. It is not a zero-write mode or sandbox. `-deleteProject` only removes a project created in that import session; it is not general cleanup of existing projects. Never use overwrite/deletion/server-commit flags as defaults.

`-import` accepts filesystem inputs; `-process` refers to a program already in a project. They are mutually exclusive. Use neither uncontrolled recursive imports nor another person's open project. An analysis timeout may still permit post-scripts to run, so it is not a total deadline or proof of complete analysis. Apply an external overall deadline and inspect the outcome/logs.

## Pseudocode export limitation

Headless import/analysis **does not automatically emit C pseudocode**. No stock script with the exact names `DecompileAll.java`, `Decompile.java` or `ExportDecompiled.java` was found in the inspected 12.2 tree. Do not invoke one merely because it appears in an upstream example. `ExportProgramScript.java` exports binary bytes, not decompiled C.

For a separately supplied, reviewed and tested script, headless uses:

```text
-scriptPath ACTUAL_SCRIPT_DIRECTORY -postScript ACTUAL_SCRIPT_BASENAME ARGUMENTS
```

Use the basename with extension and supply its directory separately. Script-path lists are semicolon-separated even on Unix and must be quoted. The helper must handle cancellation/partial analysis, bounded function/output selection, UTF-8, no-clobber output and explicit success/failure counts. LeanREA+ v0.1.0 does **not** ship an untested Java exporter; automated Ghidra pseudocode export remains a documented limitation. Use an already verified user script only within its documented contract.

The community `-loader-libraryLoadDepth 0` observation concerns Ghidra 12.1.4 and particular loaders. Check installed loader options and imported-program count before applying it; do not claim universal behavior. Processor/compiler IDs must come from the installed language definitions, not a guessed ABI.

## Verification and license

Before a Verified label: check installed Ghidra/JDK/native components, run an authorized benign import, inspect logs/exit status, confirm analysis completeness and actual filesystem effects, and separately test any exporter against known function evidence. No such runtime pass is claimed here. Native platform coverage is tracked separately.

Ghidra is Apache-2.0 with separately licensed components. No tool binaries, third-party scripts or framework are bundled. Source: [12.2 README](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/README.md), headless reference above and [DecompInterface API](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/Ghidra/Features/Decompiler/src/main/java/ghidra/app/decompiler/DecompInterface.java).
