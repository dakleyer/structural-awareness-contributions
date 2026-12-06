# Journal-style figures for R3 (P7). All values are recomputed from the closed-form
# expressions / exact rational arithmetic stated in the manuscript.
import math, os
from fractions import Fraction as Fr
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

OUT = '/home/claude/work/sub/figs/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
mpl.rcParams.update({
    'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'],
    'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True,
    'axes.unicode_minus': False, 'pdf.fonttype': 42,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'lines.linewidth': 1.3,
})
BLUE, VERM, GREY, DARK, LIGHT = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#d9d9d9'
GREEN = '#009E73'

def pl(ax, s, dx=-0.14, dy=1.04):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold',
            family='DejaVu Serif', va='bottom', ha='left')

def ptitle(ax, s):
    ax.set_title(s, loc='left', fontsize=9, fontweight='normal', pad=5)

# ---------------------------------------------------------------- Figure 1
f = [Fr(6,1000), Fr(3,1000), Fr(1,1000), Fr(0)]
s = [Fr(4,1000), Fr(37,1000), Fr(149,1000), Fr(800,1000)]
pi = sum(f)
assert pi == Fr(1, 100) and sum(f) + sum(s) == 1
order = sorted(range(4), key=lambda i: -(f[i] / (f[i] + s[i])))   # posterior order
def V(A, b):
    """exact optimum of LP (2): common-prefix policy with at most one fractional cell"""
    v = Fr(0); a_s = Fr(0); load = Fr(0)
    for i in order:
        w = f[i] + s[i]
        if f[i] == 0: break
        t = Fr(1)
        if s[i] > 0: t = min(t, (A - a_s) / s[i])
        t = min(t, (b - load) / w)
        t = max(t, Fr(0))
        v += t * f[i]; a_s += t * s[i]; load += t * w
        if t < 1: break
    return v
alpha = Fr(1, 100); A = alpha * (1 - pi)
bs = np.linspace(0, 0.025, 501)
tpr = [float(V(A, Fr(b).limit_denominator(10**6)) / pi) for b in bs]
assert abs(float(V(A, Fr(1,100)) / pi) - 0.6) < 1e-12
assert V(A, Fr(2,100)) / pi == Fr(2397, 3700)
bk = Fr(303, 18500)
assert V(A, bk) / pi == Fr(2397, 3700)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.75), gridspec_kw={'width_ratios': [1.05, 1], 'wspace': 0.34})
ax1.plot(bs * 100, np.array(tpr) * 100, color=BLUE, lw=1.6, zorder=3)
ax1.plot(bs * 100, np.minimum(bs, float(alpha)) * 100, color=GREY, lw=1.1, ls=(0, (4, 2)), zorder=2)
for bx, by in [(1.0, 60.0), (float(bk) * 100, float(Fr(2397, 3700)) * 100)]:
    ax1.plot(bx, by, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
ax1.set_xlim(0, 2.5); ax1.set_ylim(0, 75)
ax1.set_xlabel(r'Alert-load budget $b$ (%)'); ax1.set_ylabel(r'Maximum sensitivity (%)')
ax1.set_xticks([0, 0.5, 1, 1.5, 2, 2.5]); ax1.set_yticks([0, 20, 40, 60])
ax1.text(0.50, 38.5, 'slope 60', rotation=0, color=BLUE, fontsize=7, ha='left', va='center')
ax1.annotate('', xy=(0.43, 25.8), xytext=(0.55, 33), arrowprops=dict(arrowstyle='-', lw=0.4, color=BLUE))
ax1.text(1.30, 60.2, 'slope 7.5', color=BLUE, fontsize=7, ha='left', va='top')
ax1.text(2.45, 67.5, r'plateau $2397/3700\approx 64.8\%$', color=BLUE, fontsize=7, ha='right', va='bottom')
ax1.text(2.45, 6.0, r'coarsened interface: $\min\{\alpha,b\}$', color=GREY, fontsize=7, ha='right', va='bottom')
ax1.annotate(r'$b=1\%$: $60\%$', xy=(1.0, 60), xytext=(1.02, 48), fontsize=7, color=DARK,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=DARK), ha='left', va='top')
ax1.annotate(r'$b=303/18500$', xy=(float(bk) * 100, 64.78), xytext=(1.75, 52), fontsize=7, color=DARK,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=DARK), ha='left', va='center')
ptitle(ax1, r'Frontier at $\mathrm{FPR}\leq 1\%$'); pl(ax1, 'a', dx=-0.2)

# panel b: operating characteristic of the refined interface
cf = np.cumsum([0] + [float(f[i]) for i in order]) / float(pi)
cs = np.cumsum([0] + [float(s[i]) for i in order]) / float(1 - pi)
ax2.plot(cs, cf, color=BLUE, lw=1.6, marker='o', ms=3, mfc='white', mec=BLUE, mew=1.0, zorder=3)
xx = np.linspace(0, 0.06, 50)
ax2.plot(xx, xx, color=GREY, lw=1.1, ls=(0, (4, 2)), zorder=1)
ax2.axvline(0.01, color=VERM, lw=0.9, zorder=1)
for bval, ls in [(0.01, '-'), (0.02, '-')]:
    fp = np.linspace(0, 0.06, 100)
    tp = (bval - 0.99 * fp) / 0.01
    ax2.plot(fp, np.clip(tp, 0, 1.3), color=DARK, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
ax2.plot(float(Fr(2, 495)), 0.6, 's', ms=4.6, color=BLUE, zorder=5)
ax2.plot(0.01, float(Fr(2397, 3700)), 'D', ms=4.4, color=BLUE, zorder=5)
ax2.set_xlim(0, 0.06); ax2.set_ylim(0, 1.04)
ax2.set_xlabel(r'False-positive rate'); ax2.set_ylabel(r'True-positive rate (sensitivity)')
ax2.set_xticks([0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06]); ax2.set_xticklabels(['0', '.01', '.02', '.03', '.04', '.05', '.06'])
ax2.text(0.0102, 0.06, r'$\alpha=1\%$', color=VERM, fontsize=7, ha='left')
ax2.text(0.0012, 1.0, r'$b=1\%$', color=DARK, fontsize=7, ha='left', va='top')
ax2.text(0.0114, 1.0, r'$b=2\%$', color=DARK, fontsize=7, ha='left', va='top')
ax2.text(0.0052, 0.575, 'A', fontsize=8, color=BLUE, ha='left', va='top')
ax2.text(0.0114, 0.625, 'P', fontsize=8, color=BLUE, ha='left', va='top')
ax2.text(0.0425, 0.94, 'B', fontsize=7, color=BLUE, ha='left', va='top')
ax2.text(0.052, 0.050, 'coarsened', fontsize=7, color=GREY, ha='right', va='bottom', rotation=0)
ptitle(ax2, 'Operating characteristic, refined interface'); pl(ax2, 'b', dx=-0.2)
for ax in (ax1, ax2):
    ax.margins(0.0)
fig.savefig(OUT + 'R3_fig1.pdf'); fig.savefig(OUT + 'R3_fig1.png', dpi=200); plt.close(fig)

# ---------------------------------------------------------------- Figure 2
p = Fr(1, 100); c = Fr(1)
def Racq(B): return min(Fr(1), Fr(1, 2) + B / (4 * p * c))
Bs = np.linspace(0, 0.025, 251)
y = [float(Racq(Fr(b).limit_denominator(10**7))) * 100 for b in Bs]
pts = [Fr(0), Fr(1, 100), Fr(16, 1000), Fr(2, 100)]
vals = [Racq(b) for b in pts]
assert [float(v) for v in vals] == [0.5, 0.75, 0.9, 1.0]
# exact per-mode accounting (as in r3.py): policy with query probability q
def modes(q):
    mass = [p, p, 1 - 2 * p]
    out = []
    for mode in (0, 1):
        alert = [(1 - q) / 2 + q * (cell == mode) if cell < 2 else Fr(0) for cell in range(3)]
        det = mass[mode] * alert[mode]
        load = sum(w * a for w, a in zip(mass, alert))
        assert load == p
        out.append(det / p)
    return out
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.75), gridspec_kw={'width_ratios': [1.25, 1], 'wspace': 0.34})
ax1.plot(Bs, y, color=BLUE, lw=1.6, zorder=3)
ax1.plot(Bs, [50] * len(Bs), color=GREY, lw=1.1, ls=(0, (4, 2)))
ax1.plot(Bs, [0] * len(Bs), color=VERM, lw=1.1, ls=(0, (1.5, 1.5)))
for b, v in zip(pts, vals):
    ax1.plot(float(b), float(v) * 100, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
    ax1.annotate(f'{float(v)*100:.0f}', xy=(float(b), float(v) * 100), xytext=(0, 6), textcoords='offset points', fontsize=7, color=BLUE, ha='center')
ax1.set_xlim(-0.0004, 0.0254); ax1.set_ylim(-5, 112)
ax1.set_xlabel(r'Expected query-cost allowance $B_{\mathrm{obs}}$ per episode'); ax1.set_ylabel(r'Guaranteed sensitivity, worst mode (%)')
ax1.set_xticks([0, 0.005, 0.01, 0.015, 0.02, 0.025]); ax1.set_xticklabels(['0', '.005', '.010', '.015', '.020', '.025'])
ax1.set_yticks([0, 25, 50, 75, 100])
ax1.text(0.0250, 46, 'robust, no query', color=GREY, fontsize=7, ha='right', va='top')
ax1.text(0.0250, 3, 'nominal fixed-mode policy', color=VERM, fontsize=7, ha='right', va='bottom')
ax1.text(0.0152, 70, r'$\min\{1,\,\frac{1}{2}+B_{\mathrm{obs}}/4pc\}$', color=BLUE, fontsize=8, ha='left', va='center', rotation=0)
sec = ax1.secondary_xaxis('top', functions=(lambda b: b / (2 * 0.01 * 1), lambda q: q * 2 * 0.01))
sec.set_xlabel(r'Query probability $q$ for A/B episodes', fontsize=8); sec.set_xticks([0, 0.5, 1, 1.25]); sec.set_xticklabels(['0', '.5', '1', ''])
sec.tick_params(labelsize=7)
ptitle(ax1, ''); pl(ax1, 'a', dx=-0.21, dy=1.22)
# panel b: per-mode sensitivity
pol = [('nominal\ndetector', None), ('robust,\nno query', Fr(0)), (r'$q=\frac{1}{2}$', Fr(1, 2)), (r'$q=1$', Fr(1))]
xs = np.arange(4)
nom = [1.0, 0.0]
rows = [nom] + [[float(v) for v in modes(q)] for _, q in pol[1:]]
assert rows[1] == [0.5, 0.5] and rows[2] == [0.75, 0.75] and rows[3] == [1.0, 1.0]
w = 0.27
for k, (col, lab, off) in enumerate([(BLUE, 'mode 1', -w / 2 - 0.01), ('#9ecae1', 'mode 2', w / 2 + 0.01)]):
    ax2.bar(xs + off, [r[k] * 100 for r in rows], width=w, color=col, edgecolor=BLUE, linewidth=0.7, label=lab, zorder=3)
for xi, r in zip(xs, rows):
    for k, off in enumerate([-w / 2 - 0.01, w / 2 + 0.01]):
        ax2.text(xi + off, r[k] * 100 + 2.5, f'{r[k]*100:.0f}', ha='center', va='bottom', fontsize=7, color=DARK)
ax2.set_xticks(xs); ax2.set_xticklabels([l for l, _ in pol], fontsize=7)
ax2.set_ylim(0, 118); ax2.set_yticks([0, 25, 50, 75, 100]); ax2.set_ylabel(r'Sensitivity (%)')
ax2.legend(loc='upper left', fontsize=7, frameon=False, ncol=2, bbox_to_anchor=(0.0, 1.08), handlelength=1.2, columnspacing=1.0)
ptitle(ax2, ''); pl(ax2, 'b', dx=-0.21, dy=1.22)
fig.subplots_adjust(top=0.80, bottom=0.2, left=0.085, right=0.985)
fig.savefig(OUT + 'R3_fig2.pdf'); fig.savefig(OUT + 'R3_fig2.png', dpi=200); plt.close(fig)

# ---------------------------------------------------------------- Figure 3
def Rq(B, g, e): return 0.5 + g * (0.5 - e) * min(1.0, B / (2 * 0.01 * 1))
profiles = [(1.0, 0.0, 'ideal', BLUE, '-'), (0.9, 0.05, None, GREEN, (0, (5, 1.5))), (0.9, 0.1, None, VERM, (0, (3, 1.5))), (0.6, 0.2, None, GREY, (0, (1.5, 1.5)))]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.85), gridspec_kw={'width_ratios': [1.25, 1], 'wspace': 0.32})
Bs = np.linspace(0, 0.025, 251)
for g, e, _, col, ls in profiles:
    ax1.plot(Bs, [Rq(b, g, e) * 100 for b in Bs], color=col, ls=ls, lw=1.5)
    ax1.plot(0.02, Rq(0.02, g, e) * 100, 'o', ms=3.6, mfc='white', mec=col, mew=1.0, zorder=4)
ax1.axhline(90, color=DARK, lw=0.6, ls=(0, (1, 2)))
Bmin = Fr(8, 405)
assert abs(Rq(float(Bmin), 0.9, 0.05) - 0.9) < 1e-12
for bx, col, dxl, ha_, txt in [(0.016, BLUE, -0.0003, 'right', '0.016'), (float(Bmin), GREEN, 0.0003, 'left', '8/405')]:
    ax1.plot([bx, bx], [46, 90], color=col, lw=0.6, ls=(0, (2, 2)), zorder=1)
    ax1.plot(bx, 90, 'o', ms=3.4, color=col, zorder=5)
    ax1.text(bx + dxl, 48, txt, fontsize=7, color=col, ha=ha_, va='bottom')
ax1.text(0.0001, 91.2, '90% target', fontsize=7, color=DARK, ha='left', va='bottom')
handles = []
from matplotlib.lines import Line2D
labs = [r'$\gamma=1,\ e=0$ (plateau 100)', r'$\gamma=0.9,\ e=0.05$ (90.5)', r'$\gamma=0.9,\ e=0.1$ (86)', r'$\gamma=0.6,\ e=0.2$ (68)']
for (g, e, _, col, ls), lb in zip(profiles, labs):
    handles.append(Line2D([0], [0], color=col, ls=ls, lw=1.4, label=lb))
ax1.legend(handles=handles, loc='lower right', bbox_to_anchor=(1.0, 0.07), fontsize=7, frameon=False, handlelength=2.4, labelspacing=0.35)
ax1.set_xlim(0, 0.0255); ax1.set_ylim(46, 106)
ax1.set_xlabel(r'Expected query-cost allowance $B_{\mathrm{obs}}$ per episode'); ax1.set_ylabel(r'Guaranteed sensitivity (%)')
ax1.set_xticks([0, 0.005, 0.01, 0.015, 0.02, 0.025]); ax1.set_xticklabels(['0', '.005', '.010', '.015', '.020', '.025'])
ax1.set_yticks([50, 60, 70, 80, 90, 100])
pl(ax1, 'a', dx=-0.2)
# panel b: plateau 1/2 + gamma(1/2 - e) over (gamma, e)
G, E = np.meshgrid(np.linspace(0, 1, 201), np.linspace(0, 0.5, 201))
Z = 0.5 + G * (0.5 - E)
cf_ = ax2.contourf(G, E, Z * 100, levels=np.arange(50, 101, 5), cmap='Blues', vmin=20, vmax=135, zorder=1)
cl = ax2.contour(G, E, Z * 100, levels=[60, 70, 80], colors='#555555', linewidths=0.5, zorder=2)
ax2.clabel(cl, fmt='%d', fontsize=6.5, inline=True)
c90 = ax2.contour(G, E, Z * 100, levels=[90], colors=[DARK], linewidths=1.3, zorder=3)
ax2.clabel(c90, fmt='90', fontsize=7, inline=True)
for g, e, _, col, ls in profiles:
    ax2.plot(g, e, 'o', ms=5.2, mfc=col, mec='white', mew=0.8, zorder=5)
ax2.set_xlim(0, 1.03); ax2.set_ylim(-0.012, 0.5)
ax2.set_xlabel(r'Usable-before-cutoff probability $\gamma$'); ax2.set_ylabel(r'Conditional mode error $e$')
ax2.text(0.60, 0.205, 'reaches\n90%', fontsize=7, color=DARK, ha='left', va='bottom') if False else None
cb = fig.colorbar(cf_, ax=ax2, ticks=[50, 60, 70, 80, 90, 100], fraction=0.05, pad=0.03)
cb.ax.tick_params(labelsize=7, width=0.5, length=2); cb.set_label(r'Plateau (%)', fontsize=8); cb.outline.set_linewidth(0.4)
pl(ax2, 'b', dx=-0.2)
fig.savefig(OUT + 'R3_fig3.pdf'); fig.savefig(OUT + 'R3_fig3.png', dpi=200); plt.close(fig)

# ---------------------------------------------------------------- Figure 4 (schematics)
fig = plt.figure(figsize=(6.4, 3.55))
gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.35], hspace=0.42)
ax1 = fig.add_subplot(gs[0]); ax2 = fig.add_subplot(gs[1])
# panel a: chronology
ax1.set_xlim(0, 100); ax1.set_ylim(-1.0, 1.6); ax1.axis('off')
ax1.annotate('', xy=(99, 0), xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', lw=0.9, color=DARK, mutation_scale=7))
ax1.text(99.5, -0.35, 'time', fontsize=7, ha='right', va='top', style='italic')
marks = [(8, r'$t_{\mathrm{base}}$'), (27, r'$t_0$'), (40, r'$T_A$'), (72, r'$T_D$'), (90, r'$T_F$')]
for x, t in marks:
    ax1.plot([x, x], [-0.12, 0.12], color=DARK, lw=0.9)
    ax1.text(x, -0.30, t, fontsize=8.5, ha='center', va='top')
def brace(x0, x1, y, text, col, up=True):
    ax1.annotate('', xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle='<->', lw=0.7, color=col, mutation_scale=6, shrinkA=0, shrinkB=0))
    ax1.text((x0 + x1) / 2, y + (0.17 if up else -0.17), text, fontsize=7, ha='center', va='bottom' if up else 'top', color=col)
brace(8, 27, 0.62, 'evidence $X$ and query\nresult available', BLUE)
brace(40, 72, 0.62, 'dispatch, qualified review,\nauthorized effect', VERM)
ax1.plot([72, 72], [0, 1.45], color=VERM, lw=0.7, ls=(0, (3, 2))); ax1.plot([27, 27], [0, 1.45], color=BLUE, lw=0.7, ls=(0, (3, 2)))
ax1.text(90, 0.2, 'outcome label revealed\nto the scorer only', fontsize=7, ha='center', va='bottom', color=GREY)
pl(ax1, 'a', dx=-0.02, dy=1.0)
# panel b: worked example, minutes
ax2.set_xlim(0, 13); ax2.set_ylim(-0.1, 2.35)
rowsg = [('nominal route', 1.45, [(1, 3, 'dispatch 3', '#c6dbef'), (4, 3, 'review 3', '#6baed6'), (7, 2, 'effect 2', BLUE)], 9),
         ('reserved route', 0.45, [(1, 1, '1', '#c6dbef'), (2, 3, 'review 3', '#6baed6'), (5, 2, 'effect 2', BLUE)], 7)]
for name, yy, segs, end in rowsg:
    for x0, wd, lab_, col in segs:
        ax2.add_patch(Rectangle((x0, yy), wd, 0.62, facecolor=col, edgecolor='white', lw=0.8, zorder=3))
        if lab_:
            ax2.text(x0 + wd / 2, yy + 0.31, lab_, fontsize=7, ha='center', va='center', color='white' if col in ('#6baed6', BLUE) else DARK, zorder=4)
    ax2.text(-0.25, yy + 0.31, name, fontsize=8, ha='right', va='center')
    ax2.text(9.25, yy + 0.31, (f'completes at {end} $>T_D$' if end > 8 else f'completes at {end} $\\leq T_D$'), fontsize=7, ha='left', va='center', color=(VERM if end > 8 else GREEN))
ax2.text(1.0, 0.2, '', fontsize=7)
ax2.text(1.5, 0.28, '', fontsize=7)
ax2.plot([1, 1], [0.25, 2.2], color=DARK, lw=0.6, ls=(0, (1, 2)), zorder=1)
ax2.plot([8, 8], [-0.05, 2.2], color=VERM, lw=1.0, zorder=2)
ax2.plot([12, 12], [-0.05, 2.2], color=DARK, lw=0.8, ls=(0, (1.5, 1.5)), zorder=2)
ax2.text(8, 2.28, r'$T_D=8$', fontsize=7.5, color=VERM, ha='center', va='bottom')
ax2.text(12, 2.28, r'$T_F=12$', fontsize=7.5, color=DARK, ha='center', va='bottom')
ax2.text(1, 2.28, r'$T_A=1$', fontsize=7.5, color=DARK, ha='center', va='bottom')
ax2.set_xticks(range(0, 14)); ax2.set_yticks([]); ax2.set_xlabel('minutes')
for sp in ('left', 'right', 'top'): ax2.spines[sp].set_visible(False)
ax2.tick_params(axis='x', labelsize=7)
pl(ax2, 'b', dx=-0.02, dy=1.12)
fig.subplots_adjust(left=0.13, right=0.985, top=0.93, bottom=0.12)
fig.savefig(OUT + 'R3_fig4.pdf'); fig.savefig(OUT + 'R3_fig4.png', dpi=200); plt.close(fig)

# ---------------------------------------------------------------- Figure 5
def nF(eps, eta): return math.ceil(math.log(2 / eta) / (2 * eps ** 2))
assert nF(0.05, 0.05) == 738
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.7), gridspec_kw={'wspace': 0.34})
eps = np.logspace(-2, np.log10(0.2), 200)
for eta, col, ls in [(0.1, GREY, (0, (1.5, 1.5))), (0.05, BLUE, '-'), (0.01, VERM, (0, (4, 2)))]:
    ax1.plot(eps, [math.log(2 / eta) / (2 * e_ ** 2) for e_ in eps], color=col, ls=ls, lw=1.5 if eta == 0.05 else 1.2)
ax1.plot(0.05, 738, 'o', ms=4.6, color=BLUE, zorder=5)
ax1.annotate(r'$\varepsilon=0.05,\ \eta=0.05$: 738', xy=(0.05, 738), xytext=(0.0135, 20), fontsize=7, color=BLUE, ha='left', va='center',
             arrowprops=dict(arrowstyle='-', lw=0.4, color=BLUE))
ax1.set_xscale('log'); ax1.set_yscale('log')
ax1.set_xlim(0.01, 0.2); ax1.set_ylim(10, 4e4)
ax1.set_xticks([0.01, 0.02, 0.05, 0.1, 0.2]); ax1.set_xticklabels(['0.01', '0.02', '0.05', '0.1', '0.2'])
ax1.set_yticks([10, 100, 1000, 10000]); ax1.set_yticklabels(['10', '100', '1k', '10k'])
ax1.minorticks_off()
ax1.set_xlabel(r'Absolute sensitivity error $\varepsilon$'); ax1.set_ylabel(r'Failure episodes required, $n_F$')
ax1.legend([Line2D([0],[0],color=VERM,ls=(0,(4,2)),lw=1.2),Line2D([0],[0],color=BLUE,lw=1.5),Line2D([0],[0],color=GREY,ls=(0,(1.5,1.5)),lw=1.2)],[r'$\eta=0.01$',r'$\eta=0.05$',r'$\eta=0.1$'],loc='upper right',bbox_to_anchor=(0.98,0.98),fontsize=7,frameon=False,handlelength=2.2,labelspacing=0.3)
ptitle(ax1, r'Failures required, $n_F\geq\ln(2/\eta)/2\varepsilon^2$'); pl(ax1, 'a', dx=-0.2)
pr = np.logspace(-3.3, -0.7, 100)
ax2.plot(pr, 738 / pr, color=BLUE, lw=1.5)
for pv in (0.1, 0.01, 0.001):
    ax2.plot(pv, 738 / pv, 'o', ms=4.4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
lab2 = {0.1: '7.4k', 0.01: '73.8k', 0.001: '738k'}
for pv in (0.1, 0.01, 0.001):
    ax2.annotate(lab2[pv], xy=(pv, 738 / pv), xytext=(6, 4), textcoords='offset points', fontsize=7, color=BLUE, ha='left')
ax2.set_xscale('log'); ax2.set_yscale('log')
ax2.set_xlim(5e-4, 0.2); ax2.set_ylim(3e3, 2e6)
ax2.set_xticks([1e-3, 1e-2, 1e-1]); ax2.set_xticklabels(['0.1%', '1%', '10%'])
ax2.set_yticks([1e4, 1e5, 1e6]); ax2.set_yticklabels(['10k', '100k', '1M'])
ax2.minorticks_off()
ax2.set_xlabel(r'Prevalence $\pi$'); ax2.set_ylabel('Expected stream length, $738/\\pi$')
ptitle(ax2, r'Expected episodes to observe $n_F=738$'); pl(ax2, 'b', dx=-0.2)
fig.subplots_adjust(left=0.1, right=0.985, top=0.9, bottom=0.17)
fig.savefig(OUT + 'R3_fig5.pdf'); fig.savefig(OUT + 'R3_fig5.png', dpi=200); plt.close(fig)
print('figures written')
