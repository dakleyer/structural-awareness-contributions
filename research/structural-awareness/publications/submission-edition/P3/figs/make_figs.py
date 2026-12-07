# Journal-style figures for P3 (From obstruction to minimum requalification, v0.19).
# Figures 1, 2 and 4 are computed from the article's own exact instances; asserts check every value they
# show and the worked numbers of Sections 4-6.3 and 10. Figures 3, 5 and 6 are schematics with the author's labels.
import os
from itertools import product, combinations
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

_HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
if 'apply_figure_style' not in globals():          # stand-ins when the Claude figure helpers are absent
    apply_figure_style = lambda **k: None
    render_check = lambda *a, **k: {}
OUT = '/home/claude/work/sub5/figs/' if os.path.isdir('/home/claude/work/sub5/figs') else _HERE + '/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
BOLD = ['cmb10', 'DejaVu Serif']
mpl.rcParams.update({'font.family': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.unicode_minus': False, 'pdf.fonttype': 42, 'axes.formatter.use_mathtext': True})
BLUE, VERM, GREY, DARK, GREEN = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73'
LBLUE, LVERM, LGREEN = '#e6f1f8', '#fbe9df', '#e3f4ee'

# ============================================================ exact instance of Section 5
W = [(g, t) for g in (1, 2, 3) for t in (0, 1)]
o = lambda w: w[0]; r = lambda w: w[1]
Q = {'a': lambda w: w[1] if w[0] in (1, 2) else 0, 'b': lambda w: w[1] if w[0] in (2, 3) else 0, 'c': lambda w: w[1]}
cost = {'a': 3, 'b': 3, 'c': 5}
U = [(a, b) for a, b in combinations(W, 2) if o(a) == o(b) and r(a) != r(b)]
assert U == [((1, 0), (1, 1)), ((2, 0), (2, 1)), ((3, 0), (3, 1))]
D = {i: [u for u in U if Q[i](u[0]) != Q[i](u[1])] for i in Q}
assert [len(D[i]) for i in 'abc'] == [2, 2, 3]
k = [sum(u in D[i] for i in Q) for u in U]
nQ = 3 + sum(int(np.ceil(np.log2(x))) for x in k if x >= 2)
assert k == [2, 3, 2] and nQ == 7
def sufficient(J, WW=W, oo=o, rr=r, QQ=Q):                        # Theorem V1, checked directly
    seen = {}
    for w in WW:
        key = (oo(w),) + tuple(QQ[i](w) for i in J)
        if key in seen and seen[key] != rr(w): return False
        seen[key] = rr(w)
    return True
rows = []
for bits in product((0, 1), repeat=7):
    a, b, c, s1, s2, s3, s4 = bits
    res = (a + c - 1 - s1, a + b + c - 1 - s2 - 2 * s3, b + c - 1 - s4)
    E = 3 * a + 3 * b + 5 * c + 12 * sum(v * v for v in res)
    rows.append((E, bits, not any(res)))
feas = sorted({(bits[:3], E) for E, bits, ok in rows if ok}, key=lambda x: (x[1], [-v for v in x[0]]))
Emin = min(x[0] for x in rows); winners = [bits for E, bits, _ in rows if E == Emin]
assert len(rows) == 128 and len(feas) == 5 and Emin == 5 and winners == [(0, 0, 1, 0, 0, 0, 0)]
menus = [(''.join(n for n, v in zip('abc', m) if v), E) for m, E in feas]
assert menus == [('c', 5), ('ab', 6), ('ac', 8), ('bc', 8), ('abc', 11)]
assert all(sufficient(list(J)) for J, _ in menus) and not sufficient(['a']) and not sufficient(['b'])
assert 12 > 3 + 3 + 5                                              # lambda > sum of costs (Theorem V2)

# Procedure V3 on the same instance: empty master -> u1; Q_a -> u3; Q_c -> sufficient
def master(H):
    best = None
    for J in [J for n in range(4) for J in combinations('abc', n)]:
        if all(any(u in D[i] for i in J) for u in H):
            cJ = sum(cost[i] for i in J)
            if best is None or cJ < best[0]: best = (cJ, J)
    return best
H, trace = [], []
while True:
    cJ, J = master(H); trace.append((J, cJ))
    wit = [u for u in U if not any(u in D[i] for i in J)]
    if not wit: break
    H.append(wit[0])
assert trace == [((), 0), (('a',), 3), (('c',), 5)] and H == [U[0], U[2]]

# Proposition V4 example: costs 1, 1, 4; roots A, A, B; plain two-query minimum 2, robust minimum 5
qs = [(1, 'A'), (1, 'A'), (4, 'B')]
two = min(sum(qs[i][0] for i in J) for J in combinations(range(3), 2))
rob = min(sum(qs[i][0] for i in J) for n in range(1, 4) for J in combinations(range(3), n) if len({qs[i][1] for i in J}) >= 2)
assert (two, rob) == (2, 5)

# Proposition V5 example: histories a=(0,0,0), b=(0,1,0), c=(0,0,1), responses 0,0,1 -> k* = 3
hist = {'a': (0, 0, 0), 'b': (0, 1, 0), 'c': (0, 0, 1)}; resp = {'a': 0, 'b': 0, 'c': 1}
Uk = lambda kk: [(x, y) for x, y in combinations('abc', 2) if hist[x][:kk] == hist[y][:kk] and resp[x] != resp[y]]
assert [bool(Uk(kk)) for kk in range(4)] == [True, True, True, False]

# EC3 example: strict saving, cost 1 for the question vs 2 for identification
Qs = {1: (0, 0, 1), 2: (0, 1, 0)}; rr3 = (0, 0, 1)
answers = lambda J: all(len({rr3[s] for s in range(3) if tuple(Qs[i][s] for i in J) == tuple(Qs[i][t] for i in J)}) == 1 for t in range(3))
ident = lambda J: len({tuple(Qs[i][s] for i in J) for s in range(3)}) == 3
assert answers([1]) and not ident([1]) and ident([1, 2]) and not ident([2])

# Section 10: H_PC energy equals -nu on all 64 assignments; quadratization penalty zero iff w = xy
for bits in product((0, 1), repeat=6):
    p, rq = bits[:3], bits[3:]
    nu = sum((1 - p[j]) * (1 - rq[j]) for j in range(3))
    Z = lambda bb: 1 - 2 * bb                                       # b = (1 - Z)/2
    H = -0.25 * sum(1 + Z(p[j]) + Z(rq[j]) + Z(p[j]) * Z(rq[j]) for j in range(3))
    assert abs(H + nu) < 1e-12
for x, y, w in product((0, 1), repeat=3):
    pen = x * y - 2 * x * w - 2 * y * w + 3 * w
    assert (pen == 0) == (w == x * y) and pen >= 0

# Figure 4 counterexample of Article 4: E0 = -3x - 2y + 4xy, E1 = -x - 2y + 4xy
E0 = lambda x, y: -3 * x - 2 * y + 4 * x * y; E1 = lambda x, y: -x - 2 * y + 4 * x * y
grid0 = np.array([[E0(x, y) for y in (0, 1)] for x in (0, 1)]); grid1 = np.array([[E1(x, y) for y in (0, 1)] for x in (0, 1)])
assert grid0.tolist() == [[0, -2], [-3, -1]] and grid1.tolist() == [[0, -2], [-1, 1]]
assert np.argwhere(grid0 == grid0.min()).tolist() == [[1, 0]] and np.argwhere(grid1 == grid1.min()).tolist() == [[0, 1]]
print('checks ok')

def box(ax, x, y, w, h, title, body='', ec=BLUE, fc='white', ts=8, bs=7.5, tc=DARK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.9))
    ax.text(x + 1.6, y + h - 1.8, title, ha='left', va='top', fontsize=ts, color=tc, family=BOLD)
    if body: ax.text(x + 1.6, y + 1.8, body, ha='left', va='bottom', fontsize=bs, color=DARK, linespacing=1.3)

def arrow(ax, p, q, col=DARK):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=7, lw=0.8, color=col))

def canvas(h_in, ylim):
    fig, ax = plt.subplots(figsize=(6.4, h_in)); ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, ylim)
    return fig, ax

def save(fig, name):
    fig.savefig(OUT + name + '.pdf', bbox_inches='tight'); fig.savefig(OUT + name + '.png', dpi=400, bbox_inches='tight')
    print(name, render_check(fig, bbox_inches='tight')); plt.close(fig)

# ============================================================ Figure 1: coverage matrix
fig, ax = plt.subplots(figsize=(4.6, 2.0))
M = np.array([[u in D[i] for i in 'abc'] for u in U], dtype=int)
for yi, u in enumerate(U):
    for xi, i in enumerate('abc'):
        if M[yi, xi]:
            ax.add_patch(plt.Circle((xi, yi), 0.22, color=GREEN))
            ax.text(xi, yi, r'$\checkmark$', ha='center', va='center', color='white', fontsize=8)
        else:
            ax.plot([xi - 0.12, xi + 0.12], [yi, yi], color=GREY, lw=0.8)
ax.set_xlim(-0.6, 2.6); ax.set_ylim(3.0, -0.6); ax.set_aspect('equal')
ax.set_xticks(range(3)); ax.set_xticklabels([r'$Q_a$', r'$Q_b$', r'$Q_c$']); ax.xaxis.tick_top()
ax.set_yticks(range(3)); ax.set_yticklabels([r'$u_%d=\{(%d,0),(%d,1)\}$' % (g, g, g) for g in (1, 2, 3)])
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
for xi, i in enumerate('abc'):
    ax.text(xi, 2.72, 'cost %d' % cost[i], ha='center', va='center', fontsize=7.5, color=VERM if i == 'c' else DARK)
save(fig, 'P3_fig1')

# ============================================================ Figure 2: costs of the five feasible menus
fig, ax = plt.subplots(figsize=(4.6, 2.1))
labs = [' + '.join(r'$Q_%s$' % ch for ch in J) for J, _ in menus]
vals = [E for _, E in menus]
ys = np.arange(len(menus))[::-1]
ax.barh(ys, vals, color=[GREEN] + [LBLUE] * 4, edgecolor=[GREEN] + [BLUE] * 4, lw=0.8, height=0.62)
for y, v in zip(ys, vals): ax.text(v + 0.2, y, str(v), va='center', fontsize=8, color=GREEN if v == 5 else DARK)
ax.set_yticks(ys); ax.set_yticklabels(labs); ax.set_xlim(0, 12.4); ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
ax.set_xlabel('cost = energy of the feasible assignment')
ax.tick_params(axis='y', length=0)
save(fig, 'P3_fig2')

# ============================================================ Figure 3: formulation, search, verification
fig, ax = canvas(2.5, 40)
box(ax, 1, 25, 30, 13, 'Qualified problem', 'pairs, sources and costs\nconstraints and version')
box(ax, 35.5, 25, 30, 13, 'QUBO encoding', 'energy and penalties\ndiagonal Hamiltonian')
box(ax, 70, 25, 30, 13, 'Variational circuit', 'prepare and measure\ncandidates and energies')
box(ax, 70, 2, 30, 13, 'Classical verifier', 'coverage, cost and profile\nquery still eligible', ec=GREEN, fc=LGREEN)
box(ax, 35.5, 2, 30, 13, 'Classical optimizer', 'adjusts the parameters\nrepeats the search')
arrow(ax, (31.5, 31.5), (35, 31.5)); arrow(ax, (66, 31.5), (69.5, 31.5)); arrow(ax, (85, 24.5), (85, 15.5))
arrow(ax, (69.5, 8.5), (66, 8.5))
ax.plot([50.5, 50.5, 78], [15.5, 20, 20], color=DARK, lw=0.8); arrow(ax, (78, 20), (78, 24.5))
save(fig, 'P3_fig3')

# ============================================================ Figure 4: local coefficient change
fig, axes = plt.subplots(1, 2, figsize=(5.6, 2.15))
for ax, g, title in ((axes[0], grid0, r'$E_0=-3x-2y+4xy$'), (axes[1], grid1, r'$E_1=-x-2y+4xy$')):
    mn = g.min()
    for xi in (0, 1):
        for yi in (0, 1):
            best = g[xi, yi] == mn
            ax.add_patch(FancyBboxPatch((yi - 0.42, xi - 0.42), 0.84, 0.84, boxstyle='round,pad=0.0,rounding_size=0.06',
                                        fc=LGREEN if best else 'white', ec=GREEN if best else BLUE, lw=1.0 if best else 0.7))
            ax.text(yi, xi, '$%d$' % g[xi, yi], ha='center', va='center', fontsize=10, color=GREEN if best else DARK)
    ax.set_xlim(-0.6, 1.6); ax.set_ylim(1.6, -0.6); ax.set_aspect('equal')
    ax.set_xticks([0, 1]); ax.set_xticklabels([r'$y=0$', r'$y=1$']); ax.xaxis.tick_top()
    ax.set_yticks([0, 1]); ax.set_yticklabels([r'$x=0$', r'$x=1$'])
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title(title, fontsize=8.5, pad=18)
fig.text(0.5, 0.5, r'$-3x\;\to\;-x$', ha='center', va='center', fontsize=8, color=VERM)
fig.tight_layout(w_pad=4)
save(fig, 'P3_fig4')

# ============================================================ Figure 5: route pilot
fig, ax = canvas(2.5, 40)
box(ax, 1, 25, 30, 13, 'Authorized input', 'eligible plan and records\nversions and access time')
box(ax, 35.5, 25, 30, 13, 'Two declared rules', 'punctuality / occupancy\nhard constraints first')
box(ax, 70, 25, 30, 13, 'Held-out reference', 'actual state and rule\nfor scoring only', ec=VERM, fc=LVERM)
arrow(ax, (31.5, 31.5), (35, 31.5))
box(ax, 1, 2, 47, 14, 'Q1: conformance', 'can the declared rule select\nthis plan in the admitted state?', ec=GREEN, fc=LGREEN)
box(ax, 53, 2, 47, 14, 'Q2: identification', 'which rule was actually used?\nmay remain open after Q1 is settled', ec=VERM, fc=LVERM)
arrow(ax, (47, 24.5), (30, 16.5)); arrow(ax, (54, 24.5), (71, 16.5))
save(fig, 'P3_fig5')

# ============================================================ Figure 6: three families
fig, ax = canvas(2.1, 34)
fam = [('PC: find insufficiency', 'find a conflicting pair', 'same information delivered\ndifferent responses', BLUE, 'white'),
       ('Select queries', 'separate every pair', 'sufficient coverage\neligible sources', GREEN, LGREEN),
       ('PR: repair', 'select interventions', 'feasible, authorized actions\nnew basis verified', BLUE, 'white')]
for k_, (t, b, c_, ec, fc) in enumerate(fam):
    y = 23 - k_ * 11
    ax.add_patch(FancyBboxPatch((1, y), 99, 9.4, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.8))
    ax.text(3, y + 6.6, t, fontsize=8, color=DARK, family=BOLD, va='center')
    ax.text(3, y + 2.6, b, fontsize=7.5, color=DARK, va='center')
    ax.plot([46, 46], [y + 1.2, y + 8.2], color=GREY, lw=0.6)
    ax.text(49, y + 4.7, c_, fontsize=7.5, color=DARK, va='center', linespacing=1.3)
save(fig, 'P3_fig6')
