"""One finite, offline Qwen run. This file is never invoked by the replay."""
import collections,datetime,hashlib,json,os,random,re,subprocess,time,math,sys,resource,shutil
from pathlib import Path
from cases import tasks,prompts
here=Path(__file__).resolve().parent
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def chat(prompt):
    return '<|im_start|>user\n'+prompt+'<|im_end|>\n<|im_start|>assistant\n'
def schedule():
    tree=[]
    for t in tasks():
        a=t['alphabet']
        grammar='root ::= (['+a+']{'+str(len(a))+'} "\\n"){200}'
        tree.extend([(t['id']+'-'+str(i),chat(t['prompt']),grammar,(768 if not i else 192)) for i in range(5)])
    seen=collections.Counter();pairs=[]
    for uid,d in prompts():
        key=json.dumps(d,sort_keys=True)
        order=seen[key];seen[key]+=1
        opts=['A = follows. B = does not follow.','B = follows. A = does not follow.'][order]
        q=('Decide if the claim must follow mathematically from the supplied premise alone. '
           'Definitions in the claim apply. '+opts+'\nTitle: '+d['title']+'\nClaim: '+d['claim']+
           '\nPremise: '+d['prior']+'\nReply A or B.')
        pairs.append((uid,chat(q),'root ::= [AB]',None))
    assert len(seen)==32 and set(seen.values())=={2}
    rows=tree+pairs
    random.Random(24122631).shuffle(rows)
    return rows
def run():
    model=os.environ['QMODEL']
    with open(model,'rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    assert sha=='6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e'
    assert len(schedule())==114
    out=here/'local.jsonl'
    log=out.open('x')
    tic=time.monotonic()
    def remaining():return 1080-(time.monotonic()-tic)
    def put(x):print(json.dumps(x,ensure_ascii=False),file=log,flush=True)
    put(dict(start=utc(),sha=sha,engine=subprocess.check_output(['llama-completion','--version'],stderr=subprocess.STDOUT,text=True).strip()))
    cache={}
    try:
        for j,(uid,p,grammar,total) in enumerate(schedule()):
            if remaining()<45:break
            row=dict(id=uid,seed=50431+j,start=utc(),budget=total)
            t=time.monotonic()
            try:
                if p not in cache:
                    x=subprocess.run(['llama-tokenize','--offline','-m',model,'--ids','-p',p],timeout=min(12,remaining()),capture_output=True,text=True,check=True)
                    cache[p]=len(json.loads(x.stdout))
                plen=cache[p]
                n=1 if total is None else total-plen
                if not(1<=n<=768):raise ValueError('prompt length')
                row.update(prompt_tokens=plen,cap=n)
                cmd=['llama-completion','--offline','-m',model,'-ngl','0','-t','4','-tb','4','-c','1024','--device','none','--no-op-offload','--no-kv-offload','--fit','off','-n',str(n),'-s',str(row['seed']),'--temp','0.8','--no-warmup','-no-cnv','--no-display-prompt','--grammar',grammar,'-p',p]
                v=subprocess.run(cmd,capture_output=True,text=True,timeout=min(60,remaining()))
                if v.returncode:raise ValueError('engine error '+str(v.returncode))
                stat=re.search(r'prompt eval time = +([\d.]+) ms / +(\d+) tokens',v.stderr)
                row.update(answer=v.stdout.rstrip('\n'),measured_input=int(stat[2]),prefill_ms=float(stat[1]))
                gen=re.search(r' I common_perf_print: +eval time = +([\d.]+) ms / +(\d+) runs',v.stderr)
                if gen:row.update(decode_ms=float(gen[1]),steps=int(gen[2]))
                if int(stat[2])!=plen:raise ValueError('prefill discrepancy')
                if total is not None and (not gen or int(gen[2])+1!=n):raise ValueError('output discrepancy')
                if total is None and v.stdout.strip() not in ('A','B'):raise ValueError('invalid response')
            except Exception as e:row['failure']=str(e) if type(e)==ValueError else type(e).__name__
            row.update(end=utc(),seconds=round(time.monotonic()-t,4))
            put(row)
            print(j+1,uid,row.get('failure','ok'),round(remaining()),flush=True)
            if 'failure' in row:break
    finally:
        r=resource.getrusage(resource.RUSAGE_CHILDREN)
        put(dict(stop=utc(),elapsed=round(1080-remaining(),3),user_cpu_s=r.ru_utime,system_cpu_s=r.ru_stime))
        log.close()
if __name__=='__main__':run()
