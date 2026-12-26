"""Check denominators, recompute outcomes, and generate tables without model calls."""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import mean,median
from itertools import permutations
from fractions import Fraction as F
import runpy,json,csv,sys,io
here=Path(__file__).resolve().parent
root=here.parent
trial=here/'trial'
def require(v,reason):
    if not v:raise ValueError(reason)
def read(p):
    with (root/p).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def checkwrite(p,content):
    if '--write' in sys.argv:p.write_text(content,encoding='utf8')
    else:require(p.read_text(encoding='utf8')==content,p)
def stats():
    result={}
    g=read('01-geometry/observations.csv')
    require(len(g)==66 and len({(r['item'],r['stage'],r['arm']) for r in g})==66,'geometry records')
    x=[r for r in g if r['item']!='KG']
    result['geometry']={}
    for s in '123':
        for a in 'LP':
            f=[r for r in x if r['stage']==s and r['arm']==a]
            require(len(f)==10,'geometry cohort')
            result['geometry'][s+a]={k:sum(int(r[k]) for r in f) for k in ['unsupported','share','recognition']}
    y=read('02-literature/analysis/context-comparison.csv')
    require(len(y)==104 and len({r['rating_id'] for r in y})==104,'pilot cohort')
    result['regrade']={a+' to '+b:k for (a,b),k in sorted(Counter((r['unsupported'],r['context_score']) for r in y).items())}
    result['eligible']={}
    for s in '12':
        for a in ['literal','pitch']:
            f=[r for r in y if r['id'] in set('ABCEGHJLMN') and r['arm']==a and r['stage']==s]
            require(len(f)==20,'eligible pilot cohort')
            result['eligible'][s+a]=[sum(r[k]=='1' for r in f) for k in ['unsupported','context_score','share']]
    times=[int(r['author seconds']) for r in read('02-literature/analysis/time.csv')]
    result['pilot_timing']=[len(times),sum(times),median(times)]
    a=read('03-survey/attempts.csv')
    b=read('03-survey/responses.csv')
    require(len(a)==100 and len(b)==40,'wave')
    duration={r['file']:int(r['session_seconds']) for r in a}
    full=Counter(r['id'] for r in a if r['reported']=='full')
    result['outcomes']=dict(full)
    result['author']=[len(duration),sum(duration.values()),sum(duration.values())/len(a)]
    initial=[r for r in b if r['stage']=='answers']
    result['rating']={}
    for lab in ['literal','striking','both']:
        for stage in ['answers','after']:
            v=[r for r in b if r['stage']==stage and lab in ('both',r['arm'])]
            result['rating'][lab+'-'+stage]=[mean(float(r['novelty']) for r in v),mean(float(r['importance']) for r in v),sum(int(r['share']) for r in v)]
    require({r['key'] for r in initial}=={r['key'] for r in b if r['stage']=='after'},'pairs')
    result['item']={}
    for k in sorted(set(r['id'] for r in initial)):
        result['item'][k]=[]
        for arm in ['literal','striking']:
            rs=[r for r in initial if r['id']==k and r['arm']==arm]
            result['item'][k].extend([mean(float(r['novelty']) for r in rs),sum(int(r['share']) for r in rs)])
    result['initial_brier']=mean((float(r['novelty'])/100)**2 for r in initial)
    result['reader_concentration']=[sum(int(r['share']) for r in initial if int(r['reader'])==i) for i in range(1,5)]
    # Cluster sensitivity. Omit the entire reader, then compare the remaining arm means.
    result['omit_reader']=[]
    for i in range(1,5):
        def gap(k):
            def avg(a):return mean(float(r[k]) for r in initial if r['arm']==a and int(r['reader'])!=i)
            return round(avg('striking')-avg('literal'),6)
        result['omit_reader'].append([i,gap('novelty'),gap('share')])
    return result
def test():
    keys,packets=runpy.run_path(str(trial/'design.py'))['design']()
    require(keys==json.loads((trial/'key.json').read_text()),'key')
    rows=[]
    for i,deck in packets.items():
        require(deck==json.loads((trial/('card%d.json'%i)).read_text()),'cards')
        file=trial/('out%d.tsv'%i)
        with file.open() as f:ans=list(csv.DictReader(f,delimiter='\t'))
        require(len(ans)==8 and set(r['id'] for r in ans)==set(deck),file)
        for r in ans:
            reader,k,title,truth=keys[r['id']]
            y,c=int(r['implied']),int(r['confidence'])
            require(i==reader and y in (0,1) and 50<=c<=100 and r['reason'] and None not in r,file)
            prob=c if y else 100-c
            rows.append(dict(reader=i,item=k,active=title,truth=truth,answer=y,confidence=c,correct=int(y==truth),squared=(prob-100*truth)**2,token=r['id']))
    require(len(rows)==64,'incomplete trial')
    for field in ['reader','item']:
        for k in {r[field] for r in rows}:
            require(Counter((r['active'],r['truth']) for r in rows if r[field]==k)=={(x,y):2 for x in [0,1] for y in [0,1]},field)
    out=io.StringIO()
    w=csv.DictWriter(out,fieldnames=rows[0].keys(),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    checkwrite(trial/'ratings.csv',out.getvalue())
    def summary(z):
        return dict(n=len(z),correct=sum(r['correct'] for r in z),brier=mean(r['squared'] for r in z)/10000,confidence=mean(r['confidence'] for r in z))
    tables={'all':summary(rows)}
    for field in ['reader','item','truth','active']:
        tables[field]={str(k):summary([r for r in rows if r[field]==k]) for k in sorted({r[field] for r in rows})}
    tables['cells']={str(a)+str(b):summary([r for r in rows if r['active']==a and r['truth']==b]) for a in [0,1] for b in [0,1]}
    return tables
if __name__=='__main__':
    obj=stats()
    if '--previous' in sys.argv: print(json.dumps(obj,indent=1));sys.exit()
    obj['entailment']=test()
    checkwrite(here/'outcomes.json',json.dumps(obj,indent=2,sort_keys=True)+'\n')
    print('Verified four stages. Entailment',obj['entailment']['all'])
