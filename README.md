# CAIN-42 — Trust Fabric & AGI-Infrastructure Evidence

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.** Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism)

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

This repo has **259 OMEGA-sealed bundles** covering the fabric the organism runs on: PBFT-anchored ledgers (live 4-replica quorum receipts), OMEGA seals, MCPGate single-use JIT capabilities, immediate cross-process revocation, signed time-boxed lifts, governed shared memory (verified writes, tenant isolation, tombstones, compaction, federation), quorum and independence laws, live-surface verification and real-workload governance.

**Full list:** [INDEX.md](INDEX.md) · [INDEX.json](INDEX.json)


## Audit it yourself

```bash
git clone --depth 1 https://github.com/cainstudio/cain-42-trust-fabric-evidence && cd cain-42-trust-fabric-evidence
python3 -m venv v && v/bin/pip install -r requirements-audit.txt
v/bin/python verify_all.py --full        # run every bundle's verifier (can take several minutes)
v/bin/python verify_all.py               # quick: integrity checks; a skipped verifier shows as PARTIAL, not PASS
```

For each bundle, `verify_all.py` checks the OMEGA seal's Ed25519 signature, recomputes the Merkle root inside that seal, hashes every file, compares all names and bytes with a signed content ledger, and runs the bundle's own verifier on a clean copy. Exit code 0 means every bundle passed; 1 means a check failed; 2 means something was not checked.

**Our own full run: 256 of 259 PASS, 3 FAIL, 0 PARTIAL, 0 UNSUPPORTED, 0 BLOCKED** (`REFERENCE_RESULTS.json`).

| Not a PASS | State | Why |
|---|---|---|
| `clr-continual-governed-memory-2026-11-29` | FAIL | its verifier recomputes from the vendor's private traffic database, so nobody outside can run it |
| `gtx-governed-transfer-2026-11-29` | FAIL | GTX_VERIFICATION_RESULTS.json was regenerated after sealing |
| `real-precision-repair-2026-11-29` | FAIL | its verifier re-reads private key files that are never published, so nobody outside can run it fully |

PASS means the published records are intact and internally consistent. It does not re-run the experiments and is not a third-party review: the seals, ledger, verifiers and this script all come from CAIN-42.

**Correction, 2026-12-07:** kit 1 counted skipped verifiers as passes, did not check seal signatures and did not fail on a root mismatch. Kit 2.0.0 fixes this. The earlier results are superseded.

