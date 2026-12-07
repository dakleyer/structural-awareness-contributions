from build import *
import math
K = 'P4 · Adaptive requalification'
def kk(n): return K + f' · Fig. {n}'


@figure('P4_F01')
def p4f1(nt):
    f = Fig(kk(1), 'Computational precision does not replace the validity of its model',
            'Two failure marginals of 0.1 and 0.1; policy threshold τ = 0.05.', notitle=nt)
    y = f.y + 64
    x0, x1 = 330, 1110
    X = lambda v: x0 + v / 0.10 * (x1 - x0)
    rows = [('Marginals only', 'Admissible joint range', 0.10, 'amber'), ('Qualified evidence', 'Joint bound ≤ 0.03', 0.03, 'teal')]
    rh = 130
    top = y
    bot = y + 2 * rh
    f.line(X(0.05), top - 34, X(0.05), bot + 4, stroke=RED, sw=2.2, dash='7 6')
    f.text(X(0.05), top - 62, 'Policy threshold τ = 0.05', size=16, wt=600, fill='#7B232A', anchor='middle')
    for i, (lab, sub, hi, tone) in enumerate(rows):
        yy = y + i * rh
        f.text(64, yy + rh / 2 - 12, lab, size=21, wt=600, fill=INK, maxw=230)
        t = TONES[tone]
        f.rect(X(0), yy + 36, X(hi) - X(0), 46, fill=t['fill'], stroke=t['bar'], sw=2, rx=8)
        if hi >= 0.1:
            f.text((X(0) + X(hi)) / 2, yy + 36 + (46 - 19 * 1.38) / 2, sub, size=19, wt=600, fill=t['ink'], anchor='middle')
        else:
            f.text((X(0) + X(hi)) / 2, yy + 36 + (46 - 19 * 1.38) / 2, sub, size=19, wt=600, fill=t['ink'], anchor='middle')
        if i < 1:
            f.line(64, yy + rh, 1136, yy + rh, stroke=HAIR, sw=1.2)
    # independence point on row 1
    px = X(0.01)
    f.circle(px, y + 59, 9, fill=TEAL, stroke='#FFFFFF', sw=3)
    f.line(px, y + 36, px, y + 14, stroke=TEAL, sw=1.6)
    f.text(px + 8, y - 10, '0.01 with independence', size=16, wt=600, fill=TEAL_D)
    # axis
    ay = bot + 6
    f.line(x0, ay, x1, ay, stroke='#6B7C8C', sw=1.6)
    for v in (0, 0.01, 0.03, 0.05, 0.10):
        f.line(X(v), ay, X(v), ay + 7, stroke='#6B7C8C', sw=1.4)
        f.text(X(v), ay + 14, f'{v:.2f}', size=16, fill=BODY, anchor='middle')
    f.text((x0 + x1) / 2, ay + 52, 'Joint failure probability', size=16, wt=500, fill=INK, anchor='middle')
    f.y = ay + 100
    f.takeaway('The robust guarantee depends on the admitted set, not only on a point estimate.', size=21)
    return f


@figure('P4_F02')
def p4f2(nt):
    f = Fig(kk(2), 'Four objects that must remain in correspondence', notitle=nt)
    y = f.y
    w, g = 480, 112
    specs = [('Receiving contract K', ['Operation, question and authority', 'Precision, tolerance and deadline'], 'blue'),
             ('Model M', ['Dependencies, states and evolution', 'Failure F and horizon T'], 'n'),
             ('Certificate W', ['Guarantee and validity conditions', 'Problem version covered'], 'teal'),
             ('Computational artifact A', ['Preparation, oracle or Hamiltonian', 'Access, circuit and parameters'], 'amber')]
    h = max(f.need(w, t, l, 23, 18) for t, l, _ in specs) + 10
    vg = 88
    pos = [(64, y), (64 + w + g, y), (64, y + h + vg), (64 + w + g, y + h + vg)]
    for (x, yy), (t, l, tone) in zip(pos, specs):
        f.card(x, yy, w, h, t, l, tone, tsize=23, bsize=18, center=True, bar='top', gap=10)
    def dbl(x1, y1, x2, y2):
        f.arrow(x1, y1, x2, y2, color='#6B7C8C', sw=2.2)
        f.arrow(x2, y2, x1, y1, color='#6B7C8C', sw=2.2)
    dbl(64 + w + 10, y + h / 2, 64 + w + g - 10, y + h / 2)
    dbl(64 + w + 10, y + h + vg + h / 2, 64 + w + g - 10, y + h + vg + h / 2)
    dbl(64 + w / 2, y + h + 10, 64 + w / 2, y + h + vg - 10)
    dbl(64 + w + g + w / 2, y + h + 10, 64 + w + g + w / 2, y + h + vg - 10)
    f.y = y + 2 * h + vg
    return f


@figure('P4_F03')
def p4f3(nt):
    f = Fig(kk(3), 'An exact analytic reference to check the certificate',
            'Synthetic absorbing model: p_0 = 0; q = 0.005; bound = 1 − 0.995^T.', notitle=nt)
    y = f.y + 70
    cx, cy, cw, chh = 190, y, 900, 380
    vals = [1 - 0.995 ** t for t in range(11)]
    c = Chart(f, cx, cy, cw, chh, (0, 10), (0, 0.05), list(range(11)), [0, 0.01, 0.02, 0.03, 0.04, 0.05],
              xfmt=str, yfmt=lambda v: f'{v:.2f}', xlabel='Horizon T (steps)', ylabel='Bound R_T')
    pts = [(c.px(t), c.py(v)) for t, v in enumerate(vals)]
    area = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + f' L{pts[-1][0]:.1f} {c.py(0):.1f} L{pts[0][0]:.1f} {c.py(0):.1f} Z'
    f.add(f'<path d="{area}" fill="{TEAL}" opacity="0.08"/>')
    f.path('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), stroke=TEAL, sw=3.4)
    for (a, b) in pts[:-1]:
        f.circle(a, b, 5.5, fill='#FFFFFF', stroke=TEAL, sw=2.6)
    a, b = pts[-1]
    f.circle(a, b, 8.5, fill=TEAL, stroke='#FFFFFF', sw=3)
    f.line(a, b - 14, a, b - 44, stroke=TEAL, sw=1.5)
    f.text(a - 14, b - 82, 'R_{10} ≤ 0.04889', size=22, wt=600, fill=TEAL_D, anchor='end', fam='serif')
    f.text(a - 14, b - 56, 'rounded up', size=15, fill=SLATE, anchor='end')
    f.y = cy + chh + 100
    return f


@figure('P4_F04')
def p4f4(nt):
    f = Fig(kk(4), 'Two positive routes to keep a certificate', notitle=nt)
    y = f.y
    cxl, cxr = 330, 870
    f.text(cxl, y, 'Problem restriction', size=22, wt=600, fill=INK, anchor='middle', fam='serif')
    f.text(cxr, y, 'Faithful unitary re-expression', size=22, wt=600, fill=INK, anchor='middle', fam='serif')
    ey = y + 190
    f.add(f'<ellipse cx="{cxl}" cy="{ey}" rx="240" ry="132" fill="#EAF0F9" stroke="{BLUE}" stroke-width="2.6"/>')
    f.add(f'<ellipse cx="{cxl}" cy="{ey + 38}" rx="130" ry="68" fill="#E5F3F2" stroke="{TEAL}" stroke-width="2.6"/>')
    f.text(cxl, ey - 100, 'Previous C', size=21, wt=600, fill='#173B72', anchor='middle')
    f.text(cxl, ey + 38 - 15, 'New C', size=21, wt=600, fill=TEAL_D, anchor='middle')
    bw, bh = 220, 130
    by = ey - bh / 2 + 10
    f.card(cxr - 250, by, bw, bh, None, ['ρ, F, W', 'and channels Φ'], 'n', bsize=21, center=True, bar='none', align='center')
    f.card(cxr + 30, by, bw, bh, None, ['VρV†, VFV†,', 'VWV†'], 'teal', bsize=21, center=True, bar='none', align='center')
    f.arrow(cxr - 250 + bw + 10, by + bh / 2, cxr + 30 - 10, by + bh / 2, color=TEAL, sw=2.6)
    f.text(cxr - 250 + bw + 30 + (cxr + 20 - cxr + 250 - bw - 30) / 2 - 20, by + bh / 2 - 44, 'V', size=26, wt=600, fill=TEAL_D,
           anchor='middle', fam='serif', it=True)
    ty = ey + 190
    f.text(cxl, ty, 'Same F and T; covered evolutions', size=19, fill=BODY, anchor='middle')
    f.text(cxl, ty + 32, 'The bound does not increase', size=19, wt=600, fill=TEAL_D, anchor='middle')
    f.text(cxr, ty, 'Same problem and horizon', size=19, fill=BODY, anchor='middle')
    f.text(cxr, ty + 32, 'The bound is preserved', size=19, wt=600, fill=TEAL_D, anchor='middle')
    f.line(600, y + 10, 600, ty + 60, stroke=HAIR, sw=1.4)
    f.y = ty + 70
    return f


@figure('P4_F05')
def p4f5(nt):
    f = Fig(kk(5), 'Review what is affected and keep the other branches',
            'Selective-continuity scheme: correspondence is verified on each path.', notitle=nt)
    y = f.y
    w, g = 320, 56
    xs = [64 + i * (w + g) for i in range(3)]
    for x, t in zip(xs, ['Evidence', 'Model / certificate', 'Receiver use']):
        f.text(x + w / 2, y, t, size=17, wt=600, fill=SLATE, anchor='middle', track=1.0, upper=True)
    y += 44
    rows = [('Affected branch', 'amber', [('New dependency', 'Affected relation'), ('Review obligations', 'Revalidate or redo'),
                                          ('New conclusion', 'for this branch')]),
            ('Preserved branch', 'teal', [('Basis preserved', 'No material change'), ('Applicable guarantee', 'Reuse checked'),
                                           ('Continuity', 'supported')])]
    ch = 112
    for r, (lab, tone, cells) in enumerate(rows):
        f.text(64, y, lab, size=14, wt=700, fill=TONES[tone]['bar'], track=1.4, upper=True)
        yy = y + 30
        for x, (a, b) in zip(xs, cells):
            f.card(x, yy, w, ch, a, [b], tone, tsize=21, bsize=18, center=True, align='center', bar='top')
        for p, q in zip(xs[:-1], xs[1:]):
            f.arrow(p + w + 8, yy + ch / 2, q - 8, yy + ch / 2, color=TONES[tone]['bar'])
        y = yy + ch + 40
    f.y = y - 16
    return f


@figure('P4_F06')
def p4f6(nt):
    f = Fig(kk(6), 'A prospective protocol with changes and positive controls', notitle=nt)
    y = f.y
    h, bx = f.cards_row(y, [dict(title='R2: documented tie', tone='n'), dict(title='Freeze rules and resources', tone='n'),
                            dict(title='R3: unprepared change', tone='amber')], gap=64, tsize=21, bar='top', hmin=74, center=True)
    y += h + 46
    f.label(64, y, 'Changes that require review', color=SLATE)
    y += 34
    w, g = (1072 - 2 * 28) / 3, 28
    ch = [('T1', 'Dependency between sources'), ('T2', 'Selective update'), ('T3', 'New receiving question')]
    for i, (t, d) in enumerate(ch):
        x = 64 + i * (w + g)
        f.card(x, y, w, 92, None, [], 'amber', bar='left')
        f.chip(x + 24, y + 28, t, size=15, fill=AMBER)
        f.text(x + 24 + 66, y + 28, d, size=19, wt=600, fill='#7A3F07', maxw=w - 110, lh=1.25)
    y += 92 + 44
    f.label(64, y, 'Controls that must retain value', color=SLATE)
    y += 34
    w2 = (1072 - 28) / 2
    cp = [('CP1', 'Preservable guarantee', 'Restriction or demonstrated transport'), ('CP2', 'Same computation', 'Statistical precision and coverage')]
    for i, (t, a, b) in enumerate(cp):
        x = 64 + i * (w2 + 28)
        f.card(x, y, w2, 108, None, [], 'teal', bar='left')
        f.chip(x + 24, y + 22, t, size=15, fill=TEAL)
        f.text(x + 24 + 74, y + 20, a, size=20, wt=600, fill=TEAL_D)
        f.text(x + 24 + 74, y + 54, b, size=18, fill=BODY, maxw=w2 - 130)
    f.y = y + 108
    return f


@figure('P4_F07')
def p4f7(nt):
    f = Fig(kk(7), 'Certificate, computation and alert keep their own tests', notitle=nt)
    y = f.y
    rows = [('Robust certificate', ['Over all admitted states / channels', 'Bound and policy tolerance'], 'blue'),
            ('Fixed computation', ['QAE / classical comparator, same problem', 'Error, confidence and total cost'], 'n'),
            ('Prospective alert', ['Signals available before the deadline', 'Lead time, false alarms and utility'], 'teal')]
    wl, ch, g = 380, 118, 30
    for i, (t, l, tone) in enumerate(rows):
        yy = y + i * (ch + g)
        f.card(64, yy, wl, ch, t, [], tone, tsize=24, center=True, tfam='serif', bar='left')
        f.card(64 + wl + 56, yy, 1072 - wl - 56, ch, None, l, 'white', bsize=20, center=True, bar='left')
        f.arrow(64 + wl + 8, yy + ch / 2, 64 + wl + 48, yy + ch / 2)
    f.y = y + 3 * ch + 2 * g + 34
    f.takeaway('The contract links the three questions; one test does not replace the others.', size=21)
    return f
