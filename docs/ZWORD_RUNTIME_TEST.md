# Zword runtime qualification — 2026-12-25

## Verdict: PARTIAL — basic Linux ELF execution validated

**Zword runs and performs the documented static-analysis workflow on the tested Linux host.** Identification, known-function decompilation, caller/string lookup and bounded error/pagination behavior were exercised. This is not a whole-engine, whole-program or cross-platform correctness certification. A real rendering defect and partial-analysis conditions were retained rather than hidden.

Ghidra was not installed or executed. Its runtime status is unchanged; similarity to REA does not establish a new test result.

## Version, provenance and setup

- Engine: `zword 0.2.4 (commit 69f50a754054, x86_64-unknown-linux-gnu)`.
- Official release: [sai2fast/zword v0.2.4](https://github.com/sai2fast/zword/releases/tag/v0.2.4).
- Asset: `zword-v0.2.4-x86_64-unknown-linux-gnu.tar.gz`, 36,337,704 bytes.
- Archive SHA-256: `fc0be176b38b44ad92f2dbb2c28f6dd021b75d61ebed87bec10da95458811e1c`; matched both official `SHA256SUMS` and GitHub's asset digest. These are publisher checksums, not an independently verified signature.
- Host: Linux x86-64, kernel `7.0.14-8-pve`, glibc 2.41; compiler GCC 14.2.0.
- Only the CLI executable was extracted into a private temporary workspace. No global installation, MCP/GUI process, service or automatic project installer was introduced.
- Credentials were not passed to the engine. HOME, XDG paths, temporary output and `ZWORD_STATE_DIR` were redirected into the private run directory. Processes had CPU/memory/file-size limits and external wall-clock deadlines.

The namespace-isolation probe was denied by the container, and no syscall write trace was available. This was **not an OS sandbox** and does not prove absence of all writes outside the observed workspace. Only project-owned benign fixtures were supplied.

## Fixture and ground truth

The committed [fixture source](../tests/fixtures/zword_smoke.c) contains:

- `add_bias(value)`: returns `value + 7`.
- `choose_score(value)`: calls `add_bias` when `value > 10`, otherwise returns `value - 3`.
- `main`: references `LEANREA_ZWORD_FIXTURE` and would attempt to create an execution marker if run in a writable working directory.

The primary build used `-O0 -g -fno-inline -fno-pie -no-pie -Wl,--export-dynamic`. A second build omitted DWARF and dynamic exports; `strip --strip-all` removed its local names. `readelf` confirmed that `add_bias`/`choose_score` names were absent, and the known function's machine-code bytes were unchanged after stripping. Decompilation by the address observed before stripping therefore did not depend on those source names or DWARF.

Targets were made non-executable and read-only before Zword runs. Original/copy SHA-256 checks remained unchanged; no execution marker appeared. The fixture itself was never deliberately launched, and no Zword process remained after testing. These observations are not a general proof that arbitrary third-party targets cannot execute.

## Executed checks

**27 Zword CLI invocations** and **28 asserted observations** were recorded privately. Help/version commands are included in the invocation count; the observations include negative cases and reproduced limitations, not 28 universal success guarantees. No invocation exceeded its wall-clock deadline.

| Area | Observed result |
|---|---|
| Version/help | Correct pinned build; installed option syntax checked |
| ELF identification | Correct format, x86-64 architecture and load segments |
| Function lookup | Found `add_bias` at `0x401156` in the primary fixture; discovery index explicitly partial |
| Leaf decompilation | Recovered the `+ 7` operation; complete leaf analysis/IR reported |
| Conditional function | Recovered comparison with 10, call and subtraction by 3; nested `analysis_status: partial` retained |
| Callers | Found `choose_score` calling `add_bias`; reference-index result partial |
| Strings | Found the exact fixture string and a reference from `main`; result partial |
| Name-stripped binary | Name lookup returned an empty partial index; address-based native decompilation recovered `+ 7`, with debug loading disabled |
| Filename handling | Absolute filename containing a leading dash, spaces and Unicode worked |
| Unknown function | `decompile` returned JSON `status: not_found` with **exit 0** |
| Unsupported plain text | `decompile` returned `unsupported`, exit 1; it still imported an input snapshot |
| Truncated ELF | `inspect` exited **0** with `kind: elf` but nested `image_status: unsupported`; decompilation failed with exit 1 and a truncated-header error |
| Missing input | Structured error, exit 1 |
| Input-size bound | An explicit 16-byte limit rejected the 18,768-byte fixture, exit 1 |
| Output paging | A 64-byte pseudocode budget returned a bounded page and continuation; concatenated pages matched the full output |
| Incorrect inspect flag | `inspect --store` rejected with exit 2, matching the documented command distinction |
| Persistence | Explicit stores and redirected private state received files; omitting `--store` created `.zword` under the controlled working directory |

## Important integration findings

### A successful exit or top-level `complete` is insufficient

Read the command-specific payload, not just the process code. Preserve at least:

- `analysis_status`, `graph.status`, `decompilation.ir_status` and index completeness.
- `complete_text`, `next_offset` and pagination context.
- `image_status` for inspection, even if `kind` identifies an ELF signature.
- `not_found`, empty partial matches and their limits; absence from a partial index is not proof the function does not exist.

The branch query returned top-level `status: complete` while `analysis_status` was `partial` and call arguments were inferred. A continuation at a nonzero offset reported no further page but still was not the entire text by itself. Do not relabel those results fully verified.

### DWARF-assisted naming collision: reproduced limitation

Default debug-derived naming generated this fragment:

```c
int add_bias(int value) {
    uint32_t value;
    value = value;
    return value + 7;
}
```

With `<stdint.h>` supplied, `cc -fsyntax-only` rejected the duplicate `value` declaration. Zword's `complete` result is therefore **not a compilable-C guarantee**.

A diagnostic rerun using `--no-types --no-debug-info` produced:

```c
uint64_t add_bias(uint32_t rdi) {
    uint32_t var_4;
    var_4 = rdi;
    return var_4 + 7;
}
```

That fragment passed a syntax-only check. It is a comparison aid, **not a repair of Zword or proof of semantic/type equivalence**: inferred types and signatures differ from original source. Disabling debug loading alone does not hide types already imported into a store; `--no-types` was used explicitly. Never compile/execute arbitrary recovered output automatically.

### State is not confined to `--store`

The Linux run created input snapshots, indexes, packed analysis/decompilation artifacts and annotation/type metadata under the chosen store. It also created an installation key and store-registration files under redirected `ZWORD_STATE_DIR`. No key contents or raw stores are committed.

Thus `--store` alone is not a zero-write or stateless guarantee. Authorize and scope **both** analysis output and private state; use a run-owned working directory. `inspect` created no additional state files in the observed workspace during these runs, but broader write-free behavior is not certified.

## Reproduction outline

Use an explicitly obtained, checksum-verified existing CLI; these commands do not install it. Paths below must be assigned as quoted absolute arguments for the host shell. Choose a fresh private run directory and redirect HOME/XDG/TMPDIR/state as described above before analysis.

```sh
cc -O0 -g -fno-inline -fno-pie -no-pie -Wl,--export-dynamic \
  -o "$RUN/fixture" tests/fixtures/zword_smoke.c
chmod 400 "$RUN/fixture"
"$ZWORD" --version
"$ZWORD" inspect "$RUN/fixture" --offset 0 --limit 20
"$ZWORD" decompile "$RUN/fixture" add_bias \
  --store "$RUN/store" --detail full \
  --max-input-bytes 1048576 --budget-ms 1000 --max-bytes 8192
"$ZWORD" callers "$RUN/fixture" add_bias --store "$RUN/store" --detail full
"$ZWORD" find-string "$RUN/fixture" LEANREA_ZWORD_FIXTURE \
  --store "$RUN/store" --detail full
```

`--budget-ms` is preparation time, not a whole-process deadline; apply a separate timeout. Do not execute the fixture. Private local evidence records exact argument arrays, outputs, exit statuses, hashes and observed workspace files; no binary/store/raw-log artifact is part of this repository.

## Remaining coverage

- Native Windows/macOS Zword execution and non-ELF formats were not tested.
- These tiny fixtures did not exercise a `preparing`/resume cycle or large-input behavior.
- No whole-program completeness, arbitrary pseudocode recompilation or performance benchmark claim.
- No Ghidra runtime test, exporter validation or new compatibility claim.
- Per-run state measurement is not an OS-enforced containment guarantee.

See [Zword guidance](../tools/zword.md), [project status](../PROJECT_STATUS.md) and the [verification record](VERIFICATION.md). The published v0.1.0 assets remain unchanged; this qualification applies to the subsequent main-branch update.
