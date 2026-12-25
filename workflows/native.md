# Native static investigation

Load the host platform module first. Only inspect a target within the user's authorization. Establish file format, CPU architecture, bitness and build identity before interpreting addresses.

## Cheapest evidence first

- Headers and linked libraries establish packaging and imported dependencies, not full runtime behavior.
- Exports provide named entry points when present. Stripped or optimized binaries may omit ordinary names.
- Bounded printable strings suggest feature names, paths or diagnostics; they can be dead code, examples or decoys.
- Cross-references and calls can connect a string/API to a function. Do not infer the enclosing function from the nearest textual label when boundaries are uncertain.

Use the platform's existing tools before decompilation. Save a bounded disassembly of the selected function/architecture, then inspect calls, branches and literal references. Preserve original address, image base and tool configuration; state whether an offset is file-relative or virtual.

## Decompilation selection

Read [Zword](../tools/zword.md) only when a supported task needs pseudocode; use it preferentially only where installed capabilities are verified. Otherwise read [Ghidra](../tools/ghidra.md). Neither is mandatory for metadata-only questions. Do not guess an executable name or flags from a product name.

Decompiler output is a tool interpretation, not recovered original source. Type recovery, indirect calls, exceptions, optimized loops and inlining can be wrong. Compare ambiguous pseudocode with relevant instructions or an independent analysis tool. Do not mark runtime effects seen unless observed under separately authorized execution.

## Comparison

Compare matching architecture/build metadata and import/export inventories before comparing code. Different addresses or symbol spelling are not automatically semantic changes. Keep changed, unchanged and unknown observations distinct. Do not infer a missing function solely from stripping or inlining.

## Stop

Stop when the requested behavior has an evidence trail, or the missing tool/version/permission is explicit. No cryptanalytic research, protection bypass, exploit construction, credential recovery or modifications are part of this workflow. Archive extraction and debugger attachment need their own scoped authorization; a static question does not imply it.
