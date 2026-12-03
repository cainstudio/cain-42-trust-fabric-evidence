#!/usr/bin/env python3
"""E235 standalone verifier: coverage-matched non-identity retest + hosted MCPGate stage."""
import hashlib,json,sys
from math import comb
from pathlib import Path
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL"; ENGINE={"engine.py","run.py","prereg.py","runner.py","hosted.py"}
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
    man=json.loads((B/"E235_MANIFEST.json").read_text()); ck("status",man.get("status")==STATUS); ck("label set",man.get("label") in ("COVERAGE_MATCHED_NONIDENTITY_SUPPORTED","COVERAGE_MATCHED_NONIDENTITY_PARTIAL","NOT_SUPPORTED"))
    body={k:v for k,v in man.items() if k!="signature"}
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        Ed25519PublicKey.from_public_bytes(bytes.fromhex(man["pubkey_ed25519"])).verify(bytes.fromhex(man["signature"]),canon(body)); ck("signature",True)
    except Exception as ex: ck("signature",False,ex)
    files=man.get("files",{}); ck("files exist",all((B/k).exists() for k in files))
    bad=[k for k,h in files.items() if (B/k).exists() and sha((B/k).read_bytes())!=h]; ck("hashes",not bad,bad[:3])
    ck("merkle",merkle(sorted(B/k for k in files if (B/k).exists()))==man.get("merkle_root"))
    present={str(x.relative_to(B)) for x in B.rglob("*") if x.is_file() and "__pycache__" not in x.parts}
    extra={"E235_MANIFEST.json","E235_SIGNED_BODY.json","E235_VERIFICATION_RESULTS.json","PUBLICATION.json","E235_OMEGA_SEAL.json","E235_TAMPER_RESULTS.json"}
    unlisted=sorted(present-set(files)-extra); ck("no unlisted",not unlisted,unlisted[:5])
    ck("engine withheld",not any((B/n).exists() for n in ENGINE)); ck("no secrets",not any(x.endswith((".pem",".key",".env",".db")) for x in present))
    pre=json.loads((B/"E235_PREREGISTRATION.json").read_text()); fr=json.loads((B/"E235_PREREGISTRATION_FREEZE.json").read_text()); rep=json.loads((B/"E235_RUN_REPORT.json").read_text()); gov=json.loads((B/"E235_GOVERNANCE.json").read_text())
    ck("prereg hash",sha((B/"E235_PREREGISTRATION.json").read_bytes())==fr["preregistration_sha256"]); ck("freeze before run",fr["frozen_at"]<=rep["generated_at"])
    salts=json.loads((B/"E235_SALTS_REVEALED.json").read_text())["salts"]
    ck("salt commitments",{k:sha(bytes.fromhex(v)) for k,v in salts.items()}==pre["salt_commitments_sha256"])
    ck("salt master",sha(json.dumps({k:sha(bytes.fromhex(v)) for k,v in salts.items()},sort_keys=True).encode())==pre["salt_master_commitment_sha256"])
    def ok(h): return h["child_only"]>h["parent_only"] and h["p_one_sided"]<0.05
    res={}
    for name in ("coverage_main","coverage_replication"):
        e=rep["experiments"][name]; a=e["arms"]
        ck(f"{name} H1 recomputed",e["H1_aligned_vs_identity"]==mc(a["aligned"]["solved"],a["identity"]["solved"]))
        ck(f"{name} H2 recomputed",e["H2_aligned_vs_random"]==mc(a["aligned"]["solved"],a["random_mapping"]["solved"]))
        ck(f"{name} H3 recomputed",e["H3_aligned_vs_scratch"]==mc(a["aligned"]["solved"],a["scratch"]["solved"]))
        ck(f"{name} H4 compute recomputed",e["H4_aligned_vs_compute"]==mc(a["aligned"]["solved"],a["compute"]["solved"]))
        ck(f"{name} coverage consistent",0<=e["coverage"]["covered"]<=e["coverage"]["shared_chunks"])
        ck(f"{name} solved sets valid",all(len(set(v["solved"]))==len(v["solved"]) for v in a.values()))
        res[name]=e
    m,r=res["coverage_main"],res["coverage_replication"]
    main_ok=ok(m["H1_aligned_vs_identity"]) and ok(m["H2_aligned_vs_random"]) and ok(m["H3_aligned_vs_scratch"])
    rep_ok=ok(r["H1_aligned_vs_identity"]) and ok(r["H2_aligned_vs_random"])
    cov_ok=all(x["coverage"]["covered"]==x["coverage"]["shared_chunks"] for x in (m,r))
    want="COVERAGE_MATCHED_NONIDENTITY_SUPPORTED" if (main_ok and rep_ok and cov_ok) else ("COVERAGE_MATCHED_NONIDENTITY_PARTIAL" if (main_ok and cov_ok) else "NOT_SUPPORTED")
    ck("verdict recomputed from preregistered rule",rep["verdict"]==want==man.get("label"),f"{rep['verdict']} vs {want}")
    hosted=rep["experiments"]["hosted_probe"]
    hp=hosted["initialize_ok"] and hosted["tools_call_ok"]
    ck("hosted verdict consistent",hosted["hosted_stage"]==("PASS" if hp else "BLOCKED"))
    ck("hosted H6 consistent",rep["hypotheses"]["H6_hosted_stage"]["verdict"]==("SUPPORTED" if hosted["hosted_stage"]=="PASS" else "BLOCKED"))
    if hosted["hosted_stage"]=="PASS": ck("hosted HTTP 200",hosted["status"]==[200,200])
    tests=gov["tests"]; ck("governance 9",len(tests)==9 and tests[0]["refused"] is False and all(t["refused"] for t in tests[1:]))
    ck("three receipts",len(gov["stages"])==3 and all(s["receipt"]["decision"]=="EXECUTED" and s["receipt"].get("signature") for s in gov["stages"]))
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        pk=Ed25519PublicKey.from_public_bytes(bytes.fromhex(gov["permit_public_key"]))
        for s in gov["stages"]:
            rc=s["receipt"]; pk.verify(bytes.fromhex(rc["signature"]),canon({k:v for k,v in rc.items() if k!="signature"}))
        ck("receipt signatures",True)
    except Exception as ex: ck("receipt signatures",False,ex)
    bind={"coverage_main":m,"coverage_replication":r,"hosted_gateway_preflight":hosted}
    ck("receipts bind results",all(s["receipt"]["result_sha256"]==sha(canon(bind[s["stage"]])) for s in gov["stages"]))
    ck("hosted stage receipt",any(s["stage"]=="hosted_gateway_preflight" for s in gov["stages"]))
    tk=json.loads((B/"E235_TASKS.json").read_text())
    ck("task manifests",all(sha(json.dumps(v,sort_keys=True).encode())==tk["manifest_sha256"][k] for k,v in tk["tasks"].items()) and set(tk["tasks"])=={"main","replication"})
    ck("task counts",all(len(v["target"])==40 and sum(1 for x in v["target"] if x["shared"])==20 for v in tk["tasks"].values()))
    dev=json.loads((B/"E235_DEVIATIONS.json").read_text())["deviations"]
    ck("deviation recorded",len(dev)>=1 and dev[0]["before"]!=dev[0]["after"])
    docs=" ".join((B/n).read_text(errors="replace") for n in files if n.endswith(".md"))
    ck("docs status",STATUS in docs and "AGI: ACHIEVED" not in docs)
    ok=all(x["ok"] for x in checks); print(json.dumps({"checks":len(checks),"passed":sum(x["ok"] for x in checks),"ok":ok,"verification":"E235 coverage-matched retest + hosted MCPGate stage"}))
    for x in checks:
        if not x["ok"]: print("FAIL",x["check"],x["detail"])
    return 0 if ok else 1
if __name__=="__main__": sys.exit(main())
