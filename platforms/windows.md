# Windows native guidance

Scope: Windows 10/11 using PowerShell. These are native PowerShell examples, not commands for WSL, Bash or cmd.exe. Windows functionality remains unverified until exercised on Windows; see the release matrix.

## Literal paths and executable invocation

```powershell
$Target = (Get-Item -LiteralPath '.\folder with spaces\sample.exe' -ErrorAction Stop).FullName
Get-Item -LiteralPath $Target | Select-Object FullName, Length
Get-Command dumpbin -ErrorAction SilentlyContinue
```

`-LiteralPath` prevents wildcard expansion in PowerShell filesystem operations. Invoke native commands using `&` with each argument separate; never use `Invoke-Expression`, a concatenated command string or a POSIX variable-assignment recipe.

If Visual Studio's existing developer environment provides `dumpbin`:

```powershell
& dumpbin /headers $Target
if ($LASTEXITCODE -ne 0) { throw 'dumpbin headers failed' }
& dumpbin /imports $Target
if ($LASTEXITCODE -ne 0) { throw 'dumpbin imports failed' }
```

Use existing `llvm-readobj --help` as an alternative; confirm supported PE/COFF flags before selecting them. `MZ` alone is only a DOS/PE candidate, not validated PE architecture. `.dll` does not imply managed .NET. Existing `ilspycmd` may inspect supported managed assemblies after help/version checks; NativeAOT is native code. An unavailable developer shell is a dependency limitation, not permission to install Visual Studio.

The optional Python helper can inspect magic bytes without invoking a target:

```powershell
py -3 scripts/inspect_target.py --pretty $Target
if ($LASTEXITCODE -ne 0) { throw 'inspection failed' }
```

Python is optional for the skill; use an existing interpreter and confirm its supported version. Absolute paths protect dash-leading basenames from option parsing. Python's generic `MZ` result is provisional.

## Temporary output

Prefer `[System.IO.Path]::GetTempPath()` and a unique name when output is authorized. The UUID avoids fixed shared names; stop on a collision/error.

```powershell
$Work = Join-Path ([System.IO.Path]::GetTempPath()) ('leanrea-plus-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $Work -ErrorAction Stop | Out-Null
```

The new directory inherits parent ACLs; it is not guaranteed private on every configuration. Choose/check an appropriate private parent for sensitive artifacts. Retain output by default. No recursive cleanup command is recommended as a first move.

## Compatibility traps

- PowerShell 5.1 and 7 differ, particularly native argument passing and text encodings. Record the actual version; do not claim both tested from one run.
- Unix `file`, `readelf`, `head`, `grep`, `mktemp` and POSIX pipelines are not guaranteed installed.
- `Get-Content` without deliberate encoding is not a binary header reader. Do not rewrite binary data through a text pipeline.
- Check `$LASTEXITCODE` immediately after a native tool. PowerShell cmdlet errors and native exit codes are different mechanisms.
- File sharing locks, reparse points and antivirus can prevent reads. Report the failure; do not disable protections.
- Long paths, case collisions and archive drive/UNC names require extractor-specific review, not a guessed replacement of slashes.

## Verification

Test on native Windows with the actual PowerShell version, spaces, dash-leading names, missing executables and unreadable input. Record the command's exit status and evidence. Linux unit tests are not Windows runtime verification; Windows CI validates only the checks it actually runs.
