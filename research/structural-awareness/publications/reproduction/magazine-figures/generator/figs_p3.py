from build import *
K = 'P3 · Minimal requalification'
def kk(n): return K + f' · Fig. {n}'


@figure('P3_F01')
def p3f1(nt):
    f = Fig(kk(1), 'Three queries to separate three conflicting pairs',
            'Mathematical instance: six states (g,t); each pair shares g and differs in t.', notitle=nt)
    y = f.y
    xl = 64
    cx = [560, 760, 960]
    cw = 170
    rh = 76
    f.rect(cx[2] - cw / 2, y - 8, cw, 56 + 3 * rh + 72, fill=TONES['teal']['fill'], rx=12)
    f.label(xl, y + 10, 'Pair to be separated', color=SLATE)
    for c, q in zip(cx, ['Q_a', 'Q_b', 'Q_c']):
        f.text(c, y + 6, q, size=24, wt=600, fill=INK, anchor='middle', fam='serif', it=True)
    y += 56
    f.line(xl, y, 1136, y, stroke='#6B7C8C', sw=1.6)
    pairs = [('u_1 = {(1,0), (1,1)}', [1, 0, 1]), ('u_2 = {(2,0), (2,1)}', [1, 1, 1]), ('u_3 = {(3,0), (3,1)}', [0, 1, 1])]
    for i, (lab, marks) in enumerate(pairs):
        yy = y + i * rh
        f.text(xl, yy + rh / 2 - 12, lab, size=21, fill=INK, wt=500)
        for c, m in zip(cx, marks):
            if m:
                f.tick(c, yy + rh / 2, 15)
            else:
                f.line(c - 10, yy + rh / 2, c + 10, yy + rh / 2, stroke='#B3BFCB', sw=2.4, cap='round')
        f.line(xl, yy + rh, 1136, yy + rh, stroke=HAIR, sw=1.2)
    yy = y + 3 * rh
    f.line(xl, yy, 1136, yy, stroke='#6B7C8C', sw=1.6)
    f.text(xl, yy + 26, 'Full cost', size=21, wt=600, fill=INK)
    for c, v, col in zip(cx, ['3', '3', '5'], [INK, INK, TEAL_D]):
        f.text(c, yy + 14, v, size=34, wt=600, fill=col, anchor='middle', fam='serif')
    f.y = yy + 104
    f.takeaway('Q_c covers all three pairs for 5; Q_a + Q_b cover them for 6.', size=22)
    return f


@figure('P3_F02')
def p3f2(nt):
    f = Fig(kk(2), 'The exact minimum is five',
            'The five feasible covers of the instance; costs are stipulated, not measured times.', notitle=nt)
    y = f.y
    data = [('Q_c', 5), ('Q_a + Q_b', 6), ('Q_a + Q_c', 8), ('Q_b + Q_c', 8), ('Q_a + Q_b + Q_c', 11)]
    x0, x1 = 300, 1090
    X = lambda v: x0 + v / 12 * (x1 - x0)
    rh, bh = 66, 34
    top = y
    for t in range(0, 13, 2):
        f.line(X(t), top - 6, X(t), top + 5 * rh, stroke='#E6ECF1', sw=1.3)
        f.text(X(t), top + 5 * rh + 10, str(t), size=15, fill=BODY, anchor='middle')
    f.line(x0, top - 6, x0, top + 5 * rh, stroke='#6B7C8C', sw=1.6)
    for i, (lab, v) in enumerate(data):
        yy = top + i * rh
        f.text(x0 - 22, yy + rh / 2 - 13, lab, size=20, wt=600 if i == 0 else 500, fill=INK, anchor='end', fam='serif', it=True)
        f.rect(x0, yy + (rh - bh) / 2, X(v) - x0, bh, fill=TEAL if i == 0 else '#9FB2C6', rx=4)
        f.text(X(v) + 14, yy + rh / 2 - 15, str(v), size=22, wt=700, fill=TEAL_D if i == 0 else BODY, fam='serif')
    f.text((x0 + x1) / 2, top + 5 * rh + 44, 'Total cost (stipulated units)', size=16, wt=500, fill=INK, anchor='middle')
    f.y = top + 5 * rh + 90
    f.takeaway('128 binary assignments enumerated; a single minimum-energy assignment.', size=21)
    return f


@figure('P3_F03')
def p3f3(nt):
    f = Fig(kk(3), 'Quantum search proposes; verification checks', notitle=nt)
    y = f.y + 6
    w, g = 320, 56
    xs = [64 + i * (w + g) for i in range(3)]
    specs = [('Qualified problem', ['Pairs, sources and costs', 'Constraints and version'], 'n'),
             ('QUBO encoding', ['Energy and penalties', 'Diagonal Hamiltonian'], 'n'),
             ('Variational circuit', ['Prepare and measure', 'Candidates and energies'], 'blue')]
    h = max(f.need(w, t, l, 22, 18) for t, l, _ in specs) + 6
    for x, (t, l, tone) in zip(xs, specs):
        f.card(x, y, w, h, t, l, tone, tsize=22, bsize=18, center=True, bar='top')
    for a, b in zip(xs[:-1], xs[1:]):
        f.arrow(a + w + 8, y + h / 2, b - 8, y + h / 2)
    y2 = y + h + 92
    f.card(xs[1], y2, w, h, 'Classical optimizer', ['Adjusts the parameters', 'Repeats the search'], 'n', tsize=22, bsize=18,
           center=True, bar='top')
    f.card(xs[2], y2, w, h, 'Classical verifier', ['Coverage, cost and profile', 'Query still eligible'], 'teal', tsize=22,
           bsize=18, center=True, bar='top')
    f.arrow(xs[2] + w / 2, y + h + 8, xs[2] + w / 2, y2 - 8, color=TEAL, sw=2.4)
    f.arrow(xs[2] - 8, y2 + h / 2, xs[1] + w + 8, y2 + h / 2)
    f.elbow([(xs[1] + w / 2, y2 - 8), (xs[1] + w / 2, y + h + 46), (xs[2] + 60, y + h + 46), (xs[2] + 60, y + h + 8)])
    f.y = y2 + h
    return f


@figure('P3_F04')
def p3f4(nt):
    f = Fig(kk(4), 'A local change of one coefficient can change both bits',
            'The four assignments are evaluated exactly; each energy has a unique minimum.', notitle=nt)
    y = f.y
    cw, rh = 150, 92
    def grid(x0, eq, vals, mn):
        f.text(x0 + 70 + cw, y, eq, size=24, wt=500, fill=INK, anchor='middle', fam='serif', it=True)
        yy = y + 52
        for j, lab in enumerate(['y = 0', 'y = 1']):
            f.text(x0 + 100 + cw * j + cw / 2, yy, lab, size=17, wt=600, fill=SLATE, anchor='middle', track=0.4)
        yy += 36
        for i in range(2):
            f.text(x0 + 76, yy + i * rh + rh / 2 - 12, f'x = {i}', size=17, wt=600, fill=SLATE, anchor='end', track=0.4)
            for j in range(2):
                v = vals[i][j]
                is_min = (i, j) == mn
                cx = x0 + 100 + cw * j
                f.rect(cx + 4, yy + i * rh + 4, cw - 8, rh - 8, fill=TONES['teal']['fill'] if is_min else '#F4F7FA',
                       stroke=TEAL if is_min else HAIR, sw=2.2 if is_min else 1.2, rx=10)
                f.text(cx + cw / 2, yy + i * rh + rh / 2 - 15, ('−' if v < 0 else '') + str(abs(v)), size=30, wt=600,
                       fill=TEAL_D if is_min else INK, anchor='middle', fam='serif')
        return yy + 2 * rh
    b0 = grid(64, 'E_0 = −3x − 2y + 4xy', [[0, -2], [-3, -1]], (1, 0))
    grid(64 + 560, 'E_1 = −x − 2y + 4xy', [[0, -2], [-1, 1]], (0, 1))
    f.arrow(64 + 100 + 2 * cw + 20, y + 52 + 36 + rh, 64 + 560 + 60, y + 52 + 36 + rh, color=AMBER, sw=2.4)
    f.text((64 + 100 + 2 * cw + 20 + 64 + 560 + 60) / 2 - 20, y + 52 + 36 + rh - 40, 'Only −3x becomes −x', size=15, wt=600,
           fill='#7A3F07', anchor='middle')
    f.y = b0 + 40
    f.takeaway('The optimum moves from (1,0) to (0,1): keeping the terms does not guarantee local search.', size=21)
    return f


@figure('P3_F05')
def p3f5(nt):
    f = Fig(kk(5), 'A plan can conform without identifying the rule applied',
            'Proposed instance: two vehicles, four groups and six candidate plans.', notitle=nt)
    y = f.y
    f.label(64, y, 'Inputs', color=SLATE)
    y += 34
    specs = [dict(title='Authorized input', lines=['Eligible plan and records', 'Versions and access time'], tone='n'),
             dict(title='Two declared rules', lines=['Punctuality / occupancy', 'Hard constraints first'], tone='n'),
             dict(title='Reserved reference', lines=['Real state and rule', 'Only for scoring'], tone='amber')]
    h, bx = f.cards_row(y, specs, gap=52, tsize=21, bsize=18, bar='top', arrows=False)
    f.arrow(bx[0][0] + bx[0][2] + 8, y + h / 2, bx[1][0] - 8, y + h / 2)
    f.rect(bx[2][0], y, bx[2][2], h, stroke=AMBER, sw=1.8, rx=12, extra='stroke-dasharray="7 6"')
    y += h + 40
    f.label(64, y, 'Questions the verifier asks', color=SLATE)
    y += 34
    specs2 = [dict(title='Q1: conformity', lines=['Can the declared rule select that plan in the admitted state?'], tone='teal'),
              dict(title='Q2: identification', lines=['Which rule was actually applied?', 'It can remain open even when Q1 closes.'], tone='blue')]
    h2, _ = f.cards_row(y, specs2, gap=52, tsize=21, bsize=18, bar='top', arrows=False)
    f.y = y + h2 + 36
    f.takeaway('The verifier separates a supported answer, ambiguity and a useful new observation.', size=21)
    return f


@figure('P3_F06')
def p3f6(nt):
    f = Fig(kk(6), 'Three families: three objectives and three certificates', notitle=nt)
    y = f.y
    xl, wl, xr = 64, 440, 600
    wr = 1136 - xr
    f.label(xl, y, 'Family and objective', color=SLATE)
    f.label(xr, y, 'Certificate', color=SLATE)
    y += 38
    rows = [('PC · find insufficiency', 'Find a conflicting pair', ['Same information delivered', 'Different answers'], 'amber'),
            ('PS · select queries', 'Separate all pairs', ['Sufficient coverage', 'Eligible sources'], 'blue'),
            ('PR · repair', 'Choose interventions', ['Feasible and authorized actions', 'New verified basis'], 'teal')]
    ch, g = 118, 28
    for i, (a, b, c, tone) in enumerate(rows):
        yy = y + i * (ch + g)
        f.card(xl, yy, wl, ch, a, [b], tone, tsize=22, bsize=19, center=True, bar='left', gap=8)
        f.arrow(xl + wl + 10, yy + ch / 2, xr - 10, yy + ch / 2)
        f.card(xr, yy, wr, ch, None, c, 'n', bsize=19, center=True, bar='left')
    f.y = y + 3 * ch + 2 * g
    return f
