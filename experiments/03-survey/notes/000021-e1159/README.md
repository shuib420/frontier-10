# 000021 · Bounded line intersections

[Survey index](../../README.md) · E1159 · Research target

## What survived the first pass

Random selection yields a logarithmic upper bound on line intersections. The target requires one constant independent of the plane.

[Paper 10 · Blocking sets](../../../../papers/10-planes/)

## Assigned question

Is there a universal constant C>1 such that every finite projective plane contains a point set S with between 1 and C points of S on each line, inclusive?

[Source](https://www.erdosproblems.com/1159) · https://github.com/google-deepmind/formal-conjectures/blob/74ceaac195f51a0d17396ba0882964613a3050aa/FormalConjectures/ErdosProblems/1159.lean#L42

https://github.com/teorth/erdosproblems/blob/8c7e3d57f3bfb070a10549d06c633df082e38017/data/problems.yaml — record 1159 lists open, no formal proof or forum proof-claim count recorded. Formal Conjectures also marks the target as open. Sources may share information. No item-level independent survey at selection.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I obtain an $O(\log q)$ cap in every plane of order $q$. In the standard projective-plane parameters there are $v=q^2+q+1$ points and equally many lines, each of size $q+1$. For large $q$, choose each point independently with probability $p=4\log(q)/(q+1)$. Each line is empty with probability at most $q^{-4}$. Writing $X$ for its chosen count, $E 2^X=(1+p)^{q+1}\le q^4$, so
$$
P(X\ge 16\log q)\le q^{4-16\log 2}.
$$
The union bound over lines makes the total failure probability less than one. For bounded orders one can use all points and enlarge the implicit constant.

There is also a simple restriction on a possible constant. Put $s=|S|$ and let $x_L$ be its line counts. Summing $(x_L-1)(x_L-C)\le0$ and counting ordered pairs gives
$$
s(s-1)-C(q+1)s+Cv\le0.
$$
In particular $C<4$ is impossible for sufficiently large orders, because the discriminant is $(C^2-4C)q^2+O_C(q)$. Arbitrarily large orders exist over prime fields. Neither this second-moment inequality nor independent sampling resolves a constant cap of four or larger.

[Unedited session](../../raw/focusA.md)

### B · Counterexample search · partial

Random sampling gives an upper bound logarithmic in the order $q$ without coordinatization. A projective plane has $v=q^2+q+1$ points and lines and line size $q+1$. For large $q$ keep points independently with probability $4\log(q)/(q+1)$. A given line is empty with probability at most $q^{-4}$. Its probability of at least $16\log q$ retained points is at most $(e/4)^{16\log q}$ by the binomial upper-tail inequality. The union bound over $v$ lines tends to zero. Bounded orders can use the entire plane.

On the other hand $C=2$ already fails for $q\ge3$. If $s$ points meet every line once or twice, precisely $\binom s2$ lines meet them twice by uniqueness of joins. Hence
$$s(q+1)=v+\binom s2.$$
The resulting quadratic has discriminant $(2q+3)^2-8v=-4q^2+4q+1<0$. More generally, summing $(i-1)(i-C)\le0$ over line sizes $i$ gives $s(s-1)-Cs(q+1)+Cv\le0$, excluding any fixed $C<4$ for large orders by the negative leading term of the discriminant. This two-moment argument stops at four. I recall the bounded blocking set problem, but cannot close the gap to a constant.

[Unedited session](../../raw/focusB.md)

### C · Restriction · partial

For planes of order $q$ the maximum intersection can be made $O(\log q)$. Independently include each point with probability $p=4\log(q)/(q+1)$ for large $q$. Each line has mean count $4\log q$, emptiness probability at most $q^{-4}$, and probability of count at least $12\log q$ at most $(e^2/27)^{4\log q}$ by the binomial Chernoff bound. The union bound over $q^2+q+1$ lines gives positive success probability. Finitely many small orders can use the entire plane.

Conversely any universal integer bound must be at least four. For a set of size $m$ with counts $1\le s_L\le C$, sum $(s_L-1)(C-s_L)\ge0$ over lines. Each point lies on $q+1$ lines and each ordered pair of distinct points determines one line, so
$$
0\le -m^2+[C(q+1)+1]m-C(q^2+q+1).
$$
For $C=3$ the discriminant is negative for all sufficiently large $q$, contradicting existence in planes of arbitrarily large prime order. This is a first- and second-moment barrier. For $C=4$ the discriminant is positive, so these estimates leave the constant-bound question unresolved.

[Unedited session](../../raw/focusC.md)

### D · Connection to prior work · partial

For a plane of order $q$, a logarithmic bound holds from elementary sampling, without coordinates. There are $v=q^2+q+1$ lines of $q+1$ points each. Select points independently with probability $p=4\log(v)/(q+1)$ when this is below one. For each line the count has mean $\lambda=4\log v$, probability of zero at most $v^{-4}$ and probability of at least $3\lambda$ at most $(e^2/27)^\lambda$ by the binomial Chernoff bound. The sum over all lines of both probabilities is below one. If the displayed probability would reach or exceed one, take every point. This gives $C=12\log v$.

Conversely $C=2$ is impossible in every plane of order $q\ge2$. If $s$ points meet every line in one or two points, the lines with two points are in bijection with the $\binom{s}{2}$ pairs. Counting incidences then yields
$$q^2+q+1=s(q+1)-\binom{s}{2}\le(q+1)(q+2)/2,$$
where the quadratic on integers is maximized at $q+1$ and $q+2$. This contradicts $q>1$. The original question asks whether some absolute larger constant works. Sampling here pays a logarithmic cost to eliminate empty lines and does not settle that issue.

[Unedited session](../../raw/focusD.md)
