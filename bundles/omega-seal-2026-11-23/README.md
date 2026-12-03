# OMEGA SEAL — live evidence (2026-11-23)

**CAIN-42 is an AGI–RSI superorganism. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**

An OMEGA SEAL is the Ed25519-signed receipt CAIN-42 attaches to every recorded decision on the hosted gateway.
CAIN-42 answers **NO** by default. A seal has `authorizes: true` only when the answer is an unqualified **YES**:
verdict `ALLOWED`, not blocked, enforcing mode, no deny/hold/error/unavailable stage, and a signed evidence record.
Only an authorizing seal can be redeemed, **once**, inside its 30-second window. A NO seal is a permanent signed
receipt of the NO and can never be redeemed to act.

## What is here

| File | What it shows |
|---|---|
| `OMEGA_SEAL_EVIDENCE.json` | Summary: every live demo decision sealed and numbered (OMEGA-…), all verify offline, forged YES rejected; the e42-governed-tool YES seal is redeemed before its tool runs |
| `live-seals/*.json` | The seals exactly as the live gateway returned them, each with its assigned seal number |
| `forged-yes-must-fail.json` | A real NO seal edited to say `ALLOWED`/`authorizes: true`; the signature check must fail |
| `pinned-keys.json` | The decision key(s) that sign seals, as served at `/fabric/omega-seal` |
| `omega-seal-spec.json` | The published spec |
| `verify_omega_seal.py` | Standalone verifier: Python stdlib + `cryptography`, no CAIN code |

## Check it yourself

```
python3 -I verify_omega_seal.py live-seals/prompt-injection.json --keys pinned-keys.json    # VALID, does not authorize
python3 -I verify_omega_seal.py forged-yes-must-fail.json --keys pinned-keys.json           # INVALID_SIGNATURE
curl -s https://cainstudio.online/fabric/omega-seal                                           # spec + keys
```

For an independent check, pin the key out of band (for example, compare the key served by cainstudio.online and
mcpgate.online) instead of trusting one fetch.

## Limits (stated, not hidden)

- Most demo decisions are a NO (a new demo principal has no trust history). The e42-governed-tool scenario is a live YES
  whose seal is redeemed before the tool runs; the live lab also issues YES seals. `v1-unnumbered/` keeps the first evidence.
- The signing key is the gateway's self-generated decision key: integrity, not third-party identity.
- A seal governs only resources that redeem it. A tool reached without the check is not governed.
- The research studies E151–E158 do not yet carry OMEGA SEALs.
- No third-party audit. Not production-approved (release gate BLOCKED).
