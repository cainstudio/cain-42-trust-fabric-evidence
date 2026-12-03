# E235 — Knowledge-transfer report

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

## A. Direct transfer of learned knowledge (tested)
Source: a Z6 learner discovers 2-op macros (main 11 macros, replication 8). They are frozen before the target exists. Target: Z101 length-6 vectors with a target-salt op permutation and a non-identity transform. Mapping and coverage repair use only a 28-task calibration set; the sealed target is never used.

| | main | replication |
|---|---|---|
| aligned (transferred + repaired) | 20/40 | 20/40 |
| identity (unmapped source knowledge) | 3/40 | 1/40 |
| random library, same size | 2/40 | 3/40 |
| scratch, same budget | 0/40 | 0/40 |
| scratch, 2× budget | 3/40 | 7/40 |
| shared-concept tasks solved by aligned | 20/20 | 20/20 |
| target-only tasks solved by aligned | **0/20** | **0/20** |

**Positive transfer:** yes, large, on shared concepts, on both salts, against compute-matched, 2×-compute and random-library controls.

**Zero transfer:** target-only concepts.

**Negative transfer:** not observed. Aligned never lost a task to scratch (0 scratch-only).

Coverage repair added 1 macro (main) and 2 macros (replication).

**Preregistered verdict: NOT_SUPPORTED**, because H5 coverage was 5/6 on replication.

## B. Transfer of the procedure for learning new knowledge (not tested)
E235 does not test whether the *learning procedure* transfers. The target never runs its own library learner. This stays **NOT TESTED**. E231 (method transfer, 59/90 vs 37/90) is the nearest prior evidence and is a different study.

## Interpretation
Reusable knowledge beats rediscovery here, but only for concepts the source already had. Twice the search compute does not recover it (3 and 7 vs 20). Depth-matched search was not a separate arm in E235: the prereg fixed max depth 6 for every arm.
