# E235 — Organism architecture: what is wired, what is not

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

E233 found components for every intended layer but **no single runtime that binds them**. E234 built the first binding: the governed research runner. E235 extends that binding by one hop, to the **hosted** MCPGate endpoint. This document states which interfaces are exercised by a test or a run. It does not describe a target.

## Exercised end to end in E235

```
frozen prereg + committed salts ──▶ run.py
                                     │
              ┌──────────────────────┴────────────────────────┐
              ▼                                               ▼
  MCPTransparentInterceptor.evaluate_tool_call      (one stage only)
   (production cain/mcp_proxy, default-deny)        hosted.py ──HTTPS──▶ cainstudio.online/mcp
              │ ALLOW                                  initialize + tools/call list_services
              ▼                                        (read-only, no key)
  PermitAuthority.mint  (Ed25519, 30 s, bound to stage + SHA-256(params))
              │
  PermitAuthority.consume (signature, scope, expiry, atomic single-use)
              │ CONSUMED
              ▼
  engine.coverage_retest  ── uses ──▶ e232.engine (learner, arm search) + e234.engine (domains, alignment)
              │
  signed execution receipt (result SHA-256) ──▶ E235_GOVERNANCE.json
              │
  build_e235.py ─▶ signed manifest + Merkle ─▶ verify_e235_offline.py (no CAIN imports)
              │
  tamper_e235.py ─▶ seal_publications.py (verifier + IP guard) ─▶ OMEGA seal ─▶ publish
```

| Interface | Producer → consumer | Test that exercises it |
|---|---|---|
| Authorisation | run.py → production `MCPTransparentInterceptor` | 9 conformance cases (`E235_GOVERNANCE.json`) + 3 live stages |
| Permit | `PermitAuthority` mint → consume | valid executes; missing, expired, replayed, mis-scoped, tampered, forged and unknown cases refused |
| Hosted boundary | hosted.py → `cainstudio.online/mcp` | H6 (`hosted_probe`) |
| Transfer engine | e234 alignment → e235 coverage repair → e232 arm search | H1–H5 |
| Evidence | run report → manifest → standalone verifier | verifier checks + tamper fixtures |
| Publication governance | bundle → OMEGA seal (verifier + IP guard) | seal verdict in `omega-publication-seals/INDEX.json` |

## Not integrated (unchanged since E233, stated plainly)

| Layer requested by the directive | State | Why it is not claimed |
|---|---|---|
| General intelligence core | ABSENT as a unit | Separate constructed solvers; no shared reasoning core |
| World model engine | PARTIAL (E109/E157/E163 studies) | Not connected to the runner |
| Persistent knowledge engine | PARTIAL (AETHER-33, E69/E71) | Not read or written by E235 |
| Continual learning / retention | NOT BUILT | No cross-generation retention suite |
| Scientific discovery scheduler | NOT BUILT | No persistent backlog executor; E233 backlog is a file |
| RSI engine (multi-generation) | PARTIAL (E129–E203 lineages) | E235 is a transfer test, not an RSI generation |
| Collective intelligence | NEGATIVE so far (E79, E157, E164) | No measured advantage at matched compute |
| Independent evaluation | same-team record-level verifier | No external reviewer |
| Hosted compute under MCPGate | NOT DONE | The hosted stage is a read-only preflight; experiment compute is in-process |

**Disposition:** E235 adds one tested interface (hosted MCPGate preflight) to the E234 runner. It does **not** establish an integrated twelve-system organism.
