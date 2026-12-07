# Journal-style figures for P4 (Adaptive requalification of quantum assessment, v0.18).
# Figures 1 and 3 are computed from the article's own numbers; asserts check every value they show and the
# worked numbers of Sections 4.1-4.3 (defects, corrected bound, renewal window, joint schedule).
# Figures 2 and 4-7 are schematics with the author's labels.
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
p1 = p2 = Fr(1, 10)
lo, hi = max(Fr(0), p1 + p2 - 1), min(p1, p2)
assert (lo, hi, p1 * p2) == (0, Fr(1, 10), Fr(1, 100)) and Fr(3, 100) <= Fr(5, 100) < hi

q0, q1, T = Fr(1, 200), Fr(3, 500), 10                          # 0.005 and 0.006
R = lambda q, t: 1 - (1 - q) ** t
assert abs(float(R(q0, 10)) - 0.0488898695342281) < 1e-15 and R(q0, 10) <= Fr(4889, 100000)
# A4-R3 absorbing example: scalar form of the defects for the two-state absorbing chain.
def Wt(t): return 1 - (1 - q0) ** (T - t)                         # W_t = F + Wt(t)(I - F); value on the live state
eps = [max(Fr(0), (Wt(t + 1) + (1 - Wt(t + 1)) * q1) - Wt(t)) for t in range(T)]   # one-step defect on the live state
assert eps == [(q1 - q0) * (1 - q0) ** (T - t - 1) for t in range(T)]
S = sum(eps); corrected = R(q0, 10) + S
assert abs(float(S) - 0.00977797390684562) < 1e-15 and abs(float(corrected) - 0.0586678434410738) < 1e-15
assert abs(float(R(q1, 10)) - 0.0584056497897878) < 1e-15 and R(q1, 10) <= corrected <= Fr(6, 100)
# A4-R4 window: beta0 = 1 - 0.995^10, L = 0.0001 * sum 0.995^j, tau = 0.06, latency 2
beta0 = R(q0, 10); L = Fr(1, 10000) * sum((1 - q0) ** j for j in range(10)); tau, ell = Fr(6, 100), Fr(2)
H = (tau - beta0) / L
assert round(float(beta0), 8) == 0.04888987 and round(float(L), 10) == 0.0009777974
assert round(float(H), 5) == 11.36241 and round(float(H - ell), 6) == 9.362406
assert beta0 + L * (9 + ell) <= tau < beta0 + L * (10 + ell)
assert L * 10 == S                                                # same geometric sum as the defects
# Section 4.3: two 2-minute renewals, one person, deadline 10
def feasible(avail_from, jobs=2, dur=2, deadline=10):
    starts = range(avail_from, deadline - dur + 1)
    return any(all(a + dur <= b or b + dur <= a for a, b in [(x, y)]) for x, y in product(starts, repeat=2)) if jobs == 2 else True
assert feasible(6) and not feasible(8) and 8 + 2 <= 10              # each alone can start at 8
# A4-R2: unitary conjugation preserves the bound (numeric check on a 2-level example)
rng = np.random.default_rng(0)
Qm, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
W0 = np.diag([0.0, 0.3]); rho = np.array([[0.7, 0.2], [0.2, 0.3]])
assert abs(np.trace(Qm @ W0 @ Qm.conj().T @ Qm @ rho @ Qm.conj().T) - np.trace(W0 @ rho)) < 1e-12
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

# ============================================================ Figure 1: joint risk ranges
fig, ax = plt.subplots(figsize=(5.6, 1.9))
ax.hlines(1, float(lo), float(hi), color=ORANGE, lw=5)
ax.plot([float(p1 * p2)], [1], 'o', color=BLUE, ms=6, zorder=3)
ax.hlines(0, 0, 0.03, color=GREEN, lw=5); ax.plot([0.03], [0], 'o', color=GREEN, ms=6, zorder=3)
ax.axvline(0.05, color=VERM, lw=0.9, ls=(0, (3, 2)))
ax.text(0.0505, 1.45, r'threshold $\tau=0.05$', fontsize=7.5, color=VERM, va='center')
ax.text(0.011, 1.3, 'independence 0.01', fontsize=7.5, color=BLUE, va='bottom')
ax.set_yticks([1, 0]); ax.set_yticklabels(['marginals alone:\nadmissible joint range', 'qualified evidence:\njoint bound $\\leq 0.03$'])
ax.set_ylim(-0.6, 1.7); ax.set_xlim(-0.003, 0.104)
ax.set_xticks([0, 0.01, 0.03, 0.05, 0.1]); ax.set_xticklabels(['0', '0.01', '0.03', '0.05', '0.10'])
ax.set_xlabel('joint failure probability'); ax.tick_params(axis='y', length=0); ax.spines['left'].set_visible(False)
save(fig, 'P4_fig1')

# ============================================================ Figure 2: four objects
fig, ax = canvas(2.3, 38)
box(ax, 1, 21, 45, 14, 'Receiving contract $K$', 'operation, question and authority\nprecision, tolerance and deadline', ec=GREEN, fc=LGREEN)
box(ax, 55, 21, 45, 14, 'Model $M$', 'dependencies, states and evolution\nfailure $F$ and horizon $T$')
box(ax, 55, 2, 45, 14, 'Computational artifact $A$', 'preparation, oracle or Hamiltonian\naccess, circuit and parameters')
box(ax, 1, 2, 45, 14, 'Certificate $W$', 'guarantee and validity conditions\ncovered problem version')
arrow(ax, (46.5, 28), (54.5, 28)); arrow(ax, (77.5, 20.5), (77.5, 16.5)); arrow(ax, (54.5, 9), (46.5, 9)); arrow(ax, (23.5, 16.5), (23.5, 20.5))
save(fig, 'P4_fig2')

# ============================================================ Figure 3: analytical reference 1 - 0.995^T
fig, ax = plt.subplots(figsize=(5.0, 2.4))
Ts = np.arange(0, 11); vals = [float(R(q0, int(t))) for t in Ts]
ax.plot(Ts, vals, '-o', color=GREEN, ms=3.5, lw=1.2)
ax.annotate(r'$R_{10}\leq 0.04889$ (rounded up)', (10, vals[-1]), (4.2, 0.046), fontsize=7.5, color=GREEN,
            arrowprops=dict(arrowstyle='-', lw=0.6, color=GREEN), va='center')
ax.set_xlabel('horizon $T$ (steps)'); ax.set_ylabel('bound $R_T$')
ax.set_xticks(range(0, 11)); ax.set_ylim(-0.002, 0.052); ax.set_xlim(-0.3, 10.4)
save(fig, 'P4_fig3')

# ============================================================ Figure 4: two positive routes
fig, ax = canvas(2.3, 38)
ax.add_patch(Ellipse((24, 20), 44, 26, fc=LBLUE, ec=BLUE, lw=0.9))
ax.add_patch(Ellipse((25, 17), 22, 12, fc=LGREEN, ec=GREEN, lw=0.9))
ax.text(24, 29.5, r'$C_{\mathrm{previous}}$', ha='center', fontsize=8.5, color=BLUE)
ax.text(25, 17, r'$C_{\mathrm{new}}$', ha='center', va='center', fontsize=8.5, color=GREEN)
ax.text(24, 36, 'Problem restriction', ha='center', fontsize=8, family=BOLD, color=DARK)
ax.text(24, 2.5, 'same $F$ and $T$; covered evolutions\nthe bound does not increase', ha='center', fontsize=7.5, color=DARK, linespacing=1.3)
ax.text(78, 36, 'Faithful unitary re-expression', ha='center', fontsize=8, family=BOLD, color=DARK)
box(ax, 57, 12, 16, 16, r'$\rho,\ F,\ W$' + '\nand channels $\\Phi$', ec=BLUE, center=True, ts=8)
box(ax, 83, 12, 17, 16, r'$V\rho V^\dagger,\ VFV^\dagger$' + '\n' + r'$VWV^\dagger$', ec=GREEN, fc=LGREEN, center=True, ts=8)
arrow(ax, (73.6, 20), (82.4, 20)); ax.text(78, 22, '$V$', ha='center', fontsize=8.5, color=GREEN)
ax.text(78, 2.5, 'same problem and horizon\nthe bound is preserved', ha='center', fontsize=7.5, color=DARK, linespacing=1.3)
save(fig, 'P4_fig4')

# ============================================================ Figure 5: selective continuity
fig, ax = canvas(2.0, 32)
for x, lab in ((15, 'evidence'), (50, 'model / certificate'), (85, 'receiving use')):
    ax.text(x, 30, lab, ha='center', fontsize=7.5, color=GREY)
rows = [(16, ['new dependency\naffected relation', 'review obligations\nrevalidate or rebuild', 'new conclusion\nfor this branch'], VERM, LVERM),
        (2, ['preserved basis\nno material change', 'applicable guarantee\nverified reuse', 'continuity\nsupported'], GREEN, LGREEN)]
for y, labs, ec, fc in rows:
    for kx, lab in enumerate(labs):
        x = 1 + kx * 35
        box(ax, x, y, 29, 10, lab, ec=ec, fc=fc, center=True, ts=7.5)
        if kx < 2: arrow(ax, (x + 29.6, y + 5), (x + 34.4, y + 5), col=ec)
save(fig, 'P4_fig5')

# ============================================================ Figure 6: protocol
fig, ax = canvas(2.4, 40)
for kx, (lab, ec, fc) in enumerate([('R2: documented tie', BLUE, 'white'), ('freeze rules and resources', BLUE, LBLUE), ('R3: unprepared change', VERM, LVERM)]):
    x = 1 + kx * 34; box(ax, x, 31, 31, 7, lab, ec=ec, fc=fc, center=True, ts=7.5)
    if kx < 2: arrow(ax, (x + 31.5, 34.5), (x + 33.5, 34.5))
ax.text(1, 27.5, 'Changes requiring review', fontsize=7.5, color=GREY)
for kx, (c, lab) in enumerate([('T1', 'dependency between sources'), ('T2', 'selective update'), ('T3', 'new receiving question')]):
    box(ax, 1 + kx * 34, 15, 31, 10, c, lab, ec=VERM, fc=LVERM)
ax.text(1, 11.5, 'Controls that must preserve value', fontsize=7.5, color=GREY)
box(ax, 1, 0.5, 48, 9, 'CP1: preservable guarantee', 'proven restriction or transport', ec=GREEN, fc=LGREEN)
box(ax, 52, 0.5, 48, 9, 'CP2: same computation', 'statistical precision and coverage', ec=GREEN, fc=LGREEN)
save(fig, 'P4_fig6')

# ============================================================ Figure 7: three verifications
fig, ax = canvas(2.1, 34)
ver = [('Robust certificate', 'over all admitted states / channels\nbound and policy tolerance', GREEN, LGREEN),
       ('Fixed computation', 'QAE / classical comparator, same problem\nerror, confidence and total cost', BLUE, 'white'),
       ('Prospective warning', 'signals available before the cutoff\nuseful advance, false alarms and utility', BLUE, 'white')]
for kx, (t, b, ec, fc) in enumerate(ver):
    y = 23 - kx * 11
    ax.add_patch(FancyBboxPatch((1, y), 99, 9.4, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.8))
    ax.text(3, y + 4.7, t, fontsize=8, color=DARK, family=BOLD, va='center')
    ax.plot([36, 36], [y + 1.2, y + 8.2], color=GREY, lw=0.6)
    ax.text(39, y + 4.7, b, fontsize=7.5, color=DARK, va='center', linespacing=1.3)
ax.set_ylim(-4, 34); ax.text(1, -3, 'The contract links all three questions; one test does not replace the others.', fontsize=7.5, color=GREEN)
save(fig, 'P4_fig7')
