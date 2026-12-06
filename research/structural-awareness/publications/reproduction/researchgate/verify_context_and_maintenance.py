import itertools,json,math
from pathlib import Path
PARTITIONS=[(0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)]
def witness(base,labels,target,m):
 mask=(1<<m)-1
 for a in range(3):
  for b in range(a+1,3):
   if base[a]==base[b] and (labels[a]&mask)==(labels[b]&mask) and target[a]!=target[b]:
    return (a,b)
 return None
def scan(base,labels,target,M):
 for m in range(M+1):
  buckets={}
  for i in range(3):
   # Build the whole observed tuple independently of the bit-mask oracle.
   key=(base[i],)+tuple((labels[i]>>j)&1 for j in range(m))
   buckets.setdefault(key,set()).add(target[i])
  if all(len(values)==1 for values in buckets.values()):return m
 return None
def binary(base,labels,target,M):
 calls=1
 bad=witness(base,labels,target,M)
 if bad is not None:return None,calls,bad
 lo,hi=-1,M
 lower_bad=None
 while hi-lo>1:
  mid=(lo+hi)//2
  calls+=1
  mid_bad=witness(base,labels,target,mid)
  if mid_bad is None:hi=mid
  else:lo=mid;lower_bad=mid_bad
 if hi>0:
  assert lower_bad is not None
 return hi,calls,lower_bad
profiles=0;failures=0;max_calls=0;cost_profiles=0
for M in range(5):
 for labels in itertools.product(range(1<<M),repeat=3):
  for target in itertools.product((0,1),repeat=3):
   for base in PARTITIONS:
    profiles+=1
    expected=scan(base,labels,target,M)
    got,calls,bad=binary(base,labels,target,M)
    assert got==expected,(M,labels,target,base,got,expected)
    assert calls<=1+math.ceil(math.log2(M+1))
    max_calls=max(max_calls,calls)
    if got is None:
     failures+=1
     a,b=bad
     for m in range(M+1):
      assert base[a]==base[b] and (labels[a]&((1<<m)-1))==(labels[b]&((1<<m)-1)) and target[a]!=target[b]
    else:
     assert witness(base,labels,target,got) is None
     if got>0:
      assert bad is not None
      a,b=bad
      assert base[a]==base[b] and (labels[a]&((1<<(got-1))-1))==(labels[b]&((1<<(got-1))-1)) and target[a]!=target[b]
     for costs in [list(range(M+1)),[m//2 for m in range(M+1)],[m*m for m in range(M+1)]]:
      feasible=[m for m in range(M+1) if witness(base,labels,target,m) is None]
      assert costs[got]==min(costs[m] for m in feasible)
      cost_profiles+=1
example_base=(0,0,0);example_labels=(0,2,4);example_target=(0,0,1)
m,calls,bad=binary(example_base,example_labels,example_target,3)
assert m==3
# The third lag alone answers the target; the first two do not.
assert all(((example_labels[i]>>2)&1)==example_target[i] for i in range(3))
def schedules(available):
 starts=[t for t in range(10) if {t,t+1}<=set(available)]
 feasible=[]
 for x,y in itertools.product(starts,repeat=2):
  if {x,x+1}.isdisjoint({y,y+1}):feasible.append((x,y))
 return starts,feasible
late_starts,late=schedules([8,9]);early_starts,early=schedules([6,7,8,9])
assert late_starts==[8] and not late
assert (6,8) in early
additional={'empty_record_witness':{'records':[[],[]],'required_response':[0,1]},'typed_reports':{'A_reports_phi':True,'B_reports_not_phi':True,'both_reports_can_be_true':True},'strict_pointwise_counterexample':{'no_harm_inaction_utility':0,'no_harm_response_utility':-1},'fixed_C_bookkeeping':{'initial_C':10,'initial_Ks':1,'initial_Kb':1,'final_Ks':2,'final_Kb':2,'initial_Etot':8,'final_Etot':6},'partition_identity':{'initial_H_omega':1,'initial_H':1,'initial_E':0,'final_H':0,'final_E':1,'delta_E_plus_delta_H':0},'finite_reindexing':{'constructive_inverse':'j = 2m; m = j//2 on positive even integers','max_tested_m':1000}}
assert additional['fixed_C_bookkeeping']['initial_Etot']==10-1-1
assert additional['fixed_C_bookkeeping']['final_Etot']==10-2-2
assert additional['partition_identity']['final_E']-additional['partition_identity']['initial_E']+additional['partition_identity']['final_H']-additional['partition_identity']['initial_H']==0
assert all((2*m)//2==m for m in range(1,1001))
# A nonconstant total string predicate: both accepted and rejected inputs halt.
def parity_decider(x):return len(x)%2
assert parity_decider('')==0 and parity_decider('0')==1
additional['total_decider']={'predicate':'parity of string length','halts_on_every_finite_string':True,'nonconstant':True}
report={'source_checks':additional,'context_prefix':{'profiles':profiles,'no_sufficient_window':failures,'cost_profile_comparisons':cost_profiles,'max_oracle_calls':max_calls,'domain':'three admitted worlds; five initial partitions; all binary responses and binary histories through four lags','independent_reference':'exhaustive grouping of observed tuples versus witness-oracle binary search','example':{'histories_most_recent_first':[[0,0,0],[0,1,0],[0,0,1]],'response':[0,0,1],'minimum_prefix':m,'minimum_free_queries':1}},'renewal_scheduling':{'deadline':10,'duration':2,'available_late':[8,9],'late_feasible_schedules':len(late),'available_early':[6,7,8,9],'early_witness':[6,8]},'scope':'finite mathematical reconstruction; no operational experiment or external code'}
Path(__file__).with_name('researchgate_reuse_report.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report))
