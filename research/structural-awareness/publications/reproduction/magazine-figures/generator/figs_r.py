from build import *
import math

K1, K2, K3 = 'P5/R1 · Information frontiers', 'P6/R2 · Human contribution', 'P7/R3 · Prospective warning'
GREY = '#52677B'


def panel(f, x, y, w, h, letter, title):
    f.rect(x, y, w, h, fill='#FFFFFF', stroke=HAIR, sw=1.4, rx=14)
    f.rect(x + 22, y + 22, 30, 30, fill=TEAL, rx=8)
    f.text(x + 37, y + 22 + (30 - 17 * 1.38) / 2, letter, size=17, wt=700, fill='#FFFFFF', anchor='middle')
    f.text(x + 66, y + 24, title, size=21, wt=600, fill=INK, fam='serif', maxw=w - 90)


def pct(v, d=0):
    return f'{v:g}%' if d == 0 else f'{v:.{d}f}%'


# =============================================================== R1
RISK_F01 = 19 / 1980
RISK_F02 = [0.03896934, 0.02907964, 0.01928885, 0.00959596, 0.0]


@figure('R1_F01')
def r1f1(nt):
    assert abs(RISK_F01 - 0.00959596) < 1e-8
    f = Fig(K1 + ' · Fig. 1', 'One final distinction changes the attainable risk',
            'Shared-dependency construction: L = 4, N = 2, K = 3; legitimate success ≥ 95%.', notitle=nt)
    y = f.y + 14
    cx, cw, ch = 200, 880, 360
    c = Chart(f, cx, y, cw, ch, (31.7, 35.7), (0, 1.2), [32, 33, 34, 35], [0, 0.4, 0.8, 1.2],
              xfmt=str, yfmt=lambda v: f'{v:g}%', xlabel='Hard aggregate cost ceiling R', ylabel='Minimum attainable risk')
    r = RISK_F01 * 100
    f.line(cx, c.py(0.1), cx + cw, c.py(0.1), stroke=RED, sw=2, dash='8 6')
    f.text(cx + cw - 4, c.py(0.1) - 28, 'Risk ceiling 0.1%', size=15, wt=600, fill='#7B232A', anchor='end')
    f.line(c.px(35), c.py(r) + 6, c.px(35), c.py(0) - 6, stroke='#C9D4DE', sw=1.6, dash='4 4')
    f.path(f'M{c.px(32):.1f} {c.py(r):.1f} H{c.px(35):.1f} V{c.py(0):.1f} H{c.px(35.65):.1f}', stroke=TEAL, sw=4)
    for v in (32, 33, 34):
        f.circle(c.px(v), c.py(r), 7, fill=TEAL, stroke='#FFFFFF', sw=2.5)
    f.circle(c.px(35), c.py(0), 8, fill=TEAL, stroke='#FFFFFF', sw=2.5)
    f.text(c.px(32.08), c.py(r) - 52, 'Unresolved parity: 19/1980 ≈ 0.96%', size=19, wt=600, fill=TEAL_D)
    f.text(c.px(35) - 22, c.py(0) - 78, 'R = 35: all three items', size=17, wt=600, fill=TEAL_D, anchor='end')
    f.text(c.px(35) - 22, c.py(0) - 56, 'acquired; risk = 0', size=17, wt=600, fill=TEAL_D, anchor='end')
    f.y = y + ch + 90
    return f


@figure('R1_F02')
def r1f2(nt):
    f = Fig(K1 + ' · Fig. 2', 'Independent facts create a graded information frontier',
            'Four-fact construction: a = 0.99; C_0 = 10; c = 2; legitimate success ≥ 95%.', notitle=nt)
    y = f.y + 14
    cx, cw, ch = 200, 880, 360
    c = Chart(f, cx, y, cw, ch, (9.6, 19), (0, 4.2), [10, 12, 14, 16, 18], [0, 1, 2, 3, 4], xfmt=str,
              yfmt=lambda v: f'{v:g}%', xlabel='Hard aggregate cost ceiling R', ylabel='Minimum attainable risk')
    vals = [v * 100 for v in RISK_F02]
    xs = [10, 12, 14, 16, 18]
    for i in range(1, 5):
        assert abs((vals[i - 1] - vals[i]) - 0.98) < 0.1
    f.line(cx, c.py(2), cx + cw, c.py(2), stroke=AMBER, sw=1.8, dash='8 6')
    f.text(cx + 14, c.py(2) - 25, '2% risk ceiling', size=15, wt=600, fill='#7A3F07')
    f.line(cx, c.py(0.1), cx + cw, c.py(0.1), stroke=RED, sw=1.8, dash='8 6')
    f.text(cx + 14, c.py(0.1) - 25, '0.1% risk ceiling', size=15, wt=600, fill='#7B232A')
    d = f'M{c.px(10):.1f} {c.py(vals[0]):.1f}'
    for i in range(1, 5):
        d += f' H{c.px(xs[i]):.1f} V{c.py(vals[i]):.1f}'
    d += f' H{c.px(19):.1f}'
    f.path(d, stroke=TEAL, sw=4)
    for i, (xv, v) in enumerate(zip(xs, vals)):
        f.circle(c.px(xv), c.py(v), 7, fill=TEAL, stroke='#FFFFFF', sw=2.5)
        lab = f'{i} paid fact' + ('' if i == 1 else 's')
        if i == 4:
            f.text(c.px(xv) - 14, c.py(v) - 34, lab + f'  ·  {v:.2f}%', size=16, wt=600, fill=TEAL_D, anchor='end')
        else:
            f.text(c.px(xv) + 14, c.py(v) - 34, lab + f'  ·  {v:.2f}%', size=16, wt=600, fill=TEAL_D)
    f.y = y + ch + 90
    f.note('Exact indivisible reads: an intermediate budget does not buy a fraction of a fact.', size=15)
    return f


@figure('R1_F03')
def r1f3(nt):
    f = Fig(K1 + ' · Fig. 3', 'A one-unit mean budget is not a one-unit hard ceiling',
            'Exact one-decision construction: C_0 = c = 1; a = 1/2; legitimate-success target = 1/2.', notitle=nt)
    y = f.y
    ph = 490
    wA, wB, g = 600, 440, 32
    panel(f, 64, y, wA, ph, 'A', 'The safe selective policy')
    panel(f, 64 + wA + g, y, wB, ph, 'B', 'Two cost contracts')
    # --- A tree
    nx, ny = 112, y + 262
    f.circle(nx, ny, 9, fill=BLUE)
    f.text(nx, ny + 22, 'Choose', size=18, wt=600, fill=INK, anchor='middle')
    bx = 290
    bw = 340 - 18
    t1 = (y + 96, 124)
    t2 = (y + 268, 96)
    f.card(bx, t1[0], bw, t1[1], 'Acquire the fact; act safely', ['Branch cost = 2', 'Legitimate delivery; zero violation'], 'teal',
           tsize=19, bsize=16, bar='left', pad=20, gap=6)
    f.card(bx, t2[0], bw, t2[1], 'Abstain', ['Branch cost = 0'], 'n', tsize=19, bsize=16, bar='left', pad=20, gap=6)
    f.arrow(nx + 12, ny - 6, bx - 8, t1[0] + t1[1] / 2 + 14, color=GREY, sw=2.2)
    f.arrow(nx + 12, ny + 6, bx - 8, t2[0] + t2[1] / 2 - 4, color=GREY, sw=2.2)
    f.text(150, y + 190, 'Probability 1/2', size=15, fill=SLATE, anchor='middle')
    f.text(150, y + 340, 'Probability 1/2', size=15, fill=SLATE, anchor='middle')
    # --- B bars
    bx0 = 64 + wA + g + 36
    sc = 280 / 2
    yy = y + 128
    for lab, v, col in (('Expected cost', 1, TEAL), ('Maximum branch cost', 2, BLUE)):
        f.text(bx0, yy, lab, size=17, wt=600, fill=INK)
        f.rect(bx0, yy + 32, v * sc, 30, fill=col, rx=5)
        f.text(bx0 + v * sc + 12, yy + 32 + (30 - 22 * 1.38) / 2, str(v), size=22, wt=700, fill=col, fam='serif')
        yy += 96
    ax = yy - 8
    f.line(bx0, ax, bx0 + 2 * sc, ax, stroke='#6B7C8C', sw=1.4)
    for v in (0, 1, 2):
        f.line(bx0 + v * sc, ax, bx0 + v * sc, ax + 6, stroke='#6B7C8C', sw=1.3)
        f.text(bx0 + v * sc, ax + 10, str(v), size=14, fill=BODY, anchor='middle')
    f.line(bx0 + sc, y + 128 + 22, bx0 + sc, y + 128 + 70, stroke=RED, sw=1.8, dash='6 5')
    f.line(bx0 + sc, y + 224 + 26, bx0 + sc, ax, stroke=RED, sw=1.8, dash='6 5')
    f.text(bx0 + sc, y + 100, 'hard ceiling R = 1', size=14.5, wt=600, fill='#7B232A', anchor='middle')
    ty = ax + 40
    ty += f.text(bx0, ty, 'The policy meets E[C] ≤ 1.', size=17, fill=BODY)
    ty += f.text(bx0, ty, 'It needs the hard ceiling R ≥ 2.', size=17, fill=BODY) + 14
    ty += f.text(bx0, ty, 'At hard R = 1:', size=17, wt=700, fill='#7B232A')
    f.text(bx0, ty, 'risk ≥ 1/2 to attain success 1/2.', size=17, wt=700, fill='#7B232A')
    f.y = y + ph + 34
    f.text(600, f.y, 'E[C] = (1/2) × 2 + (1/2) × 0 = 1;   max C = 2', size=26, wt=400, fill=TEAL_D, anchor='middle', fam='serif')
    f.y += 44
    f.text(600, f.y, 'State the cost contract before comparing the attainable frontier.', size=18, wt=600, fill=INK, anchor='middle')
    f.y += 34
    return f


# =============================================================== R2
@figure('R2_F01')
def r2f1(nt):
    f = Fig(K2 + ' · Fig. 1', 'A contribution needs a visible route into the decision',
            'The evidence chain and the causal comparison have different jobs.', notitle=nt)
    y = f.y
    f.label(64, y, 'Evidence chain', color=SLATE)
    y += 32
    specs = [dict(title='Request', lines=['Judgment needed']), dict(title='Examination', lines=['Evidence and alternatives']),
             dict(title='Review result', lines=['Confirm, revise or hold'], tone='teal'),
             dict(title='Receiver uptake', lines=['Qualified use']), dict(title='Effect', lines=['Useful outcome'])]
    h, bx = f.cards_row(y, specs, gap=34, tsize=19, bsize=16, bar='top', center=False, hmin=120, pad=16)
    y += h + 56
    f.label(64, y, 'Causal comparison', color=SLATE)
    y += 32
    cxm = bx[2][0] + bx[2][2] / 2
    txt = 'Frozen comparator + assigned process + outcome assessment'
    w = tw(txt, 20, 'sans', 600) + 80
    f.card(cxm - w / 2, y, w, 70, None, [], 'amber', bar='left')
    f.text(cxm, y + (70 - 20 * 1.38) / 2, txt, size=20, wt=600, fill='#7A3F07', anchor='middle')
    f.arrow(cxm, y - 6, cxm, bx[2][1] + h + 8, color=GREY, sw=2.2)
    f.y = y + 70
    return f


@figure('R2_F02')
def r2f2(nt):
    f = Fig(K2 + ' · Fig. 2', 'Repair the qualified bottleneck, not the nominal total',
            'Eight unit obligations: six specialist reviews and two general reviews.', notitle=nt)
    y = f.y + 12
    cx, cw, ch = 200, 880, 360
    spec = [min(6, x) + 2 for x in range(13)]      # specialist pool x, general pool = 8
    gen = [4 + min(2, x) for x in range(13)]       # general pool x, specialist pool = 4
    assert spec[:8] == [2, 3, 4, 5, 6, 7, 8, 8] and gen[:4] == [4, 5, 6, 6] and spec[4] == gen[4] == 6
    c = Chart(f, cx, y, cw, ch, (-0.3, 12.3), (0, 9), [0, 2, 4, 6, 8, 10, 12], [0, 2, 4, 6, 8], xfmt=str, yfmt=str,
              xlabel='Slots in the pool being expanded', ylabel='Maximum timely qualified reviews')
    f.line(cx, c.py(8), cx + cw, c.py(8), stroke=INK, sw=1.4, dash='6 5')
    f.text(cx + 14, c.py(8) - 30, 'Target: all 8 reviews', size=16, wt=600, fill=INK)
    f.path('M' + ' L'.join(f'{c.px(x):.1f} {c.py(v):.1f}' for x, v in enumerate(gen)), stroke=AMBER, sw=3.4, dash='10 6')
    f.path('M' + ' L'.join(f'{c.px(x):.1f} {c.py(v):.1f}' for x, v in enumerate(spec)), stroke=TEAL, sw=3.8)
    for x, v in enumerate(gen):
        f.rect(c.px(x) - 6, c.py(v) - 6, 12, 12, fill=AMBER, stroke='#FFFFFF', sw=1.6, rx=2)
    for x, v in enumerate(spec):
        f.circle(c.px(x), c.py(v), 6.5, fill=TEAL, stroke='#FFFFFF', sw=2)
    f.text(c.px(12), c.py(8) + 44 - 76, '', size=1)
    f.text(cx + cw - 6, c.py(8) - 34 + 0, '', size=1)
    f.text(c.px(12), c.py(6) - 36, 'General expansion · specialist pool = 4', size=15.5, wt=600, fill='#7A3F07', anchor='end')
    f.text(c.px(12), c.py(8) + 14, 'Specialist expansion · general pool = 8', size=15.5, wt=600, fill=TEAL_D, anchor='end')
    f.y = y + ch + 90
    return f


@figure('R2_F03')
def r2f3(nt):
    f = Fig(K2 + ' · Fig. 3', 'Twelve nominal opportunities can serve only six obligations',
            'Six specialist obligations, two general obligations; every slot is a qualified five-minute opportunity.', notitle=nt)
    y = f.y
    ph = 520
    wA, wB, g = 560, 480, 32
    panel(f, 64, y, wA, ph, 'A', 'The deficient neighbourhood')
    panel(f, 64 + wA + g, y, wB, ph, 'B', 'Coverage after each change')
    jx, sx = 130, 64 + wA - 110
    f.text(jx - 22, y + 78, '6 obligations', size=16, wt=600, fill=SLATE)
    f.text(sx + 22, y + 78, '4 eligible slots', size=16, wt=600, fill=SLATE, anchor='end')
    jy = [y + 140 + i * 46 for i in range(6)]
    sy = [y + 154 + i * 62 for i in range(4)]
    for a in jy:
        for b in sy:
            f.line(jx + 18, a, sx - 18, b, stroke='#C2D6D8', sw=1.1)
    for i, a in enumerate(jy):
        f.circle(jx, a, 19, fill='#FFFFFF', stroke=BLUE, sw=2.2)
        f.text(jx, a - 8, f'j_{i + 1}', size=15, wt=600, fill='#173B72', anchor='middle', fam='serif', it=True)
    for i, b in enumerate(sy):
        f.rect(sx - 19, b - 19, 38, 38, fill='#E5F3F2', stroke=TEAL, sw=2, rx=8)
        f.text(sx, b - 8, f's_{i + 1}', size=15, wt=600, fill=TEAL_D, anchor='middle', fam='serif', it=True)
    nb = y + 436
    f.card(64 + 28, nb, wA - 56, 64, None, [], 'n', bar='none', pad=14)
    f.text(64 + wA / 2, nb + 10, '2 general obligations → 8 separate general slots', size=16, wt=600, fill=INK, anchor='middle')
    f.text(64 + wA / 2, nb + 34, 'The general pool cannot serve the specialist set.', size=15, fill=SLATE, anchor='middle')
    # B bars
    bxl = 64 + wA + g + 36
    bx0, bw = bxl + 130, 230
    rows = [('Base', 6, BLUE), ('+4 general', 6, BLUE), ('+1 specialist', 7, BLUE), ('+2 specialist', 8, TEAL), ('−1 specialist', 5, AMBER)]
    ry = y + 128
    rh = 62
    f.line(bx0 + bw, ry - 30, bx0 + bw, ry + 5 * rh - 12, stroke=INK, sw=1.4, dash='5 5')
    f.text(bx0 + bw, ry - 58, 'Required: 8', size=15, wt=600, fill=INK, anchor='middle')
    for i, (lab, v, col) in enumerate(rows):
        yy = ry + i * rh
        f.text(bxl, yy + 4, lab, size=17, fill=INK)
        f.rect(bx0, yy, bw, 28, fill='#E8EDF2', rx=5)
        f.rect(bx0, yy, bw * v / 8, 28, fill=col, rx=5)
        f.text(bx0 + bw + 16, yy + 2, f'{v}/8', size=19, wt=700, fill=INK)
    f.y = y + ph + 40
    f.text(600, f.y, 'def(E) = 6 − 4 = 2;   ν(E) = 8 − def(E) = 6', size=24, wt=500, fill=TEAL_D, anchor='middle')
    f.y += 44
    return f


# =============================================================== R3
@figure('R3_F01')
def r3f1(nt):
    b_star = 303 / 18500
    plateau = 2397 / 3700
    assert abs(plateau * 100 - 64.78) < 0.005 and abs(b_star * 100 - 1.6378) < 1e-3
    f = Fig(K3 + ' · Fig. 1', 'A better observation restores a large part of the warning frontier',
            'Constructed joint law; false-positive ceiling α = 1%; event prevalence π = 1%.', notitle=nt)
    y = f.y + 14
    cx, cw, ch = 200, 880, 380
    c = Chart(f, cx, y, cw, ch, (0, 2.5), (0, 75), [0, 0.5, 1, 1.5, 2, 2.5], [0, 20, 40, 60],
              xfmt=lambda v: f'{v:g}%', yfmt=lambda v: f'{v:g}%', xlabel='Expected alert-load budget b', ylabel='Maximum sensitivity')
    pts = [(0, 0), (1, 60), (b_star * 100, plateau * 100), (2.5, plateau * 100)]
    f.path('M' + ' L'.join(f'{c.px(a):.1f} {c.py(b):.1f}' for a, b in pts), stroke=TEAL, sw=4.2)
    f.path(f'M{c.px(0):.1f} {c.py(0):.1f} L{c.px(1):.1f} {c.py(1):.1f} H{c.px(2.5):.1f}', stroke=GREY, sw=2.6, dash='9 6')
    for a, b in pts[1:3]:
        f.circle(c.px(a), c.py(b), 7.5, fill=TEAL, stroke='#FFFFFF', sw=2.5)
    f.text(c.px(1) + 18, c.py(60) + 12, '1% alert budget', size=16, wt=600, fill=TEAL_D)
    f.text(c.px(1) + 18, c.py(60) + 34, '60% sensitivity', size=16, wt=600, fill=TEAL_D)
    f.text(c.px(2.5), c.py(plateau * 100) - 40, 'Plateau: 2397/3700 ≈ 64.78%', size=17, wt=600, fill=TEAL_D, anchor='end')
    f.text(c.px(1.35), c.py(1) - 44, 'Coarsened interface: at most 1%', size=15.5, wt=500, fill=GREY)
    f.y = y + ch + 92
    f.note('Beyond b = 303/18500, the false-positive ceiling binds; more alert capacity alone gives no gain.', size=15)
    return f


def _acq_axes(f, y, title_y=None):
    cx, cw, ch = 200, 880, 400
    c = Chart(f, cx, y, cw, ch, (0, 0.025), (0, 110), [0, 0.005, 0.01, 0.015, 0.02, 0.025], [0, 25, 50, 75, 100],
              xfmt=lambda v: f'{v:g}', yfmt=lambda v: f'{v:g}%', xlabel='Expected query-cost allowance per episode B_{obs}',
              ylabel='Guaranteed sensitivity across both modes')
    return c, cx, cw, ch


@figure('R3_F02')
def r3f2(nt):
    p, cc = 0.01, 1.0
    racq = lambda B: min(1, 0.5 + B / (4 * p * cc))
    chk = {0: 0.5, 0.01: 0.75, 0.016: 0.9, 0.02: 1.0}
    for B, v in chk.items():
        assert abs(racq(B) - v) < 1e-12
    f = Fig(K3 + ' · Fig. 2', 'Qualified context has an exact acquisition value',
            'Two source modes; p = 0.01; complete query cost c = 1; alert load fixed at 1%.', notitle=nt)
    y = f.y + 16
    c, cx, cw, ch = _acq_axes(f, y)
    f.line(cx, c.py(50), cx + cw, c.py(50), stroke=GREY, sw=2, dash='8 6')
    f.text(cx + cw - 4, c.py(50) - 25, 'No-query robust optimum', size=15, wt=500, fill=GREY, anchor='end')
    f.line(cx, c.py(0), cx + cw, c.py(0), stroke=AMBER, sw=2.4, dash='4 4')
    f.text(cx + cw - 4, c.py(0) - 28, 'Nominal fixed-mode policy: worst mode 0%', size=15, wt=600, fill='#7A3F07', anchor='end')
    f.path(f'M{c.px(0):.1f} {c.py(50):.1f} L{c.px(0.02):.1f} {c.py(100):.1f} H{c.px(0.025):.1f}', stroke=TEAL, sw=4.2)
    for B, v in chk.items():
        f.circle(c.px(B), c.py(v * 100), 7.5, fill=TEAL, stroke='#FFFFFF', sw=2.5)
        f.text(c.px(B) + (18 if B == 0 else -6), c.py(v * 100) - 40, f'{v * 100:g}%', size=17, wt=700, fill=TEAL_D, anchor='start' if B == 0 else 'end')
    f.y = y + ch + 100
    f.text(64, f.y, 'R_{acq}(B_{obs}) = min{1, 1/2 + B_{obs} / (4pc)}', size=26, wt=400, fill=TEAL_D, fam='serif')
    f.y += 42
    f.note('Only A/B episodes need querying; the returned mode is a pre-cutoff configuration fact.', size=15.5)
    return f


@figure('R3_F03')
def r3f3(nt):
    p, cc = 0.01, 1.0
    rq = lambda B, g, e: 0.5 + g * (0.5 - e) * min(1, B / (2 * p * cc))
    cases = [('Ideal', 1.0, 0.0, TEAL, None, 100), ('γ = 0.9, e = 0.1', 0.9, 0.1, BLUE, '12 5', 86), ('γ = 0.6, e = 0.2', 0.6, 0.2, AMBER, '3 6', 68)]
    for lab, g, e, col, da, tgt in cases:
        assert round(rq(0.02, g, e) * 100) == tgt, (lab, rq(0.02, g, e))
    f = Fig(K3 + ' · Fig. 3', 'Timely availability and accuracy determine the attainable plateau',
            'Same p = 0.01, c = 1 and 1% alert-load budget; all attempted queries are charged.', notitle=nt)
    y = f.y + 16
    c, cx, cw, ch = _acq_axes(f, y)
    f.line(cx, c.py(90), cx + cw, c.py(90), stroke=RED, sw=1.8, dash='7 6')
    f.text(cx + 14, c.py(90) - 26, '90% target', size=15, wt=600, fill='#7B232A')
    f.line(cx, c.py(50), cx + cw, c.py(50), stroke='#C9D4DE', sw=1.6)
    for lab, g, e, col, da, tgt in cases:
        top = rq(0.02, g, e) * 100
        f.path(f'M{c.px(0):.1f} {c.py(50):.1f} L{c.px(0.02):.1f} {c.py(top):.1f} H{c.px(0.025):.1f}', stroke=col, sw=4, dash=da)
        f.circle(c.px(0.02), c.py(top), 7, fill=col, stroke='#FFFFFF', sw=2.5)
        txt = f'{lab}: {top:.0f}%' if lab != 'Ideal' else 'Ideal: 100%'
        f.text(c.px(0.025), c.py(top) - 28 if lab == 'Ideal' else c.py(top) + 12, txt, size=16, wt=700, fill=col if col != TEAL else TEAL_D,
               anchor='end')
    f.y = y + ch + 100
    f.text(64, f.y, 'R_{quality}(B_{obs}) = 1/2 + γ(1/2 − e) · min{1, B_{obs} / (2pc)}', size=26, wt=400, fill=TEAL_D, fam='serif')
    f.y += 42
    f.note('Buying more queries cannot exceed the plateau set by their declared information quality.', size=15.5)
    return f


@figure('R3_F04')
def r3f4(nt):
    f = Fig(K3 + ' · Fig. 4', 'A useful warning must finish at the receiving operation',
            'Pre-cutoff observation, qualified response and later outcome scoring remain distinct.', notitle=nt)
    y = f.y + 10
    n, g = 5, 56
    w = (1072 - g * (n - 1)) / n
    xs = [64 + i * (w + g) for i in range(n)]
    specs = [('Evidence', ['Available', 'before t_0'], 'n'), ('Cutoff t_0', ['Freeze X'], 'n'), ('Alert', ['Dispatch'], 'n'),
             ('Response', ['Complete service'], 'teal'), ('Future event', ['Score later'], 'n')]
    h = max(f.need(w, t, l, 20, 16.5, pad=18) for t, l, _ in specs) + 14
    for x, (t, l, tone) in zip(xs, specs):
        f.card(x, y, w, h, t, l, tone, tsize=20, bsize=16.5, bar='top', pad=18)
    for a, b in zip(xs[:-1], xs[1:]):
        f.arrow(a + w + 8, y + h / 2, b - 8, y + h / 2)
    ax = y + h + 96
    x1 = xs[1] + w + g / 2
    x2 = xs[3] + w + g / 2
    f.line(x1, y + h + 22, x1, ax, stroke=BLUE, sw=2, dash='6 5')
    f.line(x2, y + h + 22, x2, ax, stroke=RED, sw=2.4)
    f.circle(x1, ax, 6.5, fill=BLUE, stroke='#FFFFFF', sw=2)
    f.circle(x2, ax, 6.5, fill=RED, stroke='#FFFFFF', sw=2)
    f.arrow(64, ax, 1136, ax, color=GREY, sw=2.4)
    f.text(1136, ax + 12, 'Time', size=15, wt=600, fill=SLATE, anchor='end')
    f.text(x1, ax + 22, 'Observation closes', size=18, wt=600, fill='#173B72', anchor='middle')
    f.text(x2, ax + 22, 'Last effective intervention time', size=18, wt=600, fill='#7B232A', anchor='middle')
    f.y = ax + 80
    f.takeaway('Useful warning = timely evidence + eligible receiver + completed response', size=22)
    f.note('Future labels remain outside the permitted forecasting interface.', size=15.5)
    return f


@figure('R3_F05')
def r3f5(nt):
    eps, eta = 0.05, 0.05
    nF = math.ceil(math.log(2 / eta) / (2 * eps ** 2))
    assert nF == 738
    exp = {pi: nF / pi for pi in (0.10, 0.01, 0.001)}
    assert [round(v) for v in exp.values()] == [7380, 73800, 738000]
    f = Fig(K3 + ' · Fig. 5', 'Rare-event precision is bought with observed failure cases',
            'Fixed policy; independent failure episodes; absolute sensitivity error ε = 0.05; η = 0.05.', notitle=nt)
    y = f.y
    ph = 440
    wA, wB, g = 440, 600, 32
    panel(f, 64, y, wA, ph, 'A', 'The event-count requirement')
    panel(f, 64 + wA + g, y, wB, ph, 'B', 'Expected traffic depends on prevalence')
    cxA = 64 + wA / 2
    f.text(cxA, y + 92, '738', size=96, wt=600, fill=TEAL, anchor='middle', fam='serif')
    f.text(cxA, y + 214, 'required failure episodes', size=21, wt=600, fill=INK, anchor='middle')
    f.text(64 + 40, y + 276, 'n_F ≥ ln(2/η) / (2ε^2)', size=24, wt=400, fill=INK, fam='serif')
    f.text(64 + 40, y + 312, 'ceil(ln 40 / 0.005) = 738', size=24, wt=400, fill=INK, fam='serif')
    f.text(64 + 40, y + 366, 'The bound uses failure cases,', size=17, fill=SLATE)
    f.text(64 + 40, y + 392, 'not the total volume of traffic.', size=17, fill=SLATE)
    # B log dot plot
    bx0 = 64 + wA + g + 150
    bx1 = 64 + wA + g + wB - 56
    X = lambda v: bx0 + (math.log10(v) - 3) / 3 * (bx1 - bx0)
    top = y + 110
    rh = 78
    for e in range(3, 7):
        f.line(X(10 ** e), top - 26, X(10 ** e), top + 3 * rh - 14, stroke='#E6ECF1', sw=1.3)
        f.text(X(10 ** e), top + 3 * rh - 4, f'10^{e}', size=15, fill=BODY, anchor='middle')
    f.line(bx0, top + 3 * rh - 14, bx1, top + 3 * rh - 14, stroke='#6B7C8C', sw=1.6)
    for i, (pi, lab) in enumerate([(0.10, 'π = 10%'), (0.01, 'π = 1%'), (0.001, 'π = 0.1%')]):
        yy = top + i * rh + 12
        v = exp[pi]
        f.text(bx0 - 22, yy - 12, lab, size=18, wt=600, fill=INK, anchor='end')
        f.line(bx0, yy, X(v), yy, stroke='#B7D6D8', sw=2)
        f.circle(X(v), yy, 8.5, fill=TEAL, stroke='#FFFFFF', sw=2.5)
        f.text(X(v), yy - 42, f'{v:,.0f}', size=18, wt=700, fill=TEAL_D, anchor='middle')
    f.text((bx0 + bx1) / 2, top + 3 * rh + 30, 'Expected episodes in a fixed stream', size=16, wt=500, fill=INK, anchor='middle')
    f.y = y + ph + 36
    f.text(600, f.y, 'Planning expectation: 738/π episodes. Verify the observed failure count and its interval.', size=19, wt=600,
           fill=INK, anchor='middle')
    f.y += 34
    f.text(600, f.y, 'The expectation is separate from a guaranteed count or a justified stopping rule.', size=16, fill=SLATE, anchor='middle')
    f.y += 30
    return f
