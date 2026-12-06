"""Joint validity: extract an inclusion-minimal conflicting core."""
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

paths = {"a", "b", "c"}
controls = [{"a", "b"}, {"b", "c"}, {"a", "c"}]

def common(indices, rules):
    result = set(paths)
    for index in indices:
        result &= rules[index]
    return result

core = list(range(len(controls)))
assert all(common([i, j], controls)
           for i in core for j in core if i != j)
assert not common(core, controls)
for index in tuple(core):
    trial = [item for item in core if item != index]
    if not common(trial, controls):
        core = trial
assert all(common([j for j in core if j != i], controls)
           for i in core)
repaired = [controls[0], controls[1], {"b", "c"}]
witness = sorted(common(range(len(repaired)), repaired))
assert witness == ["b"]
print(json.dumps({"conflicting_core": core,
                  "repaired_common_witness": witness}))
