I get the following partial result by a finite prefix search. Number gaps by the number of letters preceding them, starting at zero. For a square-free word over the four given letters, either an insertion works in one of the first 13 gaps, or **both** of the following hold.

* The word has length at least 1029.
* For some integers \(0\le g\le 12\) and \(p\ge 515\) with \(p>40(g+1)\), its segment from index \(g\) through index \(2p-2\) has period \(p\). Thus its length divided by this period is \(2-(g+1)/p>79/40\).

Here only existing gaps count. A period means that all letters a period apart within the segment agree. By reversal the second requirement also holds from the right end of any counterexample, possibly with different parameters. In particular the question has a positive answer at every length for words with no factor of exponent greater than \(79/40\), where exponent uses the least period.

**Spacing of the obstructions.** Write \(W[i:j]\) for the letters with zero-based indices in \([i,j)\). A blocked insertion of letter \(a\) at gap \(g\) has a witness, a square of length \(2p\) in the enlarged word containing the inserted letter. Indeed all other squares would preexist. Ignore insertions equal to either neighbor.

Consider a collection of distinct blocked insertions at gaps at most \(h\), each with a chosen witness satisfying \(p>h\). Since the square starts at a nonnegative index at most \(g<p\), the insertion is in the first half. Comparing with the second half gives
\[
 W[g+p-1]=a,\qquad W[g:p-1]=W[g+p:2p-1].
\]
The second equality compares just the positions after the inserted letter up to enlarged index \(p-1\), which are always in the first half.

No two chosen periods are equal. At the same gap the first formula determines the letter. At gaps \(g<k\le h\), equal periods would give the second insertion letter \(W[k+p-1]=W[k-1]\) by the earlier gap's match, contrary to the neighbor exclusion.

For two periods \(p<q\), the copies of \(W[h:p-1]\) at \(h+p\) and \(h+q\) are equal. If \(q-p\le p-1-h\), their first \(q-p\) letters form consecutive equal blocks in \(W\). Hence
\[
 q\ge 2p-h.
\]
This also holds when the common string is empty, since then \(p=h+1\) and the periods are distinct.

**Bounds from a prefix.** Let \(w\) be a known nonempty prefix of length \(n\) of a possible word \(W\). Assume every insertion in the first 13 existing gaps of \(W\) is blocked. For each \(g<\min(n,13)\) and each non-neighbor letter let \(t\) be the prefix after insertion and compute \(m\), the least positive \(p\) passing this test for some square start \(s\):
\[
 \max(0,g+1-2p)\le s\le g,\qquad
 t[s+p:s+2p]\text{ is a prefix of }t[s:s+p].
\]
Slices truncate at the end, including to the empty string. The test is necessary for a witness in any continuation, and \(p=|t|-g\) passes at \(s=g\). When both halves are incomplete the second slice in position order is empty.

For each \(h<\min(n,13)\) take all the minima for gaps through \(h\) that exceed \(h\), in increasing order with repetitions, say \(m_1,\ldots,m_r\). The chosen actual witness periods in sorted order dominate these minima term by term, since each original pair satisfies the inequality before sorting. Set
\[
 b_0=h,\qquad b_i=\max(m_i,2b_{i-1}-h).
\]
By spacing, the largest chosen period is at least \(b_r\) when \(r>0\). Consequently \(|W|\ge 2b_r-1\). Also the actual largest period and its gap satisfy the displayed matching formulas above.

For example, for prefix 010 and \(h=0\), inserting 1 at the start yields 1010, with minimum 2. Inserting 2 or 3 gives minimum 4 since the new first letter has no copy in the prefix. Thus the bounds are 2, 4, 8. Blocking all initial letters in any continuation requires at least 15 original letters.

**Finite verification.** The accompanying Python script starts at 0 and appends each used letter and at most the next unused letter in numerical order. Renaming by first occurrence covers all words up to permutation. Testing square suffixes suffices after a single append. The empty word separately accepts any letter.

At each visited prefix the script computes the bounds above. It may stop checking larger values of \(h\) early, since any one bound is valid. For efficiency, a failed period stays failed as the prefix grows, since a mismatch persists. A passing minimum with both halves present stays fixed. Such a minimum at most its own gap can be discarded permanently. The preliminary letter test in `least` checks that a copy of the inserted letter could occur a period to its left or right.

The run visits 31,647 prefixes, reaching maximum length 27. At every internal node a length bound strictly greater than the current length excludes the prefix itself under the blocking assumption. The 19,604 leaves stop when \(2b_r-1>1024\). The minimum leaf value of \(b_r\) is 515, and each leaf satisfies \(b_r>40(h+1)\). Thus every word meeting the blocking assumption must extend a leaf and has a witness with \(p\ge 515\) and \(p>40(g+1)\). Its square requires at least 1029 original letters. The matching formulas give the claimed periodic segment.

**Gap.** Square-freeness allows repetitions with exponent strictly below two. The search leaves open whether the required long repetitions at both ends can coexist with blocking every interior gap. It neither rules out all longer counterexamples nor constructs one.
