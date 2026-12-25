# Community audit and integration decisions

Audited 2026-12-25 against upstream `09ba4aa0217f82cd880f855a60b877f59f39b22b`. This is source/history review, not execution certification. Full working evidence remains outside the release; no audit Git objects, unrelated fork assets or raw API/log dumps are distributed.

## Coverage

- 914 distinct fork records collected through all pagination links; 906 successful heads/tags queries, eight unavailable after retries.
- All 64 advertised SHA groups compared, including non-default branches and annotated tags: 61 peeled commits and 58 trees.
- All three upstream heads considered when assessing novelty; no upstream tags advertised. Two unmerged upstream fix heads must not be credited as original fork innovations.
- Seven PRs: five open and two closed-unmerged; none merged in the snapshot. Eight standalone issues. Available issue comments, reviews, inline comments and file lists retrieved.
- Public derivatives and current REA/Zword/Ghidra source/docs reviewed. Discussions disabled upstream; no private community access.

Upstream reports 906 forks while the list contains 914 unique IDs/names. The eight unavailable records numerically explain the difference but do not establish GitHub's server-side cause. Anonymous 404 cannot distinguish private/deleted/renamed/inaccessible. A final API refresh hit rate limits. These gaps remain explicit, not silently waived.

## Decisions and implementation

| Area and sources | Decision | v0.1.0 treatment |
|---|---|---|
| Raw command pipes: JayOfTheKeyboard #1/#2, AICodeKing #6, LydiaTools #7 | Consolidate | Router links plus fenced commands; raw escaped-pipe regression check |
| Scratch/quoting: KauaBR0 #3, AICodeKing #4, felix021, FaberVi #15 | Improve/consolidate | Owned workspace guidance, literal argv, no pre-cleanup, explicit temp/failure handling; do not copy doubled awk path in #4 |
| Linux ELF: madbullahi #8, yuchi0531, kalligator, ShreeMulay | Consolidate/improve | Separate native module; avoid universal x86 assumptions and stripped-Go claims |
| Windows: ninesky-hz, alwaysmy, shelltian, Grokeador/SIREA, vico93 #14 | Consolidate/improve | Native PowerShell/PE guidance; no WSL requirement or alleged shell equivalence |
| Electron and Ghidra: jarnowu #5 | Adopt idea/improve | Preserve adjacent unpacked tree; document real headless interface and missing exporter; defer untested script |
| Broad platform shims: brianreborn | Improve/defer/reject | Keep OS distinctions; no privileged mounts, snapshots or speculative copy-tree abstraction |
| Multi-contributor integration: kalligator | Consolidate selectively | One maintained core, no duplicate implementations or inherited unsafe runners |
| Linux/macOS quality: ShreeMulay | Consolidate ideas/defer framework | Static default, bounded evidence, progressive docs/tests; no Node installer or TypeScript framework |
| Mobile/Core Data: Kewk/KewkLW | Improve/defer | Keep general format routing; no unsupported migration chronology, blanket parsers or missing helper calls |
| Prompt collection: samikshaheartcare-create #10 | Defer/reject unsafe scope | Independently written short reporting template; no wholesale prompt import or cryptanalytic tasks |
| Version pin ideas: dgilperez, felix021, ShreeMulay | Improve | Installed help/version checks and dated official references, not auto-fetching pins |
| Sync/plugin packaging: julianxvale, XFNiubility, hdjfhfjejrjfjs-byte | Defer/reject automation | No scheduled write-enabled upstream sync or mandatory vendor adapter |
| Unrelated branches: hukeying85-ux, mqgg5630-cyber | Reject | No artwork, media, relay/cloud jobs, unrelated frameworks or binaries imported |
| Mach-O and scope caveats: MaurUppi #12/#13 | Adopt/defer benchmark | Explicit architecture and metadata limits; no transferred performance headlines |
| Listings/comparators: AIshihzong #11, kandada #9 | Defer | No badge work or comparative benchmark in v0.1.0 |

These are independently written consolidations of ideas, not wholesale imported fork code. Exact group SHAs, source repositories and dispositions are listed in the [tip ledger](AUDIT_TIPS.md). Preserve original authors as well as integrators.

## PR and issue coverage

PRs [#2](https://github.com/aicodeking/leanrea/pull/2), [#4](https://github.com/aicodeking/leanrea/pull/4), [#5](https://github.com/aicodeking/leanrea/pull/5), [#6](https://github.com/aicodeking/leanrea/pull/6), [#7](https://github.com/aicodeking/leanrea/pull/7), [#8](https://github.com/aicodeking/leanrea/pull/8), [#10](https://github.com/aicodeking/leanrea/pull/10). Closed #2/#8 are not merged. Standalone issues: #1, #3, #9, #11, #12, #13, #14, #15 in the same upstream repository.

## Independent projects and current tools

- [UKit](https://github.com/lengockhoa/UKit): source-first and runtime-authorization principles; no framework import.
- [ECC](https://github.com/affaan-m/ecc): bounded inspection and distinction between header import and decompilation; text-license chain not established, so no copied prose.
- [game-rebuild-kit](https://github.com/GF007/game-rebuild-kit): recovered/inferred/unknown distinctions; no game assets or reconstruction promises.
- `smartworldarafath/rea_skill`: discovery-only source-path gap, deferred.
- [rea-python](https://github.com/kandada/rea-python): potential future comparator, not established as LeanREA-derived.
- [REA](https://github.com/morluto/rea) source observed at `7342620c93b9c267280b12269c9ffe33359c49ba` includes CLI as well as MCP; do not describe it as MCP-only.
- [Zword](../tools/zword.md) and [Ghidra](../tools/ghidra.md): documented interfaces, state/prerequisite/export limitations; runtime checks unperformed.

## Remaining gaps

Unavailable histories, private/unadvertised refs and undiscovered derivatives remain outside coverage. The inventory and subsequent fetches are not an atomic snapshot. Unrelated branches were relevance-triaged, not exhaustively security-audited. No fork tests, live decompiler run, native Windows/macOS run or comparative benchmark is implied by this audit. See [verification](VERIFICATION.md) and [status](../PROJECT_STATUS.md).
