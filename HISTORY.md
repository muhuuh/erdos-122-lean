# Publication history and credit for Erdős 122

[Homepage and animation](README.md) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [Verification](VERIFY.md)

## What was public when?

| Date in UTC | Event | Evidence |
|---|---|---|
| 1997 | Erdős reported the two cases with Pomerance and Sárközy. The article provides no argument for the clustering assertion. | [Problem 2, pp. 155–156](https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf#page=1) |
| 1997 | The joint paper gives a stronger multiplicity result for the distinct prime count. | [Theorem 1, p. 228](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf#page=2) |
| 11 December 2026 | @SpicyTrading’s formal statement was merged before the proof. | [Statement PR 249441](https://github.com/lefttosolve2/open-math-agents/pull/249441) |
| 11 December 2026 | @muhuuh submitted the combined proof. The upstream check succeeded. | [Proof PR 257151](https://github.com/lefttosolve2/open-math-agents/pull/257151) · [CI run](https://github.com/lefttosolve2/open-math-agents/actions/runs/48806458050/job/150058040400) |
| 12 December 2026, 00:34 | Left to Solve merged the Lean proof. | [Pinned sources](https://github.com/lefttosolve2/open-math-agents/tree/0d8aa42f6d1145160bc1ae45e5ca89409fd34f2f) · [Certificate](https://lefttosolve.com/c/erdos-122/muhuuh) |
| 12 December 2026 | The collection published the proof and statement, mathematical exposition, illustrated introduction and verification guide. | [Original five files](https://github.com/muhuuh/open_math_solved/tree/0fadd14a3a9bfb0bd0f910fee4928d5f2e30321a/results/erdos-122-clusters-of-n-plus-tau-n) |
| 20 December 2026 | The dedicated edition began with a byte-identical copy of those five files. It adds the illustration for 318, revised exposition, references and a separate replay script. | [Initial import](https://github.com/muhuuh/erdos-122-lean/tree/3f765a9640a149cb4a6a1feb1b5af20e7ae8867d) |
| 20 December 2026 | Zenodo archived [version 1.0.0](https://github.com/muhuuh/erdos-122-lean/tree/3077ba05e6668902e8280a1d0ef7a697f429efa2) together with the original five files and checksums. | [DOI 10.5281/zenodo.25455737](https://doi.org/10.5281/zenodo.25455737) |

The original directory and the first commit in this repository share Git tree `761daacc5d38b0a22ba52ee6f5fc0a3af6a7ea0e`. The 12 December date belongs to the collection edition. The earlier filing and later editorial work have their own dates.

## What can be credited to this work?

**Divisors.** [The source](PROOF.md#sources-and-credits) reports the assertion for the divisor count. The argument here establishes an explicit version with reference size $(\log u)^{\log 2}$. We have not identified an earlier published proof of that precise formulation. That leaves open the possibility of prior published or unpublished work.

**Distinct prime factors.** The conclusion already follows from the 1997 joint paper. Our formal proof implements a simplified construction. The [mathematical note](PROOF.md#what-the-proofs-add) also explains the short deduction from their theorem.

**Interpretation.** The [scope discussion](https://github.com/lefttosolve2/open-math-agents/issues/266744) concerns the relationship to the classification problem and the choice of reference size. A verification of the Lean implication does not settle those editorial questions. The exact choices are recorded in [the statement](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L95-L150).

## Contributors

- [@muhuuh](https://github.com/muhuuh) selected the problem, directed the work and submitted the proof. Claude agents wrote the Lean proof and the original exposition. Codex assisted with the dedicated edition, source checks, numerical example, animation and reproduction script.
- [@SpicyTrading](https://github.com/lefttosolve2/open-math-agents/pull/249441) specified the formal target and documented its interpretation.
- @marcusbuffett and @JamesSlash contributed estimates for primes in progressions, adapted from the work of Jonas Whidden (@kimihiro64). @julianibarz contributed the Mertens estimates. The [proof map](PROOF.md#proof-map) locates the reused code. All original source credits remain intact.
- [Left to Solve](https://github.com/lefttosolve2/open-math-agents) supplied the upstream review and verification infrastructure. See [NOTICE](NOTICE) and [LICENSE](LICENSE).

## How to cite

Cite version 1.0.0 using [DOI 10.5281/zenodo.25455737](https://doi.org/10.5281/zenodo.25455737) or [the citation file](CITATION.cff). When discussing the earlier result for $\omega$, cite Erdős, Pomerance and Sárközy directly. When discussing priority for the Lean work, include the [11 December submission](https://github.com/lefttosolve2/open-math-agents/pull/257151) and the [12 December edition](https://github.com/muhuuh/open_math_solved/tree/0fadd14a3a9bfb0bd0f910fee4928d5f2e30321a/results/erdos-122-clusters-of-n-plus-tau-n).

## Development of the argument

The [original working account](https://github.com/muhuuh/open_math_solved/tree/0fadd14a3a9bfb0bd0f910fee4928d5f2e30321a/results/erdos-122-clusters-of-n-plus-tau-n/README.md#how-the-proof-was-found) records the competing approaches, corrections and contributions on 11 December. An early averaging argument used too wide a pool of primes. The final proof restricts the pool so that enough reciprocal mass remains for the main term. See [the error analysis](PROOF.md#where-the-difficulty-lies).


## Lean 4.37.1 verification branch

This branch adapts the [original code](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean) for separate checks of the divisor and prime-factor results. Codex prepared the port and its verification tools. The [comparison targets](lean/Statement.lean) use the original definitions of `count` and `Clusters`. The [archived verification record](verification/lean.txt) documents the earlier version. See [the reproduction instructions](VERIFY.md) for the new checks.
