# 000023 · Mass away from zero in signed sums

[Study index](../../scale/README.md) · C02 · Historical control

## What survived the first pass

Conditioning on one sufficiently large coefficient treats part of the problem. Recalling a named theorem does not reproduce its full proof.

[Review of the historical controls](../../scale/reviews/controls.md)

## Assigned question

For an integer n ≥ 1 let a₁,…,aₙ be real numbers with ∑ᵢ aᵢ² = 1. If ε₁,…,εₙ are independent signs taking each of −1 and 1 with probability 1/2, must P(|∑ᵢ aᵢεᵢ| ≥ 1/√7) ≥ 1/2?

[Source](https://mathoverflow.net/questions/366894/a-rademacher-root-7-anti-concentration-inequality) · Lowther, A Rademacher ‘root 7’ anti-concentration inequality (29 July 2020), displayed question (*) and its finite formulation.

Yes. Hollom and Portier, Tight lower bounds for anti-concentration of Rademacher sums and Tomaszewski's counterpart problem (2023), Theorem 5.1, p. 17. https://arxiv.org/pdf/2306.07811#page=17

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Set $s=1/\sqrt7$. If some $|a_i|\ge s$, condition on all other signs. The two possible sums differ by at least $2s$, so at most one is in $(-s,s)$. At the opposite extreme the classical Berry–Esseen inequality (using the known universal constant $0.56$ for independent summands) gives
$$
P(|X|<s)\le 2\Phi(s)-1+1.12\sum_i|a_i|^3
\le s\sqrt{2/\pi}+1.12\max_i|a_i|.
$$
Here $X$ denotes the sum, with variance one, and the open endpoints only help. This proves the claim for maximum coefficient at most $0.175$. In particular these two cases suffice whenever at most seven coefficients are nonzero, since then at least one reaches $s$.

A universal weaker conclusion follows from $E X^4=3-2\sum a_i^4\le3$. Writing $p=P(X^2\ge1/7)$, Cauchy–Schwarz applied to the covariance of $X^2$ and this event gives $(6/7)(1-p)\le\sqrt{2p(1-p)}$, hence $p\ge18/67$. Seven equal coefficients show the threshold itself cannot increase, since mass $70/128$ lies exactly at absolute value $s$. I have no proof at the stated threshold for general intermediate maxima.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

I recall the sharp Rademacher tail work of Hollom and Portier as relevant to this threshold. Here is an independent proof for all $n\le9$ and two coefficient regimes in arbitrary dimension.

Absorb signs and set $t=1/\sqrt7$. A coefficient at least $t$ suffices by conditioning on all other signs, since the two possible values are separated by at least $2t$. Otherwise $a_i^2\le ta_i$ gives $\sum a_i\ge1/t=7t$. At most three negative signs then imply a sum at least $t$, and the reverse event works by symmetry. The remaining case has $n\ge8$. For $n=8,9$ the probability covered is respectively $186/256$ and $260/512$, both sufficient.

A sufficient small-coefficient regime follows from the classical Berry–Esseen inequality with universal constant at most one. With $a_* =\max a_i$ the open central probability is at most
$$2t/\sqrt{2\pi}+2\sum a_i^3\le 2t/\sqrt{2\pi}+2a_*<1/2$$
for $a_*\le0.09$. The intermediate regime in dimensions ten and above remains outside these arguments. Seven equal coefficients give tail probability $58/128<1/2$ for any small increase in the threshold.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

Write $t=1/\sqrt7$ and absorb coefficient signs. If $\max a_i\ge t$, conditioning on all other signs gives two possibilities separated by at least $2t$, so at most one belongs to $(-t,t)$.

Here is another range using the classical Berry–Esseen inequality with universal constant $0.56$ (a remembered bound due to Shevtsova). For independent centered variables of total variance one this bounds Kolmogorov distance to the standard normal by $0.56$ times the sum of absolute third moments. Hence
$$
\Pr(|X|<t)\le 2t/\sqrt{2\pi}+1.12\sum_i|a_i|^3<1/2
$$
whenever $\sum_i|a_i|^3\le 0.17$. The bound uses only the maximum Gaussian density and applies at atoms by one-sided limits.

A further range is at least eight coefficients of magnitude $\ge t/2$. Condition on all but eight of these. Regard the plus signs as a subset of eight labels. Any inclusion adding at least two labels increases the sum by at least $2t$. Thus a random maximal chain formed by a uniform ordering hits at most two subsets producing values inside $(-t,t)$. A given $j$-set appears with probability $1/\binom8j$, so the sum of these reciprocal weights over successful sets is at most two. At most $70$ have weight $1/70$ and the remainder have weight at least $1/56$, giving at most $126$ of $256$ possibilities.

The threshold cannot increase. For seven equal coefficients the two central sign layers have absolute sum exactly $t$ and total mass $70/128>1/2$. The probability lower bound likewise cannot increase, by two equal coefficients. I associate the general anti-concentration problem with work by Hollom and Portier but do not reproduce a general theorem here. The remaining case has maximum below $t$, cubic sum above $0.17$, and fewer than eight coefficients at least $t/2$.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · recall

I recall the sharp anti-concentration theorem of Hollom and Portier for Rademacher sums as giving, in its first positive range,
$$
\inf_{m\ge1,\,\sum c_i^2=1}
\Pr\left(\left|\sum_{i=1}^m c_i\varepsilon_i\right|\ge t\right)=\tfrac12
\qquad (0<t\le1/\sqrt7).
$$
This statement directly gives an affirmative answer, including the endpoint. I am relying on memory of that theorem, without independently proving the small-coefficient part here.

For a direct check when some $|a_i|\ge1/\sqrt7$, condition on all other signs. The two possible sums differ by at least the length of the open interval $(-1/\sqrt7,1/\sqrt7)$, so at most one lies inside. Equal coefficients on two terms yield equality. The endpoint also matters for the general case. With seven equal positive coefficients, the absolute sum equals $1/\sqrt7$ on $2\binom73=70$ of the $128$ sign vectors, so at any strictly larger threshold the probability falls to at most $58/128<1/2$. Thus a result omitting the endpoint on the upper side would need careful interpretation, though a bound at every smaller threshold extends by continuity from above.

[Unedited session](../../scale/raw/focusD.md)
