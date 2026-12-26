"""Recreate the independent coverage stress test from the written review."""
from pathlib import Path
from itertools import combinations_with_replacement,product
import runpy
C=runpy.run_path(str(Path(__file__).resolve().parents[3]/'papers/04-subsequences/check.py'))
count=0
for path in product((-6,-2,0,2,6),repeat=4):
    H=C['tube'](path)
    for g in combinations_with_replacement(range(-2,3),4):
        for s in [1,2,4]:
            q=[-2+(x+2)//s*s for x in g]
            for m in [1,2,3]:
                code=C['encode'](path,g,2,s,m)
                rule=list(C['replay'](path,code,2,s,m))
                assert all(x<=y for x,y in zip(q,rule))
                assert m*sum(code)<=(s+7)*H
                assert sum(C['differs'](y,x,a) for y,x,a in zip(path,q,rule))<=(4//s)*(m-1)
                count+=1
assert count==393750 and __debug__
print(count,'deterministic path, label, scale and quota tests passed')
