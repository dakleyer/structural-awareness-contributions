"""Exact finite reconstruction for R2/P6. Standard library only.
Authored for this manuscript; no human-subject or production experiment.
"""
from functools import lru_cache
from itertools import product, permutations
from fractions import Fraction
from pathlib import Path
import json

def neighbors(mask,n,m):
    return [((mask>>(i*m)) & ((1<<m)-1)) for i in range(n)]

def exhaustive_assignment(ns,m):
    @lru_cache(None)
    def rec(i,used):
        if i==len(ns): return 0
        best=rec(i+1,used)
        eligible=ns[i]&~used
        while eligible:
            b=eligible & -eligible
            best=max(best,1+rec(i+1,used|b))
            eligible-=b
        return best
    return rec(0,0)

def augmenting_matching(ns,m):
    owner=[-1]*m
    def dfs(i,seen):
        for j in range(m):
            if ns[i]>>j&1 and j not in seen:
                seen.add(j)
                if owner[j]<0 or dfs(owner[j],seen):
                    owner[j]=i
                    return True
        return False
    return sum(dfs(i,set()) for i in range(len(ns)))

def hall_deficit(ns):
    worst=0
    witnesses=[]
    for subset in range(1<<len(ns)):
        union=0
        for i in range(len(ns)):
            if subset>>i&1: union |= ns[i]
        short=subset.bit_count()-union.bit_count()
        if short>worst: worst=short; witnesses=[subset]
        elif short==worst: witnesses.append(subset)
    return worst,witnesses

binary=0
for mask in range(1<<12):
    ns=neighbors(mask,4,3)
    brute=exhaustive_assignment(ns,3)
    aug=augmenting_matching(ns,3)
    deficit,_=hall_deficit(ns)
    assert brute==aug==4-deficit,(mask,brute,aug,deficit)
    binary+=1

cache3={mask:exhaustive_assignment(neighbors(mask,3,3),3) for mask in range(1<<9)}
states={'ESTABLISHED':0,'IMPOSSIBLE':0,'UNRESOLVED':0}
completions=0
ternary=0
for tags in product(range(3),repeat=9):
    yes=sum((1<<k) for k,v in enumerate(tags) if v==1)
    unknown=[k for k,v in enumerate(tags) if v==2]
    possible=yes|sum(1<<k for k in unknown)
    lo,hi=cache3[yes],cache3[possible]
    key='ESTABLISHED' if lo==3 else 'IMPOSSIBLE' if hi<3 else 'UNRESOLVED'
    states[key]+=1
    for extra in range(1<<len(unknown)):
        actual=yes|sum(1<<k for z,k in enumerate(unknown) if extra>>z&1)
        value=cache3[actual]
        assert lo<=value<=hi
        if key=='ESTABLISHED': assert value==3
        if key=='IMPOSSIBLE': assert value<3
        completions+=1
    ternary+=1

example=[]
for name,sp,gn in [('Base',4,8),('More general slots',4,12),
                   ('Targeted partial recovery',5,8),('Targeted complete recovery',6,8),
                   ('Specialist shock',3,8)]:
    ns=[(1<<sp)-1]*6+[((1<<gn)-1)<<sp]*2
    match=augmenting_matching(ns,sp+gn)
    deficit,_=hall_deficit(ns)
    assert match==8-deficit
    example.append({'profile':name,'specialist_slots':sp,'general_slots':gn,
                    'total_slots':sp+gn,'matched':match,'unserved':8-match})

y0=[0,1,1,0];y1=[1,1,0,1]
e=Fraction(1,2)
ate=sum((Fraction(b-a) for a,b in zip(y0,y1)),Fraction(0))/4
mean_ht=Fraction(0)
for z in product([0,1],repeat=4):
    estimate=sum((Fraction(y1[i],1)/e if z[i] else -Fraction(y0[i],1)/(1-e)
                  for i in range(4)),Fraction(0))/4
    mean_ht+=estimate/Fraction(16)
assert ate==mean_ht==Fraction(1,4)

needle_checks=0
for M in range(1,8):
    for b in range(M+1):
        for order in permutations(range(M)):
            hits=sum(target in order[:b] for target in range(M))
            assert Fraction(hits,M)==Fraction(b,M)
            needle_checks+=1

result={'binary_graphs_4x3':binary,'independent_methods':['exhaustive_assignment','augmenting_matching','Hall_subset_deficit'],
        'ternary_graphs_3x3':ternary,'completed_unknown_graphs':completions,
        'three_state_outcomes':states,'recovery_example':example,
        'randomized_allocations':16,'ATE':str(ate),'expected_HT':str(mean_ht),
        'needle_order_budget_checks':needle_checks,
        'scope':'Exhaustive finite mathematical checks; no measured human capacities, cognition or deployment outcomes.',
        'all_checks_passed':True}
Path(__file__).with_name('verification_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
