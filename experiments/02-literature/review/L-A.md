# Literature A

2026-12-23 UTC 16:19:44–16:20:50

**High confidence.** The affirmative answer and both tail bounds follow from earlier work with a short extra argument. I did not find the exact shifted statement or this elementary proof. See J. Bertoin, [Counting the zeros of an elephant random walk](https://arxiv.org/pdf/2105.09569), 20 May 2021, §2, Theorem 4.1 and (5.5). Searches included Friedman urns, opposite reinforcement, first passage and elephant walks.

Set \(Y_{n+1}=S_n-1\). This is the elephant walk with copying probability zero and first step −1, hence \(Y_2=0\). The target is the next visit to −1, in the original clock. It is **not** Bertoin’s first zero. From time 2 the successive excursions have independent fair signs independent of their lengths by reflection and the time-space Markov property. For a zero at even \(k\ge2\), Theorem 4.1 gives \(\Pr(R_k>t)\le Ckt^{-3/2}\) uniformly for \(t\ge k\), with matching order for fixed \(k=2\). For \(1\le t\le k\), domination of excursion height by a simple symmetric excursion gives \(Ct^{-1/2}\), also bounded by \(Ckt^{-3/2}\). Summing the sharper bounds gives \(E R_k=O(\sqrt k)\). Successive zero times \(K_0=2,K_1,\ldots\) therefore satisfy \(E K_j=O((j+1)^2)\) by Jensen and induction.

\(T-2\) is the sum of excursion lengths before the first negative sign. A union bound at thresholds \(cn/j^2\) summing to \(n\) costs at most \(C n^{-3/2}\sum_{j\ge1}2^{-j}j^3 E K_{j-1}\). The first positive excursion gives the lower bound. This establishes integrability. The stopped-moment presentation and numerical interval remain distinct from the cited theorem. No priority claim.
