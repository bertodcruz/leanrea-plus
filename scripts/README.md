# Optional target inspector

The core skill does not require Python. This optional helper requires only Python
3.10+ and its standard library; no packages or external analysis tools are required.

From the repository root:

```sh
python3 -B scripts/inspect_target.py --pretty "/absolute/path/to/- sample ; name.bin"
python3 -B scripts/inspect_target.py "/absolute/path/to/sample.bin"
python3 -B -m unittest discover -s tests -p test_inspect_target.py -v
```

On Windows use `py -3 -B` in place of `python3 -B`. Pass the target as one argv
value, preferably an absolute path; quote it appropriately for your shell. Shell
metacharacters have no meaning inside the helper. Relative dash-prefixed paths
need `--` before the target. Paths containing `..` are deliberately rejected
rather than normalized past a potentially symlinked component.

## Output contract

Success: exit 0, one JSON object on stdout, empty stderr. `--pretty` only changes
JSON indentation. Errors: exit 2, diagnostic on stderr, no JSON or traceback.

Fields:

- `schema_version`: integer `1`.
- `path`: absolute normalized path; all existing symlink/reparse components are
  rejected, so successful paths need no symlink resolution.
- `size_bytes`: regular-file byte size from the opened file descriptor.
- `format`: magic-only identification: `ELF`, `PE/MZ (provisional)`,
  `Mach-O 32-bit big-endian`, `Mach-O 32-bit little-endian`, the corresponding
  `Mach-O 64-bit ...` values, `Mach-O fat 32-bit big-endian (provisional)`
  and corresponding little-endian/64-bit fat variants, `WASM`, `ZIP`, `SQLite`,
  or `unknown`.
- `tools`: boolean availability from `shutil.which` for exactly `file`, `strings`,
  `readelf`, `objdump`, `otool`, `dumpbin`, `zword`. Availability is not a version,
  compatibility, safety, or successful-execution check. Nothing is launched.

## Safety and limitations

The helper only stats the input path/components and opens the target read-only.
It makes one unbuffered read of at most 32 bytes. It never executes or imports the
target, extracts archives, parses full binary structures, hashes content, uses the
network, installs software, or creates working/output files. JSON goes only to
stdout. It does not use `TMPDIR`, even when that variable is empty or absent.
`-B` also suppresses Python bytecode caches during testing/imports.

Directories, missing paths, nonregular files, symlinks (including parent
components), and detected Windows reparse points are rejected. `O_NOFOLLOW` is
used when available; `O_NONBLOCK` prevents an unexpected FIFO replacement from
blocking where supported. Device/inode, mode, size, mtime and ctime are compared
before opening, after opening, and after reading. On Windows, cross-API comparisons
exclude ctime: observed native `lstat` and `fstat` values can use different semantics
after a write. Descriptor-to-descriptor ctime changes still cause rejection; POSIX
cross-API ctime comparisons remain enabled. Parent components are rechecked
before and after reading; the named target must still match the open descriptor.

These checks detect ordinary replacements and observed mutations, **not a secure
snapshot or a sandbox**. Parent checks are not atomic descriptor-relative walks;
a malicious concurrent parent swap can evade repeated path checks. In-place
changes restored between checks or filesystems with weak identity/timestamps can
also evade detection. Windows lacks portable stdlib `O_NOFOLLOW` protection;
reparse checks and stat comparisons cannot guarantee race-free traversal there.
Use a trusted, stable directory or an isolated, read-only copy for adversarial
inputs. Reads may update filesystem access-time metadata.

Signatures do not validate executable structure: MZ may be DOS rather than PE;
fat Mach-O magic can collide with Java class magic; containers and polyglots may
be misidentified. Empty/truncated/unrecognized inputs are `unknown` when no full
signature matches. Nothing here performs cryptanalysis.

Runtime checks include the available Linux container and native hosted Linux,
Windows Server 2025 and Intel macOS 15 helper/documentation suites. Exact versions
and run links are recorded in [verification](../docs/VERIFICATION.md). Windows
10/11 desktop behavior and the current suite on Apple Silicon remain unverified;
an earlier 16-test revision passed on native Apple Silicon. External analysis-tool
compatibility is not established by these helper tests.
