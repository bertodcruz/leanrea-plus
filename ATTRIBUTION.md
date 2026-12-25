# Attribution

## Foundation

LeanREA+ derives from [AICodeKing's LeanREA](https://github.com/aicodeking/leanrea), frozen at `09ba4aa0217f82cd880f855a60b877f59f39b22b`. The original MIT notice remains unchanged in [LICENSE](LICENSE); upstream history and original skill/README are preserved. Baseline core: 8,374 bytes. The current project is independently maintained and does not imply upstream endorsement.

LeanREA in turn credits the [morluto REA team](https://github.com/morluto/rea) for tool/workflow insights. Current REA offers CLI as well as MCP; the historical comparison must not be treated as its present architecture.

## Community ideas consolidated

The [community audit](docs/COMMUNITY_AUDIT.md) and [64-group tip ledger](docs/AUDIT_TIPS.md) record provenance and adopt/improve/consolidate/defer/reject decisions. Selected material is independently rewritten; no entire fork, third-party analysis engine, Java exporter, benchmark harness, media collection or installer framework was merged.

| Contributors | Relevant contribution |
|---|---|
| JayOfTheKeyboard, AICodeKing, LydiaTools | Raw-Markdown shell/regex pipe corrections (#1, #2, #6, #7) |
| KauaBR0, AICodeKing, felix021, FaberVi | Quoting, scratch cleanup, hostile-input and temp/path issue analysis (#3, #4, #15) |
| madbullahi / MUHAMMAD ABDULLAHI, yuchi0531, kalligator, Shree Mulay | Linux ELF routing and platform/quality ideas (#8 and fork histories) |
| ninesky-hz, alwaysmy, shelltian, Grokeador / SIREA | Native Windows/PE and shell-separation directions |
| jarnowu / Jarno Wuorisalo | Electron unpacked adjacency and real Ghidra script requirement (#5) |
| Brian Fundakowski Feldman / brianreborn | OS-aware inventory and honest tracing limits |
| kalligator and original integrated authors | Multi-contributor consolidation; original authors retained here rather than crediting only integration |
| Shree Mulay | Bounded static inspection, progressive guidance, fixture/size/quality ideas; upstream fork has its own MIT notice/NOTICE, no fork code copied |
| Kewk / KewkLW | Optional mobile/resource inventory directions, deferred |
| Dr N Praveen Kumar / samikshaheartcare-create | Prompt-library proposal (#10), deferred rather than copied |
| David Gil / dgilperez | Reproducible version-reference direction |
| julianxvale, XFNiubility, hdjfhfjejrjfjs-byte | Sync/plugin proposals reviewed but not adopted |
| MaurUppi | Mach-O architecture/stripped metadata and benchmark-scope caveats (#12/#13) |
| vico93, kandada, AIshihzong | Windows requirement, future comparator and optional listing discussions |

Independent projects reviewed for general ideas: [UKit](https://github.com/lengockhoa/UKit), [ECC](https://github.com/affaan-m/ecc), [game-rebuild-kit](https://github.com/GF007/game-rebuild-kit), and [rea-python](https://github.com/kandada/rea-python). Missing or unestablished source-license chains were not treated as permission to copy prose/code.

## Tools and development

[Zword](https://github.com/sai2fast/zword) and [Ghidra](https://github.com/NationalSecurityAgency/ghidra) are optional external projects, not bundled dependencies; their Apache-2.0 and third-party notices remain their own. No endorsement is implied.

Project direction: bertodcruz. Implementation/review assistance: Hermes Agent and Pi-Pocket. Pi-Pocket/DeepSeek Flash provided scope/platform and helper-source reviews; independent Hermes workers performed source/community audit, tool research, helper implementation and review. These development activities are not blanket agent/model compatibility certifications.
