"""Exact path weights for the first 1024 steps. No simulation or external data."""


def check():
    # At step n, each probability has common denominator n!.
    # 'area' is that denominator times E[min(T, n)].
    live = {1: 1}
    den = area = 1
    horizon = 1024
    for n in range(1, horizon + 1):
        assert area == n * sum(x * weight for x, weight in live.items())
        if n == 4:
            assert live == {2: 7, 4: 1} and den == 24 and area == 72
        if n == horizon:
            break
        nxt = {}
        for x, weight in live.items():
            assert 1 <= x <= n and (n - x) % 2 == 0
            white = 1 + (n - x) // 2
            blue = n + 1 - white
            nxt[x + 1] = nxt.get(x + 1, 0) + weight * white
            if x > 1:  # A down-step from 1 would end the excursion.
                nxt[x - 1] = nxt.get(x - 1, 0) + weight * blue
        area = (area + sum(live.values())) * (n + 1)
        den *= n + 1
        live = nxt
    assert 947 * den < 100 * area < 948 * den
    print("Exact checks passed. 9.47 < E[min(T, 1024)] < 9.48.")
    print("Finite enumeration alone cannot establish finiteness or a tail rate.")


if __name__ == "__main__":
    check()
