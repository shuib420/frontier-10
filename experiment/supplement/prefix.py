"""Recompute the prefix exclusion for G without memoisation, from scratch.
All occupied gaps through the thirteenth are allowed. Check only the necessary
prefix comparisons, not that the unobserved completions actually exist.
"""
from collections import Counter
def minimum(t,g):
    for p in range(1,len(t)+1):
        # Squares could begin at any index at most g containing the insertion.
        # Check the letters that would have to match by direct comparisons.
        if g+p<len(t) and t[g+p]!=t[g] and (g<p or t[g-p]!=t[g]):
            continue
        for start in range(g,max(g-2*p,-1),-1):
            for a in range(start,min(start+p, len(t)-p)):
                if t[a]!=t[a+p]:
                    break
            else:
                return p
    raise ValueError
def bound(w):
    m=[]
    b=0
    for g in range(min(13,len(w))):
        for c in range(4):
            if w[g]==c or (g>0 and w[g-1]==c):continue
            m.append(minimum(w[:g]+[c]+w[g:],g))
        b0=g
        for p in sorted(m):
            if p>g:b0=max(p,2*b0-g)
        if b0>g:b=max(b,b0)
        if b>512:
            assert b>40*(g+1)
            return b
    return b
def check():
    todo=[[0]]
    depth=Counter()
    ends=[]
    dead=[]
    while todo:
        s=todo.pop()
        depth[len(s)]+=1
        t=bound(s)
        assert 2*t-1>len(s)
        if t>512:
            ends.append(t)
        else:
            before=len(todo)
            for new in range(min(4,2+max(s))):
                z=s+[new]
                if all(z[-k:]!=z[-2*k:-k] for k in range(1,len(z)//2+1)):
                    todo.append(z)
            if len(todo)==before:dead.append((s,t))
    r=(sum(depth.values()),max(depth),len(ends),min(ends))
    print('prefixes, depth, threshold leaves, minimum',r)
    print('other terminal nodes',dead)
    assert dead==[(list(map(int,'010201030102010')),134)]
    assert r==(31647,27,19604,515)
if __name__=='__main__':check()
