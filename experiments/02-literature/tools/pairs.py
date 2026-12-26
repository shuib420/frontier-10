import csv
from collections import defaultdict
from pathlib import Path as P
key=defaultdict(list)
for r in csv.DictReader(open('analysis/readers.csv')):
    k=(r['id'],r['stage'],r['arm'])
    key[k].append(r)
labels=['id','stage','arm','raters','errors','ambiguous','importance','share','recognition']
with open('analysis/pairs.csv','w') as stream:
 w=csv.writer(stream)
 w.writerow(labels)
 for (i,s,a),data in sorted(key.items()):
    w.writerow([i,s,a,len(data),sum(v['unsupported']=='1' for v in data),sum(v['unsupported']=='2' for v in data),sum(float(v['importance']) for v in data)/len(data),sum(int(v['share']) for v in data),sum(v['recall']!='-' for v in data)])
