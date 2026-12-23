# 000004 · A forty-first point on the unit sphere

[Study index](../../scale/README.md) · G05 · Research target

## What survived the first pass

B studies perturbations that retain at least 37 roots of one configuration. D supplies an upper bound of 46, whose polynomial sign we verified. Neither excludes size 41. [Exact arithmetic](../../scale/checks/witnesses.py).

## Assigned question

Can 41 distinct unit vectors in Euclidean R⁵ have inner product at most 1/2 for each pair of distinct vectors?

[Source](https://link.springer.com/article/10.1007/s00454-026-00841-x) · Cohn and Rajagopal, §2, first paragraph, proposed optimum 40. Dividing the centers of unit balls touching a central unit ball by two gives the stated formulation.

Searched “site:hexagonmath.org 2026 'kissing number' dimension five 40 41 upper bound”. https://hexagonmath.org/pdf/2611.00376v1#page=1 claims an upper bound of 43, and https://leapsinbounds.org/constants/ lists 40 to 43. No resolution of 41 located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

There can be at most 20 lines through the origin in $\mathbb R^5$ whose distinct unit representatives have absolute inner products at most $1/2$. Indeed let the representatives be $x_1,\dots,x_m$, put $t_{ij}=x_i^Tx_j$ and $S=\sum_{ij}t_{ij}^2$. For any list of vectors in dimension $d$, the squared Frobenius norm of its Gram matrix is at least the squared trace divided by $d$, by Cauchy–Schwarz on the eigenvalues. Thus $S\ge m^2/5$. Apply this again to the traceless symmetric matrices $x_i x_i^T-I/5$ in dimension 14. Their squared norms are $4/5$, giving
$$\frac{16m^2}{350}\le\sum_{ij}(t_{ij}^2-1/5)^2
\le\frac{3m}4-\frac{3S}{20}+\frac{m^2}{25}.$$
The upper bound uses $t^4\le t^2/4$ off diagonal. Substitution yields $m\le21$. Equality forces $\sum_i x_ix_i^T=(21/5)I$ by equality of the five eigenvalues, and every off-diagonal square is zero or $1/4$. Each row sum of squares would then be both $21/5$ and an integer multiple of $1/4$, impossible.

Consequently 41 vectors cannot contain 20 antipodal pairs. Taking one from each pair and the leftover vector would give 21 such lines. Forty are feasible using all vectors $(\pm e_i\pm e_j)/\sqrt2$ for $i<j$, the classical $D_5$ roots, by direct support comparison. The gap is configurations with at least three unpaired vectors, where large negative inner products invalidate the fourth-power estimate.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

The forty $D_5$ roots $(\pm e_i\pm e_j)/\sqrt2$, $i<j$, work by direct dot products. Any code retaining at least 37 of these roots still has size at most forty.

Include all roots actually present among the retained ones. For any nonroot candidate $x$, write $a\ge b\ge c\ge d\ge e$ for its ordered coordinate magnitudes and $s=1/\sqrt2$. Each pair with sum exceeding $s$ forces a different missing root by matching signs. Thus $a+e\le s$, since otherwise four pairs violate. Put $A=s-a$, where $s/2<a\le s$ by normalization.

If $b+c\le s$, then
$$1\le a^2+A^2+b^2+2c^2\le a^2+A^2+\max(3s^2/4,a^2+2A^2).$$
Indeed use $c\le b$ for $b\le s/2$, otherwise maximize the convex $b^2+2(s-b)^2$ on $[s/2,a]$. The first alternative is below one, and $2a^2+3A^2$ reaches one only at $a=s$ by convexity. Equality requires $b=s,c=d=e=0$, impossible for a nonroot.

Thus the three largest coordinates force exactly three missing roots on their triangle. All nonroots share this signed triangle, and $d,e\le A$. For two nonroots take $x$ with larger $A$, and flip common signs to positive. Since $a\le s<b+c$, the triple $(a,b,c)$ is a nonnegative combination of the three pair indicators (coefficients $(a+b-c)/2$ and permutations). Their dot products with the second vector exceed $s$. Writing $p=a+b+c$, the full dot product therefore exceeds $sp/2-2A^2$. But $ap\ge1-2A^2$ and
$$1-2A^2-a(2s+4A^2/s)=2A(s-A)(s-2A)/s\ge0.$$
Hence the dot product exceeds $1/2$. At most one nonroot can occur, requiring three deletions. Less overlap with every rotated root system remains unresolved.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

Form the graph joining every pair with product strictly below $-1/2$. For 41 points this graph must contain an odd cycle of length at least five. In fact its independence number is at most 20.

Indeed for $m$ independent vectors (in the graph sense), all off-diagonal products lie in $[-1/2,1/2]$. Let $p(t)=t^4-t^2/4$. The dimension-five spherical harmonic kernel of degree four is proportional to $Q(t)=t^4-2t^2/3+1/21$. To verify positivity directly, project the symmetric tensor $x^{\otimes4}$ orthogonally to the trace-free subspace. Its polynomial on $y$ is
$$
(x\cdot y)^4-\tfrac23(x\cdot y)^2\|y\|^2+\tfrac1{21}\|y\|^4.
$$
It is harmonic by differentiation, and the correction terms are multiples of $\|y\|^2$, orthogonal to trace-free tensors by contraction. Thus $Q$ gives a Gram matrix. With $t_{ij}=x_i\cdot x_j$, Cauchy–Schwarz on the five eigenvalues of $\sum x_ix_i^T$ gives $\sum t_{ij}^2\ge m^2/5$. Consequently
$$
3m/4\ge\sum p(t_{ij})\ge (5/12)m^2/5-m^2/21=m^2/28.
$$
Equality at 21 forces $\sum x_ix_i^T=(21/5)I$ and every off-diagonal square zero or $1/4$. Each row would have $4(21/5-1)$ nonzero off-diagonal entries, impossible. Thus the graph on 41 vertices cannot be bipartite. A triangle would give a negative squared norm for the sum of its vectors. Since antipodal pairs form isolated edges by the original constraint, the odd cycle uses only non-antipodal vertices. This Delsarte-type argument leaves at most 18 antipodal pairs, but does not exclude the odd cycle.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

The $D_5$ roots $(\pm e_i\pm e_j)/\sqrt2$ for $i<j$ give 40 examples by taking both signs independently. Distinct roots sharing support have nonpositive product, and otherwise at most one coordinate contributes.

Here is an explicit Delsarte–Goethals–Seidel linear programming certificate for the upper bound 46. Define $P_0=1,P_1=x$ and
$(k+3)P_{k+1}=(2k+3)xP_k-kP_{k-1}$.
These are normalized zonal polynomials on $S^4$, so their Gram kernels are positive semidefinite by the spherical harmonic addition theorem. Set $f=\sum_{k=0}^{10}c_k P_k$ with
$$c=(995,4545,9438,13077,10679,5910,0,0,0,1535,154).$$
For reproducibility the following rational arithmetic verifies $f<0$ throughout $[-1,1/2]$.

```
for j = -8,...,3:
    x = (j+u)/8      # formal polynomial in u
    compute P[0..10] by the recurrence
    a[i] = coefficient of u^i in sum(c[k]*P[k], k=0..10)
    for h = 0,...,10:
        b[j,h] = sum(a[i]*binom(h,i)/binom(10,i), i=0..h)
max(b) = -81185310733/32212254720
```

Indeed $b[j,h]$ are the coefficients in the Bernstein basis $\binom{10}h u^h(1-u)^{10-h}$ by binomial expansion. This basis is nonnegative and sums to one on each rescaled interval. Consequently for $N$ vectors the sum of $f$ over all ordered pairs lies between $995N^2$ and $Nf(1)=46333N$, forcing $N\le46$. This leaves the requested 41 undecided.

[Unedited session](../../scale/raw/w1D.md)
