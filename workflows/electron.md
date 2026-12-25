# Electron static feature tracing

Read after the core skill and the host platform module. Scope: authorized local copies. Do not launch the application or execute its JavaScript as part of static inspection.

## Preserve packaging

Locate `app.asar` without assuming a macOS bundle layout on Windows/Linux. Preserve `app.asar.unpacked` adjacent to its archive if present: ASAR entries can refer to files there. Copying the archive alone can cause missing-file errors. Preserve metadata needed to identify the build; do not copy unrelated user profiles or credentials.

Check an existing ASAR CLI's help and version. The installed command might be `asar`; the npm package is `@electron/asar`. Do not use `npx -y` or another command that fetches or installs code. If absent, explain the requirement and stop extraction or use already available metadata. The user may choose installation separately.

Before extraction, inspect entry names and the chosen extractor's path/link protections. A private workspace does not by itself prevent traversal or resource exhaustion. Use isolated analysis for untrusted archives, bound expanded size, and never overwrite existing output. Only use the following shape if `asar --help` confirms the installed syntax and extraction is authorized:

```text
asar list ABSOLUTE_ARCHIVE
asar extract ABSOLUTE_ARCHIVE NEW_RUN_OWNED_DIRECTORY
```

The uppercase words are arguments to substitute and quote using the host shell. Successful extraction is not proof that every unpacked reference exists; inspect diagnostics and required adjacent paths.

## Trace the boundary inward

1. Read only the manifest fields needed: name, version and main entry.
2. Search the authorized extracted tree including hidden bundler output. With existing ripgrep, use `-uu`, a file/output bound and fixed strings for initial needles.
3. Follow preload and `contextBridge.exposeInMainWorld` to renderer-facing APIs.
4. Find the corresponding `ipcRenderer.invoke`/`send` and `ipcMain.handle`/`on` registration. Include wrappers; an IPC-looking string alone is not registration evidence.
5. Follow the main-process caller to the native addon boundary if relevant. Route `.node` files by actual binary format/architecture.
6. Read bounded source neighborhoods; never paste whole minified bundles into model context. Source maps are optional and may be absent, stale or refer to unavailable source.

Keep literal shell pipes and regex alternation out of Markdown tables. For example, this fence preserves the intended regex rather than requiring table escapes:

```sh
rg -uu -n -m 20 -- 'ipcMain\.(handle|on)|ipcRenderer\.(invoke|send)' '/absolute/extracted tree'
```

This is POSIX quoting; use the Windows module for native PowerShell invocation. A per-file bound is not a total bound. Save/read slices when many files match.

## Report

Give the entry point, renderer/preload/main/native chain, relevant IPC names, source locations and unresolved branches. Label static flow inferred where execution was not observed. Missing source maps, packed code and unsupported bytecode are limits, not reasons to invent source. Do not disable fuses, signing or other protections to improve observability.
