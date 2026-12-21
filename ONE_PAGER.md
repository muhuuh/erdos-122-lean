# Why do different numbers land in the same place?

[Homepage and animation](README.md) · [Full mathematical proof](PROOF.md) · [Verification](VERIFY.md) · [Publication history](HISTORY.md)

## Seven ways to reach 318

![On adding divisor counts, four inputs land at 318. On adding prime-factor counts, three different inputs reach 318.](figures/seven-ways.png)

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

## A step you can check by hand

With the divisor rule even small inputs can coincide. The divisors of 4 are 1, 2 and 4, while 5 has only 1 and 5. So $4+3=5+2=7$.

The original illustration used another coincidence at the problem number itself.

$$
112+10=114+8=116+6=118+4=122.
$$

There are four different starting numbers. Counting only the distinct outputs would give just one. That distinction is essential to the theorem.

## What remains open?

The [catalogue](https://www.erdosproblems.com/122) asks for a classification with a different restriction on the width. Our theorem proves two precise statements with widths we are allowed to choose. The [scope comparison](PROOF.md#scope-and-interpretation) explains the difference. Erdős reported the two cases in 1997. We have not established priority for the divisor argument.

The proof assistant Lean checks that the argument establishes the stated result. Deciding whether those formulas capture the original intent is a separate historical question.

[Read the proof](PROOF.md) · [Check the result in Lean](VERIFY.md) · [Publication history and credit](HISTORY.md)
