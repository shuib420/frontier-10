# D · Proof review

UTC 2026-12-23 16:19:58 to 16:20:25. High confidence.

**Exact target proved.** Deletion preserves admissibility and the free slots give a bijective list of extensions. Fixed old inversions force any intermediate to stay in the fiber. The suffix chain and the inversion of the new pair then exclude intermediates. For the inter-fiber joins all new comparisons are fixed, so an intermediate would restrict to a strict intermediate downstairs.

**Auxiliary claims verified.** The two new columns are exhausted once in each parity. The even splice deletes one edge on each disjoint cycle and preserves the required two edges, including for size 2 to 4. Reflection and reversal supply all four required entrances. No closing edge is needed.

**Checks.** Independently implemented the recursion, enumerated all permutations directly and tested every consecutive inversion-set pair against the whole admissible set for sizes 1–4. Counts 2, 14, 176 and 3232. The sample agrees exactly. No correction needed.
