"""Interface sufficiency: return a decoder or a separating pair."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

worlds = list(product((0, 1), repeat=2))
answer = lambda world: world[1]

def certify(observe):
    seen = {}
    for world in worlds:
        value, key = answer(world), observe(world)
        if key in seen and seen[key][0] != value:
            return {"sufficient": False,
                    "witness": [seen[key][1], world]}
        seen[key] = (value, world)
    return {"sufficient": True, "decoder":
            [[key, value] for key, (value, _) in seen.items()]}

coarse = certify(lambda world: world[0])
refined = certify(lambda world: world)
assert not coarse["sufficient"] and refined["sufficient"]
print(json.dumps({"coarse": coarse, "refined": refined}))
