# Linux native guidance

Scope: Linux with a declared shell, preferably POSIX `sh` for these examples. Do not assume GNU options exist on macOS or PowerShell. These recipes describe Linux tooling; release status records the environment actually tested.

## Identify and inventory

Resolve a dash-leading name to an absolute path. Set the path yourself; do not interpolate untrusted text into a shell program.

```sh
TARGET='/absolute/path/with spaces/sample'
command -v file
file -b -- "$TARGET"
```

If `file` is unavailable, the optional Python helper provides bounded magic-byte inspection. It does not fully validate formats. Check `readelf --help` before use; only use it for ELF.

```sh
command -v readelf
readelf -hW -- "$TARGET"
readelf -lW -- "$TARGET"
readelf -dW -- "$TARGET"
```

Request sections only when needed: `readelf -SW`. Dynamic exports: an existing GNU `nm -D --defined-only -- "$TARGET"`; missing dynamic symbols does not establish that no functionality exists. Check the installed version and supported options first. Run probes separately so a later command cannot hide an earlier error.

For a bounded search, use an existing ripgrep installation and fixed strings when appropriate:

```sh
rg -n -F -m 20 -- 'feature-name' '/absolute/extracted tree'
```

Use `-uu` only for the authorized extracted tree when hidden/ignored bundler files are relevant. A per-file match cap is not a global output cap; cap file count and read a saved result in slices for large trees. Printable strings are hints, not execution evidence. Never pass arbitrary symbols to a shell string.

## Workspace

With authorized extraction, first check `mktemp` help and choose an existing private parent. This form is used by GNU and common BSD implementations, not guaranteed on every Unix:

```sh
WORK=$(mktemp -d "${TMPDIR:-/tmp}/leanrea-plus.XXXXXXXX") || exit 1
printf '%s\n' "$WORK"
```

An unset or empty `TMPDIR` falls back to the OS convention; a nonempty invalid parent must fail, not be created implicitly. This is an analysis workspace, not a sandbox. Do not put the input inside a directory scheduled for cleanup. Retain output by default; never recursively delete an unverified variable. No fixed extraction path or reuse based only on directory existence.

## Missing tools and failures

Use `command -v` for availability; separately confirm supported formats/options with help/version. Missing tool: choose the documented fallback or report unknown. No `npx -y`, package-manager call or download is part of analysis. A failed `readelf` is a failed probe, not proof of a non-ELF file. Distinguish zero matches from exit status 2/error. Avoid parsing human-localized error strings as success indicators.

## Verification

Record Linux distribution, architecture, shell and actual tool versions. Test paths with spaces and literal punctuation; absolute paths avoid option-like basenames. Native Windows/macOS checks are separate. Run `python3 -m unittest discover -s tests -v` only in this repository's trusted test tree; it does not execute analyzed binaries.
