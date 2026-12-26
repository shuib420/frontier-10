**The expected first return time is finite.** In fact, if \(T\) is that time, there are constants \(0<c<C<\infty\) such that
\[
 c n^{-3/2}\leq \Pr(T>n)\leq C n^{-3/2}\qquad(n\geq1).
\]

**The position before return.** Let \(S_n\) denote the position after \(n\) draws and let \(T=\inf\{n\geq1:S_n=0\}\), with \(\inf\varnothing=\infty\). The first draw is white, so \(S_1=1\). Since steps have size one, the stopped position \(X_n=S_{\min(n,T)}\) is nonnegative and for \(n\geq1\) it is positive exactly on \(\{T>n\}\).

Write \(p_n=\Pr(T>n)\), \(m_n=\mathbb E X_n\), and
\[
 A_n=\mathbb E\min(T,n)=\sum_{i=0}^{n-1}p_i.
\]
The sum counts the steps taken up to the cutoff, including the return step if it occurs. In particular \(p_0=A_1=m_1=1\).

On a surviving history at time \(n\geq1\) with position \(x\), there have been \((n+x)/2\) white draws and \((n-x)/2\) blue draws. Thus the current numbers of white and blue balls are \(1+(n-x)/2\) and \((n+x)/2\), respectively. The conditional mean step is
\[
 d_n(x)=\frac{1-x}{n+1}\leq0.
\]
This formula includes the step that can bring the walk from 1 to 0. After return the stopped process has zero increments. Consequently
\[
 (n+1)m_{n+1}=n m_n+p_n,\qquad
 \boxed{n m_n=A_n\quad(n\geq1)},
\]
where the second identity follows by summing from time 1. The restriction to positive times matters because at the initial zero the walk has yet to leave.

**Bounding the next block of steps.** Fix integers \(n,h,L\geq1\) with \(h\leq L^2\). We claim
\[
 A_{n+h}-A_n\leq 2L m_n. \tag{1}
\]
Condition on the history at time \(n\). The additional time counted is zero if the walk has returned, and is at most \(h\leq 2Lx\) if \(x=X_n\geq L\).

For \(1\leq x<L\), let \(\tau\) be the number of further steps until hitting 0 or \(L\), capped at \(h\). Set \(f(y)=y(2L-y)\). At any time \(t\) before this stop with position \(y\), the conditional expected change of \(f\) is
\[
 2(L-y)d_t(y)-1\leq -1.
\]
Here the squared step always equals one, even at \(y=1\) where the mean step vanishes. Summing over the at most \(h\) steps, with increments set to zero after the stop, gives
\[
 \mathbb E[\tau+f(X_{n+\tau})\mid\text{history at }n]\leq f(x).
\]
Pathwise, \(\tau+f(X_{n+\tau})\) covers the additional time counted. At 0 the excursion ends, at the time cap \(f\geq0\), and at the upper boundary \(f(L)=L^2\geq h\) covers even the entire block. This proves (1) by \(f(x)\leq2Lx\) and averaging.

**Finiteness.** For any positive square integer \(n\), take \(h=3n\) and \(L=2\sqrt n\). By (1) and the boxed identity,
\[
 A_{4n}\leq A_n(1+4/\sqrt n).
\]
Starting from a positive square \(N\) and iterating through \(n=4^jN\) gives
\[
 A_{4^kN}\leq A_N\exp\!\left(\frac{4}{\sqrt N}\sum_{j=0}^{k-1}2^{-j}\right)
 \leq A_N e^{8/\sqrt N}.
\]
The cutoffs increase to infinity, so the nonnegative tail sum yields
\[
 M:=\mathbb E T\leq A_N e^{8/\sqrt N}<\infty. \tag{2}
\]
Already \(N=1\) suffices. This argument allows nonreturn throughout and now implies its probability is zero.

**Tail bounds.** For any \(n\geq1\), apply (1) with \(h=n\) and \(L=\lceil\sqrt n\rceil\). Since \(p_i\) decreases weakly,
\[
 n p_{2n}\leq A_{2n}-A_n\leq 2\lceil\sqrt n\rceil M/n\leq 4M/\sqrt n.
\]
This also bounds odd indices by using the preceding even index and treating \(p_1=1\) separately.

For the lower bound put \(v_n=\mathbb E X_n^3\). On a surviving history the conditional expected change of the cube equals
\[
 3x-\frac{(3x^2+1)(x-1)}{n+1}.
\]
For \(x\geq1\), \((3x^2+1)(x-1)\geq x^3-x\), since the difference is \(x(2x-1)(x-1)\). Thus
\[
 v_{n+1}\leq\frac{n}{n+1}v_n+4m_n
 \leq\frac{n}{n+1}v_n+\frac{4M}{n}.
\]
Induction gives \(v_n\leq8M\) from \(v_1=1\) and \(4/n\leq8/(n+1)\). By convexity of the cube on the nonnegative half-line, conditioning on survival gives \(v_n\geq p_n(m_n/p_n)^3\). Survival has positive probability at each finite time by the all-white path. Since \(m_n=A_n/n\geq1/n\), we obtain \(p_n\geq(8M)^{-1/2}n^{-3/2}\).

**Worked example and limits.** At time 2 only the two-white path survives, with probability \(1/2\) and position 2. At time 3 the surviving masses at 1 and 3 are \(1/3\) and \(1/6\). At time 4 they are \(7/24\) at 2 and \(1/24\) at 4. Hence \(4m_4=4(2\cdot7+4)/24=3=A_4\), agreeing with \(1+1+1/2+1/2\).

For a numerical bound, the accompanying integer calculation propagates surviving path weights with denominator \(n!\), multiplying by the appropriate ball count at each draw and dropping paths that hit zero. It gives \(9.47<A_{1024}<9.48\). Equation (2) then implies
\[
 9.47<M<9.48\,e^{1/4}<12.2.
\]
Indeed the exponential series from its quadratic term onward is at most \((1/32)/(1-1/12)\), so \(e^{1/4}<9/7\). Finite enumeration alone cannot show convergence. The proof gives bounds, leaving the exact mean and any leading constant of the tail undetermined.
