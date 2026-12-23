"""Compare enumeration with the recurrence, with no reliance on symbolic packages."""
from itertools import combinations, permutations
def ranks(p):return tuple(sorted(p).index(x)+1 for x in p)
if not __debug__: raise RuntimeError('Assertions required')
a=[1,1,2]
for n in range(2,8):
    b,r=divmod((6*n-3)*a[n]-(n-2)*a[n-1],n+1)
    assert not r
    a.append(b)
for n in range(1,9):
    patterns = {k:{q for q in permutations(range(n),k) if ranks(q) in targets}
                for k,targets in [(4,{(2,1,4,3),(3,1,4,2)}),(6,{(2,6,3,5,1,4)})]}
    observed=sum(all(q not in bad for k,bad in patterns.items() for q in combinations(p,k))
                 for p in permutations(range(n)))
    assert observed==a[n] and observed<=6**(n-1)
    print(n,observed,6**(n-1))
