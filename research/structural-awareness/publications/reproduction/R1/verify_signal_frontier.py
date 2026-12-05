"""R1 v0.2 signal-frontier reconstruction; exact branch responses and mixtures.
CC BY-SA 4.0, Ivan Abril Palma. Finite construction, no corpus experiment.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import json
def minimum(points,p):
 vals=[r for s,r in points if s>=p]
 for (s,r),(t,u) in combinations(points,2):
  if s==t:continue
  q=(p-t)/(s-t)
  if 0<=q<=1:vals.append(q*r+(1-q)*u)
 return min(vals)
profiles=0;comparisons=0
for a,gamma in product([Q(1,2),Q(3,4),Q(99,100)],[Q(0),Q(1,4),Q(9,10),Q(1)]):
 g=(1-a)*gamma;n=(1-a)*(1-gamma)
 # Alert resolves chi=1; no-alert has the two masses a,n.
 alert=[(Q(0),Q(0)),(Q(0),g),(g,Q(0))]
 noalert=[(Q(0),Q(0)),(a,n),(n,a)]
 points=[(s+t,r+u)for(s,r),(t,u)in product(alert,noalert)]
 assert max(s for s,r in points)==a+g
 for ratio in [Q(1,4),Q(1,2),Q(3,4),Q(1)]:
  p=(a+g)*ratio
  expected=(n/a)*max(Q(0),p-g)
  assert minimum(points,p)==expected
  comparisons+=1
 profiles+=1
a=Q(99,100);p=Q(95,100);gamma=Q(9,10)
base=(1-a)/a*p
extended=(1-a)*(1-gamma)/a*max(Q(0),p-(1-a)*gamma)
assert base==Q(19,1980) and extended==Q(941,990000)
assert extended<=Q(1,1000)<base
c0,c_alert,K,R,B=11,2,10,15,23
assert c0+c_alert<=R<c0+K and B>=c0+c_alert+K
result={"contract":"Mandatory completed pre-effect signal phase; conditional no-alert histories have no further affordable distinguishing information","profiles":profiles,"target_comparisons":comparisons,"base_risk":str(base),"extended_risk":str(extended),"strict_recovery_delta":"1/1000","cost_fixture":{"C0":c0,"c_alert":c_alert,"K":K,"R":R,"B":B},"failures":[]}
Path(__file__).with_name('signal_frontier_report.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
