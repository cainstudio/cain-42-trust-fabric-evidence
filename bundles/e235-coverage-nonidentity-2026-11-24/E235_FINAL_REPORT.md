# E235 — Final report: coverage-matched non-identity transfer + hosted MCPGate stage

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Preregistered verdict: NOT_SUPPORTED.** Coverage repair reached 6/6 shared concepts on the main salt but **5/6 on replication**. The frozen rule requires H1–H5 together, including 6/6 coverage on both salts. Every transfer contrast (H1–H4) was large and significant on both salts. The hosted MCPGate stage (H6) and governance (H7) passed.

## What E235 promised (frozen 2026-11-24T21:42:21Z, prereg SHA-256 `9bf2e81c…`)
1. Does explicit coverage repair remove the E234 source-coverage confound and make non-identity transfer reliable on fresh salts?
2. Can a stage be routed through the hosted `cainstudio.online/mcp` gateway, not only the in-process interceptor?

## Results (seed salts committed before the run, revealed in `E235_SALTS_REVEALED.json`)

| Arm (40 sealed target tasks; 20 shared + 20 target-only) | main | replication |
|---|---|---|
| **aligned** (mapped source macros + coverage repair) | **20** | **20** |
| identity (raw source macros) | 3 | 1 |
| random mapping (same library size) | 2 | 3 |
| scratch (primitives, same 60k budget) | 0 | 0 |
| compute 2× (primitives, 120k budget) | 3 | 7 |

| Hypothesis | Result | Exact McNemar (aligned-only / control-only) | Holm-adjusted p |
|---|---|---|---|
| H1 aligned > identity | SUPPORTED | main 18/1, p 3.8e-5 | 3.8e-5 |
| H2 aligned > random mapping | SUPPORTED | main 18/0, p 3.8e-6 | 1.1e-5 |
| H3 aligned > scratch | SUPPORTED | main 20/0, p 9.5e-7 | 4.8e-6 |
| H4 replication (H1 + H2 on the second salt) | SUPPORTED | 19/0 p 1.9e-6; 17/0 p 7.6e-6 | ≤ 1.5e-5 |
| **H5 coverage 6/6 on both salts** | **PARTIAL (6/6 main, 5/6 replication)** | — | — |
| H6 hosted MCPGate stage | SUPPORTED | `initialize` + `tools/call list_services` returned HTTP 200/200; 105 services | — |
| H7 governance | SUPPORTED | 9/9: the valid permit executed; 8 invalid cases refused | — |

Secondary (computed, not a preregistered hypothesis): aligned beat the 2× compute arm 17/0 on the main salt and 16/3 on replication.

## What the numbers mean
- **All of the transfer gain is on shared concepts.** Aligned solved 20/20 shared tasks and **0/20 target-only tasks** on both salts. Transfer reuses concepts the source learned; it does not create new ones.
- **Alignment was correct.** The op permutation was inferred exactly on both salts. The inferred transform was "identity" while the true transforms were "rename" and "rename+reverse order", but the resulting macro sets were equivalent (`transform_equivalent = true`).
- **The coverage failure did not cost tasks.** Post-hoc: on replication the repaired library covered 5/6 shared chunks exactly, yet aligned still solved all 20 shared tasks, so the remaining chunk was reachable within budget. This does not change the frozen verdict. H5 was stated as 6/6, and it was 5/6.
- **E234's failure is explained.** E234 had 3/6 coverage on main and transferred 4/40. With repair, coverage rose to 6/6 and 5/6, and transfer rose to 20/40 on both salts. This supports coverage, not mapping, as E234's limit. Because the verdict is not SUPPORTED, it is reported as a directional finding, not a confirmed claim.

## Governance
Every stage was evaluated by the production `MCPTransparentInterceptor` (`cain/mcp_proxy.py`, default-deny). Each executed only after a signed, single-use, 30-second permit bound to the stage and SHA-256 of its parameters was consumed atomically. Three Ed25519-signed execution receipts are published, and each binds the SHA-256 of its result. The verifier recomputes that binding.

The hosted stage is a **read-only preflight** through the public endpoint. The experiment compute itself ran in-process, not on the hosted gateway. No production change and no paid call were made.

## Deviations (see `E235_DEVIATIONS.json`)
- D1: `run.py` was edited after the freeze. `engine.py`, `hosted.py`, the runner, the salts and the verdict rule are unchanged, and the engine is deterministic.
- D2: three earlier attempts consumed permits and wrote no report. The last was interrupted by the 2026-11-24 22:03Z power emergency. Their stdout was not saved.
- D3: a different session completed the run, with the same team.

## Resources
Wall time 475 s (run 4). 0 model calls, $0 API. One host.

## Not established
Transfer to new (target-only) concepts. Graph or rule domains. Hosted compute. External review. RSI: E235 is a transfer test, not a self-improvement generation.
