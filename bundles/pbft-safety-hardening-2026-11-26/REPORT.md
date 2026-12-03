# PBFT View-Change Safety Hardening — cain-mr-03 & cain-mr-01 (2026-11-26)

FIRME AI CORPORATION · CAIN-42 · vendor-operated validators · AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL

## What was fixed (commit `253d410d6`)
Audit of the 2026-11-24 `6f3460545` hotfix identified four remaining view-change safety and liveness holes in `platform-gateway/cain_pbft_engine_33.py`:
1. **Removed unsafe anti-entropy view step-down:** `anti_entropy_tick()` previously stepped `self.view` down and cleared `pbft_left_view`, which could allow committing a request above `newest` in the lower view and later re-adopting the already-signed higher `NEW_VIEW` to commit a conflicting request at the same sequence. `PBFTWriteAheadLog.set_left_view()` is now strictly monotonic (`MAX`), and `anti_entropy_tick()` advances strictly forward.
2. **Primary guard in left views:** `submit_request()`, `_propose_locked()`, `_resend_stale_proposals()`, `_redrive_outstanding()`, and `_drive_new_view_proposals()` refuse to sign `PRE_PREPARE` / `PREPARE` once `_has_left_view(self.view)` is true (Castro-Liskov 4.4).
3. **Monotonic `NEW_VIEW` formation & adoption:** `_maybe_form_new_view_locked()` and `handle_new_view()` reject views already left and durably advance `pbft_left_view` before installing a view.
4. **Primary-resignation liveness:** when the current primary resigns view `v` via `VIEW_CHANGE(v+1)`, peers join `VIEW_CHANGE(v+1)` so healed partitions rotate cleanly to `v+1` without ever voting in `v`.

## Verification
- Deterministic PBFT tests: `test_pbft_vote_after_view_change.py` 10/10, `test_cain42_pbft_view_divergence.py` 5/5, `test_pbft_leader_equivocation.py` 3/3, healed-partition tests 3/3, full PBFT suite 251/251, exhaustive reference model 5/5.
- Byzantine fuzzing (`pbft_fuzz.py`): 100/100 seeds across all 4 Byzantine positions (`n1`, `n2`, `n3`, `n4`, 25 seeds each) — `0` safety findings, `safe=True`, `post_fuzz=ALLOW`.

## Live rolling deployment (`cain-cluster-node:mr-253d410`)
- **`cain-mr-03` (4/4 upgraded, primary last):** `byzantine_health.py` verdict **`SAFE`**, view `3033`, stable checkpoint `800810` (`PROVEN`), identical `application_state_hash`, `quarantined=[]`, `findings=[]`. `cain-mr3-node-1`'s historical view-781 witness certificate is preserved. The new `propose_refused_after_view_change` guard already fired live once on `cain-mr3-node-1`.
- **`cain-mr-01` (4/4 upgraded off `mr-b2005ba`, primary last):** `byzantine_health.py` verdict **`SAFE`**, view `1535`, height `143754`, `max_commit_spread=0`, identical `application_state_hash`, `quarantined=[]`, `findings=[]`.

## Honest limits (not established)
- `cain-mr-03` remains quarantined for customer anchoring until a fresh 48-hour soak completes and verifies offline.
- The historical seq 386,367 violation is preserved as forensic evidence and is not undone.
- Validators are operated by FIRME AI CORPORATION in one administrative domain; independent external witness cosignatures remain `0` until a human submits `docs/strategy/WITNESS-NETWORK-APPLICATION-2026-11-16.md`.
- No third-party audit or certification is claimed.
