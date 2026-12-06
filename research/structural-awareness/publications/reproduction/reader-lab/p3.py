"""Exact seven-bit QUBO: compare every assignment with coverage."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

rows = []
for bits in product((0, 1), repeat=7):
    a, b, c, s1, s2, s3, s4 = bits
    residual = (a + c - 1 - s1,
                a + b + c - 1 - s2 - 2*s3,
                b + c - 1 - s4)
    cost = 3*a + 3*b + 5*c
    energy = cost + 12*sum(value**2 for value in residual)
    rows.append((energy, bits, not any(residual)))
minimum = min(row[0] for row in rows)
winners = [bits for energy, bits, _ in rows if energy == minimum]
feasible = [(bits[:3], energy)
            for energy, bits, valid in rows if valid]
assert len(rows) == 128 and len(feasible) == 5
assert minimum == 5 and winners == [(0, 0, 1, 0, 0, 0, 0)]
assert all(a+c >= 1 and a+b+c >= 1 and b+c >= 1
           for (a, b, c), _ in feasible)
print(json.dumps({"assignments": len(rows), "minimum": minimum,
                  "selected": ["Qc"], "feasible_menus": feasible}))
