# Independent review of the Friedman urn argument

23 December 2026 UTC · AI mathematical review · No human peer review or priority determination

**Verdict.** I find the elementary proof of finite mean and the two-sided survival bounds sound for the published one-dimensional initial condition. I also find the numerical enclosure valid and the leading constant correct given Bertoin’s Theorem 4.1. The finite-mean conclusion stands independently of that theorem and the computations. The strongest defensible description is a proof of the specific first-return expectation conjectured in §5, with an elementary proof of the tail order and a literature-assisted asymptotic. Priority remains unverified.

I reviewed only `Friedman-urn.md`, `supplement/finite.py` and `supplement/mean.py` in the project. I checked the external sources below, ran both programs and recomputed the truncated means independently. This scope cannot verify the provenance of an earlier draft or the circumstances of a blind run.

## Which event did the authors conjecture about?

[Balaji and Mahmoud, *Urn-driven random walks*, DMTCS 28:2, article 24](https://dmtcs.episciences.org/articles/18015) was submitted 23 April 2025, accepted 25 March 2026 and published 15 April 2026. [Section 4, p. 7](https://dmtcs.episciences.org/articles/18015/download#page=7) starts with a single white ball and counts the draw colors as signed steps. Each draw adds the opposite color. [Section 5, pp. 9–10](https://dmtcs.episciences.org/articles/18015/download#page=9) initializes the **draw counts** to one white and zero blue after the first draw. It records their sum when they first agree and [conjectures a finite mean](https://dmtcs.episciences.org/articles/18015/download#page=10). This includes the initial mandatory draw and the return step. Equality of the *ball* counts occurs at position 1 and would give a different stopping time.

The authors also use the term “positive recurrent.” The transition law at a fixed position depends on the date. The expected return from the specified start answers their precise numerical question. It does not supply a stationary distribution, a time-homogeneous classification, or a conclusion in two dimensions. None of the argument requires their recurrence proof.

## Checks of the elementary proof

1. On survival the upward probability is $(n+2-x)/(2n+2)$. The drift $(1-x)/(n+1)$ applies through the killing step, with zero change on earlier deaths. Thus $(n+1)m_{n+1}-nm_n=p_n$ for $n\ge1$. Starting at $m_1=p_0=1$ gives $nm_n=A_n$. No integrability assumption on $T$ enters.
2. For $1\le y<L$ the conditional change of $y(2L-y)$ is $2(L-y)d_t(y)-1\le-1$. The bounded stop permits finite summation. At the upper exit the test function pays $L^2\ge h$, so any additional live time after that exit is covered. The other exits and $x\ge L$ obey the same block bound. Iteration at $4^jN$ for square $N$ gives the exponent $8/\sqrt N$. Monotone convergence allows a priori nonreturn and rules it out afterward.
3. Monotonicity on $[n,2n)$ gives the claimed upper tail. For the lower tail, the corrected difference $(3x^2+1)(x-1)-(x^3-x)=(x-1)(2x^2-x+1)$ is nonnegative. Consequently $v_{n+1}\le n v_n/(n+1)+4M/n$ preserves $v_n\le8M$ starting at 1. Conditional Jensen gives $p_n^2\ge m_n^3/v_n$. The exponent is $3/2$ on both sides. The factorization only affects this lower-bound argument. The order bounds alone yield the stated moment threshold, including divergence at equality.

## Computation and an independent enclosure

Both supplied programs ran successfully. The exact fraction checks cover the excursion decomposition through 66. In the forward computation, rounding each outgoing mass downward and accounting for excess above the space cutoff preserves a lower bound. The transition restricted to live states cannot increase the sum of missing masses. The accumulated losses therefore bound that sum from above. The loop includes $p_0$ and ends with $p_{16383}$. With denominator $10^{32}$ the lower and upper numerators were respectively

```text
1010009614496609970981058544739247
1010009614496609970981087195656726
```

I checked $A_{1024}=9.47057897692944016\ldots$ by propagating integer weights with denominator $1024!$ at the final step and applying $1024m_{1024}$. Neither of the two supplied scripts itself prints this particular checkpoint. I also checked the larger cutoff by **backward** recursion for the expected remaining truncated duration. Set the value to zero at time $N$ and at position zero. At position 1025 at time $t$, bound it by $[0,N-t]$. Elsewhere add one to the probability-weighted continuation value, rounding the two endpoints outward. Parity ensures that each in-place update reads only entries from the next time. This reproduces the check independently of the forward mass accounting.

```python
N, B, D = 16384, 1024, 10**40
lo = [0] * (B + 2)
hi = lo.copy()
for n in range(N - 1, 0, -1):
    hi[B + 1] = (N - n - 1) * D
    d = 2 * (n + 1)
    for x in range(2 - n % 2, min(B, n) + 1, 2):
        lo[x] = D + ((n+x)*lo[x-1] + (n+2-x)*lo[x+1]) // d
        hi[x] = D + ((n+x)*hi[x-1] + (n+2-x)*hi[x+1] + d-1) // d
print(D + lo[1], D + hi[1])
```

The two numerators over $10^{40}$ were

```text
101000961449660997098108086736910626111946
101000961449660997098108086736910626111954
```

Thus $10.1000<A_{16384}<10.1001$. The proved tail inequality and $e^{1/16}<16/15$ give $10.10<M<10.78$. The extra digits above describe only the truncated expectation.

## Shift, theorem and asymptotic

[Jean Bertoin, *Counting the zeros of an elephant random walk*](https://arxiv.org/abs/2105.09569), submitted 20 May 2021, revised 6 January 2022, defines the conditional process at even zero clocks in [§2, equations (2.1)–(2.2)](https://arxiv.org/pdf/2105.09569#page=5) and the sum of squares in [(2.6)](https://arxiv.org/pdf/2105.09569#page=6). [Theorem 4.1, p. 11](https://arxiv.org/pdf/2105.09569#page=11) concerns the **elapsed** next return time from a zero at clock $k$. It includes $p=0$ for $k\ge2$, uniformly when $k\le bm$ for fixed $b>0$ and duration $m\to\infty$.

- With $Y_0=0$ and $Y_{n+1}=S_n-1$ we have $Y_1=-1$, $Y_2=0$. The upward probability at clock $t$ is $(t-Y_t)/(2t)$. Thus the event of interest is the next visit to $-1$ at clock $T+1$. Future zero excursions depend only on clock and position. Fixing the initial sign causes no bias there.
- At $p=0$, $a_{k+1}=k$ and the sum of squares increment is $\sum_{r=k}^{k+m-1}r^2$. The theorem gives a numerator $\sqrt{2/\pi}\,k$ asymptotically. For fixed $k$ the denominator is asymptotic to $m^{3/2}/\sqrt3$. Uniformly for $2\le k\le m$, this yields $q_k(m)\le C k m^{-3/2}$ after enlarging $C$ for small $m$. The simple walk domination gives $C m^{-1/2}$ for all clocks because the absolute position moves outward with probability at most half until its first zero.
- At urn time $k-1$ the surviving mass at 1 is $2f_k$. Half goes up and the next zero avoidance lasts $n+1-k$ steps **including** this upward step. Reflection and the Markov property in time and position justify using the unconditional excursion survival. The possible final visit at $n$ contributes $2f_{n+1}$. This accounts for both factors of two and the clock shift.
- For $k\le n/2$ the rescaled summands are dominated by $C k f_k$, a summable sequence. Fixed-$k$ convergence therefore gives $c=\sqrt{6/\pi}\,M$. For later clocks, summing over $aN\le n\le bN$ costs at most $C_b\sqrt N$ per unit of $f_k$, including the possible final visit. Since $k>aN/2$, the total is $O(N^{-1})$ by the elementary upper bound. This is $o(N^{-1/2})$. Monotonicity sandwiches the rescaled survival between the right and left interval averages of $c u^{-3/2}$ around 1 in the limit. As the interval shrinks, both tend to $c$. No local asymptotic for individual return masses, and no extra lattice factor, is needed.

## What follows from earlier work?

Bertoin’s theorem already gives a short route to finiteness with an additional argument. Start the successive zero clocks at $K_0=2$. Splitting the two survival bounds at $m=k$ gives conditional expected excursion duration $O(\sqrt k)$. Thus $b_j=E K_j$ obeys $b_{j+1}\le b_j+C\sqrt{b_j}$, so $\sqrt{b_j}\le\sqrt2+Cj/2$. By the Markov property and reflection, conditional on the lengths the subsequent signs are independent fair choices. If $J$ counts positive excursions before the first negative one, then $T=K_J$ and $E T=\sum_{j\ge0}2^{-j-1}b_j<\infty$. The deterministic first excursion from clock zero is excluded here.

The original article lists Bertoin in its references. The shifted event requires a further argument even though his estimates suffice. Targeted searches on 23 December 2026 for the named conjecture, Friedman walk first returns and elephant first passage did not identify a separate direct resolution. This search cannot establish priority or certify that the question was still open. The elementary route is self-contained and the constant is a consequence of the cited theorem combined with the additional decomposition and estimates.
