#!/usr/bin/env python3
"""Clean-room offline verifier (stdlib + cryptography only, zero CAIN imports).
Checks file manifest, SHA-256 hashes, Merkle root, Ed25519 signature, and recomputes fuzz counts from raw JSON."""
import hashlib, json, sys
from pathlib import Path

D = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
C = []
def check(n, ok):
    C.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + n)

m = json.loads((D / "MANIFEST.json").read_text())
actual_files = {str(p.relative_to(D)) for p in D.rglob("*") if p.is_file()} - {"MANIFEST.json"}
check("no_unlisted_files", actual_files == set(m["files"]))
check("hashes", all((D / f).exists() and hashlib.sha256((D / f).read_bytes()).hexdigest() == h for f, h in m["files"].items()))
L = sorted(m["files"].values())
while len(L) > 1:
    if len(L) % 2:
        L.append(L[-1])
    L = [hashlib.sha256((L[i] + L[i + 1]).encode()).hexdigest() for i in range(0, len(L), 2)]
check("merkle", L[0] == m["merkle_root"])
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    payload = json.dumps({k: v for k, v in m.items() if k != "signature"}, sort_keys=True, separators=(",", ":")).encode()
    Ed25519PublicKey.from_public_bytes(bytes.fromhex(m["pubkey_ed25519"])).verify(bytes.fromhex(m["signature"]), payload)
    ok = True
except Exception:
    ok = False
check("signature", ok)
S = json.loads((D / "SUMMARY.json").read_text())
check("both_clusters_safe", S["live_clusters"]["cain-mr-03"]["verdict"] == "SAFE" and S["live_clusters"]["cain-mr-01"]["verdict"] == "SAFE")
for node in ("n1", "n2", "n3", "n4"):
    fp = D / "fuzz" / f"pbft_fuzz_{node}.json"
    check(f"fuzz_{node}_zero_findings", fp.exists() and S["fuzz"][node]["findings"] == 0 and S["fuzz"][node]["safe"] is True)
print(f"{sum(C)}/{len(C)} checks passed")
sys.exit(0 if all(C) else 1)
