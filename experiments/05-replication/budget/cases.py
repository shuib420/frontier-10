"""Generate fixed witness and one-token comparison assignments, without loading a model."""
from itertools import permutations
from pathlib import Path
import json, random
ROOT=Path(__file__).resolve().parents[2]
def tasks():
    comb7='01 02 13 14 35 36'
    bush7='01 02 13 14 25 26'
    comb9='01 02 13 14 35 36 57 58'
    bush9='01 02 13 14 25 26 37 38'
    fork9='01 02 13 14 35 36 47 48'
    for i,(edges,pins) in enumerate([(comb7,'0615'),(bush7,'061'),(comb9,'08172'),(bush9,'0817'),(fork9,'0817'),(comb7,'06'),(bush7,'0'),(comb9,'081'),(bush9,'08'),(fork9,'0')]):
        n=len(edges.split())+1
        path=[0,1,3,5,7] if edges==comb9 else [0,1,3,7] if edges==bush9 else [0,1,3,5]
        fixed=dict(zip(path,map(int,pins)))
        rest=sorted(set(range(n))-set(fixed))
        alphabet=''.join(str(a) for a in range(n) if a not in fixed.values())
        prompt=('Tree on vertices 0 to %s, edges (ij connects i and j): %s. Label each vertex with a different number 0 to %s so all absolute edge differences are distinct. Fixed labels: '%(n-1,edges,n-1)+', '.join('%s=%s'%t for t in fixed.items())+'. List candidate assignments to vertices '+','.join(map(str,rest))+' in order, one per line. Each line must permute the digits '+alphabet+' once. No explanation.')
        yield dict(id='T%02d'%(i+1),n=n,fixed=fixed,rest=rest,alphabet=alphabet,edges=[tuple(map(int,s)) for s in edges.split()],prompt=prompt)
def valid(t,s):
    if sorted(s)!=list(t['alphabet']):return False
    f={**t['fixed'],**dict(zip(t['rest'],map(int,s)))}
    return len({abs(f[a]-f[b]) for a,b in t['edges']})==t['n']-1
def solutions(t):
    return {''.join(s) for s in permutations(t['alphabet']) if valid(t,s)}
def prompts():
    base=ROOT/'04-development/trial'
    for f in sorted(base.glob('card?.json')):
        for k,d in json.loads(f.read_text()).items():
            # Reader pair with same truth and title gets distinct label order.
            yield (k,d)
if __name__=='__main__':
    for t in tasks():print(t['id'],t['alphabet'],len(solutions(t)))
