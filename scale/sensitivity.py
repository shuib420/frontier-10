"""Post hoc checks on the first ratings. No new observations, no significance claims."""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
import csv
root=Path(__file__).resolve().parent
with (root/'responses.csv').open(encoding='utf8') as file:
    data={(r['id'],int(r['reader'])):r for r in csv.DictReader(file) if r['stage']=='answers'}
items=sorted({i for i,j in data})
masks=tuple(tuple(int(data[i,j]['arm']=='striking') for j in range(1,5)) for i in items)
if sorted(masks)!=sorted([(0,0,1,1),(1,1,0,0),(0,1,0,1),(1,0,1,0),(0,1,1,0)]):
    raise ValueError('unexpected assignment pattern')
def diff(name,layout,skip=''):
    return sum(F(data[i,j+1][name])*(2*v-1) for i,mask in zip(items,layout) if i!=skip
               for j,v in enumerate(mask))/(2*(len(items)-int(bool(skip))))
for name in ['novelty','importance','share','recognized']:
    obs=diff(name,masks)
    vals=[diff(name,p) for p in permutations(masks)]
    print(name, 'observed', float(obs), 'reshuffles >= observed',sum(x>=obs for x in vals),
          '|gap| >= |observed|', sum(abs(x)>=abs(obs) for x in vals),'of',len(vals))
    print('  gap after omitting each item:',[(i,float(diff(name,masks,i))) for i in items])
print('First answers giving novelty >50 are exactly the share votes:',
      all((F(r['novelty'])>50)==bool(int(r['share'])) for r in data.values()))
print('First answers with recognized=0 and share=1:',
      sum(int(r['share']) for r in data.values() if r['recognized']=='0'))
