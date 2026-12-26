"""Explanatory figure for the mock announcement. No model calls or data from the trials."""
from itertools import accumulate
from random import Random
from bisect import bisect_right

def example():
    rng=Random(1234)
    values=list(accumulate([rng.choice([-1,1]) for i in range(119)],initial=0))
    paths=[]
    tails=[]
    for j,value in enumerate(values):
        best=max((paths[i] for i in range(j) if values[i]<=value),key=len,default=[])
        paths.append(best+[j])
        k=bisect_right(tails,value)
        tails[k:k+1]=[value]
    keep=max(paths,key=len)
    assert len(keep)==len(tails) and all(values[a]<=values[b] for a,b in zip(keep,keep[1:]))
    return values,keep

if __name__=='__main__':
    values,keep=example()
    print('Walk:',values)
    print('Indices, counted from one:',[i+1 for i in keep])
    print('Selected values:',[values[i] for i in keep])
    print('Retained',len(keep),'of',len(values),'observations.')
