---
name: leanrea
description: Compatibility entry for the LeanREA+ CLI skill.
license: MIT
---

# Legacy LeanREA entry point

The maintained core is [../SKILL.md](../SKILL.md). Read that file, then only the relevant linked platform/tool/workflow module. Keep the whole repository together; copying this directory alone is no longer a complete installation.

The old `/leanrea` name remains a navigation entry where your agent discovers it. Exact slash-command discovery depends on the harness and is not universally verified. New installs should use the root skill named `leanrea-plus`. Do not load both entries into context as separate implementations.

The original skill is retained for attribution and comparison at [archive/upstream/SKILL.md](../archive/upstream/SKILL.md), not as executable guidance. Historical recipes have known compatibility and safety limitations.
