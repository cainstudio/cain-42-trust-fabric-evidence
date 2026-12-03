# CAIN-42 — Trust Fabric & AGI-Infrastructure Evidence

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.** Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

This repo has **259 OMEGA-sealed bundles** covering the fabric the organism runs on: PBFT-anchored ledgers (live 4-replica quorum receipts), OMEGA seals, MCPGate single-use JIT capabilities, immediate cross-process revocation, signed time-boxed lifts, governed shared memory (verified writes, tenant isolation, tombstones, compaction, federation), quorum and independence laws, live-surface verification and real-workload governance.

**Full list:** [INDEX.md](INDEX.md) · [INDEX.json](INDEX.json)


## Audit it in under 60 seconds

```bash
git clone --depth 1 https://github.com/cainstudio/cain-42-trust-fabric-evidence && cd cain-42-trust-fabric-evidence
pip install cryptography
python3 verify_all.py            # 60 s: hash every file, check every Merkle root against its OMEGA seal,
                                 # re-run every fast verifier, then a random sample of slow ones
CAIN_AUDIT_SEED=my-seed python3 verify_all.py   # you choose the random sample
python3 verify_all.py --full     # re-run every bundle verifier (slow ones take minutes; see VERIFY_TIMING.json)
python3 verify_all.py ksr28      # one bundle, full
```

`verify_all.py` is ~200 lines of standard-library Python that you can read before running. It never modifies the repo: every verifier runs in a temporary copy. Our own run is in `REFERENCE_RESULTS.json`, so you can compare yours with ours. Failures are printed with their published explanation, not hidden. The last line reads `UNEXPLAINED FAILURES: 0`, or names each unexpected failure.
