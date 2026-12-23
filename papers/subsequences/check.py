"""Finite tests for the increasing subsequences paper. No dependencies."""
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import accumulate, combinations_with_replacement, product
from math import ceil, floor


def sign(x):
    return (x > 0) - (x < 0)


def lis(values):
    tops = []
    for x in values:
        i = bisect_right(tops, x)
        if i == len(tops):
            tops.append(x)
        else:
            tops[i] = x
    return len(tops)


def tube(values):
    # Any optimizing labels can be clamped to these limits.
    labels = range(floor(min(values)), ceil(max(values)) + 1)
    scores = [0] * len(labels)
    for y in values:
        scores = [m + int(abs(j - y) <= 1)
                  for j, m in zip(labels, accumulate(scores, max))]
    return max(scores)


def differs(y, a, b):
    return a != b and min(a, b) - 3 <= y <= max(a, b) + 3


def in_band(y, level, s):
    return level - 3 <= y <= level + s + 3


def encode(path, g, r, s, m):
    # b_j is first time at or beyond the NEXT level.
    a = 0
    result = []
    for x in range(-r, r, s):
        b = bisect_right(g, x + s - 1)
        assert a <= b
        hits = [t for t in range(a, b) if in_band(path[t], x, s)]
        quota = len(hits) // m
        if quota:
            a = hits[quota * m - 1] + 1
        result.append(quota)
    return result


def replay(path, code, r, s, m):
    # Only code and observations up to the previous step affect this level.
    j = used = 0
    for y in path:
        while j < len(code) and used == code[j] * m:
            j += 1
            used = 0
        x = -r + j * s
        yield x
        if j < len(code) and in_band(y, x, s):
            used += 1


def verify_cover(path, g, r, h, eta):
    last = None
    s = 1
    while s <= 2 * r:
        k = 2 * r // s
        m = ceil(eta * s * s * h / (2 * r))
        code = encode(path, g, r, s, m)
        assert len(code) == k and eta * sum(code) <= 8 * k
        rule = list(replay(path, code, r, s, m))
        q = [-r + (x + r) // s * s for x in g]
        assert all(x <= a for x, a in zip(q, rule))
        assert sum(differs(y, x, a) for y, x, a in zip(path, q, rule)) <= k * (m - 1)
        errors = sum(differs(y, x, a) for y, x, a in zip(path, g, rule))
        assert errors <= (eta * h if s == 1 else 9 * s * h)
        if last is not None:
            joint = sum(differs(y, x, a) for y, x, a in zip(path, last, rule))
            assert joint <= 27 * s * h // 2
        last, s = rule, s * 2


def test_paths():
    r, n = 4, 5
    count = 0
    for moves in product((-1, 1), repeat=n):
        y = list(accumulate(moves, initial=0))
        path = y[:-1]
        h = tube(path)
        l = lis(path)
        best = best_tube = 0
        for g in combinations_with_replacement(range(-r, r + 1), n):
            count += 1
            best_tube = max(best_tube, sum(abs(a - b) <= 1 for a, b in zip(path, g)))
            contacts = sum(a == b for a, b in zip(path, g))
            best = max(best, contacts)
            jumps = sum(abs(y[t + 1] - g[t]) - abs(path[t] - g[t]) for t in range(n))
            u = sum(sign(a - b) * dx for a, b, dx in zip(path, g, moves))
            assert jumps == contacts + u and jumps <= 4 * r + 1
            for s in [1, 2, 4, 8]:
                base = [-r + (a + r) // s * s for a in g]
                coarse = [-r + (a + r) // (2 * s) * (2 * s) for a in g]
                variance = sum((sign(x - a) - sign(x - b))**2
                               for x, a, b in zip(path, base, coarse))
                assert variance <= 4 * (s + 1) * l
            verify_cover(path, g, r, h, Q(1, 2))
        assert best_tube == h and best == l <= h
    # Worked example from the last page of the manuscript.
    alternating = [i % 2 for i in range(240)]
    labels = [-4 + 2 * bisect_right([3, 7, 14, 17], i) for i in range(240)]
    code = encode(alternating, labels, 4, 2, 2)
    assert code == [1, 2, 4, 1]
    rule = list(replay(alternating, code, 4, 2, 2))
    assert [i for i in range(240) if rule[i] != labels[i]] == [2, 6, 16]
    # Long paths make the finest-scale quota exceed one even at eta=1/64.
    for length in (1201, 1999):
        path = [Q((i % 9) - 4, 2) for i in range(length)]
        for g in ([min(4, 9 * i // length - 4) for i in range(length)],
                  [-4] * (length // 2) + [4] * (length - length // 2)):
            verify_cover(path, g, r, tube(path), Q(1, 64))
    print(f"Checked {count} path and target pairs and four long fractional examples.")


def segment(a, b):
    # Solve the hitting probability and mean duration equations independently.
    states = list(range(1 - ceil(a), ceil(b)))
    matrix = []
    n = len(states)
    for i, y in enumerate(states):
        d, e = min(Q(1), y + a), min(Q(1), b - y)
        row = [Q(0)] * (n + 2)
        row[i] = row[-1] = Q(1)
        for dest, prob in [(y - d, e / (d + e)), (y + e, d / (d + e))]:
            if dest == b:
                row[-2] += prob
            elif dest != -a:
                row[states.index(dest)] -= prob
        matrix.append(row)
    for i in range(n):
        pivot = matrix[i][i]
        matrix[i] = [x / pivot for x in matrix[i]]
        for j in range(n):
            if i != j:
                matrix[j] = [x - matrix[j][i] * y for x, y in zip(matrix[j], matrix[i])]
    win, duration = matrix[states.index(0)][-2:]
    assert win == a / (a + b) and duration <= a * b + 2
    return win, duration


def test_mixtures():
    atoms = [Q(1, 7), Q(2, 3), Q(1), Q(7, 5), Q(5, 2), Q(6)]
    for a, b in product(atoms, repeat=2):
        segment(a, b)
    # A zero atom and four different nonzero support points.
    law = {Q(-3): Q(1, 8), Q(-1, 2): Q(1, 4), Q(0): Q(1, 4),
           Q(1): Q(1, 4), Q(2): Q(1, 8)}
    r = sum(x * p for x, p in law.items() if x > 0)
    variance = sum(x * x * p for x, p in law.items())
    out = {x: Q(0) for x in law}
    out[0] = total_time = law[0]
    mean_ab = Q(0)
    for lo, hi in product(law, repeat=2):
        if lo < 0 < hi:
            mass = (hi - lo) * law[lo] * law[hi] / r
            win, duration = segment(-lo, hi)
            out[lo] += mass * (1 - win)
            out[hi] += mass * win
            total_time += mass * duration
            mean_ab -= mass * lo * hi
    assert law == out and mean_ab == variance and total_time <= variance + 2
    print("Verified 36 exact absorption systems and the five-atom mixture.")


if __name__ == "__main__":
    test_paths()
    test_mixtures()
