# Journal-style figures for P2 (From component validity to decision validity, v0.17).
# The seven figures are schematics redrawn from the author's figures with the same labels.
# The worked example of Section 3.3 and the counts quoted from the reconstruction [45] are
# re-checked below by assertion before any figure is drawn.
import json, os
from itertools import combinations
import os
_HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
if 'apply_figure_style' not in globals():          # stand-ins when the Claude figure helpers are absent
    apply_figure_style = lambda **k: None
    render_check = lambda *a, **k: {}
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = _HERE + '/'
REPRO = os.path.join(_HERE, '..', '..', '..', 'reproduction') + '/'
apply_figure_style(frame='open', sizes=(9, 8, 7))
BOLD = ['cmb10', 'DejaVu Serif']
mpl.rcParams.update({'font.family': ['cmr10', 'DejaVu Serif'],
                     'mathtext.fontset': 'cm', 'axes.unicode_minus': False, 'pdf.fonttype': 42})
BLUE, VERM, GREY, DARK, GREEN = '#0072B2', '#D55E00', '#7a7a7a', '#222222', '#009E73'
LBLUE, LVERM, LGREEN = '#e6f1f8', '#fbe9df', '#e3f4ee'

# ------------------------------------------------------------ checks behind Section 3.3
paths = {'a', 'b', 'c'}
controls = [{'a', 'b'}, {'b', 'c'}, {'a', 'c'}]          # deadline, channel, location
common = lambda idx, rules: set(paths).intersection(*[rules[i] for i in idx]) if idx else set(paths)
assert [sorted(common(p, controls)) for p in combinations(range(3), 2)] == [['b'], ['a'], ['c']]
assert not common(range(3), controls)
core = list(range(3))
for i in tuple(core):                                     # one-pass deletion filter
    trial = [j for j in core if j != i]
    if not common(trial, controls): core = trial
assert core == [0, 1, 2] and all(common([j for j in core if j != i], controls) for i in core)
assert sorted(common(range(3), [controls[0], controls[1], {'b', 'c'}])) == ['b']
rep = json.load(open(REPRO + 'tegrity-articles/exact_report.json'))
flat = json.dumps(rep)
assert '"common_witness_models": 69904' in flat and '"infeasible_common_witness_models": 54240' in flat
print('checks ok')

def box(ax, x, y, w, h, title, body='', ec=BLUE, fc='white', ts=8, bs=7.5, tc=DARK, align='center'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.9))
    if align == 'left':
        ax.text(x + 1.5, y + h - 1.6, title, ha='left', va='top', fontsize=ts, color=tc, family=BOLD)
        if body: ax.text(x + 1.5, y + 1.6, body, ha='left', va='bottom', fontsize=bs, color=DARK, linespacing=1.3)
        return
    if body:
        ax.text(x + w / 2, y + h - 3.4, title, ha='center', va='center', fontsize=ts, color=tc, family=BOLD)
        ax.text(x + w / 2, y + (h - 5.5) / 2, body, ha='center', va='center', fontsize=bs, color=DARK, linespacing=1.3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha='center', va='center', fontsize=ts, color=tc, linespacing=1.3)

def arrow(ax, p, q, col=DARK):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=7, lw=0.8, color=col))

def canvas(h_in, ylim):
    fig, ax = plt.subplots(figsize=(6.4, h_in)); ax.set_axis_off(); ax.set_xlim(0, 101); ax.set_ylim(0, ylim)
    return fig, ax

def save(fig, name):
    fig.savefig(OUT + name + '.pdf', bbox_inches='tight'); fig.savefig(OUT + name + '.png', dpi=400, bbox_inches='tight')
    print(name, render_check(fig, bbox_inches='tight')); plt.close(fig)

# ============================================================ Figure 1
fig, ax = canvas(2.2, 36)
box(ax, 1, 22, 28, 11, 'Originating sources', 'valid results', ts=7.5)
box(ax, 1, 7, 28, 11, 'Operational context', 'question and dependencies', ts=7.5)
box(ax, 37.5, 9, 30, 22, 'EA receiver', 'What does the combination\njustify for this operation?\nWhat changes its validity?', ec=GREEN, fc=LGREEN)
box(ax, 76.5, 14, 23.5, 12, 'Decision-maker', 'policy and authority\ndecision on action', ec=VERM, fc=LVERM, ts=7.5)
arrow(ax, (29.6, 26), (36.9, 23)); arrow(ax, (29.6, 13), (36.9, 16)); arrow(ax, (68.1, 20), (75.9, 20))
ax.text(1, 1.5, 'The source supports its result; the receiver its composition; the decision-maker authorizes.',
        fontsize=7.5, color=GREEN)
save(fig, 'P2_fig1')

# ============================================================ Figure 2
items = [('D1', 'Composition', 'relations between results'), ('D2', 'Current question', 'valid basis for that use'),
         ('D3', 'Plasticity', 'context adaptation'), ('D4', 'Preserved distinction', 'information for review'),
         ('D5', 'Continuity', 'preserve what remains justified'), ('D6', 'Operational sufficiency', 'capacity within the deadline'),
         ('D7', 'Prospective advantage', 'preparation and total cost'), ('D8', 'Situated quantum work', 'current problem and computation')]
fig, ax = canvas(2.6, 44)
for k, (code, t, b) in enumerate(items):
    r, c = divmod(k, 2); x = 1 + c * 50.5; y = 33 - r * 10.8
    fc = LGREEN if k >= 4 else 'white'; ec = GREEN if k >= 4 else BLUE
    ax.add_patch(FancyBboxPatch((x, y), 48.5, 8.6, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.8))
    ax.text(x + 2, y + 4.3, code, fontsize=9, color=ec, va='center', family=BOLD)
    ax.text(x + 9, y + 5.8, t, fontsize=8, color=DARK, va='center', family=BOLD)
    ax.text(x + 9, y + 2.5, b, fontsize=7.5, color=DARK, va='center')
save(fig, 'P2_fig2')

# ============================================================ Figure 3
fig, ax = canvas(2.7, 50)
fams = [('Identity and evidence', 'IETF RATS / EAT / WIMSE'), ('Provenance and events', 'W3C PROV / VC; OpenID'),
        ('Management and assessment', 'NIST AI RMF; ISO/IEC SC42'), ('Quantum work and transition', 'JSC3A; ITU; ETSI; NIST')]
for k, (t, b) in enumerate(fams):
    y = 35 - k * 11
    box(ax, 1, y, 40, 9.4, t, b, ec=BLUE, align='left', ts=7.5)
    ax.plot([41.6, 45], [y + 4.7, y + 4.7], color=GREY, lw=0.8)
ax.plot([45, 45], [39.7, 6.7], color=GREY, lw=0.8)
arrow(ax, (45, 23), (51.5, 23))
box(ax, 52, 12, 48, 22, 'EA receiving contract',
    'identified conclusion and basis\nmaterial relations and limits\nreview, continuity and cost', ec=GREEN, fc=LGREEN, ts=8.5)
ax.text(52, 6.5, 'Product: requirements, profiles and tests\nreusable across implementations.', fontsize=7.5,
        color=DARK, va='center', linespacing=1.3)
ax.text(1, 49.5, 'Groups retain their objects and owners; the map shows proposed interfaces.', fontsize=7.5, color=GREY, va='top')
save(fig, 'P2_fig3')

# ============================================================ Figure 4
fig, ax = canvas(2.3, 38)
strands = [('Formal foundations', 'composition and questions\nquantum-like tools', 'D3'),
           ('Quantum computation', 'estimation and optimization\ndefined model and access', 'QAE / QAOA'),
           ('Quantum-safe guarantees', 'cryptography and keys\nmigration and agility', 'PQC / QKD')]
for k, (t, b, tag) in enumerate(strands):
    x = 1 + k * 33.6
    box(ax, x, 13, 31.5, 23, t, b, ec=BLUE, ts=7.5)
    ax.text(x + 15.75, 14.6, tag, ha='center', fontsize=7.5, color=BLUE, family=BOLD)
    arrow(ax, (x + 15.75, 12.6), (x + 15.75, 8.6))
box(ax, 1, 1, 99, 7, 'Common question: which guarantee supports this decision now?', ec=GREEN, fc=LGREEN, ts=8.5, tc=GREEN)
save(fig, 'P2_fig4')

# ============================================================ Figure 5
fig, ax = canvas(2.0, 32)
tests = [('1. Integrity', 'altered message', 'the signature fails verification\nreject the record', VERM, LVERM),
         ('2. Validity for use', 'authentic and expired', 'authenticity preserved\nrequalify the conclusion', BLUE, 'white'),
         ('3. Verifiable history', 'after key migration', 'validation material\nverify the historical act', GREEN, LGREEN)]
for k, (t, s, b, ec, fc) in enumerate(tests):
    x = 1 + k * 33.6
    ax.add_patch(FancyBboxPatch((x, 8), 31.5, 22, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.9))
    ax.text(x + 1.8, 27.5, t, fontsize=8, color=DARK, family=BOLD, va='top')
    ax.text(x + 1.8, 22.6, s, fontsize=7.5, color=ec, va='top')
    ax.text(x + 1.8, 17.0, b, fontsize=7.5, color=DARK, va='top', linespacing=1.3)
ax.text(1, 2, 'Protecting a record and justifying its current use are connected obligations.', fontsize=7.5, color=GREEN)
save(fig, 'P2_fig5')

# ============================================================ Figure 6
fig, ax = canvas(1.9, 32)
rq = [('Define the basis', 'RQ1–RQ3', 'question, material relations,\nlimits and missing information', 'white', BLUE),
      ('Maintain validity', 'RQ4–RQ8', 'review, continuity, capacity,\nquantum problem and preservation', LGREEN, GREEN),
      ('Interoperate and demonstrate', 'RQ9–RQ10', 'owners and supported semantics;\nprospective test and full cost', 'white', BLUE)]
for k, (t, code, b, fc, ec) in enumerate(rq):
    y = 21.5 - k * 10.5
    ax.add_patch(FancyBboxPatch((1, y), 99, 8.8, boxstyle='round,pad=0.2,rounding_size=0.8', fc=fc, ec=ec, lw=0.8))
    ax.text(3, y + 5.9, t, fontsize=8, color=DARK, family=BOLD, va='center')
    ax.text(3, y + 2.5, code, fontsize=7.5, color=ec, va='center', family=BOLD)
    ax.text(50, y + 4.4, b, fontsize=7.5, color=DARK, va='center', linespacing=1.3)
save(fig, 'P2_fig6')

# ============================================================ Figure 7
fig, ax = canvas(2.4, 40)
ax.text(40, 37, 'Classical computation', ha='center', fontsize=8, color=DARK, family=BOLD)
ax.text(80, 37, 'Quantum computation', ha='center', fontsize=8, color=DARK, family=BOLD)
ax.text(1, 25.5, 'Conventional\nbaseline', fontsize=7.5, color=GREY, va='center', linespacing=1.2)
ax.text(1, 12.5, 'EA capacity', fontsize=7.5, color=GREEN, va='center')
cells = [(22, 20, 'competent conventional system\n+ classical solution', 'white', BLUE),
         (62, 20, 'competent conventional system\n+ quantum solution', 'white', BLUE),
         (22, 7, 'EA adaptation\n+ classical solution', LGREEN, GREEN),
         (62, 7, 'EA adaptation\n+ quantum solution', LGREEN, GREEN)]
for x, y, t, fc, ec in cells:
    box(ax, x, y, 36, 11, t, ec=ec, fc=fc, ts=7.5)
ax.text(1, 1.5, 'Same question and decision conditions; preparation and adaptation accounted for.', fontsize=7.5, color=GREEN)
save(fig, 'P2_fig7')
