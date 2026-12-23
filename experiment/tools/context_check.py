"""Sensitivity analysis for underspecified abbreviated context given to first scorer."""
from pathlib import Path as P
import json
folder=P('readers')
def read(tag):return json.loads((folder/(tag+'.json')).read_text())
key=read('key')
records=read('score')
private=read('private')
for rid,(claim,response) in records.items():
    tag=key[private[rid][0]][1]
    statement=(P('blind')/tag/'question.txt').read_text().strip()
    records[rid]=[statement,claim,response]
with open('readers/context-score.json','x') as f:json.dump(records,f,indent=1,ensure_ascii=False)
