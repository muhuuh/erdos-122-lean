# Checking the two clustering proofs

The [statement file](lean/Statement.lean) defines the count, gives the quantifiers for clustering and states the two theorems. Read it first. It permits a new interval for each pair of bounds. The two deliberate `sorry` placeholders are the comparison targets. The [proof file](lean/Proof.lean) imports Mathlib independently, proves the conjunction and extracts each result.

## Prepare the checkout

Use the pinned Lean 4.37.1 toolchain with the Mathlib revision in [lakefile.toml](lakefile.toml). Use a fresh checkout with no prior .lake directory. On Linux, as an unprivileged user with Bubblewrap installed, prepare the dependencies from the repository root

```sh
lake exe cache get
```

This fills the dependency cache. Run Comparator before building the local proof modules so that it compiles them in its own sandbox.

## Compare the declarations

From that same directory run

```sh
lake comparator --json
```

[comparator.json](comparator.json) asks Lean to check both declarations, their types and dependencies. Keep sandboxing enabled. A local pass gives evidence about the specified statements. The registry performs its own verification and editorial review.

## Inspect the axiom reports

```sh
python3 verify.py
```

This standard-library script builds both modules, checks the named results against the three permitted axioms and reports source hashes. Expect two deliberate placeholder warnings in the statement file. The Lean 4.37.1 port also produces deprecation and style warnings in the proof file. Neither proof relies on a placeholder.

## Original publication

The [original instructions](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/VERIFY.md) and [saved results](verification/lean.txt) refer to the conjunction checked with Lean 4.33.1. The [Zenodo archive](https://doi.org/10.5281/zenodo.25455737) preserves that edition. The classification for every admissible width remains a separate question.
