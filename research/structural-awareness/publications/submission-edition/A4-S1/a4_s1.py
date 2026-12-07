"""UC21: preserve compatible records and complete requalification."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

def coherent(state):
    a, mandate, old, changed, current, signal, review = state
    return changed == (old != current) and review <= signal

def admissible(state):
    a, mandate, old, changed, current, signal, review = state
    return bool(a and mandate and (old == current or signal and review))

states = [s for s in product((0, 1), repeat=7) if coherent(s)]
authorized = [s for s in states if s[0] and s[1]]
before = (1, 1, 0, 1, 1, 0, 0)
after = (1, 1, 0, 1, 1, 1, 1)
assert coherent(before) and coherent(after)
assert before[:2] == after[:2]
assert not admissible(before) and admissible(after)
assert len(states) == 48 and len(authorized) == 12
assert sum(map(admissible, states)) == 8
print(json.dumps({"coherent_states": len(states),
                  "admissible_states": sum(map(admissible, states)),
                  "before": admissible(before),
                  "after_requalification": admissible(after)}))
