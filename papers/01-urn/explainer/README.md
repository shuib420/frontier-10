# How long does the walk take to come home?

[Paper 01](../) · Original note 000001

[Read the paper](../main.pdf) · [TeX](../main.tex) · [First draft](../../../experiments/02-literature/blind/A/body.md) · [Correction](../../../experiments/02-literature/supplement/errata-A.md) · [Source question, p. 10](https://dmtcs.episciences.org/articles/18015/download#page=10)

Put one white ball in a bag. Every time you draw a ball, put it back and add a ball of the other color. A white draw moves you a step right. Blue moves you a step left. Count the draws until you first get back to the starting point.

Half the trips take two draws. The second draw is then blue. The other half includes some extraordinary trips. **The average is about 10.32 draws. The variance is infinite.** The first number comes from bounding every trip, including the ones that run past any simulation cutoff.

## Why eventual return did not settle it

If the game used a fair coin, you would get home with probability one. Yet the average wait would be infinite. When the cutoff on a simulation increases, enough rare walks keep going to push that average arbitrarily high. Balaji and Mahmoud had already established return for the urn. They observed sample averages around eight to twelve. They asked whether the untruncated mean is finite.

The urn supplies a weak pull back. If you are still away and have moved far to the right, you have drawn extra white balls, so you have added extra blue ones. The pull weakens with the age of the walk. Showing that the pull wins is the proof.

## What the timed attempt found

Stop counting a trip at its return or at a cutoff of n draws. The average number of draws counted is exactly n times the average position at that cutoff, with completed trips sitting at zero. A quadratic function of the remaining distance bounds how many extra draws become chargeable if we extend the cutoff.

Start at 64 draws, then 256, then 1,024. The relative increases are at most 50%, 25%, 12.5% and so on. All those factors multiplied together stay bounded. So does the average when we remove the cutoff. The original argument also bounds the chance of a trip lasting beyond n draws above and below by constant multiples of n to the power −3/2.

The author reported [160 seconds](../../../experiments/02-literature/blind/A/meta.md) for the draft and finite check. It omitted a +1 in a later factorization. The proof of finiteness stands without the cubic calculation.

## What came later

- The [first literature-assisted route](../../../experiments/02-literature/Friedman-urn.md) uses Bertoin's 2021 work, plus an argument for the different stopping event.
- The paper gives another derivation by racing two clocks. Oliveira used this representation for overtaking. A 2018 first-passage theorem supplies the tail once we identify the expected lead at crossing. This covers the original mean and gives a leading constant. The clock method also produces a criterion for a family of weighted walks. Its priority remains unverified.
- [The certificate](certificate.md) and [two](enclosure.py) [implementations](interpolation.py) bound the full mean using exact rational arithmetic. The smaller interval is 10.320251471103 to 10.320283442941. They share the same polynomial coefficients. [A separate check](clocks.py) compares finite hitting probabilities from the urn and the clock process.
- [Lean](lean/Cutoff.lean) checks the local quadratic inequality and the rational induction bounding all truncated means by 192 **assuming the block inequality and monotonicity**. This is a deliberately loose uniform bound. The paper proves the assumptions and the sharper results on paper. Lean 4.24.0 with Std suffices.

The simple proof, its applications of earlier work and its numerical refinement deserve different kinds of credit. None of the checks establishes historical priority.
