
# R3 v0.4 strengthening: imperfect marker, weighted dispatch and logged queries.
# Iván Abril Palma / IMSV / Tegrity.AI. CC BY-SA 4.0.
from fractions import Fraction as Q
from itertools import combinations,product
from pathlib import Path
import json
if not __debug__:
 raise SystemExit('Verification requires assertions enabled: run Python without -O or PYTHONOPTIMIZE.')
def solve(A,b):
 n=len(b);m=[list(map(Q,A[i]))+[Q(b[i])]for i in range(n)]
 for j in range(n):
  piv=next((i for i in range(j,n)if m[i][j]),None)
  if piv is None:return None
  m[j],m[piv]=m[piv],m[j];v=m[j][j];m[j]=[x/v for x in m[j]]
  for i in range(n):
   if i!=j and m[i][j]:
    v=m[i][j];m[i]=[x-v*y for x,y in zip(m[i],m[j])]
 return [r[-1]for r in m]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def lp(A,b,c):
 n=len(c);pbest=None;dbest=None
 for inds in combinations(range(len(b)),n):
  M=[A[i]for i in inds];v=solve(M,[b[i]for i in inds])
  if v is not None and all(dot(row,v)<=h for row,h in zip(A,b)):
   value=dot(c,v);pbest=value if pbest is None else max(pbest,value)
  y=solve(list(map(list,zip(*M))),c)
  if y is not None and all(t>=0 for t in y):
   value=sum(b[i]*t for i,t in zip(inds,y));dbest=value if dbest is None else min(dbest,value)
 assert pbest is not None and pbest==dbest,(pbest,dbest)
 return pbest
def imperfect(p,c,a,e,B):
 # q, U=u+(1-a)v_erasure, v_match, v_opposite. Symmetry is proved in the paper.
 A=[];b=[]
 def add(row,h):A.append(list(map(Q,row)));b.append(Q(h))
 for j in range(4):
  row=[0]*4;row[j]=-1;add(row,0)
 add([1,0,0,0],1);add([a,1,0,0],1)
 add([-1,0,1,0],0);add([-1,0,0,1],0)
 add([0,2,a,a],1);add([2*p*c,0,0,0],B)
 # FPR allowance is exactly the no-query baseline p/2.
 add([0,p,p*a*e,p*a*(1-e)],p/2)
 val=lp(A,b,[0,1,a*(1-e),a*e])
 q=min(Q(1),B/(2*p*c));target=Q(1,2)+a*(Q(1,2)-e)*q
 assert val==target
 # Full (two-law) query dual: zero erasure residual, opposite signed resolved residuals.
 g=a*(1-2*e)/4
 xi=g/(p*c) if B<=2*p*c else Q(0)
 dual=Q(1,2)+xi*B+2*max(Q(0),g-xi*p*c)
 assert dual==val
 return val
counts={"imperfect_marker_primal_dual_cases":0,"target_budget_cases":0,
        "weighted_eligibility_graphs":64,"weighted_matching_graph_profile_cases":0,"ipw_expectation_cells":0,"positivity_counterexamples":0}
curve=[]
for a,e,qmax in product([Q(0),Q(3,5),Q(9,10),Q(1)],[Q(0),Q(1,10),Q(1,2)],[Q(0),Q(1,4),Q(1,2),Q(1),Q(3,2)]):
 p=Q(1,100);c=Q(1);B=2*p*c*qmax
 imperfect(p,c,a,e,B);counts["imperfect_marker_primal_dual_cases"]+=1
for p,c,a,e,qmax in [(Q(1,1000),Q(3,2),Q(9,10),Q(1,20),Q(3,4)),
                      (Q(1,20),Q(2),Q(4,5),Q(1,4),Q(2)),
                      (Q(1,100),Q(1),Q(9,10),Q(1,20),Q(80,81))]:
 imperfect(p,c,a,e,2*p*c*qmax);counts["imperfect_marker_primal_dual_cases"]+=1
for a,e in [(Q(1),Q(0)),(Q(9,10),Q(1,20)),(Q(9,10),Q(1,10))]:
 gain=a*(Q(1,2)-e)
 for r in [Q(1,2),Q(3,4),Q(9,10),Q(1)]:
  attainable=r<=Q(1,2)+gain
  if attainable:
   B=Q(0) if r<=Q(1,2) else Q(1,50)*(r-Q(1,2))/gain
   assert imperfect(Q(1,100),Q(1),a,e,B)==r
  counts["target_budget_cases"]+=1
 for B in [Q(0),Q(1,200),Q(1,100),Q(3,200),Q(1,50)]:
  curve.append({"availability":str(a),"error":str(e),"query_budget":str(B),
                "sensitivity":str(Q(1,2)+gain*min(Q(1),B*50))})
# Independent exhaustive assignment versus residual-network min-cost max-flow.
def brute(adj,weights):
 def rec(i,used,total):
  if i==len(adj):return total
  best=rec(i+1,used,total)
  for s in adj[i]:
   if s not in used:best=max(best,rec(i+1,used|{s},total+weights[i]))
  return best
 return rec(0,set(),Q(0))
def flow(adj,weights,slots):
 n=len(adj);N=n+slots+2;source=N-2;sink=N-1;G=[[]for _ in range(N)]
 def edge(a,b,cost):
  G[a].append([b,1,cost,len(G[b])]);G[b].append([a,0,-cost,len(G[a])-1])
 for i,w in enumerate(weights):
  edge(source,i,-w)
  for s in adj[i]:edge(i,n+s,Q(0))
 for s in range(slots):edge(n+s,sink,Q(0))
 cost=Q(0)
 while True:
  dist=[None]*N;dist[source]=Q(0);prev=[None]*N
  for _ in range(N-1):
   changed=False
   for u in range(N):
    if dist[u]is None:continue
    for j,(v,cap,c,rev)in enumerate(G[u]):
     if cap and (dist[v]is None or dist[u]+c<dist[v]):
      dist[v]=dist[u]+c;prev[v]=(u,j);changed=True
   if not changed:break
  if dist[sink]is None:break
  cost+=dist[sink];v=sink
  while v!=source:
   u,j=prev[v];ed=G[u][j];ed[1]-=1;G[v][ed[3]][1]+=1;v=u
 return -cost
profiles=[(Q(9,10),Q(1,10),Q(1,2)),(Q(1,10),Q(1,2),Q(9,10)),
          (Q(3,5),)*3,(Q(0),Q(3,10),Q(1))]
for mask in range(64):
 adj=[[s for s in range(2)if mask&(1<<(2*i+s))]for i in range(3)]
 for weights in profiles:
  assert brute(adj,weights)==flow(adj,weights,2)
  counts["weighted_matching_graph_profile_cases"]+=1
assert brute([[0],[0]],[Q(9,10),Q(1,10)])==Q(9,10)
# Outcome dependence changes no conditional linearity identity.
for worlds in [[((1,0),Q(9,10)),((0,1),Q(1,10))],
               [((1,1),Q(1,10)),((1,0),Q(4,5)),((0,0),Q(1,10))]]:
 assert sum(f[0]*w for f,w in worlds)==Q(9,10)
# Enumerate all latent cells and query-coin outcomes as observable records.
laws=[[Q(x,36)for x in range(1,9)],[Q(1,8)]*8]
for masses in laws:
 assert sum(masses)==1
 for q0,q1 in [(Q(1,4),Q(1,2)),(Q(1,10),Q(1)),(Q(1),Q(1))]:
  records=[]
  for j,mass in enumerate(masses):
   x=j//4;z=(j//2)%2;f=j%2;q=[q0,q1][x]
   for queried,pr in [(0,1-q),(1,q)]:
    records.append(((x,queried,z if queried else None,f),mass*pr))
  assert sum(pr for rec,pr in records)==1
  for j,mass in enumerate(masses):
   x=j//4;z=(j//2)%2;f=j%2;q=[q0,q1][x]
   vals=[((Q(1)/q)if rec==(x,1,z,f)else Q(0),pr)for rec,pr in records]
   expectation=sum(v*pr for v,pr in vals)
   second=sum(v*v*pr for v,pr in vals)
   assert expectation==mass
   assert all(v<=1/min(q0,q1)for v,pr in vals)
   assert second-mass*mass<=1/min(q0,q1)
   counts["ipw_expectation_cells"]+=1
# The unweighted queried-only X distribution differs despite uniform true X.
true_X0=Q(1,2);queried_X0=(Q(1,2)*Q(1,4))/(Q(1,2)*Q(1,4)+Q(1,2)*Q(1,2))
assert queried_X0==Q(1,3)and queried_X0!=true_X0
# With no query, Z=F and Z=1-F yield the same observed F marginal.
obs1={0:Q(1,2),1:Q(1,2)};obs2=dict(obs1)
joint1={(0,0):Q(1,2),(1,1):Q(1,2)}
joint2={(0,1):Q(1,2),(1,0):Q(1,2)}
assert obs1==obs2 and joint1!=joint2;counts["positivity_counterexamples"]+=1
report={"article":"R3 v0.4","scope":"Exact finite reconstructions; no operational trial","arithmetic":"fractions.Fraction",
 "counts":counts,"imperfect_marker_curves":curve,
 "target_0.9":{"availability_0.9_error_0.05":{"maximum":"181/200","minimum_query_budget":"8/405"},
               "availability_0.9_error_0.1":{"maximum":"43/50","target_attainable":False}},
 "query_selection_bias_example":{"true_X0":"1/2","queried_only_X0":"1/3"},
 "weighted_dispatch_example":{"one_slot_optimum":"9/10","other_max_cardinality_choice":"1/10"},
 "failures":[]}
Path(__file__).with_name("r3_audit_strengthening_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report))
