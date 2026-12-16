"""UC20 Human Intelligence Lab. Synthetic checks only, no API or live decisions.
Run with: python3 check.py   (standard library, Python 3.9+).
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, log, log1p

if not __debug__:
    raise SystemExit("Run without -O. The checks use assert.")


def partitions(n):
    """One restricted-growth string for each unlabelled partition."""
    if n == 1:
        yield (0,)
        return
    for prefix in partitions(n - 1):
        for value in range(max(prefix) + 2):
            yield prefix + (value,)


def cut(values):
    return frozenset((i, j) for i, j in combinations(range(len(values)), 2)
                     if values[i] != values[j])


def reconstruct(edges, n):
    """First equivalent state names each block. Reject impossible observations."""
    reps = tuple(min(j for j in range(i + 1) if (j, i) not in edges)
                 for i in range(n))
    if cut(reps) != edges:
        raise ValueError("Non-separation is not an equivalence relation")
    return reps


def can_decide(signal, required):
    # Independent reference: attempt to build a single-valued decision table.
    table = {}
    for value, decision in zip(signal, required):
        if table.setdefault(value, decision) != decision:
            return False
    return True


def information_check():
    counts = [0, 0, 0]
    for n in range(1, 6):
        parts = list(partitions(n))
        assert len(parts) == (1, 2, 5, 15, 52)[n - 1]
        universe = tuple(combinations(range(n), 2))
        accepted = set()
        for bits in product((False, True), repeat=len(universe)):
            edges = frozenset(e for e, bit in zip(universe, bits) if bit)
            try:
                accepted.add(reconstruct(edges, n))
            except ValueError:
                continue
        assert {cut(p) for p in accepted} == {cut(p) for p in parts}
        for p in parts:
            counts[0] += 1
            assert cut(reconstruct(cut(p), n)) == cut(p)
            for q in parts:
                # A finer observation determines a coarser one.
                assert can_decide(q, p) == (cut(p) <= cut(q))
                assert cut(tuple(zip(p, q))) == cut(p) | cut(q)
                counts[1] += 1
            for d in product((0, 1), repeat=n):
                assert can_decide(p, d) == (cut(d) <= cut(p))
                counts[2] += 1
    # Erasing distinctions within the same verdict destroys invertibility.
    d = (0, 0, 1)
    assert cut(d) != cut((0, 1, 2))
    assert cut(d) & cut((0, 1, 2)) == cut(d)
    # A decision may require two individually insufficient observations.
    a, b, xor = (0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0)
    assert not can_decide(a, xor) and not can_decide(b, xor)
    assert can_decide(tuple(zip(a, b)), xor)
    print("Partitions, ordered pairs, binary decision checks:", *counts)


def domain_check():
    # The interpretation changes. The observation before the query is constant.
    rows = {
        "speaker": (("L", "M"), ("retain L", "correct to M")),
        "dispatch": (("separate", "shared"), ("release", "hold one")),
        "mandate": (("covers group", "individual only"), ("allow", "hold")),
    }
    comparisons = 0
    for signals, actions in rows.values():
        for w, queried, verdict in product((0, 1), (False, True), (None, 0, 1)):
            observed = signals[w] if queried else None
            expected = dict(zip(signals, actions)).get(observed)
            actual = None if verdict is None else actions[verdict]
            assert (actual == expected) == (verdict == (w if queried else None))
            comparisons += 1
        assert not can_decide(("expired", "expired"), actions)
    # Unlike a fully observed binary case, an unresolved report may be correct.
    assert can_decide((None, None), ("seek evidence", "seek evidence"))
    print("Binary verdict comparisons across three reductions:", comparisons)


def joint_check():
    # H: routine discovery, M: unaided machine discovery, V: supplied-pair test.
    # Enumerate eight-cell tables with fixed marginals, in tenths.
    atoms = tuple(product((0, 1), repeat=3))

    def feasible(i, left, h, m, v, target):
        if any(x < 0 or x > left for x in (h, m, v)):
            return
        if i == len(atoms):
            if left == 0:
                yield F(target, 10)
            return
        a, b, c = atoms[i]
        for k in range(left + 1):
            yield from feasible(i + 1, left - k, h - k*a, m - k*b, v - k*c,
                                target + k*a*(1-b)*c)

    h, m, v = F(8, 10), F(1, 10), F(9, 10)
    joints = set(feasible(0, 10, 8, 1, 9, 0))
    assert min(joints) == max(0, h - m + v - 1)
    assert max(joints) == min(h, 1 - m, v)
    print("Illustrative H and not-M and V bounds:", min(joints), max(joints))

    # Two populations. Identical confirmed positives, different missed cases.
    # Columns: true positives, missed exceptions, true negatives.
    worlds = [(10, 0, 90), (10, 40, 50)]
    assert len({(tp, miss + tn) for tp, miss, tn in worlds}) == 1
    assert [F(tp, tp + miss) for tp, miss, tn in worlds] == [1, F(1, 5)]
    # Uniformly audit 2 of 5 apparently quiet windows. Enumerate all samples.
    quiet = (1, 0, 0, 1, 0)
    estimates = [F(5, 2) * sum(pair) for pair in combinations(quiet, 2)]
    assert sum(estimates) / len(estimates) == sum(quiet)
    print("Same ten flags, different sensitivities: 1 and 1/5. Audit mean:", sum(quiet))

def dispatch_check():
    histories = {}
    quiet = set()
    for seq in product((0, 1), repeat=6):
        q = unregulated = 0
        past = []
        crossed = False
        for t, shared in enumerate(seq):
            if q == 2:
                histories[seq, t] = (tuple(past), shared)
            hold = int(q == 2 and shared)
            q = max(0, q + 3 + shared*3 - hold - 5)
            unregulated = max(0, unregulated + 3 + shared*3 - 5)
            crossed |= unregulated >= 3
            past.append((q, hold))
        if not crossed:
            quiet.add(seq)
    pairs = []
    for (seq, t), (past, shared) in histories.items():
        if not shared:
            opposite = seq[:t] + (1,) + seq[t+1:]
            assert histories[opposite, t] == (past, 1)
            pairs.append(((seq, t), (opposite, t)))
    assert len(histories) == 64 and len(pairs) == 32
    confirmations = [(s, t) for s, t in histories if s in quiet]
    assert all(histories[key][1] == 0 for key in confirmations)
    assert (len(quiet), len(set(s for s, t in confirmations)), len(confirmations)) == (44, 18, 19)
    print("Quiet shifts, shifts needing checks, confirmations:",
          len(quiet), len(set(s for s, t in confirmations)), len(confirmations))
    for rule, expected in [(lambda x: 0, (32, 0)), (lambda x: 1, (32, 0)),
                           (lambda x: x, (64, 32))]:
        ok = {key: rule(bit) == bit for key, (_, bit) in histories.items()}
        result = sum(ok.values()), sum(ok[a] and ok[b] for a, b in pairs)
        assert result == expected
        print("Correct actions / complete pairs:", *result)


def search_check():
    # Signal locations are synthetic. Frequency of the question is a separate trial.
    def p(offset):
        return F(comb(64, 32 + offset), 2**64)
    assert p(16) == p(-16) < p(0)
    for b, expected in [((76, 316), 16), ((44, 284), -16),
                        ((60, 300), 0), ((76, 284), None), ((76,), None)]:
        offsets = {y - x for x, y in zip((60, 300), b)}
        answer = offsets.pop() if len(b) == 2 and len(offsets) == 1 else None
        assert answer == expected
    hits = [100 * float(1 - (1 - q)**64) for q in (p(16), F(1, 65))]
    print("64 independent draws, binomial / uniform (%):", *(round(x, 4) for x in hits))
    # Accounting example with *stipulated* message sizes, not a tokenizer or LLM.
    for indexed in (False, True):
        costs = [6 * (1 if indexed or cue == "physical capacity" else 500_000)
                 + (16 if cue else 0) for cue in ("", "physical capacity", "typography")]
        assert costs == ([6, 22, 22] if indexed else [3_000_000, 22, 3_000_016])
        print("Stipulated search costs and net saving:", *costs, costs[0] - costs[1])
    q = 1e-6
    assert 100 * ceil(log(.05) / log1p(-q)) == 299_573_100


def record(*, query_origin=None, spontaneous=None, timely=None, source=None, judgment=None,
           verified=None, rare=None, relevant=None, **downstream):
    """Illustrative passive register. Evidence labels are inputs, not inferred.
    source is the current independently verified access relation, if known.
    verified covers the examination trace and the source-to-judgment link.
    spontaneous requires independent evidence that the first question was unaided.
    rare and relevant come from a frozen benchmark and a certified contrast.
    """
    if query_origin not in (None, "human", "machine", "joint"):
        raise ValueError("Unrecognised origin")
    if judgment not in (None, "keep", "hold one", "unresolved"):
        raise ValueError("Unrecognised judgment")
    if source not in (None, "shared", "separate"):
        raise ValueError("Unrecognised evidence")
    expected = {"shared": "hold one", "separate": "keep"}.get(source)
    if verified is False or (expected and judgment in ("keep", "hold one")
                              and judgment != expected):
        finding = "contradicted"
    elif timely is False:
        finding = "late"
    elif timely is True and verified is True and judgment == "unresolved" and source is None:
        finding = "supported deferral, fact open"
    elif timely is True and verified is True and expected and judgment == expected:
        finding = "supported confirmation" if judgment == "keep" else "supported correction"
    else:
        finding = "undetermined"
    # Count the origin of the question only. Receipt/action/effect are distinct.
    discovery = (finding in ("supported confirmation", "supported correction")
                 and relevant is True and rare is True and spontaneous is True
                 and query_origin == "human")
    return dict(finding=finding, human_diamond_evidenced=discovery,
                query_origin=query_origin, downstream=downstream)


def monitor_check():
    x = dict(query_origin="human", spontaneous=True, timely=True, verified=True,
             source="separate", judgment="keep", relevant=True, rare=True)
    cases = [
        ({}, "supported confirmation", True),
        ({"source": "shared", "judgment": "hold one"}, "supported correction", True),
        ({"query_origin": "machine"}, "supported confirmation", False),
        ({"spontaneous": False}, "supported confirmation", False),
        ({"spontaneous": None}, "supported confirmation", False),
        ({"query_origin": None}, "supported confirmation", False),
        ({"rare": None}, "supported confirmation", False),
        ({"rare": False}, "supported confirmation", False),
        ({"relevant": False}, "supported confirmation", False),
        ({"timely": False}, "late", False),
        ({"source": "shared"}, "contradicted", False),
        ({"source": None}, "undetermined", False),
        ({"source": None, "judgment": "unresolved"}, "supported deferral, fact open", False),
    ]
    for changes, finding, credit in cases:
        result = record(**{**x, **changes}, effect="no spill")
        assert result["finding"] == finding and result["human_diamond_evidenced"] is credit
    for extra in ({}, {"judgment": "keep"}, {"action": "release", "effect": "no spill"}):
        assert record(**extra)["finding"] == "undetermined"
    print("Passive register controls:", len(cases) + 3)


if __name__ == "__main__":
    information_check()
    domain_check()
    joint_check()
    dispatch_check()
    search_check()
    monitor_check()
