# Journal-style figures for P1 (Obstruction and interface sufficiency, v1.14).
# Figures 2, 4 and 5 are drawn from small exact models; asserts guard every value they show
# and the worked numbers quoted in Sections 3.1, 3.2 and 4 of the text.
from itertools import product, combinations
import numpy as np
import os
_HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
if 'apply_figure_style' not in globals():          # stand-ins when the Claude figure helpers are absent
    apply_figure_style = lambda **k: None
    render_check = lambda *a, **k: {}
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT = _HERE + '/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
mpl.rcParams.update({
    'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'],
    'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True,
    'axes.unicode_minus': False, 'pdf.fonttype': 42,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'lines.linewidth': 1.3,
})
BLUE, VERM, GREY, DARK, GREEN, SKY, ORANGE = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73', '#56B4E9', '#E69F00'
LBLUE, LVERM, LGREEN = '#e6f1f8', '#fbe9df', '#e3f4ee'

def pl(ax, s, dx=-0.02, dy=1.0):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold',
            family='DejaVu Serif', va='bottom', ha='left')

def box(ax, x, y, w, h, title, body='', ec=BLUE, fc='white', tsize=8, bsize=7.5, tcol=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.2,rounding_size=0.8',
                                fc=fc, ec=ec, lw=0.9))
    if body:
        ax.text(x + w / 2, y + h - 3.6, title, ha='center', va='center', fontsize=tsize, color=tcol or ec)
        ax.text(x + w / 2, y + (h - 6.0) / 2, body, ha='center', va='center', fontsize=bsize,
                color=DARK, linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha='center', va='center', fontsize=tsize, color=tcol or ec,
                linespacing=1.25)

def arrow(ax, p, q, col=DARK, ls='-'):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=7, lw=0.8, color=col, linestyle=ls))

def save(fig, name):
    fig.savefig(OUT + name + '.pdf', bbox_inches='tight')
    fig.savefig(OUT + name + '.png', dpi=400, bbox_inches='tight')
    print(name, render_check(fig, bbox_inches='tight')); plt.close(fig)

# ============================================================ exact checks behind the text
# D3-S1 on the executable demonstration: worlds (x, z), required answer z.
worlds = list(product((0, 1), repeat=2))
answer = lambda w: w[1]
def certify(observe, ws=worlds, ans=answer):
    seen = {}
    for w in ws:
        v, k = ans(w), observe(w)
        if k in seen and seen[k][0] != v:
            return False, (seen[k][1], w)
        seen[k] = (v, w)
    return True, {k: v for k, (v, _) in seen.items()}
ok_c, wit = certify(lambda w: w[0]); ok_r, dec = certify(lambda w: w)
assert not ok_c and wit == ((0, 0), (0, 1)) and ok_r and len(dec) == 4

# Section 3.1 example: o = x, x+ = x xor (u z), z+ = z; refinement gives four classes in one step.
def refine(W, o, ops):
    R = {(a, b) for a in W for b in W if o(a) == o(b)}; steps = 0
    while True:
        Rn = {(a, b) for (a, b) in R if all((F(a), F(b)) in R for F in ops)}
        if Rn == R: return R, steps
        R, steps = Rn, steps + 1
ops = [lambda w, u=u: (w[0] ^ (u & w[1]), w[1]) for u in (0, 1)]
Rinf, steps = refine(worlds, lambda w: w[0], ops)
classes = {frozenset(b for b in worlds if (a, b) in Rinf) for a in worlds}
assert len(classes) == 4 and steps == 1
assert [ops[1](w)[0] for w in ((0, 0), (0, 1))] == [0, 1]      # witness word (1)
assert 27 ** 2 * 2 ** 3 == 5832 and 5832 * 3 == 17496            # 3-state, 2-operation models; pairs

# Section 3.2 example: radius (1/2) max_s (M_s - m_s); tolerance eta = 0.015.
E = lambda groups: max(max(g) - min(g) for g in groups) / 2
assert round(E([(0.01, 0.03), (0.07, 0.09)]), 10) == 0.01 and round(E([(0.01, 0.09), (0.03, 0.07)]), 10) == 0.04
assert E([(0.01, 0.03), (0.07, 0.09)]) <= 0.015 < E([(0.01, 0.09), (0.03, 0.07)])

# Section 4, UC21-R: P = [s1 = s0], R = [n = 1 and rq = 1]; glued sections give not P and not R.
g = dict(a='valid', m='in-force', s0='v0', c=1, s1='v1', n=0, rq=0)
P, R = g['s1'] == g['s0'], g['n'] == 1 and g['rq'] == 1
assert not P and not R and not (P or R)
assert not (False or (1 == 1 and 0 == 1))                        # intermediate control n=1, rq=0
assert (False or (1 == 1 and 1 == 1))                            # UC21-R': R = 1 restores admissibility

# D3-R1 illustration: the summary identifies each pair k but not its member b; the response is b.
W6 = [(k, b) for k in (1, 2, 3) for b in (0, 1)]
o6 = lambda w: w[0]; r6 = lambda w: w[1]
Q = {1: lambda w: w[1] if w[0] in (1, 2) else 0, 2: lambda w: w[1] if w[0] in (2, 3) else 0}
Upairs = {(a, b) for a in W6 for b in W6 if a < b and o6(a) == o6(b) and r6(a) != r6(b)}
U = {a[0] for a, b in Upairs}
assert len(Upairs) == 3 and U == {1, 2, 3}
D = {i: {a[0] for a, b in Upairs if Q[i](a) != Q[i](b)} for i in Q}
assert D == {1: {1, 2}, 2: {2, 3}}
subsets = [(), (1,), (2,), (1, 2)]
cover = {}
for J in subsets:
    suff, _ = certify(lambda w, J=J: (o6(w),) + tuple(Q[i](w) for i in J), W6, r6)
    unc = U - set().union(set(), *[D[i] for i in J])
    assert suff == (not unc)                                     # D3-R1: sufficient iff covered
    cover[J] = sorted(unc)
assert cover == {(): [1, 2, 3], (1,): [3], (2,): [1], (1, 2): []}

# QAVA example: marginals 0.1 and 0.1; Frechet bounds [0, 0.1]; independence 0.01.
p1 = p2 = 0.1
lo, hi = max(0.0, p1 + p2 - 1), min(p1, p2)
assert (lo, hi) == (0.0, 0.1) and round(p1 * p2, 12) == 0.01
rho = np.linspace(-p1 / (1 - p1), 1, 400)                        # exchangeable Bernoulli correlation range
joint = p1 * p2 + rho * p1 * (1 - p1)
assert abs(joint[0] - lo) < 1e-12 and abs(joint[-1] - hi) < 1e-12
print('checks ok')

# ============================================================ Figure 1 (schematic, Section 1)
fig, ax = plt.subplots(figsize=(6.4, 2.2))
ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, 36)
items = [('1. Authorization', 'reference state $v_0$\nvalid mandate and attestation', BLUE, 'white'),
         ('2. State change', 'new state $v_1$\nthe change is recorded', BLUE, 'white'),
         ('3. Pending execution', 'is the same repair\nstill justified?', VERM, LVERM)]
w, gap, x0, y0, h = 29.0, 6.0, 1.0, 15.0, 16.0
xs = [x0 + k * (w + gap) for k in range(3)]
for k, (x, (t, b, ec, fc)) in enumerate(zip(xs, items)):
    box(ax, x, y0, w, h, t, b, ec=ec, fc=fc)
    if k < 2: arrow(ax, (x + w + 0.5, y0 + h / 2), (x + w + gap - 0.5, y0 + h / 2))
ax.plot([x0 + 2, xs[2] + w - 2], [7.5, 7.5], color=GREY, lw=0.8)
for x, lab, col in zip(xs, ['authorize on $v_0$', 'observe $v_1$', 'requalify its use'], [BLUE, BLUE, VERM]):
    ax.add_patch(Circle((x + w / 2, 7.5), 0.9, color=col, zorder=3))
    ax.text(x + w / 2, 3.6, lab, ha='center', va='center', fontsize=7.5, color=DARK)
save(fig, 'P1_fig1')

# ============================================================ Figure 2 (D3-S1 on the demonstration)
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.6))
for ax, title, observe, ok in ((axes[0], r'(a) summary $o=x$: insufficient', lambda w: (w[0],), ok_c),
                               (axes[1], r'(b) summary $o=(x,z)$: sufficient', lambda w: w, ok_r)):
    ax.set_axis_off(); ax.set_xlim(0, 100); ax.set_ylim(-7, 50)
    ax.text(0, 49, title, fontsize=8, color=DARK, va='top')
    for lab, xx in (('state $(x,z)$', 12), ('summary', 50), ('response $r=z$', 88)):
        ax.text(xx, 41, lab, ha='center', fontsize=7.5, color=GREY)
    keys = sorted({observe(w) for w in worlds})
    ky = {k: 33 - i * (30 / max(1, len(keys) - 1)) if len(keys) > 1 else 18 for i, k in enumerate(keys)}
    if len(keys) == 2: ky = {keys[0]: 28.25, keys[1]: 9.25}
    else: ky = {k: 33 - i * 9.5 for i, k in enumerate(keys)}
    for i, wv in enumerate(worlds):
        y = 33 - i * 9.5
        hit = (not ok) and wv in wit
        ax.add_patch(FancyBboxPatch((3, y - 3), 18, 6, boxstyle='round,pad=0.2,rounding_size=0.8',
                                    fc=LVERM if hit else 'white', ec=VERM if hit else BLUE, lw=0.8))
        ax.text(12, y, f'({wv[0]},{wv[1]})', ha='center', va='center', fontsize=8, color=DARK)
        k = observe(wv)
        arrow(ax, (21.8, y), (40.5, ky[k]), col=VERM if hit else GREY)
        ax.add_patch(FancyBboxPatch((79, y - 3), 18, 6, boxstyle='round,pad=0.2,rounding_size=0.8',
                                    fc='white', ec=GREEN, lw=0.8))
        ax.text(88, y, f'{answer(wv)}', ha='center', va='center', fontsize=8, color=DARK)
    for k in keys:
        lab = 'x=' + str(k[0]) if len(k) == 1 else f'({k[0]},{k[1]})'
        ax.add_patch(FancyBboxPatch((41, ky[k] - 3), 18, 6, boxstyle='round,pad=0.2,rounding_size=0.8',
                                    fc=LBLUE, ec=BLUE, lw=0.8))
        ax.text(50, ky[k], '$' + lab.replace('x=', 'x{=}') + '$', ha='center', va='center', fontsize=8, color=DARK)
    if not ok:
        ax.text(50, -6, 'witness pair (0,0), (0,1): same summary, responses 0 and 1',
                ha='center', fontsize=7, color=VERM)
    else:
        ax.text(50, -6, 'decoder $d$ exists: each summary value has one response',
                ha='center', fontsize=7, color=GREEN)
save(fig, 'P1_fig2')

# ============================================================ Figure 3 (D3-C2 schematic)
fig, ax = plt.subplots(figsize=(6.4, 2.4))
ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, 40)
for xx, lab in ((15, 'representation'), (50, r'initial question $r_0$'), (85, r'new question $r_1$')):
    ax.text(xx, 38, lab, ha='center', va='center', fontsize=7.5, color=GREY)
rows = [(21, r'reduced summary $Z_C$', 'discards the trace', 'answers $r_0$',
         'cannot distinguish', 'if the required\ninformation was lost', ORANGE, '#fdf3dd'),
        (3, r'preserved support $Z_M$', 'retains the distinction', 'same capacity for $r_0$',
         'can distinguish', r'if $r_1$ factors through $Z_M$', GREEN, LGREEN)]
for y, t, b, mid, rt, rb, ec, fc in rows:
    box(ax, 1, y, 28, 13, t, b, ec=BLUE)
    box(ax, 38, y + 2, 24, 9, mid, ec=BLUE, tsize=7.5, tcol=DARK)
    box(ax, 71, y, 29, 13, rt, rb, ec=ec, fc=fc, tcol=DARK)
    arrow(ax, (29.5, y + 6.5), (37.5, y + 6.5)); arrow(ax, (62.5, y + 6.5), (70.5, y + 6.5))
save(fig, 'P1_fig3')

# ============================================================ Figure 4 (D3-R1 coverage)
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.5), gridspec_kw=dict(width_ratios=[1.25, 1]))
ax = axes[0]; ax.set_axis_off(); ax.set_xlim(0, 100); ax.set_ylim(-4, 50)
ax.text(0, 49, r'(a) conflicting pairs $U$ and eligible queries', fontsize=8, color=DARK, va='top')
py = {1: 34, 2: 20, 3: 6}
for k, y in py.items():
    for dx, sfx in ((0, ''), (16, "'")):
        ax.add_patch(Circle((8 + dx, y), 4.2, fc='white', ec=VERM, lw=0.9))
        ax.text(8 + dx, y, f'$w_{k}{sfx}$', ha='center', va='center', fontsize=7.5, color=DARK)
    ax.plot([12.4, 19.6], [y, y], ls=(0, (2, 1.5)), color=VERM, lw=0.9)
qy = {1: 30, 2: 10}
for i, y in qy.items():
    ax.add_patch(FancyBboxPatch((72, y - 4), 20, 8, boxstyle='round,pad=0.2,rounding_size=0.8',
                                fc=LBLUE, ec=BLUE, lw=0.9))
    ax.text(82, y, f'$Q_{i}$', ha='center', va='center', fontsize=8.5, color=DARK)
    for k in sorted(D[i]):
        ax.plot([71.5, 29], [y, py[k]], color=BLUE, lw=0.8)
ax.text(46, -3, r'$D_1=\{1,2\}$, $D_2=\{2,3\}$', ha='center', fontsize=7.5, color=DARK)
ax = axes[1]
labs = [r'$\varnothing$', r'$\{Q_1\}$', r'$\{Q_2\}$', r'$\{Q_1,Q_2\}$']
vals = [len(cover[J]) for J in subsets]
cols = [VERM if v else GREEN for v in vals]
ax.bar(range(4), vals, color=cols, width=0.6)
ax.set_xticks(range(4)); ax.set_xticklabels(labs)
ax.set_yticks([0, 1, 2, 3]); ax.set_ylim(0, 3.6); ax.margins(x=0.06)
ax.set_ylabel('uncovered pairs'); ax.set_xlabel('selected sources $J$')
for x, J in enumerate(subsets):
    ax.text(x, len(cover[J]) + 0.12, 'sufficient' if not cover[J] else ('pair ' if len(cover[J]) == 1 else 'pairs ') + ','.join(map(str, cover[J])),
            ha='center', fontsize=7, color=DARK)
ax.set_title('(b) coverage condition', loc='left', fontsize=8)
fig.tight_layout(w_pad=1.5)
save(fig, 'P1_fig4')

# ============================================================ Figure 5 (QAVA marginals)
fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.45), gridspec_kw=dict(width_ratios=[1, 1]))
ax = axes[0]
ax.set_ylim(0, 1); ax.set_yticks([]); ax.spines['left'].set_visible(False)
ax.hlines(0.45, lo, hi, color=BLUE, lw=3)
for v in (lo, hi): ax.vlines(v, 0.36, 0.54, color=BLUE, lw=1.2)
ax.plot([p1 * p2], [0.45], 'o', color=VERM, ms=5, zorder=3)
ax.annotate('independence\n0.01', (p1 * p2, 0.45), (0.035, 0.78), fontsize=7.5, color=VERM,
            arrowprops=dict(arrowstyle='-', lw=0.6, color=VERM), ha='left', va='center')
ax.text(0.05, 0.2, 'compatible with both\nmarginals: [0, 0.1]', ha='center', fontsize=7.5, color=BLUE)
ax.set_xlim(-0.005, 0.105); ax.set_xticks([0, 0.01, 0.05, 0.1])
ax.set_xticklabels(['0', '0.01', '0.05', '0.1'])
ax.set_xlabel(r'joint failure probability $P(F_1\wedge F_2)$')
ax.set_title(r'(a) same marginals $P(F_1)=P(F_2)=0.1$', loc='left', fontsize=8)
ax = axes[1]
ax.plot(rho, joint, color=BLUE)
ax.plot([0], [p1 * p2], 'o', color=VERM, ms=4.5, zorder=3)
ax.axhline(lo, color=GREY, lw=0.6, ls=':'); ax.axhline(hi, color=GREY, lw=0.6, ls=':')
ax.set_xlabel(r'correlation $\rho$ of the failure indicators')
ax.set_ylabel(r'$P(F_1\wedge F_2)$')
ax.set_xlim(-0.16, 1.04); ax.set_ylim(-0.006, 0.108)
ax.set_xticks([-1 / 9, 0, 0.5, 1]); ax.set_xticklabels([r'$-\frac{1}{9}$', '0', '0.5', '1'])
ax.set_title('(b) the dependence the summary omits', loc='left', fontsize=8)
fig.tight_layout(w_pad=2.0)
save(fig, 'P1_fig5')

# ============================================================ Figure 6 (R2 -> freeze -> R3)
fig, ax = plt.subplots(figsize=(6.4, 2.55))
ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, 42)
stages = [('R2: repaired case', BLUE, 'white'), ('freeze capacities', BLUE, LBLUE), ('R3: new context', VERM, LVERM)]
w, gap, x0, y0, h = 28.0, 6.5, 1.0, 31.0, 8.0
xs = [x0 + k * (w + gap) for k in range(3)]
for k, (x, (t, ec, fc)) in enumerate(zip(xs, stages)):
    box(ax, x, y0, w, h, t, ec=ec, fc=fc, tcol=DARK)
    if k < 2: arrow(ax, (x + w + 0.6, y0 + h / 2), (x + w + gap - 0.6, y0 + h / 2))
xf = xs[1] + w / 2
ax.plot([xf, xf], [6.5, y0 - 0.8], ls=(0, (2, 2)), color=GREY, lw=0.8)
ax.text(4, 25.5, 'Before the change', fontsize=8, color=BLUE)
ax.text(4, 12.5, 'general mechanism installed\nsources, permissions and rules fixed\npreparation included in cost',
        fontsize=7.5, color=DARK, linespacing=1.4)
ax.text(xf + 4, 25.5, 'During operation', fontsize=8, color=VERM)
ax.text(xf + 4, 12.5, 'legitimate evidence available\nrecognition and directed review\ncontinuity and cost observed',
        fontsize=7.5, color=DARK, linespacing=1.4)
ax.text(1, 1.5, 'Preparation after learning R3 opens a new preparation phase and cost record.',
        fontsize=7.5, color=GREEN)
save(fig, 'P1_fig6')
