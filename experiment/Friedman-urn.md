# How long does it take the urn walk to come home?

**A proposed answer to the first-return question of Balaji and Mahmoud**  
AI-generated research note · 23 December 2026 UTC · No human peer review or claim of priority

[Balaji and Mahmoud, *Urn-driven random walks*, §§4–5, pp. 7–10](https://dmtcs.episciences.org/articles/18015/download#page=10) reported simulations and conjectured a finite mean. The proof below addresses that exact expectation for their initial condition. A walk can return almost surely and still have an infinite mean waiting time, so recurrence alone would leave the question open.

Start at zero with a single white ball. Draw uniformly, replace the drawn ball, and add a ball of the opposite color. A white draw moves the walk one step to the right, a blue draw one step to the left. Repeat. Count time from the start until the first positive return to zero, assigning infinite time to a path that never returns.

**Relation to earlier work.** The published conjecture concerns a shifted return. Bertoin’s Theorem 4.1 already provides enough information to derive the finite mean with an extra argument. At a zero at time $k$ in the shifted process described in §3, the next excursion has expected length $O(\sqrt{k})$ by summing the two bounds there, splitting at $k$. Consequently the expected clock of the $j$-th zero is $O((j+1)^2)$ by Jensen’s inequality and induction. Excursion signs are independent fair choices conditional on the successive lengths by reflection. The number of positive excursions before the first negative one thus has geometric tails, so the expected total length of those positive excursions is finite. Section 1 gives a direct elementary route without that theorem. This connection limits any claim about novelty.

## 1. The proof submitted in the blind run, with one correction

The only algebraic correction below is the factorization in the third-moment estimate. The first version omitted the final +1 inside a factor. This estimate is used for the lower tail bound. The calculation of the mean's finiteness comes earlier.

**The expected first return time is finite.** In fact, if $T$ is that time, there are constants $0<c<C<\infty$ such that
$$
 c n^{-3/2}\leq \Pr(T>n)\leq C n^{-3/2}\qquad(n\geq1).
$$

**The position before return.** Let $S_n$ denote the position after $n$ draws and let $T=\inf\{n\geq1:S_n=0\}$, with $\inf\varnothing=\infty$. The first draw is white, so $S_1=1$. Since steps have size one, the stopped position $X_n=S_{\min(n,T)}$ is nonnegative and for $n\geq1$ it is positive exactly on $\{T>n\}$.

Write $p_n=\Pr(T>n)$, $m_n=\mathbb E X_n$, and
$$
 A_n=\mathbb E\min(T,n)=\sum_{i=0}^{n-1}p_i.
$$
The sum counts the steps taken up to the cutoff, including the return step if it occurs. In particular $p_0=A_1=m_1=1$.

On a surviving history at time $n\geq1$ with position $x$, there have been $(n+x)/2$ white draws and $(n-x)/2$ blue draws. Thus the current numbers of white and blue balls are $1+(n-x)/2$ and $(n+x)/2$, respectively. The conditional mean step is
$$
 d_n(x)=\frac{1-x}{n+1}\leq0.
$$
This formula includes the step that can bring the walk from 1 to 0. After return the stopped process has zero increments. Consequently
$$
 (n+1)m_{n+1}=n m_n+p_n,\qquad
 \boxed{n m_n=A_n\quad(n\geq1)},
$$
where the second identity follows by summing from time 1. The restriction to positive times matters because at the initial zero the walk has yet to leave.

**Bounding the next block of steps.** Fix integers $n,h,L\geq1$ with $h\leq L^2$. We claim
$$
 A_{n+h}-A_n\leq 2L m_n. \tag{1}
$$
Condition on the history at time $n$. The additional time counted is zero if the walk has returned, and is at most $h\leq 2Lx$ if $x=X_n\geq L$.

For $1\leq x<L$, let $\tau$ be the number of further steps until hitting 0 or $L$, capped at $h$. Set $f(y)=y(2L-y)$. At any time $t$ before this stop with position $y$, the conditional expected change of $f$ is
$$
 2(L-y)d_t(y)-1\leq -1.
$$
Here the squared step always equals one, even at $y=1$ where the mean step vanishes. Summing over the at most $h$ steps, with increments set to zero after the stop, gives
$$
 \mathbb E[\tau+f(X_{n+\tau})\mid\text{history at }n]\leq f(x).
$$
Pathwise, $\tau+f(X_{n+\tau})$ covers the additional time counted. At 0 the excursion ends, at the time cap $f\geq0$, and at the upper boundary $f(L)=L^2\geq h$ covers even the entire block. This proves (1) by $f(x)\leq2Lx$ and averaging.

**Finiteness.** For any positive square integer $n$, take $h=3n$ and $L=2\sqrt n$. By (1) and the boxed identity,
$$
 A_{4n}\leq A_n(1+4/\sqrt n).
$$
Starting from a positive square $N$ and iterating through $n=4^jN$ gives
$$
 A_{4^kN}\leq A_N\exp\!\left(\frac{4}{\sqrt N}\sum_{j=0}^{k-1}2^{-j}\right)
 \leq A_N e^{8/\sqrt N}.
$$
The cutoffs increase to infinity, so the nonnegative tail sum yields
$$
 M:=\mathbb E T\leq A_N e^{8/\sqrt N}<\infty. \tag{2}
$$
Already $N=1$ suffices. This argument allows nonreturn throughout and now implies its probability is zero.

**Tail bounds.** For any $n\geq1$, apply (1) with $h=n$ and $L=\lceil\sqrt n\rceil$. Since $p_i$ decreases weakly,
$$
 n p_{2n}\leq A_{2n}-A_n\leq 2\lceil\sqrt n\rceil M/n\leq 4M/\sqrt n.
$$
This also bounds odd indices by using the preceding even index and treating $p_1=1$ separately.

For the lower bound put $v_n=\mathbb E X_n^3$. On a surviving history the conditional expected change of the cube equals
$$
 3x-\frac{(3x^2+1)(x-1)}{n+1}.
$$
For $x\geq1$, $(3x^2+1)(x-1)\geq x^3-x$, since the difference is $(x-1)(2x^2-x+1)$. Thus
$$
 v_{n+1}\leq\frac{n}{n+1}v_n+4m_n
 \leq\frac{n}{n+1}v_n+\frac{4M}{n}.
$$
Induction gives $v_n\leq8M$ from $v_1=1$ and $4/n\leq8/(n+1)$. By convexity of the cube on the nonnegative half-line, conditioning on survival gives $v_n\geq p_n(m_n/p_n)^3$. Survival has positive probability at each finite time by the all-white path. Since $m_n=A_n/n\geq1/n$, we obtain $p_n\geq(8M)^{-1/2}n^{-3/2}$.

**Worked example and limits.** At time 2 only the two-white path survives, with probability $1/2$ and position 2. At time 3 the surviving masses at 1 and 3 are $1/3$ and $1/6$. At time 4 they are $7/24$ at 2 and $1/24$ at 4. Hence $4m_4=4(2\cdot7+4)/24=3=A_4$, agreeing with $1+1+1/2+1/2$.

For a numerical bound, the accompanying integer calculation propagates surviving path weights with denominator $n!$, multiplying by the appropriate ball count at each draw and dropping paths that hit zero. It gives $9.47<A_{1024}<9.48$. Equation (2) then implies
$$
 9.47<M<9.48\,e^{1/4}<12.2.
$$
Indeed the exponential series from its quadratic term onward is at most $(1/32)/(1-1/12)$, so $e^{1/4}<9/7$. Finite enumeration alone cannot show convergence. This first argument gives bounds. Sections 2 and 3 go further.

## 2. A tighter numerical enclosure

This is an extra calculation by the coordinator. It uses the factor obtained in equation (2) of the blind note, which only uses the first moment and quadratic test. The correction to the lower tail argument does not enter.

Take N = 16,384. Run the survivor recursion from time 1 with unit probability at 1, keeping integer multiples of 10^(-32). At a positive surviving position x at time n, multiply its retained mass by the two exact probabilities (n+x)/(2n+2) down and (n+2−x)/(2n+2) up. Round each result down separately. Drop the mass known to have reached zero. Accumulate all rounding losses and all mass that crosses above position 1,024 in a single error account. Never decrease this account.

Inductively, the retained mass is a coordinatewise lower bound, since all transitions have nonnegative entries. The missing live mass is bounded by the error account at every step since discarding returns can only decrease previously missing mass. The total live mass therefore lies between the retained sum and this sum plus the account. Sum over times 0 to N−1. The calculation in `supplement/mean.py` yields integer bounds implying

$$10.1000 < E[\min(T,16384)] < 10.1001.$$

Equation (2) of the blind note gives E[T] ≤ E[min(T,N)] exp(8/√N). Using exp(1/16) < 16/15 by comparison with a geometric series, we obtain

$$\boxed{10.10 < E[T] < 10.78}.$$

This interval uses a finite recursion plus an infinite-tail inequality. The finite calculation alone supplies no upper bound on the untruncated mean.

## 3. A proposed leading constant

This literature-assisted supplement by the coordinator is separate from the blind result. The claim is

$$\Pr(T>n)\sim \sqrt{6/\pi}\, E[T]\,n^{-3/2}.$$

Write $f_k=\Pr(T=k)$, $h(n)=\Pr(T>n)$ and $\mu=M$. Set $Y_{n+1}=S_n-1$. Its first step from 0 is −1. Subsequently it picks one of its previous increments uniformly and takes the opposite step. Indeed the probability of +1 at the next step is $(n+1-Y_{n+1})/(2n+2)$. This is the parameter-zero elephant random walk. Our target is its return to **−1**, after moving from −1 to 0 at time 2. Its ordinary first return to zero is deterministic.

Use [Bertoin, *Counting the zeros of an elephant random walk*, Theorem 4.1 and equations (2.2), (2.6)](https://arxiv.org/pdf/2105.09569#page=11). From zero at even clock k ≥ 2 let $q_k(m)$ be the chance that no subsequent zero occurs in the next m steps. For k ≤ m the theorem gives uniformly as m grows

$$
q_k(m)=(\sqrt{2/\pi}+o(1))\,k\left(\sum_{r=k}^{k+m-1}r^2\right)^{-1/2}.
$$

Here $a_j=j-1$. In particular for fixed k the tail is asymptotic to $\sqrt{6/\pi}\, k m^{-3/2}$. For all k and m≥1 we also have $q_k(m)\le C/\sqrt{m}$. After the first step from zero the absolute position starts at one and, until returning, has probability at most $1/2$ of increasing. Coupling with the same uniform draws at each step bounds it by a simple symmetric walk started at one, up to killing. By reflection the latter survives $m-1$ steps with probability $2^{1-m}\binom{m-1}{\lfloor(m-1)/2\rfloor}$. The deterministic starting sign does not change future transitions from zero.

Odd return times are impossible. If T>n with n≥1, the walk has visited 1. Partition according to its last visit to 1 up to n. The mass alive at 1 at time k−1 is $2f_k$, since a downward step there has probability 1/2. For k≤n the next step must be up, followed by avoidance of 1 through time n. Excursion sign and length are independent conditional on the starting clock by reflection symmetry. Consequently

$$
h(n)=2f_{n+1}+\sum_{2\le k\le n,\ k\text{ even}} f_k q_k(n+1-k).
$$

For k≤n/2, multiplying by $n^{3/2}$ gives terms dominated by a constant times $k f_k$. Their sum tends to $\sqrt{6/\pi}\,\mu$ by dominated convergence.

The late terms require care. For any fixed $0<a<b$, sum the remaining nonnegative terms over integer n in [aN,bN]. Each contributing k is greater than aN/2. Its total weight over n is at most $C_b\sqrt N\,f_k$ by the uniform comparison, including the possible term $2f_k$. The total is $O(\sqrt N\,h(\lfloor aN/2\rfloor))=O(N^{-1})$. This is negligible relative to $N^{-1/2}$, the order of the sum of the early terms. Therefore

$$
N^{1/2}\sum_{aN\le n\le bN}h(n)\to\sqrt{6/\pi}\,\mu\int_a^b u^{-3/2}\,du.
$$

Average on [N,(1+ε)N] and [(1−ε)N,N] to bound h(N) below and above respectively, using monotonicity. Then send ε down to zero. This yields the asserted tail without assuming a local estimate for $f_k$. For $q>0$, weight the survival probabilities by $(n+1)^q-n^q$ to compute the moment of order $q$.

**Boundary check.** T=2 with probability 1/2, T=4 with probability 1/6 and odd values are impossible. The formula at n=2 gives h(2)=1/2. The check in `supplement/finite.py` tests the finite identities. Only the argument above addresses the infinite limit.

The power law also implies that positive moments of order below 3/2 are finite and those at or above 3/2 are infinite, by the tail-sum formula. In particular the waiting time has a finite mean and infinite variance. Neither claim classifies a time-homogeneous Markov chain on positions alone.
