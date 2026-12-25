# Reporting and build comparison

Use concise evidence, not an unbounded transcript. Keep sensitive raw target output outside the repository and redact incidental credentials or personal data.

## Report template

```text
Question and authorization:
Target/build/format/architecture:
Host/shell/tools and versions:
Actions actually performed:

Finding:
Label: seen | inferred | unknown
Evidence: local path:line or file offset/symbol/address
Interpretation:
Limitations and alternate explanations:

Failed probes and output caps:
Changes to target: none (or explicitly authorized changes)
Outstanding verification:
```

**Seen:** the specific bytes, metadata, source statement or observed execution exist in captured evidence. Seeing a function name does not prove that function ran. **Inferred:** a justified conclusion from the evidence. **Unknown:** insufficient evidence or unperformed verification. A failed search and an unavailable tool must never silently become absent.

When reporting a decompiled function, identify the tool/version, target architecture and address. Keep decompiler pseudocode distinct from original source. File offsets in an extracted copy are not offsets in its containing archive. Include enough reproduction detail without publishing private binaries, source, tokens or application data.

## Comparing versions

1. Identify both builds and matching architectures.
2. Compare format, manifests, dependency metadata, imports/exports and relevant strings.
3. Investigate only meaningful differences with bounded source/disassembly slices.
4. Correlate renames, stripping and optimization before declaring behavior changed.
5. Separate static findings from any authorized runtime test results.

No benchmark claims without a recorded method, workload, model, context policy, tool versions, repetitions, hardware and correctness checks. Existing LeanREA/REA benchmark numbers belong to those experiments, not LeanREA+. Full comparative benchmarking is deferred beyond v0.1.0.

## Completion

Every requested item has a finding or explicit unknown. All commands reported as executed really ran. Platform and agent compatibility labels match actual tests; documentation-only support remains unverified. Do not install missing tools, fetch remote source or widen authorization just to remove an unknown.
