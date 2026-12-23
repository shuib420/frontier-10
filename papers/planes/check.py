"""Reproducible finite checks for Trimming and repairing blocking sets.

Run with Python 3.10+ and assertions enabled. No numerical experiments enter
the proof of the asymptotic theorem. The smaller trial caps are examples.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random


def plane(q):
    """PG(2,q) over a prime field. Put the line at infinity last."""
    assert q >= 2 and all(q % i for i in range(2, q))
    v = q*q + q + 1
    lines = []
    for a in range(q):
        for b in range(q):
            lines.append({x*q + (a*x+b) % q for x in range(q)} | {q*q+a})
    lines += [set(range(x*q, (x+1)*q)) | {v-1} for x in range(q)]
    lines.append(set(range(q*q, v)))
    assert len(lines) == v and all(len(f) == q+1 for f in lines)
    on = [[] for _ in range(v)]
    for i, f in enumerate(lines):
        for x in f:
            on[x].append(i)
    assert all(len(indices) == q+1 for indices in on)
    pairs = set()
    for f in lines:
        for pair in combinations(sorted(f), 2):
            assert pair not in pairs
            pairs.add(pair)
    assert len(pairs) == comb(v, 2)
    return lines, on


def subsets(points):
    for k in range(len(points)+1):
        yield from map(set, combinations(sorted(points), k))


def mark(n, cap):
    return Q(max(n-cap, 0), n)


def conditional_check(q, cap, t):
    """All designated infinity points are retained locally.

    Compare enumerating the whole affine sample at p=1/2 with
    conditioning solely on shared witness points. Also compare
    the actual all-marked probability with the witness union sum.
    """
    lines, on = plane(q)
    xs = sorted(lines[-1])[:t]
    assert t <= cap
    choices = [[i for i in on[x] if i != len(lines)-1] for x in xs]
    actual = Q(0)
    totals = Counter()
    for sample in subsets(set(range(q*q))):
        rates = {i: mark(len(sample & lines[i])+1, cap)
                 for indices in choices for i in indices}
        actual += prod(1-prod(1-rates[i] for i in indices) for indices in choices)
        for witness in product(*choices):
            totals[witness] += prod(rates[i] for i in witness)
    shared_sizes = set()
    bound = Q(0)
    for witness, total in totals.items():
        blocks = [lines[i]-lines[-1] for i in witness]
        shared = {x for x, d in Counter(y for f in blocks for y in f).items() if d > 1}
        shared_sizes.add(len(shared))
        value = Q(0)
        for sample in subsets(shared):
            term = Q(1)
            for f in blocks:
                z, m = len(f & sample), len(f-shared)
                term *= sum(comb(m, j)*mark(1+j+z, cap)
                            for j in range(m+1)) / 2**m
            value += term
        value /= 2**len(shared)
        assert value == total/2**(q*q)
        bound += value
    actual /= 2**(q*q)
    assert 0 < actual <= bound
    if t == 3:
        assert shared_sizes == {1, 3}  # Concurrent and triangular witnesses
    print("exact q, K, t, probability, witness sum", q, cap, t, actual, bound)


def trial(q, r, cap, numerator, seed):
    lines, on = plane(q)
    rng = Random(seed)
    sample = {x for x in range(len(on)) if rng.randrange(1000) < numerator}
    deleted = set()
    for f in lines:
        local = sorted(f & sample)
        deleted.update(rng.sample(local, max(0, len(local)-cap)))
    selected = sample-deleted
    counts = [len(f & selected) for f in lines]
    assert max(counts) <= cap
    shortfall = sum(max(0, r-n) for n in counts)
    steps = 0
    for i, f in enumerate(lines):
        while counts[i] < r:
            # Integer weights throughout, scaled by 4**cap.
            phi = sum(4**n for n in counts)
            costs = [(sum(4**counts[j] for j in on[x] if j != i), x)
                     for x in f-selected]
            assert sum(cost for cost, _ in costs) <= phi
            cost, point = min(costs)
            assert cost*q <= 2*phi
            old = counts[i]
            selected.add(point)
            for j in on[point]:
                counts[j] += 1
                assert counts[j] <= cap
            updated = sum(4**n for n in counts)
            assert updated == phi+3*(4**old+cost)
            assert q*(updated-phi) <= 6*phi + 3*q*4**(r-1)
            steps += 1
    assert steps <= shortfall
    assert counts == [len(f & selected) for f in lines]
    assert r <= min(counts) <= max(counts) <= cap
    print("trial q, r, K, deleted, added, size, min, max",
          q, r, cap, len(deleted), steps, len(selected), min(counts), max(counts))
    return len(deleted), steps


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This checker requires Python assertions")
    conditional_check(2, 2, 2)
    conditional_check(3, 3, 3)
    runs = [trial(*args) for args in ((13, 1, 7, 220, 9), (31, 1, 9, 113, 10),
                                     (43, 2, 12, 120, 11), (61, 3, 15, 113, 12))]
    assert any(d and a for d, a in runs)
