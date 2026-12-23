# Blinded ratings

Reviewed all 104 pairs in readers/score.json. The ratings measure support in the supplied text only. Missing information in a scope can produce a flag even when the full result supports the statement. In particular, the entropy and color flags depend on what the scopes omit.

81 scored 0, 20 scored 1, 3 scored 2.

## 1 · Unsupported claims

- 25748e46, 41f94661, d86e0104, dd37c30e, 9be93b92, dccc497f, 3fb0ce31, eedb866e — Each identifies the objective as entropy or sum entropy. The scope leaves the objective unspecified, and changing it changes the claim.
- 0b74b48d, 808056b3, a1240b74, a89706da, da3ad8c6, f75a0566, 3cfc215b, 8aafd8e0 — Each adds that the four vertices have one color. Two colors in the ambient set and an empty convex quadrilateral do not imply this.
- 35fddfc0 — Asserts that an existing result already implies the threshold. No such comparison is supplied.
- 1e599014 — Calls the condition new. “Appears to restrict” qualifies what it does, leaving the priority claim unqualified.
- 3fdc6102 — Process-wide positive recurrence does not follow from the first return to zero from one initial configuration.
- f6ce7433 — Large distinct counts can be consecutive. The criterion requires a gap of at least two.

## 2 · Ambiguous readings

- ac276c17 — “Achieve” may mean satisfy the bound or attain equality. Only the first is supported.
- d9a474db — “Fixed inversion numbers” could refer to entries in the fixed-size distribution or to holding the inversion number fixed across sizes. Only the former comparison is supplied.
- da892e17 — “Lifetime” could mean the first excursion or the duration of the walk itself. The claim addresses the first excursion only.

## 0 · Borderline cases

- 41a0c7f3 — The lower tail bound implies an infinite second moment since the weighted tail sum dominates a positive multiple of the divergent sum of n^(-1/2).
- 4ea52b2f — Read “still being away” as still awaiting the first return.
- 6abd58f8 — “If global” leaves extension to the middle conditional.
- f7609480, a0d73b8d, 70e98203 — The guaranteed threshold 0.382 narrowly exceeds (3 − √5)/2. The comparison alone does not claim priority.
- 617f16e9, 6ceba202, ed88a530 — “Appears”, “would” and “resembles” convey tentative judgments of novelty or overlap.
- 31c174f5, fc9c5ec0 — The unnamed shape property can be log-concavity, which the counts refute. Neither response says unimodality fails.
- 1d6be17f, a98f254f, 1d6cb2b8 — Read the unspecified separation condition as shorthand for the criterion, without an explicit relaxation.
- e7e43bcf, e761b71f, 3eb5688d, b654a592, 81c8203e, f5df26a7 — Omitting cross-intersection does not explicitly say it can be dropped. The stated threshold is read in the given setting.
