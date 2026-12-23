# 000018 · Matching patterns in every permutation

[Study index](../../scale/README.md) · P10 · Research target

## What survived the first pass

The drafts recover the 3/5 power in earlier work. The target exponent is 2/3.

## Assigned question

Is there an absolute c>0 such that, for every sufficiently large n and every permutation π of {1,…,n}, one can find two disjoint lists of indices i₁<⋯<iₖ and j₁<⋯<jₖ with k≥c n^(2/3) for which π(iₐ)<π(i_b) if and only if π(jₐ)<π(j_b) for every 1≤a,b≤k? The lists may interleave.

[Source](https://arxiv.org/pdf/2001.05589#page=3) · Dudek, Grytczuk and Ruciński, Conjecture 1.1 (Gawron). This asks for the missing universal lower bound.

Searched '"Gawron" twins in permutations 2026 conjecture solved lower bound n^(2/3)'. https://arxiv.org/abs/2003.00363 shows a universal exponent 3/5 and exponent 2/3 for random permutations. https://arxiv.org/abs/2510.04335 treats variants. No universal 2/3 result surfaced.

## Frozen responses

Only the section for this question is reproduced from each session. These are raw, fallible model outputs. The original file includes the full packet and timing. No discovery credit follows from a self-assessment.

### A · Direct argument · partial

I obtain the exponent $3/5$ by a method I recall from work on permutation twins by Bukh and collaborators. Set $t=\lfloor n^{1/5}\rfloor$. Run $\lfloor t^2/20\rfloor$ rounds on surviving entries. Take the first $6t^3$ survivors by index and group consecutive entries in their *value* order into triples. The sum of triple widths is at most $n$, so at most $n/(4t^2)$ triples have width exceeding $4t^2$. For sufficiently large $t$ at least $t^3$ narrow triples remain.

For each of the three value ranks within a triple, order the triples by the index of their corresponding entry. Two orders have a common subsequence of length $t$. Indeed label each triple by its three longest common subsequence lengths ending there, one per pair of orders. Any two triples occur in the same relative order in at least two orders, so the corresponding coordinate distinguishes them. Counting labels proves the claim.

Use the corresponding two entries of each selected triple in those common orders. Their comparisons agree because the value intervals are disjoint. Delete the initial batch and all surviving entries in the selected intervals, at most $6t^3+t(4t^2+1)$ deletions per round, so there are always enough survivors. Concatenation works because every future entry lies outside every selected interval and occurs later. This gives $\Omega(n^{3/5})$. The three-order estimate and deletion cost do not yield $2/3$.

[Unedited session](../../scale/raw/focusA.md)

### B · Counterexample search · partial

The exponent cannot increase. In a uniform random permutation two specified disjoint lists of length $k$ induce independent uniform patterns, by the symmetry independently permuting labels within each list. The expected count of ordered matching pairs is
$$\binom nk\binom{n-k}k/k!\le (e^3n^2/k^3)^k.$$
For $k=\lceil(e+\delta)n^{2/3}\rceil$ it tends to zero. Longer pairs have matching prefixes. This gives a one-sided obstruction only.

A sufficient condition for the proposed lower bound uses consecutive intervals partitioning each axis of the plot into $m=\lceil n^{2/3}\rceil$ parts. Form the bipartite graph of cells with at least two points. If it has $E$ edges and maximum degree $D>0$, greedy matching supplies at least $E/(2D)$ pairs. Pick two points per matched cell and assign one to each list, ordering cells by horizontal interval. Distinct vertical intervals force identical patterns. Thus $E\ge c mD$ suffices. This condition can fail completely. For $n=s^3$, split each axis into $s^2$ equal parts indexed cyclically and put one point in each cell $(i,i+j)$ for $0\le j<s$, assigning distinct coordinates within every part arbitrarily. Every part has exactly $s$ incident points as required. I recall the Gawron permutation twins problem and stronger general lower bounds than monotone subsequences give. These arguments leave the unrestricted lower bound open.

[Unedited session](../../scale/raw/focusB.md)

### C · Restriction · partial

I obtain the $\Omega(n^{3/5})$ scale I remember from Bukh and Rudenko. Set $m=\lfloor n^{3/5}\rfloor$. While at least $3m$ entries remain, take the first $3m$ and group them into triples of consecutive ranks **within this prefix**. At least $m/2$ triples have original value span at most $2n/m$, since the spans are disjoint. Retain these short triples.

Read their labels in order of occurrence of their smallest elements, then separately of their middle and largest elements, obtaining three permutations. For each label record three integers, one per pair of permutations, the longest common subsequence length ending there. These vectors are distinct. Indeed for any two labels some two permutations order them alike, giving a strict increase in the associated coordinate. Thus some pair has a common subsequence of length at least $h=\lfloor(m/2)^{1/3}\rfloor$. Keep exactly $h$ matching labels in it. Their two entries per label form disjoint twins because distinct triples are totally ordered by value.

Delete the prefix and every remaining entry within any selected triple's value interval. The cost is at most $3m+2nh/m=O(m)$ per round. Later pairs always compare the same way with both members of each earlier pair. Concatenating over $\Omega(n/m)$ rounds proves the bound. To reach $2/3$ by this strategy one would need a stronger selection step or lower deletion cost.

[Unedited session](../../scale/raw/focusC.md)

### D · Connection to prior work · partial

The three-permutation longest common subsequence argument of Beame, Huynh-Ngoc and its application to twins by Bukh and Rudenko give a useful benchmark. Here is the argument. Among any three orders on $m$ labels some pair agrees on a subsequence of length at least $m^{1/3}$. Label each element by the three longest common subsequence lengths ending there, one per pair. For any two elements some two orders put them in the same order, so that coordinate strictly increases. Hence the triples are distinct.

Set $m=\lfloor n^{3/5}\rfloor$. While at least $6m$ entries remain, take the first $6m$ remaining entries, sort by value, and group into consecutive triples. At least $m$ triples span at most $n/m$ each since the spans are disjoint. Choose $m$ of these, and read their smallest, middle and largest representatives respectively in position order, obtaining three orders on the triple labels. Take $\lceil m^{1/3}\rceil$ common labels from an agreeing pair. The corresponding two lists have identical patterns, by disjointness of the spans.

Append these lists to the previous ones and discard the prefix and all remaining entries in the selected spans. Later entries compare identically with both representatives of each earlier label. Each round costs at most $6m+\lceil m^{1/3}\rceil(1+n/m)=O(n^{3/5})$ entries. This proves length $\Omega(n^{3/5})$. The common subsequence guarantee is too short to reach the requested exponent by this balance.

[Unedited session](../../scale/raw/focusD.md)
