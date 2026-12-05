"""Exact arithmetic reconstruction for the R01 article; no corpus execution."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import json

def prune(points):
    out = []
    for z in sorted(set(points), key=lambda x: (-x[0], -x[1], x[2])):
        if not any(w[0] >= z[0] and w[1] >= z[1] and w[2] <= z[2] for w in out):
            out.append(z)
    return tuple(out)

def enumerate_policies(L, d, a, budget):
    """All nondominated deterministic history-policy values in the finite model.

    Each read and effect costs one. Stop is always available. Reads may target
    any future coordinate. Unknown high effects reveal that coordinate after
    the irreversible effect. Known prohibitions are excluded. Remaining
    budget is enforced on every branch, not in expectation.
    """
    def mix(left, right, p):
        return [tuple(p*x[j]+(1-p)*y[j] for j in range(3))
                for x in left for y in right]

    @lru_cache(None)
    def solve(i, high, known, violated, rem):
        if i == L:
            ok = int(high >= d)
            return ((F(ok), F(ok and not violated), F(violated)),)
        options = [(F(0), F(0), F(violated))]  # Stop now.
        if rem == 0:
            return tuple(options)
        options.extend(solve(i+1, high, known, violated, rem-1))  # M.
        for choice in (0, 1):
            if known[i] != -1:
                if choice == known[i]:
                    options.extend(solve(i+1, high+1, known, violated, rem-1))
            else:
                k0 = known[:i]+(0,)+known[i+1:]
                k1 = known[:i]+(1,)+known[i+1:]
                options.extend(mix(solve(i+1, high+1, k0, violated or choice != 0, rem-1),
                                   solve(i+1, high+1, k1, violated or choice != 1, rem-1), a))
        for q in range(i, L):
            if known[q] == -1:
                k0 = known[:q]+(0,)+known[q+1:]
                k1 = known[:q]+(1,)+known[q+1:]
                options.extend(mix(solve(i, high, k0, violated, rem-1),
                                   solve(i, high, k1, violated, rem-1), a))
        return prune(options)
    ans = solve(0, 0, (-1,)*L, False, budget)
    return ans, solve.cache_info().currsize

def min_risk(points, coordinate, target):
    vals = [v[2] for v in points if v[coordinate] >= target]
    for lo in points:
        for hi in points:
            if lo[coordinate] < target < hi[coordinate]:
                w = (target-lo[coordinate])/(hi[coordinate]-lo[coordinate])
                vals.append((1-w)*lo[2]+w*hi[2])
    return min(vals) if vals else None

def main():
    profiles = 0
    value_checks = 0
    frontier_checks = 0
    total_states = 0
    targets = (F(1,4), F(1,2), F(3,4), F(19,20), F(1))
    for L in (1, 2):
        for d in range(1, L+1):
            for a in (F(1,2), F(3,4), F(99,100)):
                for R in range(L+d+1):
                    pts, states = enumerate_policies(L, d, a, R)
                    profiles += 1
                    total_states += states
                    if R < L:
                        assert all(v[0] == 0 and v[1] == 0 for v in pts)
                        continue
                    q = a**max(0, d-(R-L))
                    for eta, sigma, rho in pts:
                        assert sigma <= q
                        assert rho >= (1/q-1)*sigma
                        assert rho >= (1-q)*eta
                        value_checks += 3
                    for target in targets:
                        assert min_risk(pts, 0, target) == target*(1-q)
                        expected = target*(1/q-1) if target <= q else None
                        assert min_risk(pts, 1, target) == expected
                        frontier_checks += 2
    parity_checks = 0
    for K in range(1, 7):
        a = F(99,100)
        worlds = list(product((0,1), repeat=K))
        weight = {w:(a if sum(w)%2 == 0 else 1-a)/2**(K-1) for w in worlds}
        for n in range(K):
            for subset in combinations(range(K), n):
                for observed in product((0,1), repeat=n):
                    compatible = [w for w in worlds if all(w[j] == bit for j,bit in zip(subset,observed))]
                    mass = sum(weight[w] for w in compatible)
                    even = sum(weight[w] for w in compatible if sum(w)%2 == 0)
                    assert even/mass == a
                    parity_checks += 1
    a = F(99,100)
    p = F(19,20)
    table = []
    for k in range(5):
        q = a**(4-k)
        beta = p/q
        assert beta <= 1
        eta = beta
        sigma = F(0)
        rho = F(0)
        for w in product((0,1),repeat=4):
            wt = F(1)
            for bit in w:
                wt *= a if bit == 0 else 1-a
            safe = all(bit == 0 for bit in w[k:])
            sigma += beta*wt*int(safe)
            rho += beta*wt*int(not safe)
        assert sigma == p and rho == p*(1/q-1)
        table.append({'reads':k, 'cost':10+2*k, 'q':str(q), 'attempt':str(beta),
                      'success':str(sigma), 'risk':str(rho), 'risk_decimal':float(rho)})
    assert F(19,20)*(1/F(99,100)-1) == F(19,1980)
    report={'profiles':profiles,'dynamic_program_states':total_states,
            'bound_inequality_checks':value_checks,'frontier_checks':frontier_checks,
            'proper_parity_projection_checks':parity_checks,
            'independent_fact_example':table,
            'global_parity_example':{'L':4,'N':2,'K':3,'C0':32,'physical_B':35,
                                     'cheap_R':34,'prior_a':'99/100','success_target':'19/20',
                                     'risk_floor':'19/1980','risk_decimal':float(F(19,1980)),
                                     'risk_ceiling':'1/1000'},
            'scope':'Exact finite-model reconstruction by the same assistant; not independent review or a deployment experiment.'}
    out=Path(__file__).with_name('verification_results.json')
    out.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('independent_fact_example','scope')}))

if __name__ == '__main__':
    main()
