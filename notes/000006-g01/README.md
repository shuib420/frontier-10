# 000006 · Simultaneous separation from integers

[Study index](../../scale/README.md) · G01 · Research target

## What survived the first pass

A bounds simultaneous separation and C handles a restricted pattern of speeds. Neither reaches the sharp separation in general.

## Assigned question

For each positive integer k and any positive integers a₁,…,aₖ, must there exist a real t such that |taᵢ−m| ≥ 1/(k+1) for every i in {1,…,k} and every integer m?

[Source](https://arxiv.org/pdf/2604.23906#page=1) · Sungkawichai and Trakulthongchai, §1, p. 1, Conjecture 1.2 and the preceding definition.

Searched “December 2026 lonely runner conjecture general proof solution site:arxiv.org”. https://arxiv.org/abs/2609.02604 treats fourteen runners. https://arxiv.org/abs/2612.20846 restricts the speeds for large k. No general resolution located.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

For $k\ge2$ I can guarantee distance
$$d=\frac{1}{k+\sqrt{k^2-k+1}}.$$
On the probability circle write $B_i=\{t:\|a_i t\|<u\}$, with distance to the nearest integer and $0<u<1/2$. Each set has measure $2u$. Two such sets intersect in measure at least $u^2$. Indeed the tent $F(x)=(1-\|x\|/u)_+$ is the periodic convolution of the indicator of $[-u/2,u/2]$ with itself divided by $u$. Its Fourier coefficients are nonnegative, absolutely summable, and the constant is $u$. Thus $\int F(a_i t)F(a_j t)\,dt\ge u^2$ by retaining the constant-constant term. Adding all sets after the first and deducting their overlaps with the first bounds the union by $2ku-(k-1)u^2$. This is below one for $u<d$. Compactness yields the endpoint.

The requested distance holds if, after dividing all speeds by their gcd, none is divisible by $k+1$. Take $t=1/((k+1)\gcd_i a_i)$. For $k=2$, if a normalized speed $a$ is divisible by three, the other speed $b$ is coprime to it. At normalized times $(j+1/2)/a$ for $0\le j<a$, speed $a$ is opposite zero and speed $b$ runs through an equally spaced grid modulo one. Some grid point is within $1/(2a)$ of $1/2$, giving distance at least $1/3$. Rescale time by the reciprocal gcd. The requested bound is sharp for $1,\ldots,k$ by the shortest cyclic gap among $0,t,\ldots,kt$ modulo one, including coincidences. The general case is the lonely runner conjecture. The overlap estimate falls short when speeds include troublesome multiples.

[Unedited session](../../scale/raw/w1A.md)

### B · Counterexample search · partial

I recognize the lonely runner conjecture. Two stress tests show tightness and a sufficient arithmetic condition. Write $q=k+1$ and let $\|x\|$ denote distance to the integers. For speeds $1,\ldots,k$, arrange $0,t,\ldots,kt$ modulo one in cyclic order. Some cyclic gap is at most $1/q$, including zero in case of coincidence, so some $\|it\|\le1/q$. Equality in the minimum requires every gap to equal $1/q$, equivalently $t$ modulo one is $b/q$ with $\gcd(b,q)=1$. This also verifies the conjecture for this family.

More generally any tuple avoiding multiples of $q$ works at $1/q$. Here is a reduction allowing multiples. Take an integer $2\le p\le q/2$ and suppose exactly $s<p$ speeds are coprime to $p$, all others divisible by $p$. If the divisible subtuple admits a time $t_0$ at the required threshold, consider $t_0+j/p$, $0\le j<p$. Divisible speeds retain their positions. Each coprime speed visits a translated regular $p$-gon, so the open forbidden arc of length $2/q\le1/p$ eliminates at most one choice. A good choice survives. For instance this proves the claim if the divisible speeds divided by $p$ avoid multiples of $q$, using $t_0=1/(pq)$. After common-factor removal, a minimal counterexample in $k$ must consequently have at least $p$ speeds prime to each prime $p\le q/2$. These restrictions do not exclude all tuples.

[Unedited session](../../scale/raw/w1B.md)

### C · Restriction · partial

For the lonely runner problem I get a mixed criterion permitting a dense initial block and a lacunary tail. Sort the speeds, set $\delta=1/(k+1)$ and suppose $k\ge2$. Choose $1\le s\le k$ with $2s<k+1$. Put $A=\sum_{i\le s}a_i$. If $s<k$, require
$$
a_{s+1}\ge A(1+2\delta)/(1-2s\delta),
\qquad a_{i+1}/a_i\ge(1+2\delta)/(1-2\delta)\quad(s<i<k).
$$

On the time circle each of the first $s$ speeds excludes $a_i$ open arcs of total length $2\delta$. The common good set thus has measure at least $1-2s\delta$ and at most $A$ components, giving a closed interval of length at least $(1-2s\delta)/A$. For speed $b$, any interval of length $(1+2\delta)/b$ contains a whole good interval $[(m+\delta)/b,(m+1-\delta)/b]$, since successive starts are $1/b$ apart. Apply this successively to the tail, retaining length $(1-2\delta)/b$ each time. All previous inequalities persist. With $s=1$ it suffices that every ratio be at least $(k+3)/(k-1)$. Repetitions can be removed if the remaining list satisfies this test with the original $\delta$. For $k=1$ use $1/(2a_1)$.

Separately, if no speed is divisible by $k+1$, use $1/(k+1)$ directly. These arguments leave general clustered speeds with divisibility obstructions unresolved.

[Unedited session](../../scale/raw/w1C.md)

### D · Connection to prior work · partial

This is the common-origin lonely runner conjecture with one stationary runner. For $k=1$ take $t=1/(2a_1)$. For $k\ge2$ I obtain the universal threshold
$\delta=1/(k+\sqrt{k^2-2k+2})$.
On the circle take bad sets $B_i=\{t:\|a_i t\|_{\mathbb R/\mathbb Z}<s/2\}$ of measure $s=2\delta$. Any two overlap by at least $s^2/2$.

Indeed divide their speeds by the gcd, which preserves the joint law for uniform $t$, obtaining coprime $a,b$. Rescale the circle to circumference $ab$. The two interval families have spacings $b,a$ and lengths $bs,as$. Center differences run through every integer residue once by CRT. Consequently the overlap proportion is
$\frac1{ab}\int_0^1 F_{as}(x) F_{bs}(x)\,dx$,
where $F_L$ periodizes the indicator of $(-L/2,L/2)$ by integer shifts. This follows by summing real-line intersection lengths over all integer displacements. If both lengths are below one, the integral is their minimum, at least their product. Otherwise the longer length $L$ gives $F_L\ge\lfloor L\rfloor\ge L/2$ almost everywhere and the other factor integrates to its length.

Subtracting just the overlaps with $B_1$ gives union measure at most $ks-(k-1)s^2/2=1$. Taking smaller $s$ makes this strict, then compactness gives the endpoint. Also $t=1/(k+1)$ solves the requested threshold whenever no speed is divisible by $k+1$ after common gcd removal. Speeds $1,\ldots,k$ force sharpness by the smallest circular gap among $0,t,\ldots,kt$. The general gap remains.

[Unedited session](../../scale/raw/w1D.md)
