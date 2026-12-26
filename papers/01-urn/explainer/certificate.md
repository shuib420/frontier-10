## A computer-assisted enclosure for the full mean

For the one-white-ball initial condition the mean satisfies
$$
 10.32025 < M < 10.32029.
$$
This is a separate computation after the elementary proof. It uses only the upper survival bound from that proof. The accompanying script uses integer and rational arithmetic throughout.

Write $N=128^2$. For a table $c_{ij}$ define
$$
 F(n,x)=10^{-10}\sum_{i=0}^2\sum_{j=1}^d c_{ij}n^{1-i/2}(x/\sqrt n)^j.
$$
The tables LOWER ($d=8$) and UPPER ($d=9$) in the script give $F_-$ and $F_+$, respectively. Both functions vanish at zero. Let $\Delta F$ be the conditional expected one-step change at a live state. We verify
$$
 1+\Delta F_-\ge0,\qquad 1+\Delta F_+\le0\qquad(n\ge N,\ 1\le x\le n).
$$
The signs say that $F_-$ and $F_+$ bound the expected remaining time from below and above once the terminal terms vanish.

To justify that limit, $\mathbb E X_n^{2a}=O_a(n^a)$ for every positive integer $a$. Indeed, expanding the one-step change at a live position, every term with an odd power of the increment has nonpositive conditional expectation by the drift. The remaining terms have degrees at most $2a-2$ in the position. Induction and summation give the bound, also accounting for the absorbed state. Hölder's inequality now gives
$$
 n^{-j/2}\mathbb E X_n^j\le n^{-j/2}(\mathbb E X_n^{4j})^{1/4}p_n^{3/4}=O(n^{-9/8}).
$$
Thus the expectation of each polynomial term tends to zero even after multiplication by $n^{1-i/2}$. Sum the drift inequalities on live states from $N$ to a finite cutoff and let it grow. Since $M-A_N=\sum_{n\ge N}p_n$, this proves
$$
 A_N+\mathbb E F_-(N,X_N)\le M\le A_N+\mathbb E F_+(N,X_N).
$$

**Checking the two inequalities globally.** Set $w=(n+1)^{-1/2}$, $q=\sqrt{1-w^2}$ and $y=xw$. The next increment $\delta\in\{-1,1\}$ has conditional mean $w^2-wy$. For a term with indices $i,j$, its contribution to $10^{10}\Delta F$ is
$$
 c_{ij}w^{i-2}\big(\mathbb E[(y+w\delta)^j]-q^{2-i-j}y^j\big).
$$
Expand using the mean for odd powers and one for even powers. Let $s=w/(1+q)$. Then $0<s\le1/256$ since $s=1/(\sqrt{n+1}+\sqrt n)$. The substitutions $w=2s/(1+s^2)$ and $q=(1-s^2)/(1+s^2)$ make
$$
 4\cdot10^{10}\,\sigma(1+s^2)^D(1-s^2)^D(1+\Delta F)
$$
a polynomial in $s,y$ of degrees at most $L=4D+2$ and $d$, for $D=d+2$ and $\sigma=+1$ on LOWER, $-1$ on UPPER. The only possible negative powers of $s$ cancel in the difference of the two terms of degree $j$ in the bracket. The script checks this cancellation explicitly.

Set $s=t/256$, $y=z/(1-z)$ and multiply by $(1-z)^d$. It remains to prove nonnegativity on the unit square. If $a_{rj}$ are the coefficients of $s^r y^j$ before the last substitutions, the resulting Bernstein coefficients in degrees $(L,d)$ are
$$
 B_{bj}=\binom dj^{-1}\sum_{r=0}^b a_{rj}\,256^{-r}\binom br/\binom Lr.
$$
This uses $t^r=\sum_{b=r}^L [\binom br/\binom Lr]\binom Lb t^b(1-t)^{L-b}$. For each fixed $b$, the script verifies that the polynomial in $z$ with Bernstein coefficients $B_{bj}$ is nonnegative. If any coefficient is negative it bisects the interval using repeated midpoint averaging of adjacent coefficients (de Casteljau subdivision). At depth at most seven all remaining coefficient lists are nonnegative. Nonnegativity of the Bernstein basis in $z$ and then in $t$ proves the signs everywhere. The script multiplies by common positive factors to use integers only in these checks.

**Finite computation.** The forward recursion to $N$ retains masses in units of $10^{-32}$ up to position $1024$, rounding both outgoing masses down separately and adding all rounding losses and discarded upper crossings to one error account. It accumulates the lower and upper survival sums through time $N-1$ and retains the state distribution at $N$. The final missing live mass is at most $4332792\cdot10^{-32}$. For each term in $F(N,x)$ its absolute value on $0\le x\le N$ is at most its absolute coefficient times the monomial evaluated at $x=N$. Multiply the sum of these bounds by the missing mass and subtract the result for LOWER or add it for UPPER. This handles the signs of the table entries. The two outward-rounded endpoints in units of $10^{-10}$ are $103202514123$ and $103202864627$.

Reproduce with Python 3.8+ and assertions enabled. Both polynomial tables are certificates. Their discovery procedure is unnecessary for verifying the bounds.

## Independent audit notes

Balaji and Mahmoud, Urn-driven random walks, §§4–5, pp. 7–10, https://dmtcs.episciences.org/articles/18015/download . The stopping event is equality of draw counts after the first forced move, not equality of ball counts. The p. 10 estimates from simulation are consistent with the enclosure. Restrict the conclusion to the expectation for their specified initial condition.

Bertoin, Counting the zeros of an elephant random walk, https://arxiv.org/pdf/2105.09569 , (2.1), (2.2), (2.6), Thm. 4.1. Taking p=0 and k even, k>=2 gives exactly a_{k+1}=k and the indicated increment of the sum of squares. Conditional on zero, fixing the original sign does not alter the law. The last-visit decomposition, factor of two, truncation of early terms by k<=n/2 and moving-interval bound for late terms are sound. The third-moment correction in the existing note is correct. The two-sided estimate alone proves the moment threshold. The leading constant needs the additional asymptotic argument. No claim of publication priority follows.
