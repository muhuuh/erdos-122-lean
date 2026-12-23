# Verify both clustering results

[Homepage and animation](README.md) · [Illustrated guide](ONE_PAGER.md) · [Full mathematical proof](PROOF.md) · [Publication history](HISTORY.md)

## Choose a check

| Goal | Start here |
|---|---|
| Inspect the target | [Definition and both cases](lean/Statement.lean#L129-L150) · [Final proof](lean/Proof.lean#L8572-L8575) |
| Check the recorded results | [Automatic check on GitHub](https://github.com/muhuuh/erdos-122-lean/actions/workflows/lean.yml) · [Local run](verification/lean.txt) · [Original CI](https://github.com/lefttosolve2/open-math-agents/actions/runs/48806458050/job/150058040400) |
| Rebuild the two bundled files | [Standalone instructions](#run-the-bundled-check) |
| Reproduce the upstream submission | [Original checker](#run-the-upstream-checker) |

## Run the bundled check

To check the archived version, download and extract `erdos-122-lean-1.0.0.zip` from Zenodo ([DOI 10.5281/zenodo.25455737](https://doi.org/10.5281/zenodo.25455737)). Open the extracted `erdos-122-lean-1.0.0` directory and start at `elan toolchain install` in the commands below. The archive includes checksums for the source files.

Install Git, [Elan](https://github.com/leanprover/elan) and Python 3.10 or later. Allow several gigabytes for Mathlib. In a terminal with Bash, run the following commands. Use a fresh directory or an existing cached checkout of the exact Mathlib revision.

```bash
git clone --config core.autocrlf=false https://github.com/muhuuh/erdos-122-lean.git
cd erdos-122-lean
elan toolchain install leanprover/lean4:v4.33.1
git clone --config core.autocrlf=false --branch v4.33.1 --depth 1 https://github.com/leanprover-community/mathlib4.git ../mathlib-122
git -C ../mathlib-122 rev-parse HEAD
(cd ../mathlib-122 && lake exe cache get)
python3 verify.py ../mathlib-122
```

The revision must match the pin below. You can also pass the Mathlib directory from an existing Lake project to [verify.py](verify.py). On Windows, use `python -X utf8 verify.py PATH_TO_MATHLIB` with the same cached dependencies. Keep LF line endings for both inputs.

The script checks the hashes, compiles a fresh copy of the statement and then compiles the original proof with a type check and an axiom report appended. It does not import an existing build of this solution. The expected result is a type match for `OMA.solution` and precisely `Classical.choice`, `Quot.sound` and `propext`.

**Why is there a `sorry` in the statement file?** The upstream framework separates the target from its solution. The guard checks the type of the target. An appeal to the placeholder as a proof would introduce `sorryAx`. The script rejects that and every other unexpected axiom.

**Scope of the replay.** On 20 December 2026 the bundled check passed on Windows with a fresh checkout of the two source files, a new compilation directory and a previously built Mathlib cache. The check took 434 seconds. The upstream run used a different verification script.

**Automatic check.** On 23 December 2026 the same script passed on a new Linux machine at GitHub, with a fresh download of Mathlib and its prebuilt cache. It took 93 seconds. [Run](https://github.com/muhuuh/erdos-122-lean/actions/runs/51344157392). GitHub repeats the check whenever the Lean files, the script or the pinned Lean version change. We have not run a separate external kernel.

## Upstream record

These steps rebuild the merged proof with the upstream checker. The target is `OMA.S_erdos_122.main` and the proof is `OMA.solution`. The checker confirms that `OMA.solution` has exactly the target's type and reports the axioms the proof uses. [Merged PR](https://github.com/lefttosolve2/open-math-agents/pull/257151) · [Passing CI check](https://github.com/lefttosolve2/open-math-agents/actions/runs/48806458050/job/150058040400)

## Pinned sources

| Component | Pin |
|---|---|
| Left to Solve merge | `0d8aa42f6d1145160bc1ae45e5ca89409fd34f2f` |
| Formal Conjectures | `9097e2f90e66d2f6244209cb1c07f7120d17ec53` |
| Lean | `leanprover/lean4:v4.33.1` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |

| Bundled file | SHA-256 |
|---|---|
| [`lean/Statement.lean`](lean/Statement.lean) | `ac9f70550d6889bf5c426649dc9aa56ec8d3c2cdb8d3a15430f18bf2add0f253` |
| [`lean/Proof.lean`](lean/Proof.lean) | `11cc3dac0a4248264591d777d9e0a3780bd212520364ecee66dc0e6f5f89d036` |

The files come from [the pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/0d8aa42f6d1145160bc1ae45e5ca89409fd34f2f/statements/erdos-122.lean) and [the pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/0d8aa42f6d1145160bc1ae45e5ca89409fd34f2f/proofs/erdos-122.lean). The statement module contains the catalog's placeholder proof (`sorry`) of the target. The axiom report for `OMA.solution` confirms that the proof does not depend on that placeholder.

The hashes are for the repository bytes with LF line endings. On Windows, compare against the raw blobs or use a checkout with `core.autocrlf=false`.

## Run the upstream checker

You need Bash, plus Git, Python 3, GNU coreutils (including `timeout`), and Elan on your `PATH`. On Windows, run the same commands in WSL. The Mathlib cache requires several gigabytes of disk space. [Elan](https://github.com/leanprover/elan)

```bash
git clone --config core.autocrlf=false --filter=blob:none https://github.com/lefttosolve2/open-math-agents.git
cd open-math-agents
git checkout --detach 0d8aa42f6d1145160bc1ae45e5ca89409fd34f2f

git clone https://github.com/google-deepmind/formal-conjectures.git .oma/formal-conjectures
git -C .oma/formal-conjectures checkout --detach 9097e2f90e66d2f6244209cb1c07f7120d17ec53
(cd .oma/formal-conjectures && lake exe cache get)

bash tools/check.sh proofs/erdos-122.lean verdict-erdos-122.json
python3 -m json.tool verdict-erdos-122.json
```

**What the checker does.** `tools/check.sh` lints the file (for example, it rejects `sorry`). It builds the catalog's statements as the Lean library `OMAStatements` inside the formal-conjectures checkout, which is how `import OMAStatements.S_erdos_122` resolves. It then appends a guard, `example : type_of% @_root_.OMA.S_erdos_122.main := _root_.OMA.solution`, and `#print axioms OMA.solution` to a copy of the proof. It compiles that copy with a 30-minute limit and accepts only if there are no errors and every axiom is one of `propext`, `Classical.choice`, and `Quot.sound`.

The expected verdict is `accepted`, with axioms `propext`, `Classical.choice`, and `Quot.sound`. A warning about the placeholder in the separate statement module is part of the upstream layout.

## Our runs

| Run | Result |
|---|---|
| Upstream checker on a laptop, 11 Dec 2026, 14:44 UTC | `accepted`, 243 s, axioms `propext`, `Classical.choice`, `Quot.sound` |
| Upstream CI on the pull request, 11 Dec 2026, 14:49–14:53 UTC | `success` |
