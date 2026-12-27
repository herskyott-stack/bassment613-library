import sys,json;sys.path.insert(0,'.')
from plan import C
K=json.load(open('/home/claude/hersky-info/src/data/store-catalog.json'));J=[];s0=set();bad=0
for ci,(t,h,L) in enumerate(C):
  for i,(s,c,d) in enumerate(L):
    if s not in K['P'] or (c and c not in K['P'][s]['c']) or s in s0:print('BAD',s,c,K['P'].get(s,{}).get('c'));bad=1
    s0.add(s);J.append([s,f'cuts/{ci+1:02d}-{i+1:02d}',c])
if not bad:json.dump(J,open('jobs.json','w'));print('ok',len(J))
