# E234 — Governed runner, non-identity transfer and corrected mechanism selection

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Verdict: `NOT_SUPPORTED` for non-identity transfer.** The mapping was inferred correctly on both salts (op permutation exact; transformed macro set equivalent), but the frozen preregistered contrasts failed on the main salt: aligned 4/40 vs identity 5/40 and random mapping 7/40. A fresh replication salt showed a direction on aligned-vs-identity (10 vs 3, p 0.033) but not on aligned-vs-random-mapping (9/4, p 0.133). Under the frozen rule this is **NOT_SUPPORTED**; it is not relabeled.

The other two deliverables passed:

1. **Governed runner.** Every experiment stage was evaluated by the production `MCPTransparentInterceptor` and executed only with a signed single-use permit bound to the stage and parameters. 9/9 conformance tests passed: the valid permit executed; missing, expired, replayed, mis-scoped, tampered-params, forged, unknown-tool and self-authorizing requests were all refused.
2. **Corrected mechanism selection.** The zero-macro `M3_strict_validation` candidate is rejected; no candidate is promoted on a source-validation tie (`promoted = null`, `safe = true`). This fixes E232's degenerate promotion (−13).

## Design

- **Source:** Z6 sequences, 48 single 2-op chunk development tasks, 12 validation, 20 sealed.
- **Target:** Z101 vectors, 20 shared + 20 target-only tasks, 5 examples + 7 held-out, filtered so a primitive 60,000-candidate depth-8 search cannot solve examples + held-out.
- **Non-identity transform:** a target-salt-fixed op permutation plus one of four transforms (rename; rename+reverse chunk; rename+reverse order; both). The true transform was `rename_reverse_order` on both salts.
- **Calibration (alignment only):** 12 single-op probes, 8 chunk probes, 8 two-chunk probes. Sealed target tasks were never used for alignment or selection.
- **Arms:** aligned, identity, random mapping, scratch, 2× compute. 60,000 candidates, max 6 primitives, max 8 entries.

## Results

| Salt | Aligned | Identity | Random mapping | Scratch | 2× compute | H1 | H2 |
|---|---|---|---|---|---|---|---|
| Main | 4 | 5 | 7 | 0 | 3 | +2/−3, p 0.813 | +3/−6, p 0.910 |
| Replication | 10 | 3 | 5 | 0 | 6 | +9/−2, p 0.033 | +9/−4, p 0.133 |

Alignment: op permutation exact on both salts; inferred macro set equivalent to the true transformed set (order reversal does not change a bag of 2-op macros).

## Why it failed (post-hoc, not a change of verdict)

The source learner produced **8 macros on the main salt and 10 on replication**; exact overlap with the shared concept pool was **3/6 vs 5/6**. The aligned arm can only use transformed macros it actually learned. Main coverage was too low; replication coverage was higher and the aligned arm reached 10/40. This is consistent with source-library coverage, not with a failure of the mapping inference. The diagnostic is published as post-hoc.

## Mechanism selector

| Variant | Macros | Source validation | Source held-out |
|---|---|---|---|
| M0 | 8 | 12/12 | 20/20 |
| M1 | 8 | 12/12 | 20/20 |
| M2 | 8 | 12/12 | 20/20 |
| **M3 strict** | **0** | 12/12 | 20/20 |
| M4 | 8 | 12/12 | 20/20 |

The corrected rule rejects zero-macro candidates and requires a capability margin. It promotes nothing on ties; E232's degenerate M3 promotion cannot recur.

## Governance

- Runner: production MCPGate interceptor in-process + Ed25519 single-use permits; SQLite permit store; atomic consumption.
- Refused: missing, expired, replay, wrong scope, tampered params, forged signature, unknown tool, self-authorizing tool.
- Every experiment stage has a signed receipt (stage, params hash, permit id, result hash).
- Scope: **in-process MCPGate boundary, not the hosted gateway**. No production action was taken.

## Limits

Designed non-identity microcosm; calibration set used for alignment; no graph/rule domain; same team; no external reviewer; source library coverage varies by salt; engine source withheld; record-level verification.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
