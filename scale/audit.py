"""Check the capped sample, notebooks, reader crossover and scope. No network."""
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime
import csv, hashlib, io, json, re, sys
D=Path(__file__).resolve().parent
def load(p):return json.loads((D/p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256((D/p).read_bytes()).hexdigest()
def check(b,msg):
    if not b:raise ValueError(msg)
def attempts():
    rows=[]
    seen=set()
    for w in ['w1','focus']:
        lock=load(f'packets/{w}.lock.json')
        for kind,f in [('protocol','PROTOCOL.md'),('brief','AUTHOR.md'),('packet',f'packets/{w}.json')]:
            check(sha(f)==lock[kind],f)
        ids=[r['id'] for r in lock['records']]
        check(not (seen&set(ids)),w)
        seen.update(ids)
        q=load(f'packets/{w}.json')
        check([q[str(i+1)] for i in range(len(ids))]==[r['question'] for r in lock['records']],w)
        for role in 'ABCD':
            file=f'raw/{w}{role}.md'
            text=(D/file).read_text()
            ts=re.findall(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ',text.splitlines()[0])
            check(len(ts)==2,file)
            start,end=[datetime.fromisoformat(t.replace('Z','+00:00')) for t in ts]
            check(end>start>datetime.fromisoformat(lock['utc']),file)
            sections=re.findall(r'^## +(\d+) *\| *(full|partial|recall|unresolved|obstruction) *$',text,re.M)
            check(sorted(int(i) for i,_ in sections)==list(range(1,len(ids)+1)),file)
            for i,outcome in sections:
                name=ids[int(i)-1]
                rows.append(dict(id=name,cohort='historical' if name.startswith('C') else 'research',
                    file=file,section=i,approach=role,reported=outcome,session_seconds=int((end-start).total_seconds())))
    check(len(seen)==25 and len(rows)==100,'cap')
    return rows
def responses():
    key=load('reader/key.json')
    check(len(key)==20,'assignment size')
    rows=[]
    for r in range(1,5):
        q=load(f'reader/first{r}.json')
        z=load(f'reader/reveal{r}.json')
        check(q.keys()==z.keys() and len(z)==5,'reveal')
        for stage in ['answers','after']:
            t=(D/f'reader/{stage}{r}.tsv').read_text().strip().splitlines()
            header=t[0].split('\t')
            check(header==['id','novelty','importance','share','recognized','reason'],str(header))
            check(len(t)==6 and set(line.split('\t')[0] for line in t[1:])==set(q),'IDs')
            for line in t[1:]:
                k,p,i,s,f,reason=line.split('\t')
                j,name,arm=key[k]
                check(j==r and 0<=float(p)<=100 and 0<=float(i)<=10 and s in '01' and f in '01' and reason,k)
                rows.append(dict(id=name,reader=r,arm=['literal','striking'][arm],stage=stage,
                                 novelty=float(p),importance=float(i),share=int(s),recognized=int(f),key=k))
    for x in ['C01','C02','C03','C04','C06']:
        check(len({load('reader/first%d.json'%r)[k][1] for k,(r,n,a) in key.items() if n==x})==1,x)
        check(Counter(a for k,(r,n,a) in key.items() if n==x)=={0:2,1:2},x)
    return rows
def table(name,rows):
    out=io.StringIO()
    w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    if '--write' in sys.argv:(D/name).write_text(out.getvalue())
    else:check((D/name).read_text()==out.getvalue(),name)
def main():
    a=attempts()
    table('attempts.csv',a)
    for c in ['research','historical']:
        z=[r for r in a if r['cohort']==c]
        print(c,len(z),dict(Counter(r['reported'] for r in z)),[r['id'] for r in z if r['reported']=='full'])
    times={r['file']:r['session_seconds'] for r in a}
    print('Session-seconds',sum(times.values()),times)
    b=responses()
    table('responses.csv',b)
    for stage in ['answers','after']:
        for arm in ['literal','striking','both']:
            z=[r for r in b if (r['arm']==arm or arm=='both') and r['stage']==stage]
            print(stage,arm,len(z),'mean novelty / importance',*[sum(r[k] for r in z)/len(z) for k in ['novelty','importance']],
              'share',sum(r['share'] for r in z),'over 50',sum(r['novelty']>50 for r in z),'recognition',sum(r['recognized'] for r in z))
    for item in sorted(set(r['id'] for r in b)):
        print(item,[(r['arm'],r['novelty']) for r in b if r['id']==item and r['stage']=='answers'])
if __name__=='__main__':main()
