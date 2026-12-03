# E235 — Forensic completion audit

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Audit date 2026-11-24/25. Branch `evolution-79`. The audit was done before re-running anything; the result rows were added after the completed run.

## 1. Identity and lineage
- **E235** = `cain/cain2027/e235/` (`engine.py`, `hosted.py`, `run.py`, `verify_e235_offline.py`), `scripts/evolution235/`, `artifacts/e235/`, private state `/root/.cain-e235/` (permit key, permit ledger, salts; 0600).
- **Parent:** E234 (governed runner; non-identity transfer NOT_SUPPORTED; post-hoc coverage 3/6). E234 depends on E232 (learner and arm search). E233 is an integration audit with no new capability.
- **Commits:** checkpoint `2b09daa88` (code + prereg), `65e1b4c61` (interrupted status), `0695701a8` (emergency save record). The prereg recorded `head_at_freeze = b24947518`.
- **Latest repository evolution:** E235. No E236 exists.
- **External dependencies:** `https://cainstudio.online/mcp` (public, read-only) for H6. No other network access, model or paid API.

## 2. Original objectives (verbatim from the frozen preregistration)
Q1 coverage repair → reliable non-identity transfer on fresh salts. Q2 a stage routed through the hosted gateway. Hypotheses H1–H7. Verdict rule: `SUPPORTED iff H1, H2, H3, H4, H5`.

## 3. State found at takeover
| Item | State |
|---|---|
| Preregistration + freeze + salt commitments | present, hashes valid |
| engine.py / hosted.py / e234 runner.py | hashes **match** the freeze |
| run.py | hash **does not match** the freeze (edited 21:50Z) → deviation D1 |
| Run report | **absent**; status `INTERRUPTED_BATTERY_EMERGENCY` |
| Permit ledger | 3 earlier attempts; attempt 1 consumed all three stage permits but wrote no output → D2 |
| Verifier | present, but it **required** a passing outcome (coverage 6/6, hosted PASS) instead of recomputing; it did not recompute the verdict |
| Tamper script, docs, bundle, seal, publication | **absent** |

## 4. Requirement accounting (original E235 scope)
| ID | Requirement | Status | Evidence |
|---|---|---|---|
| H1 | aligned > identity | PASS (SUPPORTED) | run report; verifier recompute |
| H2 | aligned > random mapping | PASS | same |
| H3 | aligned > scratch | PASS | same |
| H4 | replication | PASS | same |
| H5 | coverage 6/6 on both salts | **FAIL** (6/6, 5/6) | run report `coverage` |
| H6 | hosted stage | PASS | `hosted_probe`, signed receipt |
| H7 | governance 9/9 | PASS | `E235_GOVERNANCE.json` |
| Verdict | frozen rule | **NOT_SUPPORTED** | verifier recomputes the rule |
| G7 | evidence bundle verifies offline | see acceptance registry | `E235_VERIFICATION_RESULTS.json` |
| G8 | public surfaces | see publication report | `E235_PUBLICATION_AND_SYNCHRONIZATION_REPORT.md` |

## 5. Directive requirements outside the original scope
The 2026-11-24 completion directive (Parts III–IX) asks for more than E235 ever specified. Those items are recorded in `E235_ACCEPTANCE_REGISTRY.json` with status NOT TESTED or BLOCKED. They are **not** added as E235 hypotheses, because the directive itself forbids rewriting E235's mission after seeing results.

## 6. Remaining work done in this completion
1. Re-run the frozen engine (run 4, 475 s). 2. Record deviations. 3. Make the verifier recompute the verdict and bind receipts to results. 4. Write the tamper fixtures. 5. Build and sign the bundle. 6. OMEGA-seal it. 7. Publish to the 3 sites + HF. 8. Live checks.

## 7. Dependency graph
```
prereg+salts ─▶ run.py ─▶ e235.engine ─▶ e234.engine ─▶ e232.engine
                    │──▶ e234.runner ─▶ cain.mcp_proxy (production interceptor)
                    └──▶ e235.hosted ─▶ cainstudio.online/mcp
run report ─▶ build_e235 ─▶ verify_e235_offline ─▶ tamper_e235 ─▶ seal_publications ─▶ publish_e235 ─▶ 3 sites + HF
```

## 8. Final-completion acceptance criteria
E235 is **FINISHED** when: the frozen run is complete; the verdict is recomputed by the standalone verifier; every tamper fixture is rejected; the OMEGA seal is ALLOWED; and the snapshot is live on all four surfaces. "FINISHED" means the evolution is complete, **not** that its hypothesis was supported. The scientific verdict stays NOT_SUPPORTED.
