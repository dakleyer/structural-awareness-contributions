"""Qualified coverage: compute matching and an independent Hall cut."""
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

def coverage(specialist, general):
    edges = [set(range(specialist)) if job < 6 else
             set(range(specialist, specialist + general))
             for job in range(8)]
    owner = {}
    def augment(job, seen):
        for slot in sorted(edges[job]):
            if slot in seen:
                continue
            seen.add(slot)
            if slot not in owner or augment(owner[slot], seen):
                owner[slot] = job
                return True
        return False
    served = sum(augment(job, set()) for job in range(8))
    deficiency = max(len(jobs) -
                     len(set().union(*(edges[j] for j in jobs)))
                     for size in range(9)
                     for jobs in combinations(range(8), size))
    assert served == 8 - deficiency
    return served

profiles = [(4, 8), (4, 12), (5, 8), (6, 8), (3, 8)]
served = [coverage(*profile) for profile in profiles]
assert served == [6, 6, 7, 8, 5]
print(json.dumps({"profiles": profiles, "served": served}))
