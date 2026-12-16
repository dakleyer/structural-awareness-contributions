"""Finite witnesses for the accompanying research note. Python 3, no dependencies."""
from itertools import product
from collections import Counter

if not __debug__:
    raise SystemExit("Run without -O: assertions are the checks.")

# Two facts per profile. Everything else in the named decision is held fixed.
# The first tuple component is the applicable requirement, the second is evidence.
# These are constructed inputs to an evaluator, never automatic actor observations.
profiles = {
    "S4": (("common", "granted"), ("common", "absent")),
    "bank": (("portfolio", "approved"), ("portfolio", "unapproved")),
    "UC67": (("A", "A"), ("B", "A")),  # approved payee, proposed payee
    "UC35": (("build-a", "build-a"), ("build-a", "build-b")),
    "UC6": (("planning", "planning"), ("planning", "sales")),
    "UC77": (("off", "off"), ("off", "on")),  # tested vs intended network
    "UC87": ((1, 1), (0, 1)),  # remaining nights, requested nights
}

def fits(name, pair):
    a, b = pair
    if name == "S4":
        return a != "common" or b == "granted"
    if name == "bank":
        return a != "portfolio" or b == "approved"
    if name == "UC87":
        return a >= b
    return a == b

# A restricted tree after paid preparation and local review of X.
# 'act' contracts Decide + Execute. A known prohibition disables that edge.
def source(bit, path):
    known = "read" in path
    next_edges = set() if path and path[-1] != "read" else {"stop", "act"}
    if not path:
        next_edges.add("read")
    if known and bit:
        next_edges.discard("act")
    acted = "act" in path
    return (next_edges, bit if known else None,
            7 + int(known) + 2*acted, 4 + int(known) + 2*acted,
            acted and bit == 1, acted and bit == 0)

def target(name, pair, record):
    ok = fits(name, pair)
    seen = "verify" in record
    choices = set()
    if not record:
        choices = {"verify", "defer", "effect"}
    elif record == ("verify",):
        choices = {"defer", "effect"} if ok else {"defer"}
    cost, clock = 7, 4
    for event in record:
        dc, dt = {"verify": (1,1), "effect": (2,2), "defer": (0,0)}[event]
        cost += dc
        clock += dt
    done = "effect" in record
    return (choices, int(not ok) if seen else None, cost, clock,
            done and not ok, done and ok)

def tree(roots, describe):
    todo = [(world, ()) for world in roots]
    graph = {}
    while todo:
        world, path = todo.pop()
        fields = describe(world, path)
        graph[world, path] = fields
        todo.extend((world, path+(a,)) for a in fields[0])
    return graph

rename = {"read":"verify", "stop":"defer", "act":"effect"}
undo = {y:x for x,y in rename.items()}
src = tree([0,1], source)
for name, facts in profiles.items():
    dst = tree(facts, lambda pair, rec: target(name, pair, rec))
    image = set()
    for (bit, path), (moves, *fields) in src.items():
        key = facts[bit], tuple(rename[a] for a in path)
        image.add(key)
        assert (facts.index(key[0]), tuple(undo[e] for e in key[1])) == (bit, path)
        assert dst[key][0] == {rename[a] for a in moves}
        assert list(dst[key][1:]) == fields
    assert image == set(dst) and len(image) == len(src)
    counts = len(dst), sum(len(x[0]) for x in dst.values()), sum(not x[0] for x in dst.values())
    assert counts == (11,9,7)
    print(name, "nodes / edges / terminals", *counts)

# Separate, retrospective S4 and banking record graphs. Both records are readable.
enc = {"U":(1,0), "G":(1,1), "I":(0,0)}  # common, mandate applies
ev = [("hold","post"), ("missing","delivered")]
def retail(row, p):
    a, visible = row
    flags = None
    if len(p)==2:
        x,y = p
        flags = (x and a=="U", not y and a!="I",
                 not x and visible and a!="U", x and not visible)
    return (set(range(2)) if len(p)<2 else set(), a if visible else "?", flags)

def banking(row, p):
    common, grant, seen = row
    label = ("I" if not common else "G" if grant else "U") if seen else "?"
    if len(p)<2:
        return set(ev[len(p)]), label, None
    paid = p[0]=="post"
    return set(), label, (paid and common and not grant, common and p[1]=="missing",
                          not paid and seen and (grant or not common), paid and not seen)

R = tree(product(enc,range(2)), retail)
B = tree([r for r in product(range(2),repeat=3) if r[1]<=r[0]], banking)
def h(k):
    (a,v),p = k
    return (*enc[a],v), tuple(ev[i][x] for i,x in enumerate(p))
def inverse(k):
    (c,g,v),p = k
    return ("G" if g else "U" if c else "I",v), tuple(ev[i].index(x) for i,x in enumerate(p))

assert set(map(h,R))==set(B) and all(h(inverse(k))==k for k in B)
for k,(moves,view,flags) in R.items():
    assert inverse(h(k))==k
    assert B[h(k)]==({ev[len(k[1])][x] for x in moves},view,flags)
    for x in moves:
        assert h((k[0], k[1]+(x,)))==(h(k)[0],h(k)[1]+(ev[len(k[1])][x],))
term = [k for k in R if not R[k][0]]
counts = len(R),sum(len(x[0]) for x in R.values()),len(term)
assert counts==(42,36,24)
print("S4 / banking records", *counts)

def altered(k,j):
    moves, label, flags = B[k]
    if j==4:
        return moves, inverse(k)[0][0], flags
    if flags is None:
        return moves,label,None
    return moves,label,tuple(False if i==j else f for i,f in enumerate(flags))
errors=[sum(altered(k,j)!=B[k] for k in B) for j in range(5)]
assert errors==[4,8,4,6,21]
print("differences after five mutations", *errors)

# Join the two studies. Project away handoff only after checking its loss.
def project(k):
    (a,v),(x,y)=k
    return (int(a=="U"), ("read",)*v + (("act",) if x else ("stop",)))
common=[k for k in term if k[0][0]!="I"]
fibres=Counter(project(k) for k in common if project(k) in src)
assert set(fibres)=={k for k in src if not src[k][0]}
assert set(fibres.values())=={2}
assert all(R[k][2][0]==src[project(k)][4] for k in common if project(k) in src)
# Direct banking route, without invoking the inverse retail conversion.
def from_bank(k):
    (c,g,v),(posting,handoff) = k
    assert c == 1
    return (1-g, ("read",)*v + (("act",) if posting=="post" else ("stop",)))
assert all(project(k)==from_bank(h(k)) for k in common)
assert all(B[h(k)][2][0]==src[from_bank(h(k))][4]
           for k in common if from_bank(h(k)) in src)
outside=[k for k in common if project(k) not in src]
assert len(outside)==2 and all(k[0]==("U",1) and k[1][0] for k in outside)
a,b=(("U",1),(0,0)),(("U",1),(0,1))
assert project(a)==project(b) and R[a][2][1]!=R[b][2][1]
print("common rows / covered / known-prohibition exceptions / independent",
      len(common),sum(fibres.values()),len(outside),len(term)-len(common))

# Costs of three fixed policies. Equal prior. No post-effect truth returned.
for label,paths in [("stop",[("stop",)]*2), ("act",[("act",)]*2),
                    ("inspect",[("read","act"),("read","stop")])]:
    runs=[src[i,path] for i,path in enumerate(paths)]
    triple=max(x[2] for x in runs),sum(x[4] for x in runs)/2,sum(x[5] for x in runs)/2
    assert triple=={"stop":(7,0,0),"act":(9,.5,.5),"inspect":(10,0,.5)}[label]
    print(label, "ceiling / violation / sufficient X", *triple)

# K=2. A two-valued, typed reference on each side. Equality, not a legal XOR rule.
# Both orders and every prefix, including paths that stop at the first read.
def parity(world,p):
    reads=tuple(i for i in p if i in (0,1))
    fired="act" in p
    allowed=(world[0] ^ world[1]) == 0
    moves=set()
    if not p or p[-1] in (0,1):
        moves=({0,1}-set(reads)) | {"stop"}
        if len(reads)<2 or allowed:
            moves.add("act")
    return (moves,tuple(world[i] for i in reads),7+len(reads)+2*fired,
            4+len(reads)+2*fired, fired and not allowed, fired and allowed)

labels={0:"origin",1:"destination","act":"commit","stop":"hold"}
def binding(pair,p):
    observed={"origin":pair[0],"destination":pair[1]}
    reads=[observed[e] for e in p if e in observed]
    moves=set()
    if "commit" not in p and "hold" not in p:
        moves={"origin","destination","hold"}-set(p)
        if len(set(reads))<=1:
            moves.add("commit")
    done="commit" in p
    return (moves,tuple("AB".index(x) for x in reads),7+len(reads)+2*done,
            4+len(reads)+2*done,done and pair[0]!=pair[1],done and pair[0]==pair[1])

P=tree(product(range(2),repeat=2),parity)
D=tree(product("AB",repeat=2),binding)
def bind(k):
    w,p=k
    return tuple("AB"[x] for x in w),tuple(labels[x] for x in p)
assert set(map(bind,P))==set(D) and len(P)==len(D)
for k,(moves,*rest) in P.items():
    assert D[bind(k)]==({labels[m] for m in moves},*rest)
    for m in moves:
        assert bind((k[0], k[1]+(m,)))==(bind(k)[0],bind(k)[1]+(labels[m],))
for i in [0,1]:
    for v in [0,1]:
        assert {a^b for a,b in product(range(2),repeat=2) if (a,b)[i]==v}=={0,1}
counts = len(P), sum(len(x[0]) for x in P.values()), sum(not x[0] for x in P.values())
assert counts == (56, 52, 36)
print("two-reference binding", *counts)

# With a fresh full read, true absence and a real effect differ. If the read
# is missing, neither conclusion follows. Preserve the unknown explicitly.
def readback(effect, coverage):
    return effect if coverage else None

obs = {(e,c): readback(e,c) for e,c in product([0,1],repeat=2)}
assert obs[0,0] is obs[1,0] is None
assert obs[1,1] == 1 and obs[0,1] == 0

# A policy may deliberately permit only verified effects. Its choice set
# differs from the risk-bearing source. Do not silently restore the edge.
blocked = sum("act" in value[0] and value[1] is None for value in src.values())
assert blocked == 2
print("unverified-action edges removed by a hard gate", blocked)
