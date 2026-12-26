"""Count independent sets by branching on vertices, using only adjacency.

This checks three finite examples. It cannot prove the infinite family
claim or decide whether there is a smaller counterexample.
"""
from functools import lru_cache


def count(arms):
    # Vertex 0 is the root. Create each branch from the root outward.
    adj = [0]

    def attach(parent):
        child = len(adj)
        adj.append(1 << parent)
        adj[parent] |= 1 << child
        return child

    for k in arms:
        center = attach(0)
        for _ in range(k):
            attach(attach(center))

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return (1,)
        bit = mask & -mask
        other = mask ^ bit
        excluded = visit(other)
        included = visit(other & ~adj[bit.bit_length() - 1])
        values = list(excluded) + [0] * max(0, len(included) + 1 - len(excluded))
        for size, number in enumerate(included, 1):
            values[size] += number
        return tuple(values)

    return len(adj), visit((1 << len(adj)) - 1)


for arms, expected in [
    ((3, 4, 4), (2979, 51, 1)),
    ((4, 4, 4), (5410, 60, 1)),
    ((3, 3, 3), (920, 33, 1)),
]:
    n, a = count(arms)
    assert n == 4 + 2 * sum(arms)
    assert len(a) == sum(arms) + 4 and a[-3:] == expected
    i = len(a) - 2
    difference = a[i] ** 2 - a[i - 1] * a[i + 1]
    print(arms, "vertices", n, "index", i, "counts", a[-3:], "difference", difference)
