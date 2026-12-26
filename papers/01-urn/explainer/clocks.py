"""Check the shifted hitting time by independent exact finite recursions.

One propagates ball counts. One convolves the positive density with the
next symmetric exponential increment before killing its negative part.
Densities are signed linear combinations of positive exponentials.
Only distinct scales are used here, so no repeated pole is needed.
"""
from fractions import Fraction as Q

def count_paths(w,n):
    # (white,blue)=(1,1) directly after forced draw. Time in this loop includes it.
    live={(1,1):Q(1)}
    ans=[]
    for t in range(2,2*n+1):
        nxt={}
        hit=Q()
        for (a,b),p in live.items():
            q=w(b)/(w(a)+w(b))
            if a==b:hit+=p*q
            else:nxt[a+1,b]=nxt.get((a+1,b),0)+p*q
            nxt[a,b+1]=nxt.get((a,b+1),0)+p*(1-q)
        if t%2:assert not hit
        else:ans.append(hit)
        live=nxt
    return ans

def density(w,n):
    # Unit point mass at zero going through the first Laplace transition.
    a=w(1)
    g={a:Q(1)/(2*a)}
    hits=[Q(1,2)]
    for k in range(2,n+1):
        a=w(k)
        assert a not in g
        # Integral of g(x) P(next step < -x), x>0
        lost=sum(c*a*b/(2*(a+b)) for b,c in g.items())
        hits.append(lost)
        # Direct integration over x in [0,y] and [y,infinity).
        new={b:c*b*b/(b*b-a*a) for b,c in g.items()}
        new[a]=sum(c*b/(2*(a-b)) for b,c in g.items())
        g=new
        assert sum(c*b for b,c in g.items())==1-sum(hits)
        assert sum(c*b*b for b,c in g.items())==sum(w(j)*p for j,p in enumerate(hits,1))
    return hits

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Checks need assertions')
    for name,w in [('linear',lambda k:Q(k)),('square',lambda k:Q(k*k)),('harmonic',lambda k:Q(1,k)),('doubling',lambda k:Q(2**k))]:
        mass=count_paths(w,20)
        assert mass==density(w,20)
        if name=='linear':assert mass[:3]==[Q(1,2),Q(1,6),Q(7,80)]
        print(name,'20 exact matches, first hit probabilities',*[str(p) for p in mass[:3]])
