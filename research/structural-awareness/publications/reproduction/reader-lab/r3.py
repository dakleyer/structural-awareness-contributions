"""Selective context queries: exact joint-law accounting in both modes."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

p, cost = Q(1, 100), Q(1)
mass = [p, p, 1-2*p]
rows = []
for budget in [Q(0), Q(1, 100), Q(2, 125), Q(1, 50)]:
    query = min(Q(1), budget/(2*p*cost))
    sensitivities = []
    for mode in (0, 1):
        # The query returns the source mode before the forecast cutoff.
        alert = [(1-query)/2 + query*(cell == mode)
                 if cell < 2 else Q(0) for cell in range(3)]
        detected = mass[mode]*alert[mode]
        load = sum(weight*alarm for weight, alarm in zip(mass, alert))
        false_mass = load - detected
        assert load == p and false_mass/(1-p) <= Q(1, 100)
        sensitivities.append(detected/p)
    value = min(sensitivities)
    assert value == min(Q(1), Q(1, 2) + budget/(4*p*cost))
    rows.append({"expected_query_cost": str(2*p*cost*query),
                 "worst_mode_sensitivity": str(value),
                 "alert_load": str(p)})
assert rows[-1]["worst_mode_sensitivity"] == "1"
print(json.dumps(rows))
