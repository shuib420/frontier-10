# A · Proof review

UTC 2026-12-23 16:19:37 to 16:19:58. High confidence.

**Exact target proved.** Nonreturn is allowed throughout. The stopped drift gives \(nm_n=A_n\) from time 1. The bounded stop and the value \(f(L)=L^2\) cover all exits, including a simultaneous cap and hit. The block estimate iterated over squares bounds the increasing truncated means uniformly.

**Stronger claim correct with one local algebra correction.** The displayed difference for the cubic estimate is actually \((2x^2-x+1)(x-1)\), not \(x(2x-1)(x-1)\). At \(x=2\) the values are 7 and 6. The omitted term \(x-1\) is nonnegative. The estimate, induction, conditional Jensen and both tail bounds follow. Finiteness is independent of this typo.

**Checks.** Independently propagated integer masses dropping returns. The example through time 4 matches, \(A_{1024}\approx9.47057897692944\) lies strictly between 9.47 and 9.48 by integer comparison, and the exponential series gives the stated upper bound. No unverified numerical step.
