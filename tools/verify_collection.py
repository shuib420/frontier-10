"""Replay the mathematical diagnostics and reader data, without networking or model calls."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
from time import monotonic
root=Path(__file__).resolve().parents[1]
def require(v,reason):
    if not v:raise ValueError(reason)
def py(script,*args):
    start=monotonic()
    with tempfile.TemporaryDirectory() as cwd:
        if str(script).startswith('replication/'):
            cwd=root
        p=subprocess.run([sys.executable,'-IS',str(root/script),*args],cwd=cwd,text=True,capture_output=True,timeout=210,env={**os.environ,'PYTHONUTF8':'1'})
    if p.returncode:raise RuntimeError(p.stdout[-350:]+'\n'+p.stderr[-990:])
    print(str(script),round(monotonic()-start,2),'s',p.stdout.strip().splitlines()[-1][:125],flush=True)
    return p.stdout
def main():
    args=set(sys.argv[1:])
    require(args.issubset({'--supplement-only','--require-lean'}) and len(args)<=1,
            'Choose at most one of --supplement-only and --require-lean.')
    scripts=['cube','differences','entropy','parity','planes','reinforcement','subsequences','trees']
    for k in scripts:
        out=py(Path('papers')/k/'check.py')
        require(len(out)>5,k)
    for k in ['check','counterexample','revised']:
        py('followup/source/cut/'+k+'.py')
    py('followup/reviews/cover_test.py')
    py('followup/summarize.py')
    py('docs/chart.py')
    py('docs/by-lunchtime.py')
    for entry in ['reviews/urn.py','reviews/shells.py','reviews/walk.py','score.py']:
        py('replication/'+entry)
    if '--supplement-only' not in sys.argv:
        py('tools/reproduce.py',*(['--require-lean'] if '--require-lean' in sys.argv else []))
        if shutil.which('lean'):print('Ran both narrow Lean checks.')
        else:print('Lean unavailable. Two narrow formal checks skipped. Use --require-lean to make them mandatory.')
    for name in scripts+['urn','shells','study']:
        p=root/'papers'/name
        require((p/'main.tex').is_file() and (p/'main.pdf').read_bytes().startswith(b'%PDF'),name)
    print('Ten mathematical manuscripts, one study and all requested replays accounted for.')
if __name__=='__main__':main()
