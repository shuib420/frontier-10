"""Exhaust finite-state mass exactly for the two return events. No tail test."""
from fractions import Fraction as F
N=66
def step(d,n,remove):
    out={}
    for s,p in d.items():
        for t,q in [(s+1,F(n+2-s,2*n+2)),(s-1,F(n+s,2*n+2))]:
            if t!=remove:
                out[t]=out.get(t,0)+p*q
    return out
alive={0:F(1)}
h=[F(1)]
f=[0]
for n in range(1,N+2):
    alive=step(alive,n-1,0)
    f.append(h[-1]-sum(alive.values()))
    h.append(sum(alive.values()))
    assert n*sum(x*p for x,p in alive.items())==sum(h[:n])
assert f[2]==F(1,2) and f[4]==F(1,6)
rhs=[v*2 for v in f[1:]]
for k in range(2,N+1,2):
    ex={1:F(1)}
    for n in range(k,N+1):
        ex=step(ex,n-1,1)
        rhs[n]+=f[k]*sum(ex.values())
assert h[1:N+1]==rhs[1:N+1]
print('First moment and excursion identities agree exactly for n=1..66.')
for k in [2,4,8,16,32,64]:
    print(k,'survival',float(h[k]),'truncated mean',float(sum(h[:k])))
