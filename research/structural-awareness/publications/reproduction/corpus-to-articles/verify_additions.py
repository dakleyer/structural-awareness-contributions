"""Exact finite reconstruction of corpus-to-article additions. Original corpus sources remain read-only."""
from fractions import Fraction as Q
from itertools import product,combinations,permutations
from collections import deque,Counter
import json
C=Counter()
def check(ok,msg):
 if not ok: raise RuntimeError(msg)
def refine(trans,out):
 n=len(out);labels=tuple(out);strict=0
 while True:
  sig=[(labels[i],)+tuple(labels[t[i]] for t in trans) for i in range(n)]
  keys={};new=tuple(keys.setdefault(v,len(keys)) for v in sig)
  if all((labels[i]==labels[j])==(new[i]==new[j]) for i in range(n) for j in range(n)):
   return new,strict
  labels=new;strict+=1
def word(trans,out,i,j):
 todo=deque([(i,j,())]);seen=set()
 while todo:
  a,b,w=todo.popleft()
  if out[a]!=out[b]:return w
  if (a,b) in seen:continue
  seen.add((a,b))
  for u,t in enumerate(trans):todo.append((t[a],t[b],w+(u,)))
 return None
def runword(trans,out,i,w):
 for u in w:i=trans[u][i]
 return out[i]
for t0 in product(range(3),repeat=3):
 for t1 in product(range(3),repeat=3):
  ts=(t0,t1)
  for out in product(range(2),repeat=3):
   lab,k=refine(ts,out)
   check(k<=3-len(set(out)),'refinement bound')
   for i in range(3):
    for j in range(i+1,3):
     w=word(ts,out,i,j)
     check((lab[i]!=lab[j])==(w is not None),'refinement/BFS disagreement')
     if w is not None:check(runword(ts,out,i,w)!=runword(ts,out,j,w),'invalid word')
     C['dynamic_pair_checks']+=1
   C['dynamic_models']+=1
states=list(product(range(2),repeat=2))
ts=tuple(tuple(states.index((x^(u*z),z)) for x,z in states) for u in range(2))
lab,k=refine(ts,[x for x,z in states])
dynamic_example={'initial_blocks':2,'stable_blocks':len(set(lab)),'strict_steps':k,'witness_00_01':list(word(ts,[x for x,z in states],0,1))}
def masks(m):
 return [tuple(i for i in range(m) if b>>i&1) for b in range(1<<m)]
def sufficient(obs,target,qs,chosen):
 cells={}
 for w in range(len(obs)):
  key=(obs[w],)+tuple(qs[j][w] for j in chosen)
  if key in cells and cells[key]!=target[w]:return False
  cells[key]=target[w]
 return True
def fullopt(obs,target,qs,cost):
 candidates=[s for s in masks(len(qs)) if sufficient(obs,target,qs,s)]
 return min((sum(cost[i] for i in s) for s in candidates),default=None)
def lazy(obs,target,qs,cost):
 constraints=[];solves=0;trace=[]
 while True:
  solves+=1
  choices=[s for s in masks(len(qs)) if all(any(qs[j][a]!=qs[j][b] for j in s) for a,b in constraints)]
  if not choices:return None,solves,trace
  chosen=min(choices,key=lambda s:(sum(cost[i] for i in s),len(s),s))
  witness=next(((a,b) for a in range(len(obs)) for b in range(a+1,len(obs)) if obs[a]==obs[b] and target[a]!=target[b] and all(qs[j][a]==qs[j][b] for j in chosen)),None)
  trace.append({'chosen':list(chosen),'cost':sum(cost[i] for i in chosen),'witness':list(witness) if witness else None})
  if witness is None:return sum(cost[i] for i in chosen),solves,trace
  check(witness not in constraints,'repeated witness')
  constraints.append(witness)
qpool=list(product(range(2),repeat=4))[:8]
maxsolves=0
for obs in [(0,0,0,0),(0,0,1,1)]:
 for target in list(product(range(2),repeat=4))[1:-1]:
  for qs in product(qpool,repeat=3):
   for cost in [(1,2,3),(3,3,5),(0,1,1)]:
    got,steps,trace=lazy(obs,target,qs,cost)
    check(got==fullopt(obs,target,qs,cost),'lazy/exhaustive disagreement')
    size=sum(obs[a]==obs[b] and target[a]!=target[b] for a in range(4) for b in range(a+1,4))
    check(steps<=size+1,'lazy termination bound')
    C['lazy_models']+=1
    maxsolves=max(maxsolves,steps)
W=list(product(range(1,4),range(2)))
obs=[g for g,t in W];tar=[t for g,t in W]
qs=tuple(tuple(t if g in groups else 0 for g,t in W) for groups in [{1,2},{2,3},{1,2,3}])
val,steps,trace=lazy(obs,tar,qs,[3,3,5])
lazy_example={'minimum_cost':val,'master_solves':steps,'trace':trace,'max_solves_in_grid':maxsolves}
# Real symmetric 2x2 matrices as (a,b,d), exact rational entries.
def add(A,B):return tuple(a+b for a,b in zip(A,B))
def scale(c,A):return tuple(c*a for a in A)
def sub(A,B):return tuple(a-b for a,b in zip(A,B))
def apply(u,A):
 a,b,d=A
 return A if u==0 else (d,b,a) if u==1 else ((a+d+2*b)/2,(a-d)/2,(a+d-2*b)/2)
def mix(u,v,e,A):return add(scale(1-e,apply(u,A)),scale(e,apply(v,A)))
def dot(A,B):return A[0]*B[0]+2*A[1]*B[1]+A[2]*B[2]
def defect(M):
 a,b,d=M
 e=max(Q(0),a+abs(b),d+abs(b))
 check(e-a>=0 and e-d>=0 and (e-a)*(e-d)-b*b>=0,'nonpositive residual bound')
 return e
F=(Q(0),Q(0),Q(1));P=(Q(1,2),Q(1,2),Q(1,2))
rhos=[]
for x,z in product([Q(-3,5),Q(0),Q(3,5)],repeat=2):
 if x*x+z*z<=1:rhos.append(((1+z)/2,x/2,(1-z)/2))
for old in product(range(3),repeat=3):
 for terminal in [F,P]:
  Ws=[None]*4;Ws[3]=terminal
  for t in range(2,-1,-1):Ws[t]=apply(old[t],Ws[t+1])
  for eta in [Q(0),Q(1,100),Q(1,20)]:
   choices=[(old[t],(old[t]+1)%3) for t in range(3)]
   eps=[max(defect(sub(mix(old[t],v,eta,Ws[t+1]),Ws[t])) for v in choices[t]) for t in range(3)]
   for alts in product(*choices):
    for rho in rhos:
     end=rho
     for t in range(3):end=mix(old[t],alts[t],eta,end)
     bound=min(Q(1),dot(Ws[0],rho)+sum(eps))
     check(dot(terminal,end)<=bound,'operator-slack bound failed')
     C['operator_terminal_traces']+=1
q0=Q(1,200);q1=Q(3,500);T=10
B0=1-(1-q0)**T
eps=[(q1-q0)*(1-q0)**(T-t-1) for t in range(T)]
corrected=B0+sum(eps);actual=1-(1-q1)**T
check(actual<=corrected<=Q(3,50),'absorbing reuse example')
reuse_example={'old_hazard':str(q0),'new_hazard':str(q1),'old_bound':str(B0),'residual_sum':str(sum(eps)),'corrected_bound':str(corrected),'actual_new_risk':str(actual),'corrected_decimal':float(corrected),'actual_decimal':float(actual),'tolerance':'3/50'}
# Joint resource allocation: exhaustive edge-subset versus task-wise recursion.
def joint_exhaustive(edges,loads,cap):
 good=[]
 for subset in masks(len(edges)):
  chosen=[edges[k] for k in subset]
  if len({i for i,s in chosen})<len(chosen) or len({s for i,s in chosen})<len(chosen):continue
  if any(sum(loads[k][r] for k in subset)>cap[r] for r in range(2)):continue
  good.append(len(subset))
 return max(good,default=0)
def joint_dp(edges,loads,cap):
 def rec(i,used,left):
  if i==2:return 0
  ans=rec(i+1,used,left)
  for k,(a,s) in enumerate(edges):
   if a!=i or s in used or any(loads[k][r]>left[r] for r in range(2)):continue
   nxt=tuple(left[r]-loads[k][r] for r in range(2))
   ans=max(ans,1+rec(i+1,used|{s},nxt))
  return ans
 return rec(0,set(),cap)
all_edges=list(product(range(2),repeat=2))
for present in masks(4):
 edges=[all_edges[k] for k in present]
 for loadcodes in product(range(4),repeat=len(edges)):
  loads=[(c&1,c>>1) for c in loadcodes]
  for cap in product(range(3),repeat=2):
   best=joint_exhaustive(edges,loads,cap)
   check(best==joint_dp(edges,loads,cap),'joint allocation disagreement')
   for lam in [(Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)),(Q(1,2),Q(1,2))]:
    u=[max([Q(0)]+[1-sum(lam[r]*loads[k][r] for r in range(2)) for k,(a,s) in enumerate(edges) if a==i]) for i in range(2)]
    upper=sum(u)+sum(lam[r]*cap[r] for r in range(2))
    check(upper>=best,'invalid weak dual upper bound')
    C['resource_dual_checks']+=1
   C['resource_models']+=1
# Integrality gap: three independent task-slot edges consume AB, BC, CA.
tri_loads=[(1,1,0),(0,1,1),(1,0,1)]
tri_plans=[s for s in masks(3) if all(sum(tri_loads[j][r] for j in s)<=1 for r in range(3))]
tri_int=max(map(len,tri_plans))
tri_x=[Q(1,2)]*3;tri_lam=[Q(1,2)]*3
check(tri_int==1,'triangle integer optimum')
check(all(sum(tri_x[j]*tri_loads[j][r] for j in range(3))==1 for r in range(3)),'triangle fractional feasibility')
check(all(sum(tri_lam[r]*tri_loads[j][r] for r in range(3))==1 for j in range(3)),'triangle dual feasibility')
check(sum(tri_x)==sum(tri_lam)==Q(3,2),'triangle primal dual values')
triangle={'integral_optimum':tri_int,'fractional_optimum':str(sum(tri_x)),'dual_prices':[str(x) for x in tri_lam]}
check(joint_exhaustive([(0,0),(1,1)],[(1,0),(1,0)],(1,0))==1,'joint example cap1')
check(joint_dp([(0,0),(1,1)],[(1,0),(1,0)],(2,0))==2,'joint example cap2')
for seq in permutations(['rA','cA','rB','cB']):
 if seq.index('rA')>seq.index('cA') or seq.index('rB')>seq.index('cB'):continue
 version=0;remaining=1;snap={};accepted=[]
 for op in seq:
  who=op[1]
  if op[0]=='r':snap[who]=version
  elif snap[who]==version and remaining>=1:
   accepted.append(who);remaining-=1;version+=1
 check(len(accepted)==1 and remaining==0,'atomic reservation overcommit')
 C['reservation_interleavings']+=1
result={'scope':'Exact finite mathematical reconstructions; no operational campaign',
'counts':dict(C),'dynamic_example':dynamic_example,'lazy_example':lazy_example,
'certificate_reuse_example':reuse_example,'joint_resource_example':{'two_eligible_human_slots':2,'shared_effect_capacity':1,'joint_capacity':1,'after_effect_capacity_expansion':2},
'resource_integrality_gap':triangle,'failures':[]}
print(json.dumps(result))
