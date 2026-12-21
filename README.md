# Erdős Problem 122 · How divisor counts make numbers cluster

> **Palomar verification branch · Lean 4.37.1**
>
> Keep `palomar-122` separate. **Do not merge it into `main`.** The [published Lean 4.33.1 edition](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/README.md) preserves the original proof and its verification environment. This branch lets [Comparator](VERIFY.md) check the [two historical statements](lean/Statement.lean) separately against the [proofs](lean/Proof.lean) on a newer toolchain.

The source line references below and the Zenodo citation refer to the original edition. See [the branch history](HISTORY.md#lean-4371-verification-branch) for how the two editions relate.

Start at **300** and add the number of its divisors. You reach **318**. Start at 306, 310 or 314 and follow the same rule. You land on 318 every time. Now count distinct prime factors instead. Three other starting numbers reach the very same spot.

How crowded can an interval get? **For either rule, the number of inputs landing in a suitable interval can exceed its width by any factor you choose.** This remains true arbitrarily far along the number line, even when we require the interval to be wide compared with the scale of the step.

[Original files · 12 December 2026](https://github.com/muhuuh/open_math_solved/tree/0fadd14a3a9bfb0bd0f910fee4928d5f2e30321a/results/erdos-122-clusters-of-n-plus-tau-n) · [Illustrated guide](ONE_PAGER.md) · [Mathematical proof](PROOF.md) · [Verify in Lean](VERIFY.md) · [History and credit](HISTORY.md) · [DOI 10.5281/zenodo.25455737](https://doi.org/10.5281/zenodo.25455737)

[![Four teal steps add divisor counts to 300, 306, 310 and 314. Three amber steps add distinct prime counts to 315, 316 and 317. All seven end at 318.](figures/seven-ways.gif)](ONE_PAGER.md)

[Still image and arithmetic](ONE_PAGER.md#seven-ways-to-reach-318) · [Recreate the animation](figures/draw.py)

**Scope.** We prove two historical cases associated with [Problem 122](https://www.erdosproblems.com/122) under a precise interpretation of [Erdős’s 1997 report](https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf#page=1). The broader question asks which functions work for *every* width satisfying a different condition. It remains separate.

| Where to start | On this page |
|---|---|
| A first encounter | [Counting inputs](#why-count-the-inputs) · [From one example to a theorem](#what-can-grow-without-limit) |
| The divisor case | [How to control the exact step](#part-i-the-divisor-count) · [Detailed τ argument](#divisor-case) |
| The distinct prime case | [A shorter construction](#part-ii-the-distinct-prime-count) · [Detailed ω argument](#prime-factor-case) |
| The mathematics | [Precise statement](#statement) · [Prior work](#what-the-proofs-add) · [Which question is answered?](#scope-and-interpretation) |
| Verification | [What Lean checked](#what-lean-checked) · [Proof map](#proof-map) · [Sources and credits](#sources-and-credits) |

## Why count the inputs?

For each positive integer $n$, take one step to the right by $f(n)$. We count **how many different starting numbers** end inside an interval. Several can land on the same integer. Each counts once.

For example, $300=2^2\cdot3\cdot5^2$. A divisor can contain zero, one or two factors of 2, zero or one factor of 3, and zero, one or two factors of 5. That gives $3\cdot2\cdot3=18$ choices. Write $\tau(300)=18$. The other rule counts only the three distinct primes, so $\omega(300)=3$.

| Rule | Inputs that arrive at 318 | Number of inputs |
|---|---|---:|
| Add the number of divisors, $\tau(n)$ | $300+18$, $306+12$, $310+8$, $314+4$ | 4 |
| Add the number of distinct prime factors, $\omega(n)$ | $315+3$, $316+2$, $317+1$ | 3 |

The open interval $(317,319)$ has width 2. Only 318 lies strictly inside. Its counts per unit of width are $4/2=2$ and $3/2=1.5$. We keep the rules separate throughout.

## What can grow without limit?

Choose **two targets**. For example, insist that the interval be at least ten times the reference size of a step, and that at least 100 times its width in inputs land inside. For either rule, the theorem gives such an interval beyond any starting point. You can raise both targets as high as you like. The intervals for the two rules may differ.

A single coincidence at 318 cannot prove this. The central difficulty is arranging many steps at once while the interval itself gets wider.

## Part I. The divisor count

A number made of $K$ distinct primes, each used once, has exactly $2^K$ divisors. Each prime is either in a divisor or out. Suppose we want a number to arrive at $u+i$. Try starting at $n=u+i-2^K$. If we can make that starting number a product of the right kind, it lands exactly where we want.

One value of $K$ gives at most one start for each destination. The argument uses **many different values of $K$** and counts how often the required factorizations occur. Averaging over choices of prime factors lets us control the total error. A large average guarantees at least one successful choice.

[Follow the divisor argument](PROOF.md#divisor-case) · [See the exact divisor calculation in Lean](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7006)

## Part II. The distinct prime count

Start $j$ places to the left of $u$. If the starting number has $j+1$ distinct prime factors, it lands at $u+1$. A few extra primes move it only a few places farther. That tolerance makes this case easier.

We assign different primes to the different starts. The Chinese remainder theorem arranges all the required divisibilities at once. A counting argument then finds a choice for which the extra primes never take a step past the end of the interval.

[Follow the prime-factor argument](PROOF.md#prime-factor-case) · [See the result in Lean](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L626)

## What Lean checked

[One final theorem](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8572-L8575) proves the conjunction of two statements. Both compare the number of inputs with the interval width. The scale against which the width is measured changes.

| Function | Reference size at the left endpoint $u$ | Status of the mathematics |
|---|---|---|
| $\tau(n)$ counts divisors | $(\log u)^{\log 2}$ | Erdős reported the result. We give an explicit argument for this choice of scale. Priority remains unconfirmed. |
| $\omega(n)$ counts distinct prime factors | $\log\log u$ | Follows from [Erdős, Pomerance and Sárközy, Theorem 1](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf#page=2). We give a direct formalization using a simplified construction. |

The targets were written by [@SpicyTrading](https://github.com/lefttosolve2/open-math-agents/pull/249441) before the [proof submission](https://github.com/lefttosolve2/open-math-agents/pull/257151). Claude agents working under [@muhuuh](https://github.com/muhuuh) wrote the proof using prior Lean work. The [credits](HISTORY.md) identify the contributors. The line references below point to the original proof. This branch adapts it to Lean 4.37.1 and gives each result its own name.

Lean checks the exact quantified statement below. Historical interpretation, priority and the additional consequences discussed here require separate mathematical judgment. [Reproduction and axiom checks](VERIFY.md) · [Review of the scope](https://github.com/lefttosolve2/open-math-agents/issues/266744)

## Statement

For a function $f$ on the positive integers, let $\mathrm{count}_f(u,h)$ be the number of positive integers $n$ with $u<n+f(n)<u+h$. Say that $f$ **clusters against** a reference size $F$ if for all $A$ and $C$ there are arbitrarily large $u$ and a width $h\ge A\,F(u)$ with $\mathrm{count}_f(u,h)\ge C\,h$. If $F$ is eventually positive, this says that along some sequence of intervals both $h/F(u)\to\infty$ and $\mathrm{count}_f(u,h)/h\to\infty$. [`count`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L131) · [`Clusters`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L139)

```lean
theorem main :
    Clusters (fun n : ℕ => n.primeFactors.card) (fun n : ℕ => Real.log (Real.log n)) ∧
    Clusters (fun n : ℕ => n.divisors.card) (fun n : ℕ => Real.log n ^ Real.log 2)
```

[Statement](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L146) · [Checked theorem](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8572)

## What the proofs add

**The divisor case.** [Erdős’s report](https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf#page=1) attributes both claims to joint work with Pomerance and Sárközy. It gives no proof of the divisor case. We have not located a prior published proof of the precise $\tau$ statement above. That search cannot establish priority. The argument here forces an exact divisor count and averages the error terms over randomized choices of primes. [Why a fixed choice is difficult](#where-the-difficulty-lies)

**The prime-factor case.** In [Theorem 1, p. 228](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf#page=2), Erdős, Pomerance and Sárközy show that for every sufficiently large $x$, some $b\le x$ has more than $c\sqrt{\log x}/\log\log x$ representations $m+\omega(m)=b$. Such $b$ must become unbounded, since a fixed $b$ has at most $b$ positive inputs. Put $u=b-1$ and $h=\max(2,A\log\log u)$. Every one of those inputs lands in $(u,u+h)$. For fixed $A,C>0$, the lower bound eventually exceeds $C h$ since $h=O_A(\log\log x)$. Thus this published theorem already implies the required clustering for $\omega$.

**Our route to the $\omega$ case is a simplification of theirs.** The Lean proof follows the CRT construction of the [EPS97] proof and its Lemmas 3 and 4 (a divisor sum on an arithmetic progression, then Markov's inequality and a union bound). It drops their Lemma 2, a Turán–Kubilius inequality on progressions with a large modulus. That works because the window has width at least $\theta\approx2.9\log\log x$, so an upper bound $\omega\le\theta$ on each cofactor is all that is needed.

**The formalization.** One Lean file checks both arguments, including the analytic estimates on primes in progressions and the Mertens and Chebyshev bounds. Several contributors supplied the underlying lemmas. [Proof map and attribution](#proof-map)

## Proof at a glance

1. **$\omega$ half.** Force $j+1$ primes into $u-j$ for every $j\le J$ by the CRT, and choose $u$ in that progression so that every cofactor has few prime factors. Then all $J$ values $n=u-j$ have $n+\omega(n)$ in one short interval. [`construction`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L405) · [`omega_half`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L626)
2. **$\tau$ half, exact values.** Use shifts $j=2^K-i$ with $1\le i<h$. If $u-j=Q_j\,s\,p$, with $Q_j$ a product of $K-m-1$ forced primes, $s$ a product of $m$ distinct small primes, and $p$ a large prime, then $\tau(u-j)=2^K$ exactly, and $n=u-j$ satisfies $n+\tau(n)=u+i\in(u,u+h)$. [`hit_tau`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7006) · [`window_ok`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7026)
3. **$\tau$ half, random design.** The forced primes are drawn at random from a pool. On average over the draws, every $d>1$ divides the relevant modulus with small probability. [`card_dvd_design_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6930)
4. **$\tau$ half, primes in progressions on average.** Counting the hits means counting primes $p$ in progressions. The error, averaged over the design, is bounded by the Bombieri–Vinogradov large-sieve mean value. [`h3_of`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5570)
5. **$\tau$ half, main term and parameters.** A lower bound for $\sum 1/s$ (from Mertens' theorem) gives the main term. A first moment over designs and over $u$ gives one interval with many hits, and an explicit choice of parameters makes it large enough. [`H4_ESym_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6705) · [`glue_design`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7311) · [`glueParams_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8166) · [`tau_of_pieces`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8540)

## Divisor case

Fix $A,C\ge1$. All parameters are explicit functions of one master parameter $T=2^t$: for example $x=2^{2T^{64}}$, so $\log x\asymp T^{64}$. [`glueParams_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8166)

**Candidates and exact divisor counts.** The candidates are the shifts $j=2^K-i$ with $K_0\le K<K_0+W$ and $1\le i\le h-1$. Each candidate $j$ gets its own block of $K-m-1$ forced primes, with product $Q_j$. A **hit** at $j$ means $u-j=Q_j\,s\,p$, where $s$ is a product of $m$ distinct primes up to $z$ outside the pool, and $p$ is a prime larger than $z$. Then $u-j$ is a product of $K$ distinct primes, so $\tau(u-j)=2^K$, and $n=u-j$ is counted in the window $(u,u+h)$ because $n+\tau(n)=u+i$. This is how the proof gets **exact** values of $\tau$ without any distributional law for $\tau$. [`card_divisors_prod_primes`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6834) · [`hit_tau`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7006) · [`window_ok`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7026)

**The random design.** The forced primes come from a pool, the primes in $(2Y,5Y]$ with $Y=2^{2T^4}$, so $\log Y\asymp(\log x)^{1/16}$. The pool is cut into disjoint bins of $M_b$ primes, one bin for each forced-prime position, and a design picks one prime from each bin. The CRT gives a residue $r$ modulo the product $P$ of the chosen primes with $r\equiv j$ modulo every prime of block $j$. The point of the randomness is this: for every $d>1$, at most a fraction $1/M_b$ of the designs have $d$ dividing the modulus $D_j=P/Q_j$ of block $j$, because a prime factor of $d$ can sit in only one bin. [`pool`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6790) · [`crt_exists`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6903) · [`card_dvd_design_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6930)

**Hits are primes in progressions.** For fixed $j$ and $s$, consider the integers $u\equiv r\pmod P$ in $[x,6x]$. Each prime $p$ in a suitable interval $(X,5X]$ and in one residue class modulo $D_j$ gives a distinct $u$ with a hit at $j$ through $s$. Distinct pairs $(s,p)$ give distinct $u$. [`resid_exists`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6973) · [`per_cA`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7038)

**Averaging the error (H3).** For a single modulus, the deviation of the prime count from its expected share is bounded by a sum, over $d\mid D$ with $d>1$, of maximal character sums over primitive characters modulo $d$ (orthogonality plus reduction to primitive characters). Take a family of moduli such that each $d>1$ divides at most a fraction $\eta$ of them, and with $D_{\max}^6\le X_{\max}$. Summed over the family, the bound becomes $\eta$ times the large-sieve mean value $\sum_{d\le k}d\,P(x,d)\ll(\log(xk))^3(x+x^{5/6}k+x^{1/2}k^2)$. The proof takes $\eta=1/M_b$. The condition $D_{\max}^6\le X_{\max}$ is why all forced primes must be small enough that $P^7z^m\le x$. Applying H3 with the largest $X$ costs a factor of about $(5/2)^{K_0+W}(\log x)^4$, so $M_b$ must be at least $20\,C_0(5/2)^{K_0+W}(\log 6x)^4$. The pool size $Y$ is chosen to allow this. The single-modulus bound and the mean value come from merged kits. [`T4`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5343) · [`T5`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5330) · [`H3_BVavg`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5358) · [`member_bound`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5459) · [`h3_of`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5570)

**The main term (H4).** The number of hits at $j$ is about $\bigl(\sum_s 1/s\bigr)\cdot x/(P\log x)$, where $s$ runs over products of $m$ distinct primes up to $z$ outside the pool. That sum is the elementary symmetric function $e_m$ of the numbers $1/p$. Mertens' theorem gives $\sum_{p\le z}1/p=\log\log z+O(1)$, and the pool removes at most $2$ from it. An elementary inequality for symmetric sums then shows that for every $M$ of order at least $\log\log z$, some $m\le M$ has $e_m\ge c_H\log z/(M+1)$, where $c_H>0$ is the constant of H4. [`lower`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6441) · [`fact_mul_e_ge_half`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6510) · [`H4_ESym_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6705) · [Mertens' second theorem](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6285)

**First moment and parameters.** Each candidate is hit with an averaged rate of at least $e_m/(5\log 6x)$, minus the H3 error. Summing over the $(h-1)W$ candidates and averaging over designs and over $u$, some design and some $u\in[x,6x]$ have at least $(h-1)W\,(e_m/(5\log 6x)-\text{error})$ hits. The file's choices are $h=2^{a+2}T^{48}$, $W=128\lceil C/c_H\rceil T^3$, $z=2^{T^{62}}$, $K_0=a+3+48t+T$, H4 applied with $M=T$ (so $m\le T$), and $M_b=Y/2^{\rho}$ for a moderate exponent $\rho$. They make the count at least $C\,h$ and keep $P^7z^m\le x$. They also give $h\ge A(\log 6x)^{\log2}$: $h$ is of order $(\log x)^{3/4}$ times a constant depending on $A$, and $3/4>\log2\approx0.693$. [`Vlow`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6810) · [`glue_design`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7311) · [`vlow_ge`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8147) · [`glueParams_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8166) · [`tau_of_pieces`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8540)

## Where the difficulty lies

For $\tau$, CRT forcing acts multiplicatively: if $u-j=Q_j\,m_j$ with $\gcd(Q_j,m_j)=1$, then $\tau(u-j)=\tau(Q_j)\tau(m_j)$. The Turán–Kubilius inequality pins $\tau(m_j)$ only within a factor $2^{\pm c\sqrt{\log\log x}}$. A window of width $h$ around $j$ catches $\tau(u-j)$ only if $\tau(m_j)$ hits one exact value. With one fixed design, that needs a local law for $\tau$ on a single progression whose modulus has $\log D\approx(\log x)^{\log 2+o(1)}$. We know of no result that gives this. Siegel–Walfisz and Page's theorem cover far smaller moduli, and we have not found zero-free regions for smooth moduli that reach this size. Gallagher's prime number theorem for non-exceptional moduli might suffice, but it rests on zero-density estimates.

The proof sidesteps both problems. Exactness comes from the shape $Q_j\,s\,p$, so only primes in progressions are needed, not a law for $\tau$. The large modulus is handled on average over random designs, where Bombieri–Vinogradov applies, so no single modulus has to be good.

The first version of the argument used a pool of primes in $(e^{(\log x)^{0.2}},e^{(\log x)^{0.25}}]$. Two AI referees (one of the agents, and a separate referee agent) independently found that this removes about $0.05\log\log x$ from $\sum1/p$, which breaks the main-term budget. The thin pool $(2Y,5Y]$ repairs it, since there the sum is $O(1/\log Y)$.

## Prime factor case

Fix $A,C\ge1$ and a large parameter $M$. Put $\theta=2M+4$, $h=a(M+2)+\theta+2$ with $a=\lceil A\rceil$, and $J=c\,h$ with $c=\lceil C\rceil+1$.

- **Forcing.** Take one prime $q_i$ in each dyadic interval $(2^i(J+1),2^{i+1}(J+1)]$ (Bertrand's postulate), so all of them are larger than $J$ and distinct. Give block $j$, for $j=1,\ldots,J$, its own $j+1$ of these primes. By the CRT, choose $r$ with $r\equiv j$ modulo each prime of block $j$. For every $u\equiv r$ modulo the product $P$ of all these primes, $u-j$ is divisible by the $j+1$ primes of block $j$ and by no prime of another block, because those primes exceed $J$. [Bertrand primes](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L252) · [`construction`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L405)
- **Few extra prime factors.** For each $j$, the cofactor $m_j(t)=(u-j)/Q_j$ runs through an arithmetic progression as $u=r+Pt$ varies over $t<T$. The sum of $\tau$ over that progression is $O(T\log V+\sqrt V)$, where $V$ bounds its terms ([EPS97] Lemma 3), and $2^{\omega(m)}\le\tau(m)$. So by Markov's inequality few $t$ give $\omega(m_j(t))>\theta$, and a union bound over $j$ leaves some $t$ that is good for every $j$ at once ([EPS97] Lemma 4). [`two_pow_card_primeFactors_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L50) · [`sum_card_divisors_ap_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L136) · [`exists_good_t`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L208)
- **Clustering.** For that $u$, $j+1\le\omega(u-j)\le j+1+\theta$. So $n=u-j$ has $n+\omega(n)=u+1+(\omega(u-j)-j-1)\in[u+1,u+1+\theta]$, inside $(u,u+h)$. That gives $J\ge C\,h$ values of $n$, and $h\ge A\log\log u$ because $\log\log u\le M+2$ by the size bounds. [`le_count`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L276) · [`loglog_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L587) · [`omega_half`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L626)

In the file, $T=2^{2^M}$ and $u<T(2T+1)$, while $P$ is at most $2^{O(J^4)}$, which is far below $T$, so the progression has many terms. The constants depend on $A$ and $C$. No Turán–Kubilius inequality, Mertens' theorem, or prime number theorem is needed.

## Scope and interpretation

The position of the quantifier over widths matters.

| Version | What is required |
|---|---|
| [Erdős, 1997, Problem 2, pp. 155–156](https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf#page=1) | Find intervals with widths growing faster than a reference scale and with arbitrarily many inputs per unit of width. Erdős reports success for the two functions. |
| [Our formal statement](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L129-L150) | For each pair of targets, find suitable widths at arbitrarily large left endpoints. Count inputs with multiplicity at each destination. |
| [Catalogue question](https://www.erdosproblems.com/122) | Classify functions for which a conclusion holds for every width function small relative to the shift for almost all inputs. |
| [Plasma AI’s separate development](https://github.com/plasma-ai/erdos-122) | Under a modified reading, require widths to tend to infinity as well. A single adverse choice can refute the universal condition. This is compatible with the existence of other successful widths. |

The original report uses $x$ and $u$ without specifying their relationship, and its displayed normal-order condition is problematic. The formalization uses $u$, the left endpoint, as the argument of the reference function. For $\omega$, $\log\log u$ is its normal order. For $\tau$, the choice $(\log u)^{\log 2}$ represents the leading exponent in its usual almost-everywhere estimate. It is not a claim that the ratio to this function tends to one. The average order $\log u$ would yield a different target.

Both the [original statement notes](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L29-L121) and the [upstream review](https://github.com/lefttosolve2/open-math-agents/issues/266744) explain the choices. The proof establishes the displayed formulation for two particular functions. It does not classify the arithmetic functions in the catalogue question.

**Why even the width restriction changes the answer.** With integer starts, a width of $1/x$ leaves no integer strictly inside the interval for $x\ge1$. The [forum discussion](https://www.erdosproblems.com/forum/thread/122#post-8063) explains the issue with allowing such widths. Neither of the two historical claims depends on this observation.

**A further observation about the scale.** The construction for $\tau$ takes $h$ proportional to $(\log x)^{3/4}$, up to a parameter-dependent constant. See the [power bound](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8100). This suggests a strengthening of the reference scale. The statement verified here fixes the exponent at $\log 2$.

## Consequences

- **Many solutions of $n+\tau(n)=t$.** An interval of width $h$ that holds at least $C\,h$ values $n+\tau(n)$ contains some integer $t$ hit at least $C$ times. So the number of solutions of $n+\tau(n)=t$ is unbounded. This yields the first assertion for the divisor function in [Er97]. The deduction is not formalized here. The statement's author checked it in Lean separately. [Statement notes](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Statement.lean#L117)
- **A convenient packaging of Bombieri–Vinogradov.** Once each $d>1$ divides at most a fraction $\eta$ of the moduli in a family, the averaged bound H3 is a routine consequence of the Bombieri–Vinogradov mean value. Stated this way, with products of primes drawn from disjoint bins, it may be useful wherever a CRT construction needs exact factorization patterns.

## Open questions

- **How large a reference size?** Can we formalize a strengthening to $(\log n)^{3/4}$ along the lines suggested in [Scope](#scope-and-interpretation)? The random model suggests that the property holds against $(\log n)^{1-\varepsilon}$ for every $\varepsilon>0$ and fails against $\log n$. Whether the method reaches $(\log n)^{1-\varepsilon}$ has not been checked.
- **Quantitative bounds.** [EPS97] Theorem 1 gives a value $n$ with more than $c(\log n)^{1/2}/\log\log n$ solutions of $m+\omega(m)=n$. Our argument gives some $t$ with unboundedly many solutions of $n+\tau(n)=t$, but at an astronomically slow rate. Is there a $t$ with at least $(\log t)^{\delta}$ solutions, for some $\delta>0$?
- **Other functions.** Erdős expected the property to fail for $\varphi$ and $\sigma$, which do not grow slowly, so [Er97]'s framework does not apply to them as stated. Natural tests in reading 1 are $\Omega$, the generalized divisor functions $\tau_k$, and the number of representations as a sum of two squares.

## Reusable pieces

- **CRT construction with prescribed prime factors in a run of shifts:** [`construction`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L405), with the Markov and union-bound step [`exists_good_t`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L208)
- **Divisor sums on arithmetic progressions:** [`sum_card_divisors_ap_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L136), [`sum_divisors_ap_dyadic`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L190)
- **Primes in progressions averaged over a family of moduli:** [`H3_BVavg`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5358) and its proof [`h3_of`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5570), from any single-modulus bound of the shape `T4` and a mean value of the shape `T5`
- **Lower bounds for elementary symmetric sums of $1/p$:** [`lower`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6441), [`fact_mul_e_ge_half`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6510), [`H4_ESym_holds`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6705)
- **Counting designs divisible by $d$:** [`card_dvd_design_le`](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6930)

The namespaces have generated names (`E122Omega`, `WE14Tau`, `E122H4`, and `WE14Tau.GP`). Some comments refer to the agents' scratch files and to an earlier split of the proof into several files. Rely on the declarations and the axiom report instead.

## Proof map

| Part | Lines | Approx. count | Author |
|---|---|---:|---|
| Header and credits | [1–43](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L1-L43) | 43 | @muhuuh with Claude |
| $\omega$ half | [44–756](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L44-L756) | 713 | @muhuuh with Claude |
| `T4Kit`: single-modulus bound for primes in progressions | [758–2108](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L758-L2108) | 1,350 | @marcusbuffett |
| `T5Kit`: large-sieve mean value | [2110–5311](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L2110-L5311) | 3,200 | @JamesSlash |
| H3: interface definitions and the average over moduli | [5312–5820](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5312-L5820) | 510 | @muhuuh with Claude |
| Assembly of the kits' two inputs | [5822–5874](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5822-L5874) | 55 | @muhuuh with Claude |
| Mertens' theorems | [5878–6292](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L5878-L6292) | 415 | @julianibarz |
| H4: lower bound for $\sum1/s$ | [6294–6778](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6294-L6778) | 485 | @muhuuh with Claude |
| The random design (`glue_design`) | [6781–7931](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L6781-L7931) | 1,150 | @muhuuh with Claude |
| The parameters (`glueParams_holds`) | [7933–8530](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L7933-L8530) | 600 | @muhuuh with Claude |
| $\tau$ half and final theorem | [8532–8575](https://github.com/muhuuh/erdos-122-lean/blob/d430f6dfb40aedd67442c6445c6b30bf16000dbe/lean/Proof.lean#L8532-L8575) | 45 | @muhuuh with Claude |

## Sources and credits

- [Er97] P. Erdős, [*Problems in number theory*](https://web.archive.org/web/20231014012811id_/https://www.thebookshelf.auckland.ac.nz/docs/NZJMaths/nzjmaths026/nzjmaths026-02-001.pdf#page=1), New Zealand Journal of Mathematics 26 (1997), 155–160. Problem 2 runs from the bottom of p. 155 to the top of p. 156. The article uses $v$ for $\omega$ and $d$ for $\tau$. The archived scan was checked directly.
- [EPS97] P. Erdős, C. Pomerance and A. Sárközy, [*On locally repeated values of certain arithmetic functions, IV*](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf#page=2), Ramanujan Journal 1 (1997), 227–241. See Theorem 1 on p. 228 and the [argument on pp. 233–236](https://math.dartmouth.edu/~carlp/PDF/paper112.pdf#page=7).
- [Er97e] P. Erdős, *Some of my favourite unsolved problems*, [Mathematica Japonica 46 (1997)](https://ndlsearch.ndl.go.jp/books/R100000039-I10996926), 527–537. The catalogue points to p. 533. We could verify the bibliographic record only. The interpretation above relies on the New Zealand article.
- The [catalogue](https://www.erdosproblems.com/122), [discussion](https://www.erdosproblems.com/forum/thread/122#post-5061) and [historical claim record](https://github.com/plasma-ai/erdos/blob/main/wiki/problems/arithmetic_functions/E0122/claims/1997_01_01_erdos_pomerance_sarkozy.md) distinguish the different formulations. [Plasma AI](https://github.com/plasma-ai/erdos-122) studies the modified universal-width problem.

The [formal statement](https://github.com/lefttosolve2/open-math-agents/pull/249441) is credited to @SpicyTrading. Claude agents run by [@muhuuh](https://github.com/muhuuh) wrote the proof, using contributions by @marcusbuffett, @JamesSlash and @julianibarz, including work adapted from Jonas Whidden (@kimihiro64). Codex assisted with the dedicated edition, source comparison, illustration and reproduction script. See the [publication record and credits](HISTORY.md), [notice](NOTICE) and [Apache 2.0 licence](LICENSE).
