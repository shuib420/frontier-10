"""Finite numerical checks only. No global optimization or proof is implied."""
from collections import Counter
from itertools import product, combinations_with_replacement
from math import comb, log2, sqrt

def binom(m):
    return [comb(m, k) / 2**m for k in range(m+1)]

def entropy(ps):
    return -sum(p * log2(p) for p in ps if p)

def score(m):
    ps = binom(m)
    return [-log2(p) - entropy(ps) for p in ps]

def convolve(*laws):
    out = {0: 1}
    for law in laws:
        nxt = Counter()
        for x, a in out.items():
            for y, b in law.items():
                nxt[x+y] += a*b
        out = nxt
    return out

def close(a, b):
    assert abs(a-b) < 1e-11, (a,b)

h2, h3 = [entropy(binom(m)) for m in (2, 3)]
z = 2**h3 + 2 * 2**h2
w = 2**h3 / z
first = {0: .5, 3: .5}
special = {0: w/2, 1: (1-w)/2, 2: (1-w)/2, 3: w/2}
ref = convolve(first, first, special)
close(entropy(ref.values()), log2(z))
for j in range(10):
    k,a = divmod(j, 3)
    close(ref[j], (w if a==0 else (1-w)/2) * binom(3 if a==0 else 2)[k])
print("n=r=3: w, entropy", w, log2(z))

uniform = dict.fromkeys(range(4), .25)
pair = convolve(uniform, uniform)
p = (1+1/sqrt(3))/2
carry = convolve({0:1-p,1:p}, {0:p,1:1-p})
for j in range(3):
    close(pair[3*j], (1,4,1)[j]/16)
    close(carry[j], pair[3*j]*16/6)

a = {1:.5, 7:.5}
bad = convolve(a,a,{1:.4,4:.2,7:.4})
assert len(bad)==7
residue = [bad[3+9*j] for j in range(3)]
for prob in residue:
    close(prob,.1)
conditional = entropy([x/sum(residue) for x in residue])
close(conditional,log2(3))
assert conditional > h2
print("n=3, r=9: conditional entropy, reference",conditional,h2)

count = 0
for n in range(3,8):
    g, f = score(n), score(n-1)
    assert sum(x*g[j+1] for j,x in enumerate(binom(n-2))) < 0
    signs = list(product((-1,1),repeat=n))
    # T = n/2 + sum(e_i * c_i)/2 with c_i in {0,1/4,...,1}.
    for weights in combinations_with_replacement(range(5),n):
        total = 0.
        for e in signs:
            j,rem = divmod(4*n + sum(x*y for x,y in zip(e,weights)),8)
            total += (f if rem else g)[j]
        assert total / len(signs) < 1e-11
        count += 1
print("Passed signed-sum grids:",count)
