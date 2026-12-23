from pathlib import Path as P
import json,csv
B=P('readers')
alt=json.loads((B/'context-ratings.json').read_text())
rows=list(csv.DictReader(P('analysis/readers.csv').open()))
assert set(alt)=={r['rating_id'] for r in rows}
for r in rows:
 r['context_score']=alt[r['rating_id']]
 assert r['context_score'] in [0,1,2]
with P('analysis/context-comparison.csv').open('w') as of:
 w=csv.DictWriter(of,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
for label,subset in {'original':'ABCDEGHJLM','eligible':'ABCEGHJLMN','control':'FK'}.items():
 for stage in ['1','2']:
  for arm in ['literal','pitch']:
   data=[r for r in rows if r['stage']==stage and r['arm']==arm and r['id'] in subset]
   print(label,stage,arm,len(data),{s:sum(int(r['context_score'])==s for r in data) for s in range(3)})
print('different',[(r['id'],r['rating_id'],r['unsupported'],r['context_score']) for r in rows if int(r['unsupported'])!=r['context_score']])
