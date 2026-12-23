# How long until the first return?

**Coordinator supplement to item A.** This is a literature-assisted argument developed separately after the prompts were frozen. It earns no blind-attempt credit. It is a proposed mathematical result subject to review. No assertion of priority.

[Balaji and Mahmoud, *Urn-driven random walks*, §4 and §5, pp. 7–10](https://dmtcs.episciences.org/articles/18015/download#page=10) ask if the first positive return in their one-dimensional Friedman walk has finite mean. The state starts at 0. The urn starts with one white ball. Replace each uniform draw together with an added ball of the opposite color. Let the increment of S be +1 on white, −1 on blue. Write T for the first positive return to 0.

**Proposed result.** The mean μ = E[T] is finite. More precisely,

$$
\Pr(T>n) \sim \sqrt{6/\pi}\,\mu\,n^{-3/2}.
$$

In particular E[T^q] is finite exactly for 0 < q < 3/2 among positive exponents q. A finite mean and infinite variance are compatible here. A short run of simulations can miss a substantial share of the mean. No classification of a time-homogeneous chain on positions alone is intended.

## 1. An elementary proof of finite mean

Let h(n) = P(T>n) and U(n) = E[min(n,T)] = sum of h(j) for 0 ≤ j < n. Given the history after n draws, the chance of a white draw is (n+2−S_n)/(2n+2). Hence the conditional mean of S_{n+1} is (n S_n + 1)/(n+1). Since the walk is 0 upon return, including or omitting the paths that first return on the very next step gives the same first moment. Thus for n ≥ 1,

$$
n E[S_n\mathbf1_{T>n}]=U(n)
$$

by summing the first-moment increments from time zero. This uses only bounded-time expectations.

While the walk is alive after step one, its position is positive. Its upward probability is at most 1/2. Couple it by shared uniform draws with an ordinary symmetric walk starting at the same positive integer x. Up to absorption the latter stays above or equal to it. The symmetric walk's probability of avoiding zero for m ≥ 1 steps is the probability that a symmetric walk started at zero finishes in (−x,x], by reflection. The interval has at most x reachable integers of the right parity (equivalently use [−x+1,x]). The central binomial bound gives survival at most 2x/√m.

Conditioning at time n yields h(2n) ≤ 2 U(n) n^(−3/2). By monotonicity, for j ≥ 2 use n=floor(j/2) ≥ j/3 and U(n) ≤ U(j). Consequently U(j+1) ≤ U(j)(1 + 2·3^(3/2) j^(−3/2)). The product converges, since the sum of these increments relative to U(j) is bounded. By monotone convergence μ < ∞, and h(n)=O(n^(−3/2)). This part needs no results about urns.

## 2. Why the constant is not just a return-to-zero constant

Set Y_{n+1}=S_n−1. Its first step from 0 is −1. Subsequently it picks one of its previous increments uniformly and takes the opposite step. Indeed the probability of +1 at the next step is (n+1−Y_{n+1})/(2n+2). This is the parameter-zero elephant random walk. Our target is its return to **−1**, after moving from −1 to 0 at time 2. Its ordinary first return to zero is deterministic.

Use [Bertoin, *Counting the zeros of an elephant random walk*, Theorem 4.1 and equations (2.2), (2.6)](https://arxiv.org/pdf/2105.09569#page=11). From zero at even clock k ≥ 2 let q_k(m) be the chance that no subsequent zero occurs in the next m steps. For k ≤ m the theorem gives uniformly as m grows

$$
q_k(m)=(\sqrt{2/\pi}+o(1))\,k\left(\sum_{r=k}^{k+m-1}r^2\right)^{-1/2}.
$$

Here a_j = j−1. In particular for fixed k the tail is asymptotic to √(6/π) k m^(−3/2). For all k and m≥1 we also have q_k(m) ≤ C/√m by conditioning on the first step and applying the symmetric comparison on either side. The deterministic starting sign does not change future transitions from zero.

Write f_k=P(T=k), zero at odd indices. If T>n with n≥1, the walk has visited 1. Partition according to its last visit to 1 up to n. The mass alive at 1 at time k−1 is 2f_k, since a downward step there has probability 1/2. For k≤n the next step must be up, followed by avoidance of 1 through time n. Excursion sign and length are independent conditional on the starting clock by reflection symmetry. Consequently

$$
h(n)=2f_{n+1}+\sum_{2\le k\le n,\ k\text{ even}} f_k q_k(n+1-k).
$$

For k≤n/2, multiplying by n^(3/2) gives terms dominated by a constant times k f_k. Their sum tends to √(6/π) μ by dominated convergence.

The late terms require care. For any fixed 0<a<b, sum the remaining nonnegative terms over integer n in [aN,bN]. Each contributing k is greater than aN/2. Its total weight over n is at most C_b √N times f_k by the uniform comparison, including the possible term 2 f_k. The total is O(√N h(floor(aN/2))) = O(N^(−1)). This is negligible relative to N^(−1/2), the order of the sum of the early terms. Therefore

$$
N^{1/2}\sum_{aN\le n\le bN}h(n)\to\sqrt{6/\pi}\,\mu\int_a^b u^{-3/2}\,du.
$$

Average on [N,(1+ε)N] and [(1−ε)N,N] to bound h(N) below and above respectively, using monotonicity. Then send ε down to zero. This yields the asserted tail without assuming a local estimate for f_k. The moment statement follows by summing tail probabilities against (n+1)^q−n^q.

**Boundary check.** T=2 with probability 1/2, T=4 with probability 1/6 and odd values are impossible. The formula at n=2 gives h(2)=1/2. The accompanying check tests the finite identities. Only the argument above addresses the infinite limit.
