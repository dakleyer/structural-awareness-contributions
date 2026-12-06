"""Exact finite reconstructions for the second corpus/Tegrity strengthening pass.
Standard library only. Constructed mathematical models, not operational data.
"""
from fractions import Fraction as F
from itertools import product, combinations
import json

def check(ok, label):
    if not ok:
        raise RuntimeError(label)

def partitions(n):
    def grow(prefix):
        if len(prefix) == n:
            yield tuple(prefix)
        else:
            for v in range(max(prefix, default=-1) + 2):
                yield from grow(prefix + [v])
    yield from grow([0])

def numerical_interfaces():
    labels = list(partitions(4))
    values = [F(i, 4) for i in range(5)]
    guesses = [F(i, 8) for i in range(9)]
    count = refinement = 0
    for target in product(values, repeat=4):
        risks = {}
        for observation in labels:
            cells = [[target[i] for i in range(4) if observation[i] == g]
                     for g in sorted(set(observation))]
            radius = max((max(c)-min(c))/2 for c in cells)
            # Independent per-cell finite decoder search; the grid contains all
            # endpoint midpoints of this declared target grid.
            searched = max(min(max(abs(y-v) for v in cell) for y in guesses)
                           for cell in cells)
            check(radius == searched, "minimax radius")
            check(all(max(abs((max(c)+min(c))/2-v) for v in c) <= radius
                      for c in cells), "attaining decoder")
            risks[observation] = radius
            count += 1
        for coarse in labels:
            for fine in labels:
                refines = all(fine[i] != fine[j] or coarse[i] == coarse[j]
                              for i in range(4) for j in range(4))
                if refines:
                    check(risks[fine] <= risks[coarse], "refinement monotonicity")
                    refinement += 1
    return count, refinement

def source_groups():
    worlds = range(3)
    target = (0, 0, 1)
    pairs = [(i,j) for i in worlds for j in worlds if i < j and target[i] != target[j]]
    count = overlap_count = 0
    query_tables = list(product((0,1), repeat=3))
    for queries in product(query_tables, repeat=3):
        separators = [{i for i in range(3) if queries[i][a] != queries[i][b]} for a,b in pairs]
        for groups in product((0,1), repeat=3):
            for mask in range(8):
                selected = {i for i in range(3) if mask >> i & 1}
                for k in range(3):
                    formula = all(len({groups[i] for i in sep & selected}) >= k+1
                                  for sep in separators)
                    # Direct post-failure decoding on actual world rows.
                    direct = True
                    for nf in range(k+1):
                        for failed in combinations((0,1), nf):
                            survivors = [i for i in selected if groups[i] not in failed]
                            for a,b in combinations(worlds, 2):
                                if tuple(queries[i][a] for i in survivors) == tuple(queries[i][b] for i in survivors):
                                    if target[a] != target[b]:
                                        direct = False
                    check(formula == direct, "group loss sufficiency")
                    count += 1
        # Overlapping dependency groups: explicit robust constraints, no
        # substitution by the single-group shortcut.
        for dependency_masks in product((1,2,3), repeat=3):
            for mask in range(8):
                selected = {i for i in range(3) if mask >> i & 1}
                pair_formula = all(all(any(i in selected and not (dependency_masks[i] & failure)
                                          for i in sep) for failure in (0,1,2))
                                   for sep in separators)
                direct = all(all(target[a] == target[b] or
                            any(queries[i][a] != queries[i][b] for i in selected
                                if not (dependency_masks[i] & failure))
                            for a,b in combinations(worlds,2)) for failure in (0,1,2))
                check(pair_formula == direct, "overlapping source loss")
                overlap_count += 1
    # All queries disclose the same bit; two cheap copies share a root.
    costs, groups = (1,1,4), (0,0,1)
    naive = min(sum(costs[i] for i in range(3) if m>>i&1)
                for m in range(8) if m.bit_count() >= 2)
    robust = min(sum(costs[i] for i in range(3) if m>>i&1)
                 for m in range(8)
                 if len({groups[i] for i in range(3) if m>>i&1}) >= 2)
    check((naive,robust) == (2,5), "source diversity cost")
    return count, overlap_count, {"copy_count_cost":naive,"one_group_loss_cost":robust}

def certificate_age():
    count = 0
    for beta in (F(0),F(1,100),F(4,100),F(5,100)):
        for threshold in (F(6,100),F(1,10),F(1,5)):
            for rate in (F(1,1000),F(1,100),F(1,10)):
                expiry = (threshold-beta)/rate
                for delay in (F(0),F(1,2),F(1),F(2)):
                    for interval in (F(0),F(1,2),F(1),F(3),F(10)):
                        timing = interval+delay <= expiry
                        direct = beta+rate*(interval+delay) <= threshold
                        check(timing == direct, "latency-aware expiry")
                        # The affine bound is attained at the latest completion,
                        # so earlier ages cannot be the worst age in this model.
                        check(max(beta+rate*(interval+delay)*F(j,8) for j in range(9))
                              == beta+rate*(interval+delay), "age maximum")
                        count += 1
    absorbing = 0
    for t in range(1,13):
        for q0 in (F(1,200),F(1,100)):
            weights = [(1-q0)**(t-j-1) for j in range(t)]
            base = 1-(1-q0)**t
            for age in range(21):
                increment = F(age,10000)
                corrected = base+increment*sum(weights)
                actual = 1-(1-q0-increment)**t
                check(actual <= corrected, "absorbing certificate reuse")
                absorbing += 1
    q0, t, drift, threshold = F(1,200), 10, F(1,10000), F(6,100)
    base = 1-(1-q0)**t
    rate = drift*sum((1-q0)**j for j in range(t))
    expiry = (threshold-base)/rate
    check(base+rate*11 <= threshold < base+rate*12, "expiry example")
    return count, absorbing, {"base":str(base),"rate_per_minute":str(rate),
        "expiry_minutes":str(expiry),"expiry_decimal":float(expiry),
        "latency_minutes":2,"last_start_decimal":float(expiry-2),
        "start9_complete11":True,"start10_complete12":False}

def workload():
    count = stable_count = unstable_count = 0
    monotone = 0
    vals = [F(i,4) for i in range(4)]
    for aa,ab,ba,bb in product(vals, repeat=4):
        det = (1-aa)*(1-bb)-ab*ba
        stable = det > 0  # diagonal entries <1; 2x2 nonnegative matrix.
        for d0,d1 in product((F(1,4),F(1,2),F(3,4)), repeat=2):
            rows_base = [((1-aa,-ab),d0),((-ba,1-bb),d1),
                         ((F(1),F(0)),F(0)),((F(0),F(1)),F(0))]
            if stable:
                w0 = ((1-bb)*d0+ab*d1)/det
                w1 = (ba*d0+(1-aa)*d1)/det
                check(w0 == d0+aa*w0+ab*w1 and
                      w1 == d1+ba*w0+bb*w1, "work fixed point")
                for scale in (F(0),F(1,2),F(1)):
                    dd = (1-scale*aa)*(1-scale*bb)-scale*scale*ab*ba
                    v0 = ((1-scale*bb)*d0+scale*ab*d1)/dd
                    v1 = (scale*ba*d0+(1-scale*aa)*d1)/dd
                    check(v0 <= w0 and v1 <= w1, "rationalization monotonicity")
                    monotone += 1
            for c0,c1 in product((F(1,2),F(1),F(3,2)), repeat=2):
                rows = rows_base + [((F(1),F(0)),c0),((F(0),F(1)),c1)]
                vertices = []
                for ((a,b),rhs),((u,v),rhs2) in combinations(rows,2):
                    determinant = a*v-b*u
                    if determinant:
                        x,y = (rhs*v-b*rhs2)/determinant,(a*rhs2-rhs*u)/determinant
                        if x >= 0 and y >= 0 and x <= c0 and y <= c1 and \
                           x >= d0+aa*x+ab*y and y >= d1+ba*x+bb*y:
                            vertices.append((x,y))
                feasible = bool(vertices)
                expected = stable and w0 <= c0 and w1 <= c1
                check(feasible == expected, "load formula versus polytope vertices")
                count += 1
                stable_count += int(stable)
                unstable_count += int(not stable)
    d = F(3,5)
    before, after = d/(1-F(1,2)), d/(1-F(1,5))
    check(before == F(6,5) and after == F(3,4), "feedback load example")
    return count, stable_count, unstable_count, monotone, {
        "direct_hours_each":str(d),"capacity_hours_each":1,
        "before_hours_each":str(before),"after_hours_each":str(after),
        "maximum_symmetric_feedback_for_capacity":str(1-d),
        "hours_released_each":str(before-after)}

def main():
    ni,nr = numerical_interfaces()
    sg,og,ge = source_groups()
    ca,ac,ae = certificate_age()
    wc,ws,wu,wm,we = workload()
    return {"scope":"Exact finite reconstructions and declared examples; no operational experiment",
      "counts":{"numerical_interface_models":ni,"refinement_comparisons":nr,
        "single_group_failure_profiles":sg,"overlapping_group_profiles":og,
        "certificate_timing_profiles":ca,"absorbing_reuse_cases":ac,
        "workload_capacity_profiles":wc,"stable_workload_profiles":ws,
        "unstable_workload_profiles":wu,"workload_monotonicity_checks":wm},
      "examples":{"source_diversity":ge,"certificate_age":ae,"workload_feedback":we},
      "failures":[]}
if __name__ == "__main__":
    print(json.dumps(main(),indent=2))
