# 000012 · Increasing subsequences of a walk

[Survey index](../../README.md) · P01 · Research target

## What survived the first pass

Lower bounds exclude a range of logarithmic exponents. The candidate upper estimate still allows a larger correction than any fixed power of the logarithm.

[Paper 04 · Increasing subsequences](../../../../papers/04-subsequences/)

## Assigned question

Let S₀=0 and let the increments Sᵢ−Sᵢ₋₁ be independent, each taking −1 and +1 with equal probabilities. Let Lₙ be the maximum k for which 0≤i₁<⋯<iₖ<n and Sᵢ₁≤⋯≤Sᵢₖ. Is there a fixed finite a>0 for which P(Lₙ≤√n (log n)^a) tends to 1 as n tends to infinity?

[Source](https://arxiv.org/pdf/1407.2860#page=17) · Angel, Balka and Peres, §5, Question 5.1, second part (simple random walk).

Searched '"increasing subsequences" "random walks" polylogarithmic 2026 Angel Balka solution'. https://arxiv.org/abs/2605.29185 investigates biased Gaussian walks numerically. No proof or disproof for these symmetric unit steps surfaced.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

A multiscale argument gives $L_n\le\sqrt n\exp(O(\sqrt{\log n\log\log n}))$ with probability tending to one. This follows the scaled local-time approach I recall from Angel, Balka and Peres.

Choose $d=\lceil\sqrt{\log n/\log\log n}\rceil$, $b=\lceil n^{1/(2d)}\rceil$, $N=b^{2d}=O(n)$, and extend the walk to $N$. Subdivide time recursively into $b^2$ equal children for $d$ levels. In a parent of length $(bs)^2$, each child has length $s^2$. For any fixed spatial interval of length $s$, the expected number of children visiting it is $O(b)$ uniformly in starting position. Indeed after a visit the next $s^2$ steps have expected occupation $\gtrsim s^2$ in the interval enlarged by $2s$ on each side, by strong Markov and Chebyshev. These windows overlap at most twice. Expected occupation through the parent plus one child is $O(bs^2)$ by summing the binomial point bound $C/\sqrt{j+1}$ times $O(s)$.

Restarting at the next child boundary after every $Cb$ visiting children gives a geometric tail by Markov's inequality for large $C$. Hence simultaneously all parents and grid intervals $[js,(j+1)s)$ meeting $[-N,N]$ have at most $C'b\log N$ visiting children with high probability by polynomial union bound. Also the walk range is at most $\sqrt N\log N$ with high probability by Kolmogorov's inequality.

For any nondecreasing subsequence let $P_l$ count occupied level-$l$ blocks. Its ranges within occupied parents sum to at most the whole range by monotonicity. Counting grid intervals they meet gives
$$P_l\le C'b\log N(2P_{l-1}+b^l\log N),\qquad s=\sqrt N/b^l.$$
Iterating after division by $b^l$ gives $P_d\le \sqrt N b(C''\log^2 N)^d$, as claimed. The factor $b$ and the accumulated losses exceed every fixed polylogarithm.

[Unedited session](../../raw/w1A.md)

### B · Counterexample search · partial

The dyadic construction I remember from Angel, Balka and Peres rules out every $a<1$. Stop at the first hit of $H=2^m$. Restrict to the segment from the last zero before that hit. For each dyadic interval $[u,v]$ in $[0,H]$ of length $2d\ge2$, take its successful crossing from $u$ to $v$ without returning to $u$, stopping on first arrival. Record every midpoint visit. Recurse on the left using the segment ending at the first midpoint visit, and on the right starting at the last midpoint visit. All recorded values in time order are nondecreasing since the left records are strictly smaller and the right records strictly larger.

Each segment marginally has the law of a walk from its lower endpoint conditioned to hit the upper before a positive-time return. For the root this follows by repeating independent attempts until success. For the left child the strong Markov property at first midpoint hit makes subsequent success probability constant. For the right child the last departure is a successful midpoint-to-upper attempt. Indeed successive attempts from the midpoint end in a return or an endpoint hit. By gambler's ruin each hits an endpoint with probability $1/d$, split equally, so conditioning on the upper win leaves the visit count geometric with parameter $1/d$ and gives the final attempt the asserted law.

Thus each count falls below $\epsilon d$ with probability at most $\epsilon$. The sum of weights $d$ is $mH/2$. By Markov, except with probability $2\epsilon$, at least half this weight survives, giving length at least $\epsilon mH/4$. Choose $H$ the largest power of two below $\delta\sqrt n$. By reflection and the central binomial bound the chance of missing $H$ before $n$ is $O(\delta+n^{-1/2})$. For fixed positive small $\epsilon,\delta$ the length beats $\sqrt n(\log n)^a$ eventually when $a<1$. Sending both constants to zero proves the claim. I have no suitable upper bound for larger $a$.

[Unedited session](../../raw/w1B.md)

### C · Restriction · partial

I recover a lower bound in the spirit of Angel, Balka and Peres: every proposed $a<1$ fails. Consider the walk up to its first hit of $H=2^d$. Its final excursion from 0 to $H$ has the law of a walk from 0 conditioned to hit $H$ before returning to 0, by independence of successive attempts.

For such a successful crossing of $[0,2m]$, record all visits to $m$. Their count is geometric on the positive integers with parameter $1/m$: after each visit, the chance to hit an endpoint before returning is $1/m$ by gambler's ruin, equally split between endpoints. Conditioning on upper exit leaves the count unchanged. The segment through the first midpoint hit and the segment from the last midpoint visit to upper exit are independent successful crossings of the two halves, independent of the count. Indeed the strong Markov property separates the first approach, the failed midpoint excursions, and the final successful excursion. Conditioning specifies success of the approach and the final exit side.

Recurse on both halves, stopping at width one. Taking internal levels only, the left selections, all midpoint visits, then the right selections form a nondecreasing subsequence. At width $2m$ there are $H/(2m)$ independent counts of mean $m$ and variance at most $m^2$, with independence across levels by the decomposition. The total has mean $Hd/2$ and variance $O(H^2)$ by a geometric sum, hence exceeds $Hd/4$ with probability tending to one.

For $a<1$ take $0<\epsilon<1-a$ and the largest dyadic $H\le\sqrt n/(\log n)^\epsilon$. The first hit precedes $n$ with high probability by reflection and the $O(n^{-1/2})$ maximum binomial atom bound. Thus $Hd/4$ dominates the proposed threshold. No upper bound with fixed logarithmic exponent follows, so $a\ge1$ remains undecided.

[Unedited session](../../raw/w1C.md)

### D · Connection to prior work · partial

The question is equivalent, allowing a change of exponent, to a polylogarithmic loss in the expectation upper bound. Indeed $P(L_n\ge mk)\le P(L_n\ge k)^m$. Cut at the first prefix achieving length $k$. Its LIS is exactly $k$, and the remaining segment must achieve $(m-1)k$. By the strong Markov property its relative increments are fresh and its length is at most $n$. Induct. Thus a median-scale upper bound gives $EL_n=O(k)$ by summing geometric tails, and Markov gives the converse with an extra logarithm.

The following argument in the spirit of Angel–Balka–Peres shows that $a<1$ cannot work. Stop at first hitting $H=2^m$. Use the segment from the last zero to that hit. It is a successful crossing, a walk conditioned to hit the upper endpoint before returning to the lower one, by independent trials at zero.

For a crossing of $[b,b+2d]$, retain all midpoint visits. Recurse on the segment to the first midpoint hit and the segment from the last midpoint visit to the upper endpoint, stopping at unit intervals. This gives an ordered subsequence. The two child paths are independent successful crossings. Indeed by strong Markov at first midpoint, success requires a successful left crossing followed by exit above. Each fresh midpoint excursion hits an endpoint before returning with probability $1/d$ by gambler's ruin, equally split between sides. Conditioning on exit above leaves the geometric number of midpoint visits unchanged and makes the terminal excursion a successful right crossing independent of previous trials.

Thus at each fixed $d=1,2,\ldots,H/2$ restricted to powers of two, the $H/(2d)$ counts are independent geometric variables of mean $d$. Their sum has mean $H/2$ and variance at most $Hd/2$. Summing standard deviations gives total standard deviation $O(H)$, versus mean $mH/2$. Choose dyadic $H\asymp\sqrt n/(\log n)^\varepsilon$ for $0<\varepsilon<1-a$. Reflection and the central limit theorem give hitting before $n$ with high probability. Chebyshev now beats the proposed threshold. The upper bound for some $a\ge1$ remains open here.

[Unedited session](../../raw/w1D.md)
