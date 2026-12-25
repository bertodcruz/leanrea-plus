# macOS native guidance

Scope: macOS Intel and Apple Silicon. Record which architecture and shell actually ran. Do not transfer Linux/GNU options blindly to BSD tools; neither architecture is verified merely because the other is documented.

## First inventory

Use an absolute, quoted path and separate commands. These are shell examples for `sh`/zsh-compatible syntax, not PowerShell.

```sh
TARGET='/absolute/path with spaces/sample'
command -v file
file -b "$TARGET"
command -v lipo
lipo -info "$TARGET"
```

`file` is format detection, not a security verdict. Only apply Mach-O tools to the appropriate target. Check developer-tool availability/version without triggering installation. `xcrun` may request Command Line Tools; do not authorize an installation automatically.

For a universal Mach-O, choose the architecture answering the question. Do not interpret a mixed-architecture listing as one address space. Existing `otool` supports architecture selection:

```sh
otool -arch arm64 -L "$TARGET"
otool -arch arm64 -l "$TARGET"
otool -arch arm64 -ov "$TARGET"
```

Substitute `x86_64` only when that slice exists. Confirm options in local help. `-ov` can expose Objective-C metadata when ordinary symbol listings are stripped; absence of ordinary names is not absence of classes. Use existing `nm` to inspect symbols after checking its platform-specific options. Optional `xcrun dyld_info` also varies by Xcode version; verify local help first.

If disassembly is necessary, save only the chosen architecture's output into a run-owned workspace, then read a bounded function slice. Record image base and whether reported addresses belong to the original fat file or a selected slice. Decompiler pseudocode remains inferred semantics.

## Applications and metadata

An application bundle may contain `Contents/Resources/app.asar`, but Electron packaging can differ. Read the [Electron workflow](../workflows/electron.md) before extraction and preserve adjacent unpacked files. `plutil -p` can inspect an authorized copy of a plist; do not dump unrelated privacy records or secrets. `codesign` inspection is metadata reading, not bypassing signing or a suggestion to re-sign software.

`cp -c` is APFS/macOS-specific, can fail and is not a universal copying command. Prefer an ordinary verified copy for small fixtures. If cloning/reflinking is used, verify source/destination and command result; never infer support from OS name alone.

## Workspace and dependencies

A unique directory under the existing private `$TMPDIR` is appropriate for authorized output. Use a documented `mktemp -d` template; fall back to the OS temporary convention only when `TMPDIR` is unset/empty. Stop on missing parent/permission errors. Do not reuse fixed `re/asar` paths or pre-delete directories.

No Homebrew or `npx` installation is part of analysis. Missing Xcode CLI tools, Ghidra or Zword should produce fallback guidance or an explicit unknown. Use static metadata when decompilation is unavailable; do not claim original source recovery.

## Verification

Record OS version, Intel/Apple Silicon host, selected target architecture, shell and tool version. Test thin/fat input and paths with spaces/dash-leading names. Testing an x86_64 target on Apple Silicon does not by itself establish Intel-native host support. Runtime tracing, debugger attachment and debug-server exposure need separately scoped authorization and are not this static workflow's default.
