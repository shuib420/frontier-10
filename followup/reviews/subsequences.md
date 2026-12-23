# Increasing subsequences of random walks

Independent AI proof review, 2026-12-23 18:35 UTC. Scope limited to the subsequences manuscript and companion script (SHA-256 prefixes 583b2b64d545 and bc180eb45fc7), plus a targeted literature search.

**Verdict.** I found no mathematical blocker. The proposed theorem would answer both parts of [Angel, Balka and Peres, Question 5.1, p. 17](https://arxiv.org/pdf/1407.2860#page=17). Markov's inequality gives failure probability \(O_\mu((\log n)^{2-a})\) for every fixed \(a>2\). It leaves open the sharp order even for unit steps. This assessment carries no formal or human certification.

## Main attempts to break the proof

- **Anticipation.** A quota vector is fixed before applying concentration. Replay switches only after the last charged visit and skips zero quotas immediately. Its step label is known before the increment. The proof centers the countable array at each fixed integer first. It takes no conditional expectation at the maximizing graph. The simultaneous event covers all prefixes and code pairs, so selecting a prefix and codes afterwards is valid.
- **Counting switches.** Even when the target jumps over levels, \(a_j\le b_j\) ensures that replay dominates the rounded graph. The charged intervals are disjoint. Applying the band bound to the replayed graph gives \(m\sum c_j\le(s+7)H\), hence \(\sum c_j\le8K/\eta\). This justifies exponential growth in \(K\) with no extra time factor. Overlapping error intervals cause no undercount since each intervening boundary contributes at most \(m-1\) residual visits. The enlarged interval between two replay levels lies in the union of their enlarged intervals to the target. This proves the needed indicator bound \(27sH\), stronger than merely bounding differences of centered values.
- **Concentration.** With the stated choice of \(\lambda\), the crossing exponent is \(2u-u=u\). The scale factor cancels in \(Vu=27DBH\). Summing over scales then absorbing the square-root term costs two logarithms. The separate unit-step argument also checks out.
- **Embedding.** The sum of conditional absorption probabilities on short steps has expectation at most one, hence at most two such steps in expectation. Full steps cost at most \(ab\) in expectation by the stopped square bound. Concealing each fresh pair until its first move is essential. After a short step the chance of a fresh move is at least one half. Orthogonality and division by two give variance at least \(w/8\) on each parity. The final restart uses the original i.i.d. walk.

## Checks and limitations

The supplied script passed. I also tested replay dominance, the charge bound and \(K(m-1)\) against all length-four paths on \(\{-6,-2,0,2,6\}\), all monotone integer targets in \([-2,2]\), \(s=1,2,4\) and \(m=1,2,3\). All 393,750 cases passed. The script's long fractional examples jump from 2 to −2 and therefore exercise only the deterministic cover. The probabilistic steps require the proof.

I found no earlier matching theorem in the web and arXiv results reviewed. [Mendonça et al. (2020)](https://arxiv.org/abs/1907.00486) and [Mendonça and Freire (2026)](https://arxiv.org/abs/2603.29047) report numerical evidence for one logarithm. [Pinelis (2009)](https://arxiv.org/abs/0803.2068) supports the classical mixture background. Priority remains unverified.
