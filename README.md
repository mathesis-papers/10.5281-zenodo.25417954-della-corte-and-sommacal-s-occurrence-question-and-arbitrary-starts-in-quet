# Della Corte and Sommacal's occurrence question and arbitrary starts in Quet's divisibility-count sequence

**Authors:** Haobo Ma, Wenlin Zhang

We answer Della Corte's Question 1 (MathOverflow 376929, revision 7) and Sommacal's main question (MathOverflow 515669, revision 1) affirmatively for positive integers. Finitely many threes would force residue avoidance and sublinear multiplicities, so every positive integer occurs in Quet's divisibility-count sequence (OEIS A124056). For any nonempty finite list of positive initial terms, the recurrence contains every sufficiently large integer. Every positive integer occurs when the initial list consists of one positive integer. We also prove the exact shift for Sommacal's zero-start variant.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25417955](https://doi.org/10.5281/zenodo.25417955)
- Concept DOI: [https://doi.org/10.5281/zenodo.25417954](https://doi.org/10.5281/zenodo.25417954)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [oeis-a124056-positive-integer-occurrence](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a124056-positive-integer-occurrence?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Della Corte and Sommacal's occurrence question and arbitrary starts in Quet's divisibility-count sequence. Mathesis, version 3. https://doi.org/10.5281/zenodo.25417955

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/2d36357927d1d19934b649ad58ed6e28bddf58e2/D5/S3/Arith/Recurrence/A124056Occurrence.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
