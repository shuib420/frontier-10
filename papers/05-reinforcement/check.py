"""Exact finite checks for the local-time and first-crossing manuscript."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


ROOT = 0, 0
DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def step(x, i):
    return add(x, DIRECTIONS[i])


def convolve(a, b):
    c = defaultdict(int)
    for x, mass in a.items():
        for y, weight in b.items():
            c[add(x, y)] += mass * weight
    return dict(c)


def kernels():
    lazy = {ROOT: Q(1, 2), **{e: Q(1, 8) for e in DIRECTIONS}}
    p, g = {ROOT: Q(1)}, defaultdict(int)
    answer = {}
    for t in range(1, 9):
        for x, mass in p.items():
            g[x] += mass
        p = convolve(p, lazy)
        if t not in [1, 2, 4, 8]:
            continue
        answer[t] = (p.copy(), dict(g))
        assert sum(p.values()) == 1 and sum(g.values()) == t
        if t > 1:
            half, _ = answer[t // 2]
            assert convolve(half, half) == p
        energy = Q(0)
        for x in product(range(-t, t + 1), repeat=2):
            laplace = sum(g.get(step(x, i), 0) for i in range(4)) / Q(4) - g.get(x, 0)
            assert -laplace == 2 * (int(x == ROOT) - p.get(x, 0))
            for i in [0, 1]:
                energy += (g.get(x, 0) - g.get(step(x, i), 0))**2
        assert energy == 8 * (g[ROOT] - sum(p[x] * g.get(x, 0) for x in p))
    print("Verified Green, energy, and convolution identities for T = 1, 2, 4, 8.")
    return answer


def key(x, y):
    return (x, y) if x < y else (y, x)


def histories(beta, p, g, horizon=6):
    # f = -g, centered at the origin. Store the actual signed orientations.
    f = lambda x: -g.get(x, 0)
    expectation = Q(0)
    probability = Q(0)
    checked = 0

    def visit(x, field, depth, prob, b0, smooth, mart):
        nonlocal expectation, probability, checked
        signed = sum(value * (f(v) - f(u)) for (u, v), value in field.items())
        assert 2 * (b0 - smooth) == f(x) - f(ROOT) + (beta - 1) * signed - mart
        checked += 1
        if depth == horizon:
            probability += prob
            expectation += prob * mart
            return
        neighbors = [step(x, i) for i in range(4)]
        weights = [beta if key(x, y) in field else Q(1) for y in neighbors]
        total = sum(weights)
        alpha = 4 * beta / total
        corrected = [(f(y) - f(x)) * (1 if key(x, y) in field else beta)
                     for y in neighbors]
        conditional = sum(w * a for w, a in zip(weights, corrected)) / total
        assert conditional == alpha * (sum(f(y) for y in neighbors) / Q(4) - f(x))
        for y, w, increment in zip(neighbors, weights, corrected):
            labels = field.copy()
            labels.setdefault(key(x, y), 1 if x < y else -1)
            visit(y, labels, depth + 1, prob * w / total, b0 + alpha * (x == ROOT),
                  smooth + alpha * p.get(x, 0), mart + increment - conditional)

    visit(ROOT, {}, 0, Q(1), 0, 0, 0)
    assert expectation == 0 and probability == 1
    assert checked == sum(4**i for i in range(horizon + 1))
    print(f"beta={beta}: checked {checked} prefixes and exact mean-zero terminal noise.")


def squares(beta):
    # At a first visit each internal edge is fresh. Enumerate every possible
    # pre-used subset of external edges, even ones inconsistent with first entry.
    corners = [ROOT, (1, 0), (1, 1), (0, 1)]
    outside = {key(x, step(x, i)) for x in corners for i in range(4)
               if step(x, i) not in corners}
    checked = 0
    for mask in product((0, 1), repeat=len(outside)):
        used = {e for b, e in zip(mask, sorted(outside)) if b}
        for start in range(4):
            for direction in (1, -1):
                walk = [corners[(start + direction * i) % 4] for i in range(5)]
                p = Q(1)
                oriented = {}
                for x, y in zip(walk, walk[1:]):
                    assert key(x, y) not in used | oriented.keys()
                    total = sum(beta if key(x, step(x, i)) in used | oriented.keys()
                                else Q(1) for i in range(4))
                    p /= total
                    oriented[key(x, y)] = 1 if x < y else -1
                assert p >= (4 * beta)**-4
                for i in range(2):
                    assert sum(val for (x, y), val in oriented.items() if x[i] != y[i]) == 0
                checked += 1
    print(f"Verified {checked} oriented square tours and the common lower probability.")


if __name__ == "__main__":
    data = kernels()
    histories(Q(3, 2), *data[2])
    histories(Q(7), *data[4])
    squares(Q(5, 2))
