**Abstract**

The walk returns in finite mean time. Its expected position when stopped at the first return determines the expected time spent up to each cutoff. A quadratic function bounds the extra time spent before the next cutoff. Iterating this bound proves convergence, and a third moment estimate shows that survival decays on the order of the inverse three-halves power of time.

**Recall**

I recalled standard facts about tail sums, conditional expectations, convexity, and bounding products by exponentials. I did not rely on a recalled result for this urn or return problem.

**Timing**

Started 2026-12-23 15:59:25 UTC. Finished 2026-12-23 16:02:05 UTC.

**Status**

Complete proof of finiteness and two-sided bounds on the survival probability. The exact finite check passed through 1024 steps. It verifies the worked example and the truncated numerical bound, but cannot establish the infinite-time conclusions by itself.
