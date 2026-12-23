"""Rule out extremal words through LIMIT, leaving larger sizes open."""
LIMIT = 1024
LEVELS = {}
LEAVES = []

def least(t, g, start):
    # An earlier prefix already excluded periods smaller than start.
    for p in range(start, len(t) - g + 1):
        if g + p == len(t):
            return p, False  # The square could begin at g.
        if t[g] != t[g + p] and (p > g or t[g] != t[g - p]):
            continue
        for s in range(max(0, g + 1 - 2*p), g + 1):
            if t[s:s+p].startswith(t[s+p:s+2*p]):
                return p, s + 2*p <= len(t)
    raise AssertionError

def search(w, known):
    n = len(w)
    LEVELS[n] = LEVELS.get(n, 0) + 1
    best = 0
    mins = []
    info = []
    for h in range(min(n, 13)):
        if h < len(known):
            row = known[h]
        else:
            row = [(a, 1, False) for a in '0123'
                   if a != w[h] and (h == 0 or a != w[h-1])]
        updated = []
        for a, p, fixed in row:
            if not fixed:
                p, fixed = least(w[:h] + a + w[h:], h, p)
            if p > h:
                mins.append(p)
            if not fixed or p > h:
                updated.append((a, p, fixed))
        info.append(updated)
        mins = sorted(p for p in mins if p > h)
        q = h
        for p in mins:
            q = max(p, 2*q - h)
        if mins:
            best = max(best, 2*q - 1)
            if best > LIMIT:
                if q <= 40*(h+1):
                    raise AssertionError((w, h, q))
                LEAVES.append((q, h))
                return
        if n + 1 - h <= h + 1:
            break
    if best <= n:
        raise AssertionError(('prefix not ruled out', w))
    for a in '0123'[:int(max(w)) + 2]:
        v = w + a
        if all(v[-2*p:-p] != v[-p:] for p in range(1, len(v)//2 + 1)):
            search(v, info)

search('0', [])
print('Maximum depth', max(LEVELS), 'prefix count', sum(LEVELS.values()))
print(LEVELS)

print('Leaves', len(LEAVES), 'minimum q', min(LEAVES)[0])
