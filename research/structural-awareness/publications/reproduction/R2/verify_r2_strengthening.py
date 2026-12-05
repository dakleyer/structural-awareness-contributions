"""R2 v0.2 strengthening: exact recovery cost, sharp attribution and oracle endpoints.
Author: Ivan Abril Palma. CC BY-SA4.0. No external data or experiments.
"""
from pathlib import Path
from itertools import product,combinations,permutations
from fractions import Fraction as Q
import json

counts={"weighted_graphs":0,"activation_cut_cases":0,"monotone_cost_cases":0,"causal_completions":0,"oracle_prior_budget_cases":0}
def brute_costs(n,m,edges,costs):
 best=[None]*(n+1)
 def visit(i,used,k,c):
  if i==n:
   if best[k]is None or c<best[k]:best[k]=c
   return
  visit(i+1,used,k,c)
  for s in range(m):
   if (i,s)in edges and s not in used:visit(i+1,used|{s},k+1,c+costs[s])
 visit(0,set(),0,0)
 return best
def flow_costs(n,m,edges,costs):
 size=n+m+2;source=0;sink=size-1
 G=[[]for _ in range(size)]
 def edge(a,b,cap,c):
  G[a].append([b,len(G[b]),cap,c]);G[b].append([a,len(G[a])-1,0,-c])
 for i in range(n):edge(source,1+i,1,0)
 for i,s in edges:edge(1+i,1+n+s,1,0)
 for s in range(m):edge(1+n+s,sink,1,costs[s])
 best=[0]+[None]*n;total=0
 for k in range(1,n+1):
  d=[None]*size;p=[None]*size;d[source]=0
  for _ in range(size-1):
   changed=False
   for u in range(size):
    if d[u]is None:continue
    for j,(v,rev,cap,c)in enumerate(G[u]):
     if cap and (d[v]is None or d[u]+c<d[v]):d[v]=d[u]+c;p[v]=(u,j);changed=True
   if not changed:break
  if d[sink]is None:break
  v=sink
  while v!=source:
   u,j=p[v];e=G[u][j];e[2]-=1;G[v][e[1]][2]+=1;v=u
  total+=d[sink];best[k]=total
 return best
graphs={}
cost_vectors=[(0,1,3),(0,3,1),(0,0,1)]
for mask in range(1<<9):
 edges={(i,s)for i in range(3)for s in range(3)if mask>>(3*i+s)&1}
 for costs in cost_vectors:
  b=brute_costs(3,3,edges,costs);f=flow_costs(3,3,edges,costs)
  assert b==f
  graphs[mask,costs]=b;counts["weighted_graphs"]+=1
 for active_mask in range(4):
  active={0}|{1+j for j in range(2)if active_mask>>j&1}
  sub={(i,s)for i,s in edges if s in active}
  full=brute_costs(3,3,sub,(0,1,3))[3]is not None
  cuts=True
  for taskmask in range(8):
   T={i for i in range(3)if taskmask>>i&1}
   N={s for i,s in sub if i in T}
   cuts=cuts and len(N)>=len(T)
  assert cuts==full;counts["activation_cut_cases"]+=1
for mask in range(1<<9):
 for bit in range(9):
  if mask>>bit&1:continue
  plus=mask|(1<<bit)
  for costs in cost_vectors:
   lo=graphs[plus,costs];hi=graphs[mask,costs]
   for q in range(4):
    if hi[q]is not None:assert lo[q]is not None and lo[q]<=hi[q]
    counts["monotone_cost_cases"]+=1
# Two deficient skill groups: activation of cheap A slots alone does not repair B.
edges={(0,0),(1,0),(2,1),(3,1)}
for j in (0,1):
 for s in (2,3):edges.add((j,s))
for j in (2,3):edges.add((j,4))
costs=(0,0,1,1,3)
example=flow_costs(4,5,edges,costs)
assert example==[0,0,0,1,4]
cheap_only={(i,s)for i,s in edges if s!=4}
assert brute_costs(4,5,cheap_only,costs)[4]is None
# Arbitrary slot-loss robustness, including slack >0.
counts["slot_robustness_graphs"]=0
counts["slot_loss_subsets"]=0
for mask in range(1<<8):
 edges={(i,s)for i in range(2)for s in range(4)if mask>>(4*i+s)&1}
 if brute_costs(2,4,edges,(0,0,0,0))[2]is None:continue
 sigma=min(len({s for i,s in edges if taskmask>>i&1})-taskmask.bit_count()for taskmask in range(1,4))
 first_failure=5
 for lostmask in range(16):
  sub={(i,s)for i,s in edges if not(lostmask>>s&1)}
  feasible=brute_costs(2,4,sub,(0,0,0,0))[2]is not None
  if lostmask.bit_count()<=sigma:assert feasible
  if not feasible:first_failure=min(first_failure,lostmask.bit_count())
  counts["slot_loss_subsets"]+=1
 assert first_failure==sigma+1
 counts["slot_robustness_graphs"]+=1

# Sharp causal set with all treated and binary outcomes.
for n in range(1,7):
 for y1 in product((0,1),repeat=n):
  values={Q(sum(y1)-sum(y0),n)for y0 in product((0,1),repeat=n)}
  predicted={Q(sum(y1)-k,n)for k in range(n+1)}
  assert values==predicted
  assert min(values)==Q(sum(y1),n)-1 and max(values)==Q(sum(y1),n)
  counts["causal_completions"]+=1<<n
# Both oracle endpoints, including nonuniform known priors.
for M in range(1,8):
 for weights in [tuple([1]*M),tuple(range(1,M+1))]:
  total=sum(weights);p=[Q(w,total)for w in weights]
  for b in range(M+1):
   confirmed=Q(0);identified=Q(0)
   for tested in combinations(range(M),min(b,M)):
    hit=sum(p[i]for i in tested);remaining=[p[i]for i in range(M)if i not in tested]
    confirmed=max(confirmed,hit)
    identified=max(identified,hit+(max(remaining)if remaining else 0))
   top=sorted(p,reverse=True)
   assert confirmed==sum(top[:b])
   assert identified==sum(top[:min(M,b+1)])
   if len(set(weights))==1:
    assert confirmed==Q(b,M) and identified==Q(min(M,b+1),M)
   counts["oracle_prior_budget_cases"]+=1
# Exact capacity/evidence-time and overhead examples.
def specialist_coverage(s,g=8):return min(6,s)+min(2,g)
assert [specialist_coverage(s)for s in (6,5,4)]==[8,7,6]
assert specialist_coverage(4+(10-5)//5)==7
assert specialist_coverage(4+(15-5)//5)==8
# Sharp dependence example for two 95% timing marginals.
worlds=[(False,True,Q(1,20)),(True,False,Q(1,20)),(True,True,Q(9,10))]
assert sum(p for a,b,p in worlds if a)==Q(19,20)
assert sum(p for a,b,p in worlds if b)==Q(19,20)
assert sum(p for a,b,p in worlds if a and b)==Q(9,10)
report={"article":"R2 v0.2","scope":"Finite mathematical reconstructions, not human or operational measurements","counts":counts,"two_group_recovery_costs":example,"cheap_only_full_coverage":False,"timeliness_example":{"marginals":"19/20","joint":"9/10"},"evidence_time_example":{"early":8,"late":7,"irrelevant":6},"net_recovery_example":{"release10_overhead5":7,"release15_overhead5":8},"failures":[]}
Path(__file__).with_name('r2_strengthening_report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report))
