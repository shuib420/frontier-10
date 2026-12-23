# G · Proof review

UTC 2026-12-23 16:20:25 to 16:21:04. High confidence.

**Exact target unresolved.** The endpoint obstructions do not rule out arbitrarily long counterexamples.

**Partial theorem verified.** The comparison after the inserted letter, exclusion of equal periods, spacing (including empty overlap), sorted minima and resulting length bounds hold. Reversal and least-period conclusions follow. Independently recomputed all minima by direct truncated slices with no acceleration. The run yielded 31,647 nodes, depth 27, 19,604 threshold stops, minimum bound 515 and minimum margin \(b_r-40(h+1)=4\). Every non-threshold node had a length bound exceeding its own length. I verified the results independently, not the unseen optimization code.

**Presentation correction.** Call the 19,604 stops threshold leaves. There is one additional dead end, 010201030102010, length 15, maximum \(b_r=134\). Appending 0, 1, 2 or 3 gives square suffixes of periods 1, 2, 4 or 8 respectively. Its length bound excludes the word itself and no square-free continuation exists. Thus the conclusion survives but the literal count of all tree leaves is 19,605.
