"""Independent checks for the switch cover and the two-step variance bound."""
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import product

R, B, H = 8, 16, 1025  # v=1 in the deterministic cover


def scenario(lengths):
    # Start at 0, descend, then ascend with holds.  T_p <= p = H.
    y, g = list(range(0, -R, -1)), [-R] * R
    for j, duration in enumerate(lengths):
        y.extend([j-R] * duration)
        g.extend([j-R] * duration)
    return y + [R] * (H-len(y)), g + [R] * (H-len(g))


def replay(y, g, s, reset=False):
    m = (s*s*H + 64*B-1)//(64*B)
    # Offline encoder uses sorted visit times. The deliberately wrong variant
    # starts at the target switch instead of the last replay switch.
    quotas, start = [], 0
    for x in range(-R, R, s):
        stop = bisect_right(g, x+s-1)
        hits = [t for t in range(start, stop) if x-3 <= y[t] <= x+s+3]
        count = len(hits)//m
        quotas.append(count)
        if count:
            start = hits[count*m-1]+1
        if reset:
            start = stop
    assert sum(quotas) <= 8*(B//s)*64
    # Forward decoder has no access to g or the encoder's times.
    x, remaining = -R-s, 0
    h = []
    for z in y:
        while x < R and not remaining:
            x += s
            if x < R:
                remaining = quotas[(x+R)//s]*m
        h.append(x)
        if x < R and x-3 <= z <= x+s+3:
            remaining -= 1
    return h, m


def active(y, a, b):
    return {i for i, (z, x, w) in enumerate(zip(y, a, b))
            if x != w and min(x, w)-3 <= z <= max(x, w)+3}


def check():
    for lengths in ([3]+[2]*15, [3]*16, [0, 9, 0, 0, 23, 1, 0, 50]*2):
        y, g = scenario(lengths)
        prev = None
        for s in (1, 2, 4, 8, 16):
            h, m = replay(y, g, s)
            q = [(z+R)//s*s-R for z in g]
            assert all(x >= z for x, z in zip(h, q))
            assert len(active(y, h, q)) <= (B//s)*(m-1)
            exceptions = active(y, h, g)
            if prev is not None:
                assert active(y, h, prev) <= exceptions | active(y, prev, g)
            prev = h
        fine = len(active(y, replay(y, g, 1)[0], g))
        bad = len(active(y, replay(y, g, 1, reset=True)[0], g))
        assert fine*64 <= H
        if lengths == [3]+[2]*15:
            assert fine == 16
        if lengths == [3]*16:
            assert bad*64 > H
        print(f'active fine steps: correct={fine}, wrong reset={bad}')

    # Lower-bound next variance by w only upon hitting an endpoint.
    grid = [Q(1, 10**6), Q(1, 4), Q(1, 2), Q(999, 1000), Q(1)]
    for d, e, w in product(grid, repeat=3):
        hit = ((d < 1)*e + (e < 1)*d)/(d+e)
        assert d*e + w*hit >= w
    print('two-step variance lower bound passed on 125 rational triples')


if __name__ == '__main__':
    check()
