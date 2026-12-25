# Contributing to LeanREA+

Priorities, in order: reliability, capability, cross-platform compatibility, token efficiency, speed, maintainability, simplicity.

## Design contract

Keep the core below 20,000 UTF-8 bytes, targeting roughly 8–12 KB. Put optional platform/tool/workflow detail in progressively loaded modules. No MCP, mandatory background service/database/cloud framework, telemetry or automatic installation. Tools are optional and agent-specific features must not enter the core contract.

Use short explicit instructions and separate human guidance from agent instructions. Do not claim speed, token savings, native-platform support or harness compatibility without recorded tests. Fix verified defects while preserving useful upstream behavior; document intentional differences and migration limits.

## Changes

1. Describe a bounded authorized use case and current failure.
2. Check licensing and provenance before importing community material. Public visibility does not grant reuse rights.
3. Write a small regression test first where behavior is executable; show the expected failure, then the fix and passing checks.
4. Use benign fixtures only. No private application files, copyrighted target binaries, credentials, raw session logs or generated target output.
5. Run `python3 -m unittest discover -s tests -v` with Python 3.10+.
6. Review links, fenced command syntax and byte-size impact. Distinguish Linux checks from native Windows/macOS testing.
7. Update attribution, changelog and status; keep deferred benchmarks deferred.

Use `subprocess` argument lists rather than shell-generated command strings. Any helper must justify its presence, require no extra framework and avoid automatic network/install behavior. Tests may create their own private temporary fixtures; production inspection must not execute or modify targets.

## Review and licensing

Keep contributions focused and independently reviewable. Include exact tool/runtime versions for compatibility changes and disclose unperformed checks. Contributions must be redistributable under the project MIT terms; preserve all required notices. No cryptanalysis, bypass of protections, exploit features or credential recovery belongs in this project.

Maintainers stage explicit reviewed paths, scan staged content and relevant history for secrets, and verify remote state before claiming publication. Never force-push to resolve unexpected upstream divergence.
