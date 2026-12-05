"""Exact finite reconstruction for R3/P7, v0.1.
Author: Ivan Abril Palma. Research record; CC BY-SA 4.0.
No external packages, data, network or random simulation.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, log
from pathlib import Path
import json

F=[Q(6,1000),Q(3,1000),Q(1,1000),Q(0)]
S=[Q(4,1000),Q(37,1000),Q(149,1000),Q(800,1000)]
W=[f+s for f,s in zip(F,S)]
PI=sum(F)
COUNTS={"linear_systems":0,"nonsingular_systems":0,"feasible_vertices_with_multiplicity":0,"frontier_problems":0,"dual_checks":0,"ordering_checks":0,"monotonicity_checks":0}
def solve(M,b):
 n=len(b);a=[list(map(Q,row))+[Q(v)] for row,v in zip(M,b)]
 for j in range(n):
  k=next((k for k in range(j,n) if a[k][j]),None)
  if k is None:return None
  a[j],a[k]=a[k],a[j]; pivot=a[j][j];a[j]=[v/pivot for v in a[j]]
  for k in range(n):
   if k!=j:
    m=a[k][j];a[k]=[u-m*v for u,v in zip(a[k],a[j])]
 return [row[-1] for row in a]
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def frontier(alpha,b):
 n=len(F); rows=[]; rhs=[]
 for i in range(n):
  row=[Q(0)]*n;row[i]=1;rows.append(row);rhs.append(Q(1))
  row=[Q(0)]*n;row[i]=-1;rows.append(row);rhs.append(Q(0))
 rows.extend([S,W]);rhs.extend([alpha*(1-PI),b])
 best=Q(-1);pol=None
 for active in combinations(range(len(rows)),n):
  COUNTS["linear_systems"]+=1
  a=solve([rows[i] for i in active],[rhs[i] for i in active])
  if a is None:continue
  COUNTS["nonsingular_systems"]+=1
  if any(dot(row,a)>v for row,v in zip(rows,rhs)):continue
  COUNTS["feasible_vertices_with_multiplicity"]+=1
  value=dot(F,a)
  if value>best:best=value;pol=a
 assert best>=0
 assert sum(0<v<1 for v in pol)<=2
 COUNTS["frontier_problems"]+=1
 return best,pol
def dual(alpha,b,mu,nu):
 return mu*alpha*(1-PI)+nu*b+sum(max(Q(0),f-mu*s-nu*w) for f,s,w in zip(F,S,W))
def np_opt(alpha):
 safe=alpha*(1-PI);a=[Q(0)]*len(F)
 for i in sorted(range(len(F)),key=lambda i:(F[i]/S[i] if S[i] else Q(10**9)),reverse=True):
  if F[i]==0:continue
  a[i]=min(Q(1),safe/S[i]) if S[i] else Q(1)
  safe-=S[i]*a[i]
 return dot(F,a)
v1,a1=frontier(Q(1,100),Q(1,100))
assert a1==[Q(1),Q(0),Q(0),Q(0)]
assert v1/PI==Q(3,5) and v1==dual(Q(1,100),Q(1,100),Q(0),Q(3,5))
COUNTS["dual_checks"]+=1
v2,a2=frontier(Q(1,100),Q(1,50))
assert a2==[Q(1),Q(59,370),Q(0),Q(0)]
assert v2/PI==Q(2397,3700)
assert dot(W,a2)==Q(303,18500)
assert dot(S,a2)/(1-PI)==Q(1,100)
assert v2==dual(Q(1,100),Q(1,50),Q(3,37),Q(0))
COUNTS["dual_checks"]+=1
alphas=[Q(0),Q(1,200),Q(1,100),Q(1,50),Q(1,10)]
budgets=[Q(0),Q(1,200),Q(1,100),Q(1,50),Q(1,10),Q(1)]
grid={}
for alpha,b in product(alphas,budgets):
 value,a=frontier(alpha,b);grid[alpha,b]=value
 assert value/PI>=min(alpha,b) # coarsened attainable optimum
 if alpha==0: assert value==0
 if b==1:
  assert value==np_opt(alpha);COUNTS["ordering_checks"]+=1
 if alpha==Q(1,100) and b>=Q(1,50): assert value==v2
for alpha in alphas:
 for b1,b2 in zip(budgets,budgets[1:]):
  assert grid[alpha,b1]<=grid[alpha,b2];COUNTS["monotonicity_checks"]+=1
for b in budgets:
 for al1,al2 in zip(alphas,alphas[1:]):
  assert grid[al1,b]<=grid[al2,b];COUNTS["monotonicity_checks"]+=1
curve=[]
for j in range(31):
 b=Q(j,1000);v,a=frontier(Q(1,100),b)
 curve.append({"budget":float(b),"sensitivity":float(v/PI),"exact_sensitivity":str(v/PI),"coarse_sensitivity":float(min(Q(1,100),b))})
safe_upper=1-.05**(1/1000)
required_failures=ceil(log(2/.05)/(2*.05**2))
assert required_failures==738
assert 0.00299<safe_upper<0.003
p=Q(1,100)
prob_more_than_one=1-(1-p)**100-100*p*(1-p)**99
assert prob_more_than_one>0
assert sum(f for f,s in zip(F,S) if s==0)==0
report={
 "article":"R3/P7 v0.1","scope":"Exact synthetic construction, fixed joint law; not operational measurements",
 "arithmetic":"fractions.Fraction","counts":COUNTS,
 "probability_masses":{"failure":list(map(str,F)),"safe":list(map(str,S)),"prevalence":str(PI)},
 "optimum_1":{"sensitivity":str(v1/PI),"false_positive_rate":str(dot(S,a1)/(1-PI)),"load":str(dot(W,a1)),"policy":list(map(str,a1)),"dual_mu":"0","dual_nu":"3/5"},
 "optimum_2":{"sensitivity":str(v2/PI),"false_positive_rate":str(dot(S,a2)/(1-PI)),"load":str(dot(W,a2)),"policy":list(map(str,a2)),"dual_mu":"3/37","dual_nu":"0"},
 "planning":{"required_failure_episodes_95pct_error_005":required_failures,"zero_alerts_1000_safe_one_sided_95pct_upper":safe_upper,"prob_more_than_one_alert_100_iid":float(prob_more_than_one)},
 "frontier":curve,"failures":[]}
out=Path(__file__).with_name("r3_exact_report.json");out.write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps({"passed":True,"counts":COUNTS,"optimum1":report["optimum_1"],"optimum2":report["optimum_2"],"report":out.name}))
