# Literature review J

UTC 2026-12-23 16:24:03 to 16:27:42 (shared search window).

**Exact target — unresolved in the literature checked, high confidence in identification.** Tilen Marc, [*Edge-Isoperimetric Inequalities in Chamber Graphs of Hyperplane Arrangements*](https://arxiv.org/pdf/2604.01061) (1 April 2026), Conjecture 1. Proposition 3.2 covers k=d−1, Corollary 3.6 proper convex sets and Theorem 4.1 dimension two. Theorem 4.2 gives a constant-factor lower bound in dimension three. The draft's eight-chamber example fixes the last three signs, so convexity already covers the requested inequality there.

**Partial result — equation (2) is an immediate synthesis, high confidence.** Shift each side separately using Rubinstein, Bartlett and Rubinstein, [§3, proof of Lemma 16, properties (1)–(5)](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2007/Archive/EECS-2007-86.pdf#page=10) (25 June 2007). Internal edges can only increase and VC dimension stays at most d since d+1 planes miss a pattern. Apply Marc's Theorem 2.6(ii) to each resulting down-set with weights d−j. Subtract the two internal-edge bounds from the known total. This gives (2) without the polynomial argument.

**Remaining contribution.** No match located for the single-plane rank-loss test and its numerical consequence (1), medium confidence. Those require information beyond independent shifting. The large-incidence case remains untreated. No priority established.
