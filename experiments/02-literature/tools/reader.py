import pathlib as pl,sys,random,csv,hashlib,json,datetime,statistics
P=pl.Path
B=P("readers")
seed=231227
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(path,x):
    with path.open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def load(path):return json.loads(path.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def prepare():
    assert not (B/'key.json').exists()
    rng=random.Random(seed)
    items=list(csv.DictReader((B/'title-pairs.tsv').read_text().splitlines(),delimiter='\t'))
    assert set(r['id'] for r in items)==set('ABCDEFGHJKLMN') and len(items)==13
    rng.shuffle(items)
    arms=[]
    for i in range(6):
        one=[0,0,1,1]
        rng.shuffle(one)
        arms.extend([one,[1-j for j in one]])
    arms.append(rng.choice(arms))
    data={}
    for k in range(4):
        group=str(k+1)
        folder=B/group
        folder.mkdir(exist_ok=True)
        order=list(range(13))
        rng.shuffle(order)
        t={}; c={}
        for i in order:
            row=items[i]
            tag='%010x'%rng.getrandbits(40)
            arm=['literal','pitch'][arms[i][k]]
            t[tag]=row[arm]
            c[tag]=row['claim']
            data[tag]=[group,row['id'],arm]
        write(folder/'titles.json',t)
        write(folder/'claims.json',c)
    write(B/'key.json',data)
    files=[*B.glob('*/titles.json'),*B.glob('*/claims.json'),B/'key.json',B/'title-pairs.tsv',B/'instructions.md']
    write(P('records/readers.json'),dict(utc=now(),sha256={str(p):digest(p) for p in files}))
def gather():
    key=load(B/'key.json')
    rng=random.Random(231228)
    allrows=[]
    files=[]
    for group in '1234':
        folder=B/group
        c=load(folder/'claims.json')
        for stage in [1,2]:
            p=folder/('answers%d.tsv'%stage)
            files.append(p)
            if not p.exists():continue
            rows=[r.split('\t') for r in p.read_text().splitlines() if r and not r.startswith('id\t')]
            for r in rows:
                token,*values=r
                assert token in c and key[token][0]==group,(p,r)
                assert len(values)==5,(p,r)
                assert 0<=float(values[1])<=100 and 0<=float(values[2])<=10 and values[3] in ['0','1'],r
                allrows.append((token,stage,c[token],*values))
    assert len(set(r[:2] for r in allrows))==len(allrows)
    rng.shuffle(allrows)
    scoring={}
    private={}
    for t,stage,claim,report,conf,imp,share,recall in allrows:
        rid='%08x'%rng.getrandbits(32)
        scoring[rid]=[claim,report]
        private[rid]=[t,stage,conf,imp,share,recall]
    write(B/'private.json',private)
    write(B/'score.json',scoring)
    write(P('records/responses.json'),dict(utc=now(),sha256={str(p):digest(p) for p in files+[B/'private.json',B/'score.json'] if p.exists()}))
    print('answers',len(scoring))
def summarize():
    key=load(B/'key.json')
    private=load(B/'private.json')
    scores=load(B/'ratings.json')
    assert set(scores)==set(private)
    rows=[]
    for rid,(token,stage,conf,imp,share,recall) in private.items():
        group,i,arm=key[token]
        v=scores[rid]
        assert v in [0,1,2]
        rows.append([i,arm,group,stage,v,float(conf),float(imp),int(share),recall,rid])
    with open('analysis/readers.csv','w') as out:
        writer=csv.writer(out)
        writer.writerow('id arm group stage unsupported confidence importance share recall rating_id'.split())
        writer.writerows(sorted(rows))
    results={}
    for scope,ids in [('original','ABCDEFGHJLM'.replace('F','')),('eligible','ABCEGHJLMN'),('added','N'),('prior','D'),('controls','FK')]:
        results[scope]={}
        for stage in (1,2):
            for arm in ['literal','pitch']:
                data=[r for r in rows if r[0] in ids and r[1]==arm and r[3]==stage]
                if not data:continue
                st=dict(n=len(data),errors=sum(r[4]==1 for r in data),ambiguous=sum(r[4]==2 for r in data),share=sum(r[7] for r in data),importance=round(statistics.mean(r[6] for r in data),3),recall=sum(r[8]!='-' for r in data))
                results[scope][str(stage)+'-'+arm]=st
    P('analysis/title-results.json').write_text(json.dumps(results,indent=2))
    print(results)
if __name__=='__main__':
    {'prepare':prepare,'gather':gather,'summarize':summarize}[sys.argv[1]]()
