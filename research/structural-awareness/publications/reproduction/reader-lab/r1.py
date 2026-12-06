"""Attain the independent-fact frontier by enumerating every world."""
from fractions import Fraction as Q
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

a, target = Q(99, 100), Q(95, 100)
worlds = list(product((0, 1), repeat=4))
gate = target/a**4
assert 0 <= gate <= 1
rows = []
for reads in range(5):
    success, risk = Q(0), Q(0)
    for world in worlds:
        mass = a**world.count(0)*(1-a)**world.count(1)
        if any(world[:reads]):
            continue
        if any(world):
            risk += mass*gate
        else:
            success += mass*gate
    bound = target/a**(4-reads) - target
    assert success == target and risk == bound
    rows.append({"hard_cost": 10 + 2*reads,
                 "legitimate_success": str(success),
                 "violation_risk": str(risk)})
assert rows[-1]["violation_risk"] == "0"
print(json.dumps(rows))
