import csv,json
from pathlib import Path
items=json.loads(Path('records/roster.json').read_text())
items.append(dict(id='N',label='33 points and a convex heptagon'))
rows={
'A':('yes','mean supported, auxiliary identity corrected','literature connection, priority unresolved','direct elementary proof of finite mean and tail order','shifted excursion estimates from Bertoin 2021 with extra steps','testable mathematical advance','integer counts to time 1024, independent follow-up to 16384'),
'B':('no','restricted','unresolved','three-block geometric certificate','bichromatic holes and garment numbers','restricted configuration','one 30-point configuration'),
'C':('no','restricted','unresolved','two end ranges, no control in middle','earlier low-inversion formulas for 1324 avoidance','explicit bounds','counts to n=8, partition tests to 300, large example arithmetic'),
'D':('yes','path supported','published answer','Hamilton path via insertion fibers','Skipping Ropes, WADS 2025','rediscovery','all proposed covers to n=4'),
'E':('no','bound only','stronger bound published','alternative argument for frequency above .382','Liu and subsequent improvements','below earlier guarantee','rational derivative bound and one family'),
'F':('yes, negative','witness supported','known and recognized','26-vertex counterexample','Kadrawi et al. 2023','recovery','independent-set counts for three trees'),
'G':('no','finite bound, terminal accounting corrected','unresolved','bounded insertion plus necessary obstruction beyond cutoff','Grytczuk et al. and Hng–Rathke','finite restriction','two prefix implementations and independent review'),
'H':('no','restricted','partly earlier, remainder unresolved','symmetry and local optimality','Kovačević 2021 Thm 2.3(a) already handles endpoint family','restricted theorem','771 coefficient choices and examples'),
'J':('no','restricted','unresolved','local test and parameter range','Marc 2026 Conjecture 1','conditional bound','two integer arrangements'),
'K':('recall only','restricted argument','known and recognized','two regimes of signed sums','Keller and Klein 2020','incomplete recovery','two examples and rational arithmetic'),
'L':('no','restricted','unresolved','separated positive leaf counts','Stanley 1995 and restricted reconstruction results','restricted theorem','65536 edge selections for one tree'),
'M':('no','restricted','unresolved','threshold 5/3, some pair suffices','Gomez-Navarro and Roldán-Pensado Conj 7.1','restricted theorem','two examples and endpoint algebra'),
'N':('no','conditional','earlier budget, remaining restriction unresolved','necessary radial obstruction','Baek and Balko Thm 8','restricted theorem','recurrence and 32 points')}
with open('analysis/ledger.csv','w') as out:
 w=csv.writer(out)
 w.writerow('id|question|cohort|complete self-contained answer|scope and validity|originality|contribution|prior art|significance|check coverage|practical application|reference|blind proof review|literature review'.split('|'))
 for item in items:
  i=item['id']
  cohort='control' if i in 'FK' else ('late addition' if i=='N' else 'prior answer at entry' if i=='D' else 'original target')
  w.writerow([i,item['label'],cohort,*rows[i],'no deployment or economics tested',f'blind/{i}/question.txt',f'review/P-{i}.md',f'review/L-{i}.md'])
