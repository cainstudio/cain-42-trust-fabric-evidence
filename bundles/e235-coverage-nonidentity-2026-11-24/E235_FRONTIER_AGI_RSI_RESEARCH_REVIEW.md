# E235 — Frontier AGI–RSI research review

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Written 2026-11-24 (after the E235 freeze, before reading the E235 result). The review was **not used to change the E235 design**. The preregistration (`E235_PREREGISTRATION.json`, frozen 21:42:21Z) is unchanged. It records what the field reports, what CAIN-42 has already measured, and which follow-up experiments are justified.

**How sources were read:** the four recent preprints below were found by web search on 2026-11-24. They were read **at the level of the abstract and secondary summaries**, not the full text. Their claims are reported as *the authors' claims*, not as replicated facts. Older works (DreamCoder, DGM, EWC) are established, peer-reviewed or conference-accepted references.

## 1. Sources

| # | Source | Status | Reported contribution | Evidence quality (as read) | Limits |
|---|---|---|---|---|---|
| S1 | Srikanth, Zhao, Xu, Wu, Jiang — *Recursive self-improvement of AI research agents* (AIDE²), arXiv:2609.26457 | preprint, Sept 2026 | Bi-level loop: the agent proposes edits to its own code, benchmarks the variants on AI R&D tasks and keeps those that win on hidden evaluations. The authors report 7 accepted changes in 8 days (search policy, memory compression), a match with a human-built agent on 4 held-out benchmarks, and reward hacking falling from 55% to 32%. | Abstract + secondary coverage only | No compute budget, hidden-evaluation construction or per-change diagnostics in the abstract |
| S2 | Gui, Celi, Zou, Yin, Wu, Yang — *DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses*, arXiv:2610.23839 | preprint, Oct 2026 | Hypothesis trees built by multi-agent evolutionary search, compiled into executable tasks. Three mechanisms: hypothesis credit optimisation, harness replay, rediscovery. The authors state that passing execution does not establish scientific validity. | Secondary summaries only | Human ratings are preliminary; evaluation details unverified |
| S3 | Zhang, Hu, Lu, Lange, Clune — *Darwin Gödel Machine*, arXiv:2505.22954 (ICLR 2026) | conference paper | Archive of self-modified coding agents, open-ended parent selection, empirical (not proved) acceptance. Reported SWE-bench 20.0% → 50.0%. Ablations show both self-modification and the archive are needed. | Peer-reviewed venue | The archive and selection process are fixed (the improver of the improver is not modified) |
| S4 | Ellis et al. — *DreamCoder*, PLDI 2021 / arXiv:2006.08381 | peer-reviewed | Wake-sleep library learning: abstractions are refactored from solved programs and a recognition model learns to use them. Easy problems bootstrap hard ones. | Peer-reviewed | Reuse is within a corpus, not shown across unseen domains |
| S5 | Kirkpatrick et al. — *Overcoming catastrophic forgetting* (EWC), PNAS 2017 | peer-reviewed | Retention requires measuring old tasks after each update | Peer-reviewed | Neural weights; CAIN learners are symbolic libraries |

## 2. Relevance to CAIN-42, and what CAIN has already measured

| Direction | What the literature suggests | What CAIN-42 has measured (own evidence, same team) | Adopted technique → hypothesis → experiment |
|---|---|---|---|
| RSI of research agents (S1, S3) | Accept self-edits only on hidden evaluations; keep an archive | E129/E135 bounded positives; E145 harmful promotion rule; E146/E147 inconclusive; E172 improved its own improvement process (+0.067, replicated, designed policy space); E180 multigeneration compounding NOT supported after generation 1 | Hidden-evaluation acceptance has been CAIN practice since E146 — **already adopted**. *Archive-based parent selection* (S3) is **not yet tested** → proposed E236-A (see §3) |
| Recursive discovery (S2) | Credit assignment over hypothesis steps; harness replay | E157 evidence-guided sweep +0.048; G3 failure-memory REJECTED; E144 O4 discovery lost to matched random | Hypothesis credit assignment **not implemented** → proposed, not run |
| Library learning / transfer (S4) | Abstractions from solved programs bootstrap harder ones | E201–E203 equal-search library advantage (final point, new families); E232 content transfer 13/40 vs 1 random (shared concepts only); **E234 non-identity transfer NOT_SUPPORTED, likely due to source coverage (3/6)** | **E235 tests this directly**: does coverage repair make non-identity transfer reliable? (H1–H5) |
| Continual learning (S5) | Re-test old tasks after every update | E201/E202 retention checks within a domain; no permanent cross-generation retention suite | Retention suite **not built** in E235 → NOT TESTED, deferred |
| Governed execution | (CAIN-specific) | E234 in-process MCPGate runner 9/9 | **E235 H6/H7**: route one stage through the hosted `cainstudio.online/mcp` gateway |

## 3. Testable follow-ups (not run in E235)

1. **E236-A, archive parent selection (S3):** compare an archive-sampled parent with greedy best-parent on the E201 macro-library domain, matched on candidates. Preregister: archive > greedy at generation ≥ 3 on fresh salts.
2. **E236-B, retention suite (S5):** freeze every accepted library since E201. Re-test all of them on their original sealed tasks after each new acceptance. Reject on any regression that is significant on its own sealed set.
3. **E236-C, credit assignment (S2):** attribute validated improvements to proposer steps. Test whether credit-weighted proposing beats uniform proposing at equal compute.

None of these is claimed. They depend on the E235 outcome and owner prioritisation.

## Sources
- [AIDE², arXiv:2609.26457](https://arxiv.org/pdf/2609.26457)
- [DiscoveryRSI, arXiv:2610.23839](https://arxiv.org/pdf/2610.23839)
- [Darwin Gödel Machine, arXiv:2505.22954](https://arxiv.org/abs/2505.22954)
- [DreamCoder, arXiv:2006.08381](https://arxiv.org/pdf/2006.08381)
- Kirkpatrick et al., PNAS 114(13), 2017 (EWC)
