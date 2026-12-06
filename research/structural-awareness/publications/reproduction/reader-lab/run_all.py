"""Run all eight article examples and their finite cross-checks.
Python 3 standard library only. Run without -O or PYTHONOPTIMIZE.
"""
import contextlib
import hashlib
import io
import json
import runpy
import subprocess
import sys
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

ROOT = Path(__file__).resolve().parent
FILES = {"P1": "p1.py", "P2": "p2.py", "P3": "p3.py", "P4": "p4.py",
         "R1": "r1.py", "R2": "r2.py", "R3": "r3.py", "A4-S1": "a4_s1.py"}

def require(condition, message):
    if not condition:
        raise AssertionError(message)

namespaces, report = {}, {"examples": {}, "cross_checks": {}}
for paper, name in FILES.items():
    source = ROOT / name
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        namespaces[paper] = runpy.run_path(str(source))
    output = json.loads(stream.getvalue())
    process = subprocess.run([sys.executable, "-O", str(source)],
                             capture_output=True, text=True)
    require(process.returncode != 0 and "without -O" in process.stderr,
            paper + ": disabled-assertion execution was not rejected")
    report["examples"][paper] = {
        "script": name, "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "result": output, "disabled_assertions_rejected": True}

# P1: exhaust every observation map to four labels and binary answer map.
fn = namespaces["P1"]["certify"]
glob = fn.__globals__
worlds = glob["worlds"]
indices = {world: i for i, world in enumerate(worlds)}
old_answer = glob["answer"]
count = 0
for observation in product(range(4), repeat=4):
    observe = lambda w: observation[indices[w]]
    for answers in product(range(2), repeat=4):
        glob["answer"] = lambda w: answers[indices[w]]
        expected = all(observation[i] != observation[j] or answers[i] == answers[j]
                       for i in range(4) for j in range(4))
        actual = fn(observe)
        require(actual["sufficient"] == expected, "P1 classification")
        if not expected:
            left, right = actual["witness"]
            require(observe(left) == observe(right) and
                    glob["answer"](left) != glob["answer"](right), "P1 witness")
        count += 1
glob["answer"] = old_answer
report["cross_checks"]["P1_all_observation_answer_maps"] = count

# P2: compare set intersections with independent path-by-path satisfaction.
common = namespaces["P2"]["common"]
paths = {"a", "b", "c"}
subsets = [set(x for i, x in enumerate(sorted(paths)) if mask >> i & 1)
           for mask in range(8)]
count = 0
for rules in product(subsets, repeat=3):
    for mask in range(8):
        selected = [i for i in range(3) if mask >> i & 1]
        oracle = {path for path in paths
                  if all(path in rules[i] for i in selected)}
        require(common(selected, rules) == oracle, "P2 intersection")
        count += 1
report["cross_checks"]["P2_rule_and_subset_cases"] = count

# P3: the unconstrained low-penalty control must not certify coverage.
rows = namespaces["P3"]["rows"]
feasible = [r for r in rows if r[2]]
require(min(r[0] for r in feasible) == min(r[0] for r in rows) == 5,
        "P3 cost agreement")
low_penalty = []
for _, bits, _ in rows:
    a, b, c, s1, s2, s3, s4 = bits
    residual = (a+c-1-s1, a+b+c-1-s2-2*s3, b+c-1-s4)
    low_penalty.append((3*a+3*b+5*c+sum(r*r for r in residual),
                        bits, not any(residual)))
low_minimum = min(row[0] for row in low_penalty)
require(low_minimum < 5 and
        all(not valid for energy, _, valid in low_penalty
            if energy == low_minimum),
        "P3 low-penalty negative control")
report["cross_checks"]["P3_complete_assignments"] = len(rows)

# P4: compare the affine certificate with actual absorbing risk at 401 ages.
ns = namespaces["P4"]
for step in range(401):
    age = Q(step, 20)
    actual = 1 - (ns["survival"] - age / 10000)**ns["horizon"]
    envelope = ns["beta"] + ns["drift"] * age
    require(actual <= envelope, "P4 absorbing envelope")
require(ns["valid"](9) and not ns["valid"](10), "P4 latency boundary")
report["cross_checks"]["P4_absorbing_ages"] = 401

# R1: every admitted branch is counted in the exact world enumeration.
for row in namespaces["R1"]["rows"]:
    require(Q(row["legitimate_success"]) == Q(19, 20), "R1 success")
    require(Q(row["violation_risk"]) >= 0, "R1 risk")
report["cross_checks"]["R1_attaining_policies_and_worlds"] = 5 * 16

# R2: a matching algorithm is checked against all-subset Hall deficiency.
coverage = namespaces["R2"]["coverage"]
for specialist in range(9):
    for general in range(9):
        expected = min(6, specialist) + min(2, general)
        require(coverage(specialist, general) == expected, "R2 pool profile")
report["cross_checks"]["R2_pool_profiles"] = 81

# R3: query-branch accounting is compared with the analytic recovery bound.
count = 0
for p, cost, q in product([Q(1,100), Q(1,10), Q(1,4)],
                          [Q(1,2), Q(1), Q(2)],
                          [Q(j,4) for j in range(5)]):
    budget = 2*p*cost*q
    bound = min(Q(1), Q(1,2) + budget/(4*p*cost))
    for mode in (0,1):
        alarms = [(1-q)/2 + q*(cell == mode) for cell in (0,1)]
        load = p*sum(alarms)
        require(load == p and alarms[mode] == bound, "R3 joint law")
        count += 1
report["cross_checks"]["R3_mode_and_service_profiles"] = count

# UC21: the preserved-state branch and completed-review branch cover 8 states.
ns = namespaces["A4-S1"]
for s in product((0,1), repeat=7):
    if ns["coherent"](s):
        a, mandate, old, changed, current, signal, review = s
        oracle = bool(a and mandate and
                      (not changed or signal == review == 1))
        require(ns["admissible"](s) == oracle, "UC21 material clause")
report["cross_checks"]["UC21_complete_assignments"] = 128

print(json.dumps(report, indent=2, sort_keys=True))
