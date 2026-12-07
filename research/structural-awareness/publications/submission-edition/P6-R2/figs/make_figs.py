# Journal-style figures for R2 (P6). Coverage values are recomputed by exact matching and an
# independent Hall-deficiency enumeration; asserts guard every value quoted in the text.
from itertools import combinations
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = '/home/claude/work/sub2/figs/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
mpl.rcParams.update({
    'font.family': 'serif', 'font.serif': ['cmr10', 'DejaVu Serif'],
    'mathtext.fontset': 'cm', 'axes.formatter.use_mathtext': True,
    'axes.unicode_minus': False, 'pdf.fonttype': 42,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 3, 'ytick.major.size': 3, 'lines.linewidth': 1.3,
})
BLUE, VERM, GREY, DARK, GREEN, SKY = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73', '#56B4E9'

def pl(ax, s, dx=-0.12, dy=1.03):
    ax.text(dx, dy, s, transform=ax.transAxes, fontsize=10, fontweight='bold',
            family='DejaVu Serif', va='bottom', ha='left')

def ptitle(ax, s):
    ax.set_title(s, loc='left', fontsize=9, fontweight='normal', pad=5)

# ------------------------------------------------------------ exact coverage model (Sections 4 and 9.3)
def coverage(spec, gen, n_spec=6, n_gen=2):
    J = n_spec + n_gen
    edges = [set(range(spec)) if j < n_spec else set(range(spec, spec + gen)) for j in range(J)]
    owner = {}
    def augment(j, seen):
        for s in sorted(edges[j]):
            if s in seen: continue
            seen.add(s)
            if s not in owner or augment(owner[s], seen):
                owner[s] = j; return True
        return False
    served = sum(augment(j, set()) for j in range(J))
    deficiency = max(len(T) - len(set().union(*(edges[j] for j in T))) for k in range(J + 1)
                     for T in combinations(range(J), k))
    assert served == J - deficiency
    return served

profiles = [('Base', 4, 8), ('More general slots', 4, 12), ('Targeted partial recovery', 5, 8),
            ('Targeted complete recovery', 6, 8), ('Specialist shock', 3, 8)]
served = [coverage(s, g) for _, s, g in profiles]
assert served == [6, 6, 7, 8, 5]
spec_curve = [coverage(s, 8) for s in range(13)]
gen_curve = [coverage(4, g) for g in range(13)]
assert spec_curve == [min(6, s) + 2 for s in range(13)]
assert gen_curve == [4 + min(2, g) for g in range(13)]

# ============================================================ Figure 1 (schematic)
fig, ax = plt.subplots(figsize=(6.4, 2.35))
ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, 40)
steps = [('Request', 'judgment needed'), ('Examination', 'evidence and\nalternatives'),
         ('Review result', 'confirm, revise\nor hold'), ('Receiver uptake', 'qualified use'),
         ('Effect', 'useful outcome')]
w, gap, x0, y0, h = 17.6, 2.8, 0.6, 21.0, 15.0
xs = [x0 + k * (w + gap) for k in range(5)]
for k, (x, (t, b)) in enumerate(zip(xs, steps)):
    ax.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle='round,pad=0.2,rounding_size=0.8',
                                fc='white', ec=BLUE, lw=0.9))
    ax.text(x + w / 2, y0 + h - 4.0, t, ha='center', va='center', fontsize=8, color=BLUE)
    ax.text(x + w / 2, y0 + 5.2, b, ha='center', va='center', fontsize=7.5, color=DARK, linespacing=1.25)
    if k < 4:
        ax.add_patch(FancyArrowPatch((x + w + 0.35, y0 + h / 2), (x + w + gap - 0.35, y0 + h / 2),
                                     arrowstyle='-|>', mutation_scale=7, lw=0.8, color=DARK))
ax.text(x0, y0 + h + 2.2, 'Contribution record (evidence chain)', fontsize=8, color=DARK, va='bottom')
cx, cw = 16.0, 64.0
ax.add_patch(FancyBboxPatch((cx, 1.5), cw, 9.0, boxstyle='round,pad=0.2,rounding_size=0.8',
                            fc='#fbe9df', ec=VERM, lw=0.9))
ax.text(cx + cw / 2, 6.0, 'frozen comparator  +  assigned process  +  outcome assessment',
        ha='center', va='center', fontsize=7.5, color=DARK)
ax.text(cx + cw + 2.5, 6.0, 'causal\ncomparison', fontsize=7.5, color=VERM, va='center', linespacing=1.2)
ax.add_patch(FancyArrowPatch((xs[2] + w / 2, 10.9), (xs[2] + w / 2, y0 - 0.5),
                             arrowstyle='-|>', mutation_scale=7, lw=0.8, color=VERM))
fig.savefig(OUT + 'R2_fig1.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R2_fig1.png', dpi=400, bbox_inches='tight')
print('fig1', render_check(fig, bbox_inches='tight')); plt.close(fig)

# ============================================================ Figure 2 (recovery curves)
fig, ax = plt.subplots(figsize=(4.6, 2.75))
xs_ = np.arange(13)
ax.plot(xs_, spec_curve, color=BLUE, lw=1.5, marker='o', ms=3.4, mfc='white', mec=BLUE, mew=1.0,
        label='specialist expansion (general pool = 8)')
ax.plot(xs_, gen_curve, color=VERM, lw=1.3, ls=(0, (4, 2)), marker='s', ms=3.0, mfc='white', mec=VERM, mew=1.0,
        label='general expansion (specialist pool = 4)')
ax.axhline(8, color=GREY, lw=0.7, ls=(0, (1, 2)))
ax.text(12.2, 8.15, 'required: 8', fontsize=7, color=GREY, ha='right', va='bottom')
ax.set_xlim(-0.3, 12.3); ax.set_ylim(0, 9)
ax.set_xticks(range(0, 13, 2)); ax.set_yticks([0, 2, 4, 6, 8])
ax.set_xlabel('Slots in the pool being expanded'); ax.set_ylabel('Maximum timely qualified reviews')
ax.legend(loc='lower right', fontsize=7, handlelength=2.4)
fig.savefig(OUT + 'R2_fig2.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R2_fig2.png', dpi=400, bbox_inches='tight')
print('fig2', render_check(fig, bbox_inches='tight')); plt.close(fig)

# ============================================================ Figure 3 (Hall certificate + profiles)
fig = plt.figure(figsize=(6.4, 2.9))
ax1 = fig.add_axes([0.0, 0.02, 0.46, 0.84]); ax1.set_axis_off(); ax1.set_xlim(0, 10); ax1.set_ylim(-1.3, 7.0)
ax2 = fig.add_axes([0.66, 0.16, 0.32, 0.70])
jy = np.linspace(6.0, 0.6, 6); sy = np.linspace(5.5, 1.1, 4)
for y in jy:
    for y2 in sy:
        ax1.plot([1.25, 6.65], [y, y2], color=SKY, lw=0.5, zorder=1)
for k, y in enumerate(jy):
    ax1.plot(1.0, y, 'o', ms=10, mfc='white', mec=BLUE, mew=0.9, zorder=3)
    ax1.text(1.0, y, f'$j_{k+1}$', ha='center', va='center', fontsize=7, zorder=4)
for k, y in enumerate(sy):
    ax1.add_patch(FancyBboxPatch((6.65, y - 0.33), 0.9, 0.66, boxstyle='round,pad=0.05,rounding_size=0.1',
                                 fc='white', ec=GREEN, lw=0.9, zorder=3))
    ax1.text(7.1, y, f'$s_{k+1}$', ha='center', va='center', fontsize=7, zorder=4)
ax1.text(1.0, 6.65, '6 specialist obligations', ha='center', fontsize=7.5)
ax1.text(7.1, 6.65, '4 eligible slots', ha='center', fontsize=7.5)
ax1.text(0.0, -0.55, r'2 general obligations: 8 separate general slots, not eligible for $j_1$-$j_6$', fontsize=7, color=DARK)
ax1.text(0.0, -1.2, r'$\mathrm{def}(E)=6-4=2,\quad \nu(E)=8-\mathrm{def}(E)=6$', fontsize=8, color=DARK)
ax1.text(-0.2, 7.05, 'a', fontsize=10, fontweight='bold', family='DejaVu Serif', va='bottom')
ax1.text(0.35, 7.05, 'The deficient neighbourhood', fontsize=9, va='bottom')
labels = ['base', '+4 general', '+1 specialist', '+2 specialist', '$-1$ specialist']
order = [0, 1, 2, 3, 4]
y = np.arange(5)[::-1]
cols = [BLUE, BLUE, BLUE, GREEN, VERM]
ax2.barh(y, [8] * 5, color='#eeeeee', height=0.55, zorder=1)
ax2.barh(y, served, color=cols, height=0.55, zorder=2)
for yy, v in zip(y, served):
    ax2.text(8.25, yy, f'{v}/8', va='center', fontsize=7.5)
ax2.set_yticks(y); ax2.set_yticklabels(labels, fontsize=7.5)
ax2.set_xlim(0, 9.2); ax2.set_xticks([0, 2, 4, 6, 8])
ax2.set_xlabel('Obligations served')
ax2.tick_params(axis='y', length=0)
ptitle(ax2, 'Coverage after each change'); pl(ax2, 'b', dx=-0.62)
fig.savefig(OUT + 'R2_fig3.pdf', bbox_inches='tight'); fig.savefig(OUT + 'R2_fig3.png', dpi=400, bbox_inches='tight')
print('fig3', render_check(fig, bbox_inches='tight')); plt.close(fig)
print('served', served)
