import csv,json,statistics,datetime
from pathlib import Path as P
def read_csv(path):return list(csv.DictReader(open(path)))
def values(by,ids):return [by[i] for i in ids]
def now(t): return datetime.datetime.fromisoformat(t)
rows=read_csv('analysis/time.csv')
times={r['id']:int(r['author seconds']) for r in rows}
assert set(times)==set('ABCDEFGHJKLMN')
start=min(now(r['start UTC']) for r in rows)
end=max(now(r['end UTC']) for r in rows)
out={'original_s':sum(values(times,'ABCDEGHJLM')),'eligible_s':sum(values(times,'ABCEGHJLMN')),'controls_s':sum(values(times,'FK')),'all_s':sum(times.values()),'elapsed_author_window_s':int((end-start).total_seconds()),'longest_s':max(times.values()),'summed_check_s':sum(json.loads(p.read_text())['time'] for p in P('analysis').glob('replay-?.json'))}
print(out)
P('analysis/metrics.json').write_text(json.dumps(out,indent=2))
