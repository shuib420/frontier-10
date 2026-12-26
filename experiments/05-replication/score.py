"""Reconstruct the complete analysis without invoking any language model."""
from collections import Counter,defaultdict
import math, json, re, csv, sys, datetime, itertools
from pathlib import Path
from statistics import mean
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
trial=root/'trial'
sys.path.insert(0,str(trial))
from design import design,cal
from cases import tasks,solutions,valid
from run import schedule
def read(p):return json.loads(p.read_text())
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def checks():
    reveal_files=list((root.parent/'03-survey/reader').glob('reveal*.json'))
    assert len(reveal_files)==4
    for f in reveal_files:
        assert len(read(f))==5 and all(re.match('^(Yes|No)[.]',v[0]) for v in read(f).values())
    raw,key,cards=design()
    assert raw==read(trial/'sources.json') and key==read(trial/'key.json')
    paired={}
    for i,(a,b) in cards.items():
        for pre,ls,which in [('first',a,'a'),('next',b,'b')]:
            assert read(trial/(pre+str(i)+'.json'))==ls
            answers=rows(trial/(which+str(i)+'.tsv'))
            assert len(answers)==8 and set(ls)=={u['id'] for u in answers}
            for x in answers:
                k=x['id'];r,item,kind,h,z=key[k]
                y=int(x['novelty']);s=int(x['share'])
                assert r==i and x['reason'] and None not in x and s in [0,1] and 0<=y<=100
                paired.setdefault(k,dict(reader=i,item=item,kind=kind,title=h,level=z))[which]=(y,s)
    assert len(paired)==64
    def group(a):
        def score(k):return mean(v[k][0] for v in a)
        return dict(n=len(a),before=score('a'),after=score('b'),change=score('b')-score('a'),share=[sum(v[k][1] for v in a) for k in 'ab'])
    out={}
    for kind in ['consequence','candidate']:
        v=[u for u in paired.values() if u['kind']==kind]
        lev=lambda a,z:group([w for w in a if w['level']==z])
        def effect(a):return lev(a,3)['change']-lev(a,0)['change']
        items=sorted({w['item'] for w in v})
        assert len(v)==32 and len(set((x['item'],x['level'],x['title']) for x in v))==32
        out[kind]=dict(levels=[lev(v,z) for z in range(4)],effect=effect(v),
            by_title={h:group([w for w in v if w['title']==h]) for h in ['striking','literal']},
            items={i:[lev([w for w in v if w['item']==i],z) for z in range(4)] for i in items},
            drop_one={i:effect([w for w in v if w['item']!=i]) for i in items},
            drop_reader={str(i):effect([w for w in v if w['reader']!=i]) for i in range(1,9)})
    return out
def common():
    ans={}
    for i,packet in cal().items():
        assert read(trial/('cal%d.json'%i))==packet
        r=rows(trial/('z%d.tsv'%i))
        assert len(r)==8 and {w['id'] for w in r}==set(packet)
        for w in r:
            assert w['answer'] in ['A','B']
            ans[w['id']]=w['answer']
    assert len(ans)==32
    return ans
def evaluate():
    records=[json.loads(s) for s in (root/'budget/local.jsonl').read_text().splitlines()]
    head,*local,tail=records
    assert head['sha']=='6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e'
    assert tail['elapsed']<=1080 and len(local)==len(schedule())==114
    got=defaultdict(list);stats=defaultdict(Counter)
    key=read(root.parent/'04-development/trial/key.json')
    hosted=common()
    for j,((uid,prompt,gr,b),r) in enumerate(zip(schedule(),local)):
        assert 'failure' not in r and r['id']==uid and r['seed']==50431+j and r['measured_input']==r['prompt_tokens']
        assert r['budget']==b
        if b is None:
            # A single forced choice is sampled from prefill logits. This build reports one zero-time run.
            assert r['cap']==1 and r['steps']==1 and r['decode_ms']==0 and r['answer'] in ('A','B')
        else:
            assert r['cap']==r['steps']+1
        assert not b or r['cap']+r['measured_input']==b
        assert 0<=(datetime.datetime.fromisoformat(r['end'])-datetime.datetime.fromisoformat(r['start'])).total_seconds()<75
        stats['choice' if not b else 'one' if b==768 else 'four'].update(calls=1,prompt=r['measured_input'],generated=r['cap'],wall=r['seconds'])
        if b:continue
        _,item,h,y=key[uid]
        A=int('A = follows.' in prompt)
        def result(z):
            assert z in ['A','B']
            return dict(item=item,title=h,truth=y,pred=A if z=='A' else 1-A,ok=int((z=='A')==(y==A)),a=int(z=='A'),rightA=int(A==y))
        got['local'].append(result(r['answer']))
        if uid in hosted:
            got['hosted'].append(result(hosted[uid]));got['matched'].append(result(r['answer']))
    def metric(a):
        def cell(items):return [sum(w['ok'] for w in items),len(items)]
        return dict(correct=cell(a),A=sum(w['a'] for w in a),**{f:[cell([w for w in a if w[f]==y]) for y in [0,1]] for f in ['title','truth','rightA']})
    cells={s:metric(v) for s,v in got.items()}
    pairs=defaultdict(list)
    for r in got['local']:pairs[r['item'],r['title'],r['truth']].append(r)
    assert len(pairs)==32 and all(sum(u['rightA'] for u in v)==1 and len(v)==2 for v in pairs.values())
    cells['correct_per_pair']=dict(Counter(str(sum(x['ok'] for x in v)) for v in pairs.values()))
    lookup={r['id']:r for r in local}
    exact={}
    def stats_for(t,g):
        m=len(t['alphabet']); num=len(g)
        sols=solutions(t); hits=[x for x in g if x in sols]
        assert all(valid(t,x)==(x in sols) for x in g)
        def baseline(k):return 1-(1-len(sols)/k)**num
        return dict(rows=num,unique=len(set(g)),perms=sum(sorted(x)==list(t['alphabet']) for x in g),distinct_perms=len({x for x in g if sorted(x)==list(t['alphabet'])}),valid=len(hits),witnesses=len(set(hits)),success=int(bool(hits)),uniform=baseline(math.factorial(m)),digits=baseline(m**m))
    for t in tasks():
        uid=t['id'];m=len(t['alphabet'])
        def extract(r):
            ans=r['answer'];ls=ans.splitlines()
            assert re.fullmatch('(['+t['alphabet']+']{'+str(m)+'}\n)*['+t['alphabet']+']{0,'+str(m)+'}',ans)
            return [s for s in ls if len(s)==m]
        g=[extract(lookup[uid+'-'+str(i)]) for i in range(5)]
        a=g[0];b=sum(g[1:],[]);k=min(len(a),len(b))
        exact[uid]={z:stats_for(t,v) for z,v in zip(['one','four','one_match','four_match'],[a,b,a[:k],b[:k]])}
    total={}
    for arm in next(iter(exact.values())):
        # Match the recorded floating-point totals across Python versions.
        total[arm] = {}
        for q in next(iter(exact.values()))[arm]:
            add = math.fsum if q in ('uniform', 'digits') else sum
            total[arm][q] = add(z[arm][q] for z in exact.values())
    times=rows(root/'readers.tsv')
    sec=lambda h:sum(int(x)*m for x,m in zip(h.split(':'),(3600,60,1)))
    assert len(times)==23
    return dict(header=head,footer=tail,allocation=stats,comparison=cells,tree=exact,aggregate=total,
        observed_intervals_s=sum(sec(w['end_utc'])-sec(w['start_utc']) for w in times))
if __name__=='__main__':
    out=checks()
    if '--disclosure' in sys.argv:
        for category,v in out.items():print(category,{k:w for k,w in v.items() if k!='items'})
        sys.exit()
    out['inference']=evaluate()
    p=root/'results.json'
    text=json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
    if '--record' in sys.argv:
        with p.open('x') as f:f.write(text)
    else:assert p.read_text()==text
    print('All data checks passed. Primary contrast',out['consequence']['effect'])
    print(out['inference']['comparison'])
    print(out['inference']['aggregate'])
