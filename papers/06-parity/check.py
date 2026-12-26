#!/usr/bin/env python3
"""Exact checks for the direction counts in main.tex. Run with Python 3.9+."""
from collections import Counter
from itertools import combinations
from math import gcd

P = ((0, -1), (3, -1), (-4, 0), (0, 0), (6, 0), (-1, 1), (2, 1), (0, 2))


def primitive(v):
    d = gcd(*v)
    if not d:
        return None
    if next(x for x in v if x) < 0:
        d = -d
    return tuple(x // d for x in v)


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q))


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def cross(v, w):
    a, b, c = v
    x, y, z = w
    return b*z - c*y, c*x - a*z, a*y - b*x


def signed_support(points):
    """Count the two-exponent directions from their formal coefficient arrays."""
    seen = set()
    for a, b in combinations(points, 2):
        for c in points:
            ab, ac = sub(b, a), sub(c, a)
            den = det(ab, ac)
            if not den:
                continue
            rows = []
            for p in points:
                ap = sub(p, a)
                y, z = det(ap, ac), det(ab, ap)
                rows.append((den - 2*y - z, z))
            for sign in (-1, 1):
                for reverse in (False, True):
                    vals = [(u, sign*v) for u, v in rows]
                    if reverse:
                        vals = [(v, u) for u, v in vals]
                    seen.add(primitive(tuple(x for pair in vals for x in pair)))
    tally = Counter()
    for word in seen:
        left = Counter()
        right = Counter()
        for u, v in zip(word[::2], word[1::2]):
            if u and not v:
                left[abs(u)] += 1
            if v and not u:
                right[abs(v)] += 1
        covered = sum(left[j] + right[j] for j in left.keys() & right.keys())
        tally[covered] += 1
    return sum(v for k, v in tally.items() if k % 2), dict(sorted(tally.items()))


def predicted(points, exponents):
    t = sum(bool(det(sub(a, c), sub(b, c))) for a, b, c in combinations(points, 3))
    m = len(exponents)
    steps = set(exponents) | {-e for e in exponents}
    tri = sum(x - y in steps for x in steps for y in steps)
    coeff, tally = signed_support(points)
    count = 1 + m*coeff + 4*t*(3*2*m*(2*m-1) - 2*tri)
    return count, (t, coeff, tri, tally)


def lift(points, exponents, base):
    # If base=(p,q), clear a common denominator (pq)^max(exponents).
    p, q = base
    d = max(exponents)
    scales = [(p*q)**d]
    for e in exponents:
        for i in (-e, e):
            h = p**(d+i) * q**(d-i)
            scales.extend([-h, h])
    return [(k*x, k*y, k) for k in scales for x, y in points]


def measure(points):
    """Test line parity. After that, all odd normals occur among triangle normals."""
    secants = {primitive(sub(a, b)) for a, b in combinations(points, 2)}
    for v in secants:
        if len({cross(v, p) for p in points}) % 2:
            raise AssertionError(('odd line count', v))
    normals = {primitive(cross(sub(a, c), sub(b, c))) for a, b, c in
               combinations(points, 3)}
    normals.discard(None)
    counts = Counter(len({a*x + b*y + c*z for x, y, z in points})
                     for a, b, c in normals)
    return len(secants), len(normals), sum(v for k, v in counts.items() if k % 2)


def main():
    for v in {sub(a, b) for a, b in combinations(P, 2)}:
        if len({det(v, p) for p in P}) % 2:
            raise AssertionError(('seed', v))
    degenerate = lift(P, (1,), (2, 1))
    count = len({cross((0, 1, 1), y) for y in degenerate})
    if count != 31:
        raise AssertionError(('exception', count))
    print('Base 2 exception: occupied parallel lines', count)
    cases = [
        ((1,), (4, 3), (266, 3217, 1752)),
        ((1,), (101, 1), (270, 3447, 1897)),
        ((1, 2), (101, 1), (494, 11959, 6385)),
        ((1, 3), (101, 1), (606, 16863, 8977)),
        ((1, 2, 3), (101, 1), (718, 25655, 13465)),
    ]
    for exponents, base, expected in cases:
        answer, data = predicted(P, exponents)
        points = lift(P, exponents, base)
        actual = measure(points)
        if (data[:2] != (54, 600) or data[3] != {3: 592, 4: 12, 5: 8}
                or actual != expected
                or (actual[-1] == answer) != (base == (101, 1))):
            raise AssertionError((data, expected, actual, answer))
        print('exponents', exponents, 'base', base, 'n', len(points),
              'parameters', data, 'prediction', answer, 'measured', actual,
              flush=True)


if __name__ == '__main__':
    main()
