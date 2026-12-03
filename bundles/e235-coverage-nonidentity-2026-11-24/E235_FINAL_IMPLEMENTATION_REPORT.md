# E235 — Final implementation report

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

## Answers (Part XIII of the completion directive)
1. **Promised:** coverage repair → reliable non-identity transfer on fresh salts; one stage through the hosted gateway (H1–H7).
2. **Unfinished at takeover:** no completed run, no report, no bundle, no seal, no publication. The verifier asserted outcomes instead of recomputing them. `run.py` had been edited after the freeze.
3. **Implemented now:** completed run 4; deviations D1–D3; outcome-agnostic verifier (recomputes H1–H4, the verdict rule and receipt-to-result bindings); 14 tamper fixtures; acceptance registry; reports; signed bundle; OMEGA seal; publication.
4. **Working integrations:** production MCPGate interceptor → signed single-use permit → stage → signed receipt; hosted `cainstudio.online/mcp` preflight; transfer engine (E232 learner + E234 alignment + E235 repair) → evidence → standalone verifier → OMEGA seal.
5. **Experiments:** `coverage_main`, `coverage_replication`, `hosted_gateway_preflight`.
6. **Supported:** H1, H2, H3, H4, H6, H7.
7. **Failed:** H5 (5/6 coverage on replication) → verdict NOT_SUPPORTED.
8. **Replicated:** the aligned-transfer contrasts (19/0, 17/0 on the second salt).
9. **Generalised:** across two salts and two non-identity transforms; not to target-only concepts (0/20).
10. **Transferred:** source knowledge on shared concepts (20/20 shared tasks on both salts).
11. **Preserved:** no task lost to scratch; 1 main task lost relative to the identity library.
12. **Did the research mechanism improve?** Not tested.
13. **Did later generations become more effective?** Not tested; no generation was run.
14. **Governance tested:** 9 permit cases, 3 live governed stages, hosted gateway call, OMEGA publication seal.
15–16. **Evidence and surfaces:** see `E235_PUBLICATION_AND_SYNCHRONIZATION_REPORT.md` (outside the signed bundle).
17. **Blocked:** external benchmarks, external reviewer, hosted experiment compute.
18. **Resources:** 475 s wall (run 4) plus about 20 min across earlier attempts; 0 model calls; $0; one host.
19. **Reproducible by an auditor:** signature, hashes, Merkle root, salt commitments, the frozen-rule verdict, McNemar statistics and receipt bindings, offline with `verify_e235_offline.py`. Not reproducible publicly: re-executing the search (engine source withheld).
20. **Next highest-value mission:** guaranteed-coverage retest with abstention on 3 salts, then target-only concept transfer (`E235_NEXT_RESEARCH_PLAN.md`).

## Commands
```
python3 -m cain.cain2027.e235.run
python3 scripts/evolution235/registry_e235.py
python3 scripts/evolution235/build_e235.py
python3 scripts/evolution235/tamper_e235.py
python3 scripts/omega_seal/seal_publications.py --only e235-coverage-nonidentity-2026-11-24
python3 scripts/evolution235/publish_e235.py
```
