
# R3 v0.3: exact finite law-set and acquisition checks.
# Iván Abril Palma / IMSV / Tegrity.AI. CC BY-SA 4.0.
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json

def solve(A,b):
 n=len(b); m=[list(map(Q,A[i]))+[Q(b[i])] for i in range(n)]
 for j in range(n):
  piv=next((i for i in range(j,n) if m[i][j]),None)
  if piv is None:return None
  m[j],m[piv]=m[piv],m[j]; z=m[j][j];m[j]=[v/z for v in m[j]]
  for i in range(n):
   if i!=j:
    z=m[i][j]
    if z:m[i]=[x-z*y for x,y in zip(m[i],m[j])]
 return [row[-1] for row in m]

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def lp(A,b,c):
 n=len(c); pbest=None; dbest=None; px=None;dy=None
 for inds in combinations(range(len(b)),n):
  M=[A[i] for i in inds];v=solve(M,[b[i] for i in inds])
  if v is not None and all(dot(row,v)<=h for row,h in zip(A,b)):
   obj=dot(c,v)
   if pbest is None or obj>pbest:pbest,px=obj,v
  dual=solve(list(map(list,zip(*M))),c)
  if dual is not None and all(z>=0 for z in dual):
   val=sum(b[i]*z for i,z in zip(inds,dual))
   if dbest is None or val<dbest:dbest,dy=val,(inds,dual)
 assert pbest is not None and pbest==dbest,(pbest,dbest)
 return pbest,px,dy

def robust_detector(laws,alpha,budget):
 # x=(a0,a1,r). Robust sensitivity, false positives and load.
 A=[]; b=[]
 def add(row,h):A.append(list(map(Q,row)));b.append(Q(h))
 for j in range(3):
  row=[0]*3;row[j]=-1;add(row,0)
 for j in range(2):
  row=[0]*3;row[j]=1;add(row,1)
 for f,s in laws:
  pi=sum(f);w=[x+y for x,y in zip(f,s)]
  add([-f[0],-f[1],pi],0);add([s[0],s[1],0],alpha*(1-pi));add([w[0],w[1],0],budget)
 return lp(A,b,[0,0,1])

def robust_query(laws,alpha,budget,obs):
 # x=(q,u,v0,v1,r); one initial cell, two query outcomes.
 A=[];b=[]
 def add(row,h):A.append(list(map(Q,row)));b.append(Q(h))
 for j in range(5):
  row=[0]*5;row[j]=-1;add(row,0)
 add([1,0,0,0,0],1);add([1,1,0,0,0],1)
 add([-1,0,1,0,0],0);add([-1,0,0,1,0],0)
 for f,s,cost in laws:
  pi=sum(f);w=[f[i]+s[i] for i in range(2)]
  add([0,-pi,-f[0],-f[1],pi],0)
  add([0,1-pi,s[0],s[1],0],alpha*(1-pi))
  add([0,1,w[0],w[1],0],budget)
  add([cost,0,0,0,0],obs)
 return lp(A,b,[0,0,0,0,1])

counts={"robust_detector_primal_dual_cases":0,"robust_query_primal_dual_cases":0,
"mode_switch_certificate_cases":0,"convex_hull_policy_checks":0}
detector_laws=[
 [([Q(1,10),0],[Q(2,5),Q(1,2)]),([0,Q(1,10)],[Q(1,2),Q(2,5)])],
 [([Q(1,5),Q(1,20)],[Q(1,20),Q(7,10)]),([Q(1,20),Q(1,5)],[Q(7,10),Q(1,20)])],
 [([Q(1,10),Q(1,10)],[Q(1,5),Q(3,5)]),([Q(1,20),Q(2,5)],[Q(2,5),Q(3,20)])]]
for laws in detector_laws:
 for a in [Q(1,20),Q(1,5),Q(1,2)]:
  for b in [Q(1,20),Q(1,5),Q(3,5)]:
   val,x,dual=robust_detector(laws,a,b);counts["robust_detector_primal_dual_cases"]+=1
   # Inclusion of endpoints implies inclusion of their joint-law mixtures.
   for t in [Q(1,4),Q(1,2),Q(3,4)]:
    f=[t*laws[0][0][j]+(1-t)*laws[1][0][j] for j in range(2)]
    s=[t*laws[0][1][j]+(1-t)*laws[1][1][j] for j in range(2)]
    assert dot(f,x[:2])>=sum(f)*val
    assert dot(s,x[:2])<=a*(1-sum(f))
    assert dot([f[j]+s[j] for j in range(2)],x[:2])<=b
    counts["convex_hull_policy_checks"]+=1
qlaws=[(detector_laws[1][0][0],detector_laws[1][0][1],Q(2)),
       (detector_laws[1][1][0],detector_laws[1][1][1],Q(1))]
query_values=[]
for a,b,obs in [(Q(1,5),Q(3,10),Q(1,3)),(Q(1,10),Q(1,5),Q(1,2)),
                (Q(1,4),Q(1,4),Q(1,5))]:
 v,x,d=robust_query(qlaws,a,b,obs);query_values.append(str(v))
 counts["robust_query_primal_dual_cases"]+=1
# Compatible but unequal-prevalence laws; acquisition must precede its answer.
compatible=[([Q(1,5),Q(1,20)],[Q(1,20),Q(7,10)],Q(2)),
            ([Q(9,50),Q(3,25)],[Q(7,100),Q(63,100)],Q(1))]
for a,b,obs in [(Q(1,10),Q(1,5),Q(2,5)),(Q(1,5),Q(1,3),Q(1,2))]:
 v,x,d=robust_query(compatible,a,b,obs);query_values.append(str(v))
 counts["robust_query_primal_dual_cases"]+=1
# One-law reduction reproduces the v0.2 mixed certificate.
single=[([Q(1,5),Q(1,20)],[Q(1,20),Q(7,10)],Q(2))]
v,x,d=robust_query(single,Q(1,15),Q(1,3),Q(1,3))
assert v==Q(17,90)
query_values.append(str(v));counts["robust_query_primal_dual_cases"]+=1
# Exact constructed three-cell, two-mode recovery. b=p and alpha>=p/(2(1-p)).
curve=[]
for p in [Q(1,1000),Q(1,100),Q(1,20)]:
 for cost in [Q(1),Q(3,2)]:
  for q in [Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
   B=2*p*cost*q;u=(1-q)/2;r=u+q
   assert 0<=u<=1-q and 0<=q<=1
   for mode in [0,1]:
    true=p*(u+q);safe=p*u;load=2*p*u+p*q
    assert true==p*r and load==p
    assert safe/(1-p)<=p/(2*(1-p))
    assert p*cost*(q+q)==B
   # General robust-query dual: lambda pi sums to 1.
   lam=[1/(2*p)]*2;nu=[1/(4*p)]*2;xi=[1/(4*p*cost),Q(0)]
   assert sum(z*p for z in lam)==1
   phi_pos=Q(1,4);phi_neg=-Q(1,4);query_price=sum(xi)*p*cost
   block=max(max(phi_pos+phi_neg,0),max(phi_pos,0)+max(phi_neg,0)-query_price)
   dual=sum(z*p for z in nu)+sum(xi)*B+2*block
   assert dual==r==Q(1,2)+B/(4*p*cost)
   counts["mode_switch_certificate_cases"]+=1
   if p==Q(1,100) and cost==1:curve.append({"query_budget":str(B),"sensitivity":str(r)})
# Inverse target cost and saturation.
for r in [Q(1,2),Q(3,4),Q(9,10),Q(1)]:
 p=Q(1,100);c=Q(1);B=4*p*c*(r-Q(1,2))
 assert Q(1,2)+B/(4*p*c)==r and 0<=B<=2*p*c
report={"article":"R3 v0.3","arithmetic":"fractions.Fraction","scope":"Finite mathematical constructions, not operational measurements",
 "counts":counts,"robust_query_values":query_values,"mode_switch_curve":curve,
 "example":{"prevalence":"1/100","alert_load":"1/100","nominal_policy_other_mode_sensitivity":"0",
 "no_query_robust_sensitivity":"1/2","full_recovery_query_budget":"1/50","target_0.9_query_budget":"2/125"},
 "failures":[]}
Path(__file__).with_name("r3_robust_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report))
