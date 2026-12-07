# Journal-style figures for A4-S1 (UC21 supplement to Paper 4, v0.12).
# Figure 3 is computed from the admissibility predicate A; asserts re-check Proposition 1 (unique gluing, A=false),
# the UC21-R' variant, Proposition 2 (identical collapse vectors) and the Appendix A.2 enumeration (48 / 12 / 8 / 4).
# Figures 1, 2 and 4-6 are schematics with the author's labels.
import os
from fractions import Fraction as Fr
from itertools import product
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse

_HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
if 'apply_figure_style' not in globals():          # stand-ins when the Claude figure helpers are absent
    apply_figure_style = lambda **k: None
    render_check = lambda *a, **k: {}
OUT = _HERE + '/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
BOLD = ['cmb10', 'DejaVu Serif']
mpl.rcParams.update({'font.family': ['cmr10', 'DejaVu Serif'], 'mathtext.fontset': 'cm',
                     'axes.unicode_minus': False, 'pdf.fonttype': 42, 'axes.formatter.use_mathtext': True})
BLUE, VERM, GREY, DARK, GREEN, ORANGE = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73', '#E69F00'
LBLUE, LVERM, LGREEN = '#e6f1f8', '#fbe9df', '#e3f4ee'

# ============================================================ exact checks behind the text
# order (a, m, s0, c, s1, n, r_q); valid / in-force / v1 = 1
coherent = lambda s: s[3] == (s[2] != s[4]) and s[6] <= s[5]
A = lambda s: bool(s[0] and s[1] and (s[2] == s[4] or (s[5] and s[6])))
states = [s for s in product((0, 1), repeat=7) if coherent(s)]
auth = [s for s in states if s[0] and s[1]]
adm = [s for s in states if A(s)]
obst = [s for s in auth if not A(s)]
assert (len(states), len(auth), len(adm), len(obst)) == (48, 12, 8, 4)
assert all(s[2] != s[4] and (s[5], s[6]) in {(0, 0), (1, 0)} for s in obst)
C1, C2, C3 = (0, 1, 2), (3, 2, 4), (5, 6, 4, 1)                       # {a,m,s0}, {c,s0,s1}, {n,r_q,s1,m}
assert set(C1) & set(C2) == {2} and set(C2) & set(C3) == {4} and set(C1) & set(C3) == {1}
assert not (set(C1) & set(C2) & set(C3)) and set(C1) | set(C2) | set(C3) == set(range(7))
sec = lambda g, C: tuple(g[i] for i in C)
s1, s2, s3 = (1, 1, 0), (1, 0, 1), (0, 0, 1, 1)                       # sigma_1, sigma_2, sigma_3
glue = [g for g in product((0, 1), repeat=7) if (sec(g, C1), sec(g, C2), sec(g, C3)) == (s1, s2, s3)]
assert glue == [(1, 1, 0, 1, 1, 0, 0)] and coherent(glue[0]) and not A(glue[0])          # Proposition 1
s3p = (1, 1, 1, 1)
gp = [g for g in product((0, 1), repeat=7) if (sec(g, C1), sec(g, C2), sec(g, C3)) == (s1, s2, s3p)]
assert gp == [(1, 1, 0, 1, 1, 1, 1)] and A(gp[0])                                        # UC21-R'
pi3 = lambda sig: 'PASS' if sig[3] == 1 else 'FAIL'                                       # PASS iff m = in-force
assert pi3(s3) == pi3(s3p) == 'PASS'                                                      # Proposition 2
# the four controls of Figure 3 (a = m = 1, s0 = v0)
controls = [('No change\nof basis', 0, 0, 0), ('Change\nwithout signal', 1, 0, 0),
            ('Signal without\nrequalification', 1, 1, 0), ('Review\ncompleted', 1, 1, 1)]
ctl = [(lab, s1_, n, rq, A((1, 1, 0, int(s1_ != 0), s1_, n, rq))) for lab, s1_, n, rq in controls]
assert [c[4] for c in ctl] == [True, False, False, True]
assert all(coherent((1, 1, 0, int(s != 0), s, n, rq)) for _, s, n, rq in controls)
print('checks ok')

def box(ax, x, y, w, h, title, body='', ec=BLUE, fc='white', ts=8, bs=7.5, tc=DARK, center=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.9))
    if center:
        ax.text(x + w / 2, y + h / 2, title, ha='center', va='center', fontsize=ts, color=tc, family=BOLD, linespacing=1.3); return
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

# ============================================================ Figure 1: controls green, premise changes
fig, ax = canvas(2.0, 34)
box(ax, 1, 17, 30, 14, 'Authorization', 'reference basis: $v_0$\nvalid attestation and mandate', bs=7)
box(ax, 35.5, 17, 30, 14, 'Context change', 'the dependency moves to $v_1$\nthe origin records the change', ec=VERM, fc=LVERM, bs=7)
box(ax, 70, 17, 30, 14, 'Receiving execution', 'is the basis preserved?\nwas the review completed?', ec=VERM, fc=LVERM, bs=7)
arrow(ax, (31.6, 24), (34.9, 24)); arrow(ax, (66.1, 24), (69.4, 24))
box(ax, 12, 1.5, 77, 10, 'Additional work: relate the change to the conclusion\nand requalify the operation within its useful window.', ec=GREEN, fc=LGREEN, center=True, ts=8, tc=GREEN)
save(fig, 'A4S1_fig1')

# ============================================================ Figure 2: contexts and overlaps
fig, ax = canvas(2.1, 36)
for kx, (t, b) in enumerate([('$C_1$: authorization', '$a,\\ m,\\ s_0$\nattestation, mandate, basis'),
                             ('$C_2$: dependency', '$c,\\ s_0,\\ s_1$\nchange and versions'),
                             ('$C_3$: execution', '$n,\\ r_q,\\ s_1,\\ m$\nsignal and review')]):
    box(ax, 1 + kx * 34.5, 16, 30, 14, t, b)
for x0, x1, lab in ((31.2, 35.3, '$s_0$'), (65.7, 69.8, '$s_1$')):
    ax.plot([x0, x1], [25, 25], color=BLUE, lw=1.1); ax.text((x0 + x1) / 2, 31.5, lab, ha='center', fontsize=8.5, color=BLUE)
ax.plot([16, 16, 85, 85], [15.4, 9.5, 9.5, 15.4], color=BLUE, lw=1.1); ax.text(50.5, 10.6, '$m$', ha='center', fontsize=8.5, color=BLUE)
ax.text(1, 2, '$s_1$ is the actual state; inclusion in $C_3$ does not mean the receiver already knows it.', fontsize=7.5, color=GREEN)
save(fig, 'A4S1_fig2')

# ============================================================ Figure 3: four controls (computed from A)
fig, ax = canvas(2.5, 44)
rows = [('state $s_1$', lambda c: '$v_1$' if c[1] else '$v_0$'), ('signal $n$', lambda c: str(c[2])),
        ('review $r_q$', lambda c: str(c[3])), ('admissible $A$', lambda c: 'YES' if c[4] else 'NO')]
for kx, c in enumerate(ctl):
    x = 23 + kx * 19.5; ok = c[4]
    ax.add_patch(FancyBboxPatch((x, 4), 16, 37.5, boxstyle='round,pad=0.2,rounding_size=0.8',
                                fc=LGREEN if ok else LVERM, ec=GREEN if ok else VERM, lw=0.8))
    ax.text(x + 8, 38.5, c[0], ha='center', va='top', fontsize=7.5, family=BOLD, color=DARK, linespacing=1.25)
    for ky, (lab, f) in enumerate(rows):
        y = 27 - ky * 6.6
        last = ky == 3
        ax.text(x + 8, y, f(c), ha='center', va='center', fontsize=8.5 if last else 8,
                family=BOLD if last else None, color=(GREEN if ok else VERM) if last else DARK)
for ky, (lab, _) in enumerate(rows):
    ax.text(1, 27 - ky * 6.6, lab, va='center', fontsize=8, color=DARK)
ax.text(1, 0, 'Recovery retains the new state: it restores justification for its use.', fontsize=7.5, color=GREEN)
save(fig, 'A4S1_fig3')

# ============================================================ Figure 4: summary loses a distinction
fig, ax = canvas(2.2, 36)
box(ax, 1, 21, 30, 12, "UC21-R", 'change; review pending\noperation unjustified', ec=VERM, fc=LVERM)
box(ax, 1, 5, 30, 12, "UC21-R$'$", 'change; review completed\noperation justified', ec=GREEN, fc=LGREEN)
box(ax, 38, 12, 25, 12, 'same local vector\nPASS / PASS / PASS', ec=BLUE, fc=LBLUE, center=True)
box(ax, 70, 12, 30, 12, 'Sufficient interface', 'preserves version, signal\nand applicable review', ec=GREEN, fc=LGREEN)
arrow(ax, (31.6, 25), (37.4, 20)); arrow(ax, (31.6, 13), (37.4, 16)); arrow(ax, (63.6, 18), (69.4, 18))
ax.text(1, 0.3, 'An aggregate of the lost vector cannot reconstruct that distinction.', fontsize=7.5, color=GREEN)
save(fig, 'A4S1_fig4')

# ============================================================ Figure 5: direct certificate and cohomological route
fig, ax = canvas(1.9, 32)
box(ax, 1, 8, 47, 19, 'Current certificate', 'sections and overlaps\nunique gluing $g$\nmaterial clause violated\npositive control restored', ec=GREEN, fc=LGREEN)
box(ax, 53, 8, 47, 19, 'Cohomological development', 'support and Abelian module\nrestrictions and relative complex\ncompute the obstruction\ncorrespondence with the operation')
ax.text(1, 0.5, 'The admissibility proof is checked without assuming an uncomputed invariant.', fontsize=7.5, color=GREEN)
save(fig, 'A4S1_fig5')

# ============================================================ Figure 6: R2 -> freeze -> R3
fig, ax = canvas(2.3, 38)
for kx, (lab, ec, fc) in enumerate([('R2: repaired case', BLUE, 'white'), ('freeze capacities', BLUE, LBLUE), ('R3: new context', VERM, LVERM)]):
    x = 1 + kx * 34; box(ax, x, 29, 31, 7, lab, ec=ec, fc=fc, center=True, ts=8)
    if kx < 2: arrow(ax, (x + 31.5, 32.5), (x + 33.5, 32.5))
box(ax, 1, 7, 47, 16, 'Prior preparation', 'general mechanism, sources and permissions\nupdate rules and resources\npreparation cost recorded')
box(ax, 53, 7, 47, 16, 'Observable adaptation', 'legitimate evidence arriving later\ndirected review and continuity\nnew repair = new preparation', ec=GREEN, fc=LGREEN)
ax.text(1, 0.5, 'Pre-change capacity; adaptation and full cost throughout the trajectory.', fontsize=7.5, color=GREEN)
save(fig, 'A4S1_fig6')
