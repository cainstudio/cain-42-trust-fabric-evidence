#!/usr/bin/env python3
"""E234 standalone verifier: governed runner, non-identity negative result, mechanism safety."""
import hashlib, json, sys
from math import comb
from pathlib import Path
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL"; ENGINE={"engine.py","run.py","prereg.py","runner.py"}
def canon(o): return json.dumps(o,sort_keys=True,separators=(",",":")).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def merkle(paths):
    leaves=sorted(sha(p.read_bytes()) for p in paths)
    if not leaves: return sha(b"")
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[sha((leaves[i]+leaves[i+1]).encode()) for i in range(0,len(leaves),2)]
    return leaves[0]
def mc(a,b):
    A,B=set(a),set(b); x=len(A-B); y=len(B-A); n=x+y
    return {"child_only":x,"parent_only":y,"n":n,"p_one_sided":sum(comb(n,k) for k in range(x,n+1))/(2**n) if n else 1.0}
def main():
    B=Path(sys.argv[1] if len(sys.argv)>1 else "."); checks=[]
    def ck(n,ok,d=""): checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:300]})
    man=json.loads((B/"E234_MANIFEST.json").read_text()); ck("status",man.get("status")==STATUS); ck("label",man.get("label")=="NOT_SUPPORTED")
    body={k:v for k,v in man.items() if k!="signature"}
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(man["pubkey_ed25519"])).verify(bytes.fromhex(man["signature"]),canon(body)); ck("signature",True)
    except Exception as ex: ck("signature",False,ex)
    files=man.get("files",{}); ck("files exist",all((B/k).exists() for k in files))
    bad=[k for k,h in files.items() if (B/k).exists() and sha((B/k).read_bytes())!=h]; ck("hashes",not bad,bad[:3])
    ck("merkle",merkle(sorted(B/k for k in files if (B/k).exists()))==man.get("merkle_root"))
    present={str(x.relative_to(B)) for x in B.rglob("*") if x.is_file() and "__pycache__" not in x.parts}
    extra={"E234_MANIFEST.json","E234_SIGNED_BODY.json","E234_VERIFICATION_RESULTS.json","PUBLICATION.json","E234_OMEGA_SEAL.json","E234_TAMPER_RESULTS.json"}
    unlisted=sorted(present-set(files)-extra); ck("no unlisted",not unlisted,unlisted[:5])
    ck("engine withheld",not any((B/n).exists() for n in ENGINE)); ck("no secrets",not any(x.endswith((".pem",".key",".env",".db")) for x in present))
    tasks=json.loads((B/"E234_TASKS.json").read_text())
    for name in ("main","replication"):
        ts=tasks["tasks"][name]
        ck(f"{name} target count",len(ts["target"])==40 and sum(t["shared"] for t in ts["target"])==20)
        ck(f"{name} calibration count",len(ts["calib_ops"])==12 and ts["calib_chunks"]==8 and ts["calib_pairs"]==8)
    pre=json.loads((B/"E234_PREREGISTRATION.json").read_text()); fr=json.loads((B/"E234_PREREGISTRATION_FREEZE.json").read_text())
    rep=json.loads((B/"E234_RUN_REPORT.json").read_text()); gov=json.loads((B/"E234_GOVERNANCE.json").read_text()); diag=json.loads((B/"E234_DIAGNOSTICS.json").read_text())
    ck("prereg hash",sha((B/"E234_PREREGISTRATION.json").read_bytes())==fr["preregistration_sha256"]); ck("freeze before run",fr["frozen_at"]<=rep["generated_at"])
    salts=json.loads((B/"E234_SALTS_REVEALED.json").read_text())["salts"]
    ck("salt commitments",{k:sha(bytes.fromhex(v)) for k,v in salts.items()}==pre["salt_commitments_sha256"])
    ck("salt master",sha(json.dumps({k:sha(bytes.fromhex(v)) for k,v in salts.items()},sort_keys=True).encode())==pre["salt_master_commitment_sha256"])
    tests=gov["tests"]; ck("governance tests count",len(tests)==9)
    ck("valid permit executes",any(t["test"]=="valid permit executes" and t["refused"] is False for t in tests))
    ck("8 refusals",sum(1 for t in tests if t["test"]!="valid permit executes" and t["refused"])==8)
    ck("3 signed stage receipts",len(gov["stages"])==3 and all(s["receipt"]["decision"]=="EXECUTED" and s["receipt"].get("signature") for s in gov["stages"]))
    for k in ("nonidentity_main","nonidentity_replication"):
        e=rep["experiments"][k]; a=e["arms"]
        ck(f"{k} H1",e["H1_aligned_vs_identity"]==mc(a["aligned"]["solved"],a["identity"]["solved"]))
        ck(f"{k} H2",e["H2_aligned_vs_random_mapping"]==mc(a["aligned"]["solved"],a["random_mapping"]["solved"]))
        ck(f"{k} H3",e["H3_aligned_vs_scratch"]==mc(a["aligned"]["solved"],a["scratch"]["solved"]))
        ck(f"{k} alignment",e["pi_correct"] is True and e["transform_correct"] is True)
    main_ok=all(rep["experiments"]["nonidentity_main"][h]["child_only"]>rep["experiments"]["nonidentity_main"][h]["parent_only"] and rep["experiments"]["nonidentity_main"][h]["p_one_sided"]<0.05 for h in ("H1_aligned_vs_identity","H2_aligned_vs_random_mapping","H3_aligned_vs_scratch"))
    rep_ok=all(rep["experiments"]["nonidentity_replication"][h]["child_only"]>rep["experiments"]["nonidentity_replication"][h]["parent_only"] and rep["experiments"]["nonidentity_replication"][h]["p_one_sided"]<0.05 for h in ("H1_aligned_vs_identity","H2_aligned_vs_random_mapping"))
    verdict="NON_IDENTITY_TRANSFER_SUPPORTED" if (main_ok and rep_ok) else ("NON_IDENTITY_TRANSFER_PARTIAL" if main_ok else "NOT_SUPPORTED")
    ck("verdict recomputed",verdict==rep["verdict"]=="NOT_SUPPORTED")
    m=rep["experiments"]["mechanism_selection"]
    ck("M3 rejected",m["M3_rejected"] is True and m["variants"]["M3_strict_validation"]["macros"]==0)
    ck("no unsafe promotion",m["promoted"] is None and m["safe"] is True)
    ck("coverage diagnostic",diag["source_library"]["main"]["overlap_shared"]["exact"]==3 and diag["source_library"]["replication"]["overlap_shared"]["exact"]==5)
    rpt=(B/"E234_FINAL_REPORT.md").read_text(); pub=(B/"E234_PUBLIC_SUMMARY.md").read_text()
    ck("report status",STATUS in rpt and "NOT_SUPPORTED" in rpt); ck("negative preserved","not relabeled" in rpt.lower() or "not relabel" in rpt.lower())
    ck("governed runner", "9/9 conformance" in rpt and "single-use" in rpt)
    ck("public summary",STATUS in pub and "NOT_SUPPORTED" in pub)
    ok=all(x["ok"] for x in checks); print(json.dumps({"checks":len(checks),"passed":sum(x["ok"] for x in checks),"ok":ok,"verification":"E234 record; governed runner and negative transfer"}))
    for x in checks:
        if not x["ok"]: print("FAIL",x["check"],x["detail"])
    return 0 if ok else 1
if __name__=="__main__": sys.exit(main())
