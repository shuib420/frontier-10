#!/usr/bin/env python3
"""Verify the construction on actual vertices, including all orientation choices."""
from collections import deque


def parameters(c, q):
    if c < 1 or c % 2 != 1 or q < 2:
        raise ValueError((c, q))
    z = c*q + (3-c)//2
    w = 2*c*(q+1)
    choices = []
    m = c//2
    for x in range(c):
        y = (x + m) % c
        j = 3*m - x - y
        left = 3*z + 4*x + 6*j - 2*c + 1
        right = 3*z + 4*y + 6*j - 2*c
        choices.append((left, right))
    return z, w, choices


def construct(c, q, h, mask):
    z, w, choices = parameters(c, q)
    M = h + c
    labels = [i//2 if i % 2 == 0 else 2*M - i//2 for i in range(h+1)]
    parent = [-1] + list(range(h))
    indices = []

    def side(t, p):
        indices.append(t)
        labels.append(M - t//2 if t % 2 == 0 else M + 1 + t//2)
        parent.append(p)

    if h < w + max(max(pair) for pair in choices):
        raise ValueError('height below separation threshold')
    thresholds = [z + 2*i for i in range(c)]
    pos = {}
    for i in range(h):
        k = h - i
        if i < w:
            r = i % (2*c)
            if r < c:
                t = 2*c-1-i if i < 2*c else i - 2*c
            else:
                t = 2*w-2*c-1-i if i >= w-2*c else i + 2*c
        else:
            t = i + 2*sum(s > k for s in thresholds)
        pos[k] = len(parent)
        side(t, i)
    positions = []
    for x, pair in enumerate(choices):
        y = (x + c//2) % c
        k = pair[(mask >> x) & 1]
        positions.append(k)
        side(h + 2*c - 1 - z - 4*x, pos[k])
        side(h + 2*c - z - 4*y, pos[k])
    n = len(parent)
    if n != 2*M + 1 or sorted(indices) != list(range(h+2*c)):
        raise AssertionError(('side indices', c,q,h,mask,indices))
    if sorted(labels) != list(range(n)):
        raise AssertionError('labels')
    children = [[] for _ in range(n)]
    differences = []
    for v in range(1, n):
        u = parent[v]
        children[u].append(v)
        differences.append(abs(labels[v] - labels[u]))
    if sorted(differences) != list(range(1, n)):
        raise AssertionError(('edge differences', c, q, h, mask))
    if any(len(group) not in (0, 2) for group in children):
        raise AssertionError('not full')
    todo = deque([(0, 0)])
    depth = 0
    while todo:
        v, depth = todo.popleft()
        if v <= h:
            expected = (n-1-depth//2 if depth % 2 else depth//2)
            if depth != v or labels[v] != expected:
                raise AssertionError('pin')
        todo.extend((u, depth+1) for u in children[v])
    if depth != h:
        raise AssertionError('height')
    return tuple(sorted(positions))


def main():
    tested = 0
    for c in range(1, 12, 2):
        for q in (2, 3, 5, 8):
            z, w, choices = parameters(c, q)
            flat = [k for pair in choices for k in pair]
            if len(set(flat)) != 2*c or min(flat) <= z+2*c-2:
                raise AssertionError(('locations', c, q, choices))
            for h in (w+max(flat), w+max(flat)+1, w+max(flat)+17):
                shapes = {construct(c, q, h, mask) for mask in range(1 << c)}
                if len(shapes) != 1 << c:
                    raise AssertionError('repeated shapes')
                tested += len(shapes)
        print('c =', c, 'verified', 12 * (1 << c), 'labelings')
    print('total', tested)


if __name__ == '__main__':
    main()
