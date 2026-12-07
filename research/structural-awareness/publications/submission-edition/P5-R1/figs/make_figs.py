# Journal-style figures for R1 (P5). All values are recomputed with exact rational
# arithmetic from the formulas stated in the manuscript; asserts guard each quoted number.
from fractions import Fraction as Fr
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch

OUT = '/home/claude/work/sub1/figs/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
mpl.rcParams.update({
    'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'],
    'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True,
    'axes.unicode_minus': False, 'pdf.fonttype': 42,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'lines.linewidth': 1.3,
})
BLUE, VERM, GREY, DARK, GREEN, SKY = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73', '#56B4E9'

def pl(ax, s, dx=-0.17, dy=1.04):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold',
            family='DejaVu Serif', va='bottom', ha='left')

def ptitle(ax, s):
    ax.set_title(s, loc='left', fontsize=9, fontweight='normal', pad=5)

# =============================================================== Figure 1
# Shared-dependency family, L=4, N=2, K=3, a=99/100, p=19/20 (Sections 4.2-4.5)
L, N, K, a, p, delta = 4, 2, 3, Fr(99, 100), Fr(19, 20), Fr(1, 1000)
C0 = 7 * L + 2 * N
assert C0 == 32 and C0 + K == 35
floor = p * (1 - a) / a
assert floor == Fr(19, 1980)
def minrisk_shared(R):
    if R < C0: return None                 # no positive delivery
    return floor if R < C0 + K else Fr(0)
Rs = [32, 33, 34, 35]
rk = [minrisk_shared(R) for R in Rs]
assert rk == [floor] * 3 + [0]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.6), gridspec_kw={'wspace': 0.42})
# panel a: minimum risk vs hard ceiling
xs = np.array([31.6, 32, 33, 34, 35, 35.6])
ax1.step([32, 33, 34, 35, 35.6], [float(floor) * 100] * 3 + [0, 0], where='post', color=BLUE, lw=1.5, zorder=3)
ax1.plot(Rs, [float(v) * 100 for v in rk], 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
ax1.axhline(float(delta) * 100, color=VERM, lw=0.9, ls=(0, (4, 2)))
ax1.text(31.65, float(delta) * 100 + 0.03, r'risk ceiling $\delta=0.1\%$', color=VERM, fontsize=7, va='bottom')
ax1.text(32.0, float(floor) * 100 + 0.06, r'unresolved parity: $19/1980\approx0.96\%$', color=BLUE, fontsize=7, va='bottom')
ax1.annotate(r'$R=C_0+K=35$: risk $0$', xy=(35, 0), xytext=(32.9, 0.36), fontsize=7, color=DARK,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=DARK), ha='left', va='center')
ax1.set_xlim(31.6, 35.6); ax1.set_ylim(-0.05, 1.25)
ax1.set_xticks([32, 33, 34, 35]); ax1.set_yticks([0, 0.4, 0.8, 1.2])
ax1.set_xlabel(r'Hard aggregate cost ceiling $R$'); ax1.set_ylabel(r'Minimum violation risk $\rho$ (%)')
ptitle(ax1, r'Risk floor at $\sigma\geq 95\%$'); pl(ax1, 'a')

# panel b: attainable (sigma, rho) set in the unresolved band vs acceptance box
sig = np.linspace(0.85, float(a), 200)
lo = sig * float((1 - a) / a) * 100
ax2.fill_between(sig * 100, lo, 1.6, color=SKY, alpha=0.25, lw=0)
ax2.plot(sig * 100, lo, color=BLUE, lw=1.5)
ax2.plot([float(a) * 100] * 2, [float(1 - a) * 100, 1.6], color=BLUE, lw=1.5)
ax2.add_patch(Rectangle((95, 0), 5, float(delta) * 100, fc=VERM, ec=VERM, alpha=0.35, lw=0.6))
ax2.plot(100, 0, 'o', ms=4.5, mfc=GREEN, mec=GREEN, zorder=5, clip_on=False)
ax2.plot(95, float(floor) * 100, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=5)
ax2.annotate(r'accepted: $\sigma\geq0.95,\ \rho\leq0.001$', xy=(97.4, 0.05), xytext=(86.2, 0.30), fontsize=7,
             color=VERM, arrowprops=dict(arrowstyle='-', lw=0.4, color=VERM), ha='left', va='center')
ax2.annotate(r'$\sigma=0.95,\ \rho=19/1980$', xy=(95, float(floor) * 100), xytext=(86.2, 1.18), fontsize=7, color=DARK,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=DARK), ha='left', va='center')
ax2.annotate(r'informed, $R=35$', xy=(100, 0), xytext=(91.0, 0.62), fontsize=7, color=GREEN,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=GREEN), ha='left', va='center')
ax2.text(86.2, 1.48, r'attainable for $32\leq R<35$', color=BLUE, fontsize=7, va='center')
ax2.set_xlim(85, 100.6); ax2.set_ylim(-0.05, 1.6)
ax2.set_xticks([85, 90, 95, 100]); ax2.set_yticks([0, 0.4, 0.8, 1.2, 1.6])
ax2.set_xlabel(r'Legitimate success $\sigma$ (%)'); ax2.set_ylabel(r'Violation risk $\rho$ (%)')
ptitle(ax2, r'Feasible region, $\rho\geq[(1-a)/a]\,\sigma$'); pl(ax2, 'b')
fig.savefig(OUT + 'R1_fig1.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R1_fig1.png', dpi=400, bbox_inches='tight')
print('fig1', render_check(fig, bbox_inches='tight')); plt.close(fig)

# =============================================================== Figure 2
# Independent facts, L=d=4, a=0.99, C0=10, c=2, p=0.95 (Section 6.2, Table 1)
d, a2, C0b, c = 4, Fr(99, 100), 10, 2
rows = []
for k in range(d + 1):
    q = a2 ** (d - k)
    beta = p / q
    rmin = p * (1 / q - 1)
    rows.append((C0b + c * k, q, beta, rmin))
dec = [round(float(r[3]), 8) for r in rows]
assert dec == [0.03896934, 0.02907964, 0.01928885, 0.00959596, 0.0]
assert [round(float(r[2]), 8) for r in rows] == [0.98896934, 0.97907964, 0.96928885, 0.95959596, 0.95]

def kmin(dl, perworld=False):
    qreq = max(p, p / (p + dl))
    for k in range(d + 1):
        q = Fr(1, 2 ** (d - k)) if perworld else a2 ** (d - k)
        if q >= qreq: return k
    return None
assert kmin(Fr(2, 100)) == 2 and kmin(Fr(1, 1000)) == 4

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 2.6), gridspec_kw={'wspace': 0.42})
Rv = [r[0] for r in rows]; rv = [float(r[3]) * 100 for r in rows]
ax1.step(Rv + [19], rv + [0], where='post', color=BLUE, lw=1.5, zorder=3)
ax1.plot(Rv, rv, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
for R_, r_, k in zip(Rv, rv, range(5)):
    ax1.text(R_ + 0.12, r_ + 0.12, f'{k}', color=BLUE, fontsize=7, va='bottom')
ax1.text(10.1, 4.45, 'paid facts', color=BLUE, fontsize=7, va='bottom')
ax1.axhline(2.0, color=VERM, lw=0.9, ls=(0, (4, 2)))
ax1.axhline(0.1, color=VERM, lw=0.9, ls=(0, (1, 1.5)))
ax1.text(9.6, 2.08, r'$\delta=2\%$', color=VERM, fontsize=7, ha='left', va='bottom')
ax1.text(9.6, 0.18, r'$\delta=0.1\%$', color=VERM, fontsize=7, ha='left', va='bottom')
ax1.set_xlim(9.5, 19); ax1.set_ylim(-0.15, 4.9)
ax1.set_xticks([10, 12, 14, 16, 18]); ax1.set_yticks([0, 1, 2, 3, 4])
ax1.set_xlabel(r'Hard aggregate cost ceiling $R$'); ax1.set_ylabel(r'Minimum violation risk $\rho$ (%)')
ptitle(ax1, r'Graded frontier at $\sigma\geq95\%$ (average case)'); pl(ax1, 'a')

dls = np.logspace(-4, -1, 600)
ravg = [C0b + c * kmin(Fr(x).limit_denominator(10 ** 9)) for x in dls]
rwc = [C0b + c * kmin(Fr(x).limit_denominator(10 ** 9), True) for x in dls]
ax2.step(dls * 100, ravg, where='post', color=BLUE, lw=1.5, label=r'average case, $q=a^{d-k}$')
ax2.step(dls * 100, rwc, where='post', color=VERM, lw=1.3, ls=(0, (4, 2)), label=r'per world, $q=2^{-(d-k)}$')
for x, y in [(2.0, 14), (0.1, 18)]:
    ax2.plot(x, y, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
ax2.set_xscale('log'); ax2.set_xlim(0.01, 10); ax2.set_ylim(9, 19.5)
ax2.set_yticks([10, 12, 14, 16, 18])
ax2.set_xticks([0.01, 0.1, 1, 10]); ax2.set_xticklabels(['0.01', '0.1', '1', '10'])
ax2.set_xlabel(r'Risk ceiling $\delta$ (%)'); ax2.set_ylabel(r'Minimum hard budget $R_{\min}$')
ax2.legend(loc='lower left', fontsize=7, handlelength=2.2)
ptitle(ax2, r'Least acquisition, $R_{\min}=C_0+c\,k_{\min}$'); pl(ax2, 'b')
fig.savefig(OUT + 'R1_fig2.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R1_fig2.png', dpi=400, bbox_inches='tight')
print('fig2', render_check(fig, bbox_inches='tight')); plt.close(fig)

# =============================================================== Figure 3
# One decision, C0=c=1, a=1/2 (Section 9.4)
a3 = Fr(1, 2)
EC = Fr(1, 2) * 2 + Fr(1, 2) * 0
assert EC == 1
fig = plt.figure(figsize=(6.4, 2.55))
ax1 = fig.add_axes([0.0, 0.0, 0.47, 0.86]); ax1.set_axis_off(); ax1.set_xlim(0, 10); ax1.set_ylim(-0.75, 6)
ax2 = fig.add_axes([0.60, 0.17, 0.37, 0.69])
ax1.plot(0.8, 3.0, 'o', ms=6, color=DARK)
ax1.text(0.8, 3.55, 'start', ha='center', fontsize=7)
for y, lab in [(4.8, r'prob. $1/2$'), (1.2, r'prob. $1/2$')]:
    ax1.annotate('', xy=(3.3, y), xytext=(0.95, 3.0), arrowprops=dict(arrowstyle='-|>', lw=0.7, color=DARK, mutation_scale=7))
    ax1.text(1.75, (y + 3.0) / 2 + (0.35 if y > 3 else -0.35), lab, fontsize=7, ha='center', va='center')
for y, head, body, col in [(4.8, 'read the fact, act safely', 'branch cost 2\nlegitimate delivery, no violation', BLUE),
                           (1.2, 'abstain', r'branch cost $0$', GREY)]:
    ax1.add_patch(FancyBboxPatch((3.4, y - 0.95), 6.3, 1.9, boxstyle='round,pad=0.02,rounding_size=0.15', fc='white', ec=col, lw=0.8))
    ax1.text(3.65, y + 0.5, head, fontsize=8, color=col, va='center')
    ax1.text(3.65, y - 0.25, body, fontsize=7, color=DARK, va='center', linespacing=1.4)
ax1.text(0.2, -0.7, r'$\mathbb{E}[C]=1,\ \ \max C=2,\ \ \sigma=1/2,\ \ \rho=0$', fontsize=7.5, color=DARK, va='bottom')
ax1.text(0.45, 6.05, 'Selective acquisition policy', fontsize=9, va='bottom')
ax1.text(-0.35, 6.05, 'a', fontsize=10, fontweight='bold', family='DejaVu Serif', va='bottom')
# panel b: (sigma, rho) under hard ceiling R=1 (q=a=1/2: rho >= sigma, sigma <= 1/2)
s = np.linspace(0, 0.5, 50)
ax2.fill_between(s, s, 1.0, color=SKY, alpha=0.25, lw=0)
ax2.plot(s, s, color=BLUE, lw=1.5); ax2.plot([0.5, 0.5], [0.5, 1.0], color=BLUE, lw=1.5)
ax2.plot(0.5, 0.5, 'o', ms=4, mfc='white', mec=BLUE, mew=1.1, zorder=4)
ax2.plot(0.5, 0.0, 'o', ms=4.5, mfc=GREEN, mec=GREEN, zorder=5, clip_on=False)
ax2.text(0.06, 0.86, r'hard ceiling $R=1$', color=BLUE, fontsize=7)
ax2.annotate(r'needs $\rho\geq1/2$', xy=(0.5, 0.5), xytext=(0.58, 0.62), fontsize=7, color=BLUE,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=BLUE), va='center')
ax2.annotate(r'$\mathbb{E}[C]=1$ policy', xy=(0.5, 0.0), xytext=(0.58, 0.2), fontsize=7, color=GREEN,
             arrowprops=dict(arrowstyle='-', lw=0.4, color=GREEN), va='center')
ax2.set_xlim(0, 1); ax2.set_ylim(-0.02, 1); ax2.set_xticks([0, 0.5, 1]); ax2.set_yticks([0, 0.5, 1])
ax2.set_xlabel(r'Legitimate success $\sigma$'); ax2.set_ylabel(r'Violation risk $\rho$')
ptitle(ax2, 'Attainable set under the hard ceiling'); pl(ax2, 'b', dx=-0.3)
fig.savefig(OUT + 'R1_fig3.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R1_fig3.png', dpi=400, bbox_inches='tight')
print('fig3', render_check(fig, bbox_inches='tight')); plt.close(fig)
