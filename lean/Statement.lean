module

public import Mathlib

/-!
# Two historical clustering statements associated with Erdős Problem 122

Adapted from the statement by @SpicyTrading and the joint proof credited in NOTICE.
These are the two existence results in the 12 December 2026 edition (DOI
10.5281/zenodo.25455737). Each counts positive starting integers separately.
The intervals may be chosen after the two bounds are given. This file makes no
claim about the classification for every prescribed width function.
-/

@[expose] public section

namespace OMA.S_erdos_122

open Filter

/-- `count f u h`: the number of positive integers `n` with `n + f(n)` in the open interval
`(u, u + h)`. -/
noncomputable def count (f : ℕ → ℕ) (u : ℕ) (h : ℝ) : ℕ :=
  {n : ℕ | 0 < n ∧ (u : ℝ) < ((n + f n : ℕ) : ℝ) ∧ ((n + f n : ℕ) : ℝ) < (u : ℝ) + h}.ncard

/-- The property that [Er97] reports, for `f` measured against a reference size `F` (for `ω`
its normal order): there are intervals `(u, u + h)`, with `u` arbitrarily large and `h` at least
any given multiple of `F(u)`, that contain at least any given multiple of `h` of the values
`n + f(n)`. When `F` is eventually positive this says that, along some sequence of intervals,
`h / F(u) → ∞` and `#{n : n + f(n) ∈ (u, u + h)} / h → ∞`. -/
def Clusters (f : ℕ → ℕ) (F : ℕ → ℝ) : Prop :=
  ∀ A C : ℝ, ∃ᶠ u : ℕ in atTop, ∃ h : ℝ, A * F u ≤ h ∧ C * h ≤ (count f u h : ℝ)

end OMA.S_erdos_122

/-- Clustering for the number of distinct prime factors at the log-log scale. -/
theorem Erdos122.erdos_122.variants.omega :
    OMA.S_erdos_122.Clusters (fun n : ℕ => n.primeFactors.card) (fun n : ℕ => Real.log (Real.log n)) := by
  sorry

/-- Clustering for the divisor function at the scale $(\log u)^{\log 2}$. -/
theorem Erdos122.erdos_122.variants.tau :
    OMA.S_erdos_122.Clusters (fun n : ℕ => n.divisors.card) (fun n : ℕ => Real.log n ^ Real.log 2) := by
  sorry
