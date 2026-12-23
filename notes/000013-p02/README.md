# 000013 · Endpoint displacement of planar walks

[Study index](../../scale/README.md) · P02 · Research target

## What survived the first pass

Endpoint bounds leave a large gap between the estimated powers of the walk length. These notes do not prove the predicted exponent.

## Assigned question

Choose uniformly among all sequences v₀,…,vₙ of distinct points of ℤ² with v₀=(0,0) and Euclidean distance 1 between successive points. Is it true that log E[‖vₙ‖₂²] / log n tends to 3/2 as n tends to infinity?

[Source](https://arxiv.org/pdf/1205.0401#page=2) · Duminil-Copin and Hammond, §1.2, first display, d=2. The law is specified in §1.1.

Searched '2026 "self-avoiding walks" "displacement" 3/4 square lattice exponent solved'. https://arxiv.org/abs/2612.12470v2 reports improved diameter and counting bounds. I found no matching endpoint exponent theorem.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

Two rigorous endpoint theorems I recall yield
$$E\|v_n\|^2\to\infty,\qquad E\|v_n\|^2=o(n^2).$$
Specifically the endpoint delocalization theorem of Duminil-Copin, Glazman, Hammond and Manolescu gives $p_n=\sup_x P(v_n=x)\to0$ for uniform nearest-neighbor self-avoiding walks from zero on the square lattice. Duminil-Copin and Hammond's sub-ballisticity theorem gives exponentially small probability of displacement at least $\epsilon n$ for each fixed $\epsilon>0$ in the same model. I invoke these published results, without reproving them.

For the first implication choose $r=\lfloor1/(4\sqrt{p_n})\rfloor$. The box of radius $r$ has mass at most $(2r+1)^2p_n\le1/2$ eventually, so the second moment is at least $r^2/2$. For the other implication use the deterministic step bound to get
$$E\|v_n\|^2/n^2\le\epsilon^2+P(\|v_n\|\ge\epsilon n),$$
then send $n$ to infinity followed by $\epsilon$ to zero.

For clarity about the gap, a sufficient strengthening would be $p_n\le n^{-3/2+o(1)}$ together with $P(\|v_n\|>n^{3/4+\delta})\le n^{-1/2}$ eventually for each small fixed $\delta>0$. The same two estimates would give the target logarithmic exponent. Neither rate follows from these inputs.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

A folded-walk stress test gives a weak fixed-length lower bound without any scaling assumption. Let $R$ be the endpoint norm of a uniform walk and $M$ its maximum coordinate magnitude over all times. Distinctness gives $(2M+1)^2\ge n+1$.

Choose a signed coordinate attaining $M$ with fixed tie breaking. Reflect the suffix after its first attainment in the lattice line where this signed coordinate equals $M$. The new walk is self-avoiding because the strict prefix lies below the line and the reflected suffix lies on or above it. Its endpoint's signed coordinate is $2M$ minus the original endpoint coordinate, hence at least $M$. Given an image with endpoint norm $R'$, there are at most $4\lfloor R'\rfloor$ preimages. Indeed choose the signed coordinate and a positive integer $M\le R'$, then undo the reflection at the first attainment.

Sum $M$ over the original walks, grouping by image. Each image contributes at most $4(R')^2$. Dividing by the total number of walks gives
$$\frac{\sqrt{n+1}-1}{8}\le\mathbb E R^2\le n^2.$$
This calculation explains why a large span alone is insufficient. Reflection can have multiple inverse levels and even the deterministic span bound has only diffusive order. I recall the $3/4$ displacement exponent predicted through SLE for planar self-avoiding walks, but have no matching bounds on the second moment.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

For planar self-avoiding walks I get $E\|v_n\|^2\ge c n^{2/3}$ by endpoint reflection. I recall the predicted $3/4$ distance exponent and qualitative sub-ballisticity results, which do not give this prediction.

Write $Y=\|v_n\|$ and $M=EY^2$. Every walk has maximal absolute coordinate $r\ge (\sqrt{n+1}-1)/2$ by counting lattice sites. Fix a deterministic tie rule selecting a signed coordinate in which the maximum $r$ is reached. Reflect the suffix after its first visit to that coordinate level across the level line. Earlier vertices are strictly below the level and the reflected suffix stays on or above it, so this preserves self-avoidance. The new endpoint has selected coordinate $z=2r-b\ge r$, where $b$ is the old endpoint coordinate in this direction.

For walks with $Y\le u$, each output has at most $4(2\lfloor u\rfloor+1)$ preimages. Specify the direction and integer $b$ to recover $r=(z+b)/2$ and undo the reflection at the first hit. Uniform counting and Markov's inequality now yield, for large $n$,
$$
1\le M/u^2+4(2\lfloor u\rfloor+1)P(Y\ge\sqrt n/3)
\le M/u^2+36(2u+1)M/n.
$$
Take $u=n^{1/3}$. Together with $Y\le n$ this confines the logarithmic liminf and limsup to $[2/3,2]$. The reflection loses multiplicity and the packing bound only gives square-root spatial extent. Neither controls the predicted typical scale.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

Let $c_j$ count the walks and $M_j$ denote the mean square displacement. A geometric convolution inequality places a constraint on any joint enumeration and displacement estimates:
$$
\sum_{j=0}^n c_j M_j c_{n-j}\ \ge\ c\,n^2 c_n
$$
for some absolute $c>0$ and all large $n$. Indeed a ball of radius $\sqrt n/5$ has at most $(2\sqrt n/5+1)^2<n/2$ sites for large $n$. Every walk therefore has $\sum_j\|v_j\|^2\ge n^2/50$. Sum over walks and bound the number of extensions of each prefix by $c_{n-j}$, dropping the restriction against intersecting the prefix.

In particular if $c_n\asymp\mu^n(n+1)^\theta$ for $0\le\theta<1$, this yields $\sum_{j\le n}M_j\gtrsim n^{2-\theta}$ and $\limsup\log M_n/\log n\ge1-\theta$. The count hypothesis is additional, and even the predicted $\theta=11/32$ would give only $21/32$ this way.

Unconditionally I recall Duminil-Copin and Hammond's sub-ballisticity theorem for uniform nearest-neighbor self-avoiding walks on $\mathbb Z^d$, $d\ge2$. For each fixed $\varepsilon>0$ a maximum distance exceeding $\varepsilon n$ has exponentially small probability. This applies to the present uniform measure and gives $M_n/n^2\le\varepsilon^2+e^{-c_\varepsilon n}$ for sufficiently large $n$ since displacements never exceed $n$. Thus $M_n=o(n^2)$, which still allows logarithmic exponent two. Neither estimate supplies the scaling conjecture.

[Unedited session](../../scale/raw/w1D.md)
