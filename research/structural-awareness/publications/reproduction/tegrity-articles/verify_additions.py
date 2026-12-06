"""Exact finite reconstructions for three Tegrity-to-article additions.
Standard library only. Fixed models, no operational data or external services.
"""
from functools import lru_cache
from itertools import product, combinations
from math import comb, inf
from fractions import Fraction as F
import json
counts={}
def check(ok, message):
    if not ok: raise RuntimeError(message)

# A. Information-changing and authorized state-changing clarification.
@lru_cache(None)
def trees(h):
    if h<1:return ()
    sub=trees(h-1)
    return (("a",0),("a",1))+tuple(("q",a,b) for a in sub for b in sub)+tuple(("d",a) for a in sub)
def dp_value(n, obs, trans, permit, goods, cq, cd, h, initial=None):
    if initial is None:initial=(1<<n)-1
    @lru_cache(None)
    def visit(E,t):
        if not E or t<1:return inf
        best=0 if any(E & ~g == 0 for g in goods) else inf
        if t>=2:
            for O,T,A,c in [(obs,tuple(range(n)),(1<<n)-1,cq),((0,)*n,trans,permit,cd)]:
                if E & ~A:continue
                branches={}
                for w in range(n):
                    if E>>w&1:branches[O[w]]=branches.get(O[w],0)|(1<<T[w])
                best=min(best,c+max(visit(e,t-1) for e in branches.values()))
        return best
    return visit(initial,h)
def tree_value(plan,w,obs,trans,permit,goods,cq,cd):
    if plan[0]=="a":return 0 if goods[plan[1]]>>w&1 else inf
    if plan[0]=="q":
        return cq+tree_value(plan[1+obs[w]],w,obs,trans,permit,goods,cq,cd)
    if not permit>>w&1:return inf
    return cd+tree_value(plan[1],trans[w],obs,trans,permit,goods,cq,cd)
a_cases=0
for obs in product(range(2),repeat=2):
 for trans in product(range(2),repeat=2):
  for goods in product(range(4),repeat=2):
   for permit in range(4):
    for cq,cd in [(1,1),(1,2),(2,1)]:
     for h in range(1,4):
      d=dp_value(2,obs,trans,permit,goods,cq,cd,h)
      brute=min(max(tree_value(p,w,obs,trans,permit,goods,cq,cd) for w in range(2)) for p in trees(h))
      check(d==brute,"clarification Bellman/tree mismatch")
      a_cases+=1
# w=2*theta+p; p is an established binding ownership/authorization state.
obs=(0,0,1,1); trans=(1,1,3,3); goods=(2,8); E=(1<<0)|(1<<2)
clarity_example={}
for h in range(1,5):
 v=dp_value(4,obs,trans,15,goods,1,2,h,E)
 clarity_example[str(h)]=None if v==inf else v
check(clarity_example=={"1":None,"2":None,"3":3,"4":3},"clarity example")
# No number of passive observations changes p=0.
check(all(not(g>>w&1) for w in (0,2) for g in goods),"passive-only obstruction")
counts["clarification_models"]=a_cases

# B. A common end-to-end witness and an inclusion-minimal conflict core.
def surviving(n, controls, ids):
 s=(1<<n)-1
 for i in ids:s &= controls[i]
 return s
def greedy_core(n,controls):
 if surviving(n,controls,range(len(controls))):return None
 keep=list(range(len(controls)))
 for i in range(len(controls)):
  trial=[j for j in keep if j!=i]
  if not surviving(n,controls,trial):keep=trial
 return tuple(keep)
def truth_feasible(n,controls,subset):
 return any(all((controls[i]>>p)&1 for i in subset) for p in range(n))
b_cases=unsat=0
for n in range(1,5):
 for cs in product(range(1<<n),repeat=4):
  core=greedy_core(n,cs); full=truth_feasible(n,cs,range(4))
  check((core is None)==full,"common-witness mismatch")
  if core is not None:
   unsat+=1
   all_minimal=[]
   for mask in range(1,16):
    ids=tuple(i for i in range(4) if mask>>i&1)
    if not truth_feasible(n,cs,ids) and all(truth_feasible(n,cs,tuple(j for j in ids if j!=i)) for i in ids):all_minimal.append(ids)
   check(core in all_minimal,"minimal core mismatch")
   for i in core:
    witness=surviving(n,cs,[j for j in core if j!=i])
    check(witness!=0 and (witness & cs[i])==0,"removal witness")
  b_cases+=1
conflict_example={"paths":3,"controls":[3,6,5],"pairwise_survivors":[2,1,4],"joint_survivors":0}
check(all(surviving(3,(3,6,5),ids) for ids in combinations(range(3),2)),"pairwise example")
check(greedy_core(3,(3,6,5))==(0,1,2),"three-control core")
counts["common_witness_models"]=b_cases
counts["infeasible_common_witness_models"]=unsat

# C. Uniform without-replacement diagnostic acquisition on a fixed frame.
def cc(n,k):return comb(n,k) if 0<=k<=n else 0
def miss_bound(N,K,n,e):
 return sum((F(cc(K,j)*cc(N-K,n-j),cc(N,n))*e**j for j in range(0,n+1)),F(0))
c_cases=subsets=0
for N in range(1,10):
 for K in range(N+1):
  for n in range(N+1):
   samples=list(combinations(range(N),n))
   for e in (F(0),F(1,10),F(1,2),F(1)):
    direct=sum((e**sum(w<K for w in s) for s in samples),F(0))/len(samples)
    check(direct==miss_bound(N,K,n,e),"diagnostic sampling mismatch")
    c_cases+=1
   subsets+=len(samples)
# Every positive arrangement, not just the first K positions, at zero miss error.
arrangements=0
for N in range(1,7):
 for mask in range(1<<N):
  K=mask.bit_count()
  for n in range(N+1):
   ss=list(combinations(range(N),n))
   missed=sum(not any(mask>>w&1 for w in s) for s in ss)
   check(F(missed,len(ss))==miss_bound(N,K,n,F(0)),"frame permutation check")
   arrangements+=1
counts["diagnostic_sampling_profiles"]=c_cases
counts["enumerated_sample_subsets"]=subsets
counts["positive_arrangement_profiles"]=arrangements
sampling_example={}
for e in (F(0),F(1,10)):
 nstar=next(n for n in range(101) if miss_bound(100,10,n,e)<=F(1,20))
 sampling_example[str(e)]={"minimum_sample_for_miss_at_most_0.05":nstar,
 "miss_at25":str(miss_bound(100,10,25,e)),
 "detection_at25":float(1-miss_bound(100,10,25,e)),
 "miss_at_minimum":str(miss_bound(100,10,nstar,e))}
out={"scope":"Exact finite reconstructions, not an organizational experiment",
"counts":counts,"clarification_example":clarity_example,"conflict_example":conflict_example,
"diagnostic_sampling_example":sampling_example,"failures":[]}
print(json.dumps(out,indent=2))
