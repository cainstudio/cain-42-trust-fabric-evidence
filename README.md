# CAIN-42 — Trust Fabric & AGI-Infrastructure Evidence

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.** Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

This repo has **259 OMEGA-sealed bundles** covering the fabric the organism runs on: PBFT-anchored ledgers (live 4-replica quorum receipts), OMEGA seals, MCPGate single-use JIT capabilities, immediate cross-process revocation, signed time-boxed lifts, governed shared memory (verified writes, tenant isolation, tombstones, compaction, federation), quorum and independence laws, live-surface verification and real-workload governance.

**Full list:** [INDEX.md](INDEX.md) · [INDEX.json](INDEX.json)

## Verify any bundle

```bash
cd bundles/<bundle>
python3 -I verify_*_offline.py .     # standard library (+ cryptography); imports no CAIN code
```

Each bundle has a signed manifest, per-file SHA-256 hashes, `MERKLE_ROOT.txt` and an OMEGA seal. Seals are in [cain-42-verifier-kits](https://github.com/cainstudio/cain-42-verifier-kits). "Rebuilt after seal" in the index means the bundle was re-issued after sealing (e.g. a verifier fix); the live copy is at the `live_url` in `INDEX.json`.

Engine source is withheld (FIRME AI CORPORATION IP). Verification is record-level: signatures, hashes and every recomputable number.
