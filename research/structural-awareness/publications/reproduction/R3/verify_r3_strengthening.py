"""R3 v0.2 exact strengthening checks.
Posterior prefix, optional acquisition, primal/dual certificates and response capacity.
Standard library only. Ivan Abril Palma; CC BY-SA4.0.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb
import json
counts={"base_lp_cases":0,"acquisition_lp_cases":0,"dual_block_checks":0,"frontier_piecewise_checks":0,"precursor_budget_cases":0}
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def solve(M,b):
 n=len(b);a=[list(map(Q,row))+[Q(v)]for row,v in zip(M,b)]
 for j in range(n):
  k=next((k for k in range(j,n)if a[k][j]),None)
  if k is None:return None
  a[j],a[k]=a[k],a[j];pivot=a[j][j];a[j]=[v/pivot for v in a[j]]
  for k in range(n):
   if k!=j:
    m=a[k][j];a[k]=[u-m*v for u,v in zip(a[k],a[j])]
 return [row[-1]for row in a]
def vertices(rows,rhs,n):
 for active in combinations(range(len(rows)),n):
  x=solve([rows[i]for i in active],[rhs[i]for i in active])
  if x is not None and all(dot(row,x)<=v for row,v in zip(rows,rhs)):yield x
def base_lp(f,s,A,b):
 n=len(f);w=[a+c for a,c in zip(f,s)];rows=[];rhs=[]
 for i in range(n):
  e=[Q(0)]*n;e[i]=1;rows.append(e);rhs.append(Q(1))
  e=[Q(0)]*n;e[i]=-1;rows.append(e);rhs.append(Q(0))
 rows.extend([s,w]);rhs.extend([A,b])
 return max(dot(f,x)for x in vertices(rows,rhs,n))
def prefix(f,s,A,b):
 w=[a+c for a,c in zip(f,s)];a=[Q(0)]*len(f)
 for i in sorted(range(len(f)),key=lambda i:f[i]/w[i]if w[i]else Q(-1),reverse=True):
  if not f[i]:continue
  t=min(Q(1),A/s[i]if s[i]else Q(1),b/w[i])
  a[i]=t;A-=s[i]*t;b-=w[i]*t
  if t<1:break
 return dot(f,a),a
laws=[
 ([Q(1,20),Q(2,20),Q(0)],[Q(0),Q(5,20),Q(12,20)]),
 ([Q(1,20),Q(2,20),Q(3,20)],[Q(1,20),Q(2,20),Q(11,20)]),
 ([Q(1,20),Q(3,20),Q(2,20)],[Q(9,20),Q(4,20),Q(1,20)])
]
for f,s in laws:
 assert sum(f)+sum(s)==1
 for A,b in product([Q(0),Q(1,20),Q(1,10),Q(3,10),Q(1)],repeat=2):
  value=base_lp(f,s,A,b);v,a=prefix(f,s,A,b)
  assert value==v
  assert sum(0<x<1 for x in a)<=1
  assert value==min(base_lp(f,s,A,Q(1)),base_lp(f,s,sum(s),b))
  counts["base_lp_cases"]+=1
# Acquisition with one coarse cell and two possible query outcomes.
policies=[(0,0,0,0),(0,1,0,0),(1,0,0,0),(1,0,1,0),(1,0,0,1),(1,0,1,1)]
def resources(f,s,c):
 w=[a+b for a,b in zip(f,s)]
 return [Q(0),sum(f),*f],[Q(0),sum(s),*s],[Q(0),Q(1),*w],[c,Q(0),Q(0),Q(0)]
def acquisition_primal(f,s,c,A,b,B):
 T,S,W,C=resources(f,s,c)
 rows=[];rhs=[]
 for i in range(4):
  e=[Q(0)]*4;e[i]=-1;rows.append(e);rhs.append(Q(0))
 rows.extend([[1,0,0,0],[1,1,0,0],[-1,0,1,0],[-1,0,0,1],S,W,C])
 rhs.extend([1,1,0,0,A,b,B])
 xs=list(vertices(rows,rhs,4));value=max(dot(T,x)for x in xs)
 return value,next(x for x in xs if dot(T,x)==value)
def acquisition_dual(f,s,c,A,b,B):
 T,S,W,C=resources(f,s,c)
 rows=[[-1,0,0,0],[0,-1,0,0],[0,0,-1,0]];rhs=[0,0,0]
 for p in policies:
  rows.append([-dot(S,p),-dot(W,p),-dot(C,p),-1]);rhs.append(-dot(T,p))
 objective=[A,b,B,Q(1)]
 xs=list(vertices(rows,rhs,4));value=min(dot(objective,x)for x in xs)
 y=next(x for x in xs if dot(objective,x)==value)
 return value,y
def block_value(f,s,c,mu,nu,xi):
 w=[a+b for a,b in zip(f,s)];r=[a-mu*b-nu*z for a,b,z in zip(f,s,w)]
 return max(max(Q(0),sum(r)),sum(max(Q(0),z)for z in r)-xi*c)
query_laws=[
 ([Q(1,5),Q(1,20)],[Q(1,20),Q(7,10)],Q(2)),
 ([Q(1,10),Q(1,10)],[Q(1,5),Q(3,5)],Q(1)),
 ([Q(1,1000),Q(0)],[Q(0),Q(999,1000)],Q(1))
]
query_values=[]
for f,s,c in query_laws:
 assert sum(f)+sum(s)==1
 for A,b,B in product([Q(0),sum(s)/10,sum(s)/2],[Q(1,10),Q(1,3),Q(1)],[Q(0),c/6,c/2]):
  p,x=acquisition_primal(f,s,c,A,b,B);d,y=acquisition_dual(f,s,c,A,b,B)
  assert p==d
  mu,nu,xi,theta=y
  assert theta==block_value(f,s,c,mu,nu,xi)
  query_values.append(p);counts["acquisition_lp_cases"]+=1
# Nontrivial mixed-cell certificate from the fourth review perspective.
f,s,c=query_laws[0];A=Q(1,20);b=B=Q(1,3)
v,x=acquisition_primal(f,s,c,A,b,B);d,y=acquisition_dual(f,s,c,A,b,B)
explicit=[Q(1,6),Q(1,18),Q(1,6),Q(0)]
T,S,W,C=resources(f,s,c)
assert dot(T,explicit)==v==d==Q(17,360)
assert dot(S,explicit)==A and dot(W,explicit)==Q(7,72) and dot(C,explicit)==B
mu,nu,xi=Q(1,3),Q(0),Q(11,120)
assert mu*A+nu*b+xi*B+block_value(f,s,c,mu,nu,xi)==v
counts["acquisition_lp_cases"]+=1
# Two coarse contexts verify separability and nonanticipatory local choices.
contexts=[([Q(1,10),Q(1,40)],[Q(1,40),Q(7,20)],Q(2)),
          ([Q(1,20),Q(1,20)],[Q(1,10),Q(3,10)],Q(1))]
for mu,nu,xi in product([Q(0),Q(1,3),Q(1)],[Q(0),Q(1,10),Q(1)],[Q(0),Q(1,10),Q(1)]):
 local=[]
 for ff,ss,cc in contexts:
  TT,SS,WW,CC=resources(ff,ss,cc);WW[1]=sum(ff)+sum(ss);CC[0]=(sum(ff)+sum(ss))*cc
  vals=[dot(TT,p)-mu*dot(SS,p)-nu*dot(WW,p)-xi*dot(CC,p)for p in policies]
  local.append(vals)
  rr=[f0-mu*s0-nu*(f0+s0)for f0,s0 in zip(ff,ss)]
  expected=max(max(Q(0),sum(rr)),sum(max(Q(0),r)for r in rr)-xi*(sum(ff)+sum(ss))*cc)
  assert max(vals)==expected
 assert max(a+b for a,b in product(*local))==max(local[0])+max(local[1])
 counts["dual_block_checks"]+=1
# Rare precursor frontier, including exact LP checks at zero false positives.
eps=Q(1,1000)
for B,b in product([Q(0),Q(1,4),Q(1,2),Q(1),Q(2)],[Q(0),eps/4,eps/2,eps,2*eps]):
 expected=min(Q(1),B,b/eps)
 value,x=acquisition_primal([eps,Q(0)],[Q(0),1-eps],Q(1),Q(0),b,B)
 assert value/eps==expected
 counts["precursor_budget_cases"]+=1
# Original four-cell construction: exact full frontier and investment margins.
f=[Q(6,1000),Q(3,1000),Q(1,1000),Q(0)]
s=[Q(4,1000),Q(37,1000),Q(149,1000),Q(800,1000)]
pi=sum(f);A=Q(1,100)*(1-pi);end=Q(303,18500)
for b in [Q(j,1000)for j in range(31)]+[end,end-Q(1,1000000),end+Q(1,1000000)]:
 sensitivity=prefix(f,s,A,b)[0]/pi
 expected=60*b if b<=Q(1,100)else min(Q(2397,3700),Q(3,5)+Q(15,2)*(b-Q(1,100)))
 assert sensitivity==expected;counts["frontier_piecewise_checks"]+=1
assert prefix(f,s,A,Q(11,1000))[0]/pi==Q(243,400)
# Full iid batch law: demand versus completed response.
N=100;p=Q(1,100)
pmf=[Q(comb(N,k))*p**k*(1-p)**(N-k)for k in range(N+1)]
overflow1=sum(pmf[2:]);overflow3=sum(pmf[4:])
served1=sum(min(k,1)*pmf[k]for k in range(N+1))
actionable1=Q(3,5)*served1/(N*pi)
assert served1==1-Q(99,100)**100
confusion={"coarse_true_warnings_per10000":"1","coarse_safe_alerts_per10000":"99","refined_true_warnings_per10000":"60","refined_safe_alerts_per10000":"40"}
report={"article":"R3 v0.2","scope":"Fixed-law finite mathematical reconstructions; no operational trial","arithmetic":"fractions.Fraction","counts":counts,
 "mixed_query_certificate":{"true_mass":"17/360","primal":["1/6","1/18","1/6","0"],"dual":["1/3","0","11/120"],"load":"7/72","acquisition_cost":"1/3"},
 "batch":{"episodes":N,"overflow_one_slot":float(overflow1),"overflow_three_slots":float(overflow3),"expected_one_slot_completed":float(served1),"pooled_actionable_sensitivity_one_slot":float(actionable1)},
 "observation_value":confusion,"failures":[]}
Path(__file__).with_name('r3_strengthening_report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report))
