# E188 — Claim integrity and browser verification

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

E188 is an **engineering verification** record, not a new intelligence result and not a hypothesis test.

## What was added
- **Claim ledger** (`RSI_CLAIMS.json`): 7 claims, each with status, evidence, seal and limits; 7 forbidden overclaims.
- **Browser verifier** (`/verify-rsi.html`): checks the E184 Ed25519 signature, six file SHA-256s, all 15 per-step exact McNemar comparisons, the pooled decision, Holm adjustment, the E185 strict count and the claim ledger — with WebCrypto, no CAIN code loaded.
- **Overclaim guard** (`claim_guard.py`): every checked public surface must carry the strict 6 → 14 → 28 count and the caveats, and must not carry a withdrawn headline.

## Results
- Guard: **22 surfaces checked; 0 forbidden overclaims; all passed: True**.
- Browser test (Node 22.22.1 WebCrypto Ed25519): signature **True**; file hashes **True**; per-step **True**; pooled **True**; Holm **True**; strict **True**; claims **True**; strict curve **[6, 14, 28, 33, 34]**.
- Tamper fixtures: 10/10 rejected (6 re-signed semantic, 4 corruption).
- The E184 record verifier passes 62/62; E183 30/30. Seals: E183 OMEGA-000000136 ALLOWED; E184 OMEGA-000000137 ALLOWED; E185 OMEGA-000000135 ALLOWED; earlier 133/134 DENIED and not approvals.

## What is not claimed
- Public verification is **record-level**: the engine source is withheld under the IP rule; this verifier does not re-execute the solver. The private full verifier passed 39/39 before withholding.
- The Node test uses the same WebCrypto API as the browser page; it is not a test in every browser.
- No AGI, no general RSI, no external reviewer. E185 remains an exploratory post-publication audit; the 2× control is weak, a depth-4 search wins replication 3, and the three replications share the same four concepts.

## Evidence
- https://clawx.click/verify-rsi.html
- https://clawx.click/rsi-claims.json
- https://clawx.click/evidence/e188-claim-integrity-2026-11-24/
- E184: https://clawx.click/evidence/e184-rsi-compounding-2026-11-24/
- E185: https://clawx.click/evidence/e185-audit-of-e184-2026-11-24/
- E183: https://clawx.click/evidence/e183-rsi-capability-stack-2026-11-24/
