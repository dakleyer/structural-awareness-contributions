from build import *

K = 'P1 · Interface sufficiency'


@figure('P1_F01')
def p1f1(nt):
    f = Fig(K + ' · Fig. 1', 'The data changes; the authorization keeps its history',
            'Deferred-repair example: the question is whether the basis is still valid now.', notitle=nt)
    y = f.y
    h, bx = f.cards_row(y, [
        dict(label='Step 1', title='Authorized', lines=['Reference state v_0', 'Valid mandate and attestation']),
        dict(label='Step 2', title='The state changes', lines=['New state v_1', 'The change is recorded']),
        dict(label='Step 3', title='About to execute', lines=['Is the same repair still justified?'], tone='amber'),
    ], gap=64, tsize=22, bsize=18, bar='top')
    ty = y + h + 56
    cx = [b[0] + b[2] / 2 for b in bx]
    f.line(cx[0], ty, cx[-1], ty, stroke='#B9C6D3', sw=2)
    for c, col, lab in zip(cx, [BLUE, BLUE, AMBER], ['Authorize on v_0', 'Observe v_1', 'Requalify the use']):
        f.circle(c, ty, 9, fill=col, stroke='#FFFFFF', sw=3)
        f.text(c, ty + 24, lab, size=19, wt=600, fill=INK, anchor='middle')
    f.y = ty + 60
    return f


@figure('P1_F02')
def p1f2(nt):
    f = Fig(K + ' · Fig. 2', 'An interface suffices when it keeps the necessary differences', notitle=nt)
    y = f.y
    L, Mx, R = 64, 436, 836
    wL, wM, wR = 300, 328, 300
    hh = 22
    f.label(L, y, 'Admissible state', anchor='start', color=SLATE)
    f.label(Mx, y, 'Information delivered', color=SLATE)
    f.label(R, y, 'Required response', color=SLATE)
    y += 34
    ch = 92
    f.card(L, y, wL, ch, 'World w', [], 'n', center=True, tsize=22)
    f.card(L, y + ch + 44, wL, ch, 'World w′', [], 'n', center=True, tsize=22)
    my = y + ch + 22 - 18
    f.card(Mx, my - 0, wM, ch + 36, 'Same summary', ['o(w) = o(w′)'], 'amber', center=True, tsize=22, bsize=22,
           align='center')
    f.card(R, y, wR, ch, 'Response r(w)', [], 'teal', center=True, tsize=22)
    f.card(R, y + ch + 44, wR, ch, 'A different one: r(w′)', [], 'red', center=True, tsize=22)
    cy = my + (ch + 36) / 2
    f.arrow(L + wL + 12, y + ch / 2, Mx - 12, cy - 22)
    f.arrow(L + wL + 12, y + ch + 44 + ch / 2, Mx - 12, cy + 22)
    f.arrow(Mx + wM + 12, cy - 22, R - 12, y + ch / 2)
    f.arrow(Mx + wM + 12, cy + 22, R - 12, y + ch + 44 + ch / 2)
    f.y = y + 2 * ch + 44 + 40
    f.takeaway('If r(w) ≠ r(w′), that summary cannot answer exactly.')
    return f


@figure('P1_F03')
def p1f3(nt):
    f = Fig(K + ' · Fig. 3', 'Preserving a distinction makes a later question answerable',
            'SA-O2 and change of question: the positive value of preserved information.', notitle=nt)
    y = f.y
    cols = [(64, 330), (438, 324), (806, 330)]
    for (x, w), t in zip(cols, ['Representation', 'Initial question', 'New question']):
        f.label(x, y, t)
    y += 34
    rows = [
        [dict(title='Reduced summary', lines=['Discards the trace']),
         dict(title='Both can answer r_0', tone='n'),
         dict(title='Cannot distinguish', lines=['If it lost what was necessary'], tone='amber')],
        [dict(title='Preserved support', lines=['Retains the distinction'], tone='teal'),
         dict(title='Same capacity for r_0', tone='n'),
         dict(title='Can distinguish', lines=['If r_1 is read from the support'], tone='teal')],
    ]
    for r in rows:
        hmax = 0
        for (x, w), s in zip(cols, r):
            hmax = max(hmax, f.need(w, s.get('title'), s.get('lines', ()), 21, 17))
        for i, ((x, w), s) in enumerate(zip(cols, r)):
            f.card(x, y, w, hmax, s.get('title'), s.get('lines', ()), s.get('tone', 'n'), tsize=21, center=True)
        for i in range(2):
            f.arrow(cols[i][0] + cols[i][1] + 10, y + hmax / 2, cols[i + 1][0] - 10, y + hmax / 2)
        y += hmax + 28
    f.y = y - 4
    return f


@figure('P1_F04')
def p1f4(nt):
    f = Fig(K + ' · Fig. 4', 'Requalifying means separating the pairs the decision needs', notitle=nt)
    y = f.y
    h, bx = f.cards_row(y, [
        dict(label='Before querying', title='Same summary', lines=['Different answers'], tone='amber'),
        dict(label='Eligible query Q', title='Available and authorized', lines=['Supplies the distinction']),
        dict(label='After querying', title='Enriched summary', lines=['Determined answer'], tone='teal'),
    ], gap=64, tsize=21, bsize=18, bar='top')
    y += h + 44
    f.label(64, y, 'Three conflicting pairs, each needing a query that separates it', color=SLATE)
    y += 40
    pairs = [('w_1', 'w_1′', 'Q_1 separates this pair'), ('w_2', 'w_2′', 'Q_1 or Q_2 separates it'),
             ('w_3', 'w_3′', 'Q_2 separates this pair')]
    for (cx_, _, _), (a, b, t) in zip([(b[0] + b[2] / 2, 0, 0) for b in bx], pairs):
        for dx, lab in ((-62, a), (62, b)):
            f.circle(cx_ + dx, y + 30, 30, fill='#FFFFFF', stroke=AMBER, sw=2.6)
            f.text(cx_ + dx, y + 30 - 11, lab, size=20, wt=500, fill=INK, anchor='middle', fam='serif', it=True)
        f.line(cx_ - 30, y + 30, cx_ + 30, y + 30, stroke=AMBER, sw=2.4, dash='5 5')
        f.text(cx_, y + 78, t, size=19, wt=600, fill=TEAL_D, anchor='middle')
    f.y = y + 112
    return f


@figure('P1_F05')
def p1f5(nt):
    f = Fig(K + ' · Fig. 5', 'The same local controls permit different joint risks',
            'QAVA example: p(failure 1) = p(failure 2) = 0.1.', notitle=nt)
    y = f.y
    wL, wR = 330, 420
    hh = f.need(wL, 'Local summary', ['Marginal 1: 0.1', 'Marginal 2: 0.1'], 21, 18)
    hh2 = f.need(wR, 'Receiving question', ['What joint failure risk is supported?'], 21, 18)
    hmax = max(hh, hh2)
    x0 = 64
    f.card(x0, y, wL, hmax, 'Local summary', ['Marginal 1: 0.1', 'Marginal 2: 0.1'], 'n', tsize=21, bsize=18, center=True)
    f.card(x0 + wL + 70, y, wR, hmax, 'Receiving question', ['What joint failure risk is supported?'], 'amber',
           tsize=21, bsize=18, center=True)
    f.arrow(x0 + wL + 12, y + hmax / 2, x0 + wL + 58, y + hmax / 2)
    y += hmax + 54
    # interval axis
    ax0, ax1 = 120, 1080
    X = lambda v: ax0 + v / 0.1 * (ax1 - ax0)
    f.text(600, y, 'Interval compatible with the marginals: [0, 0.1]', size=22, wt=600, fill=BLUE, anchor='middle',
           fam='serif')
    y += 62
    f.rect(X(0), y - 6, X(0.1) - X(0), 12, fill=BLUE, rx=6)
    for v, lab in ((0, '0'), (0.01, '0.01'), (0.05, '0.05'), (0.1, '0.1')):
        f.line(X(v), y - 18, X(v), y + 18, stroke=INK if v else INK, sw=1.6)
        f.text(X(v), y + 28, lab, size=18, fill=BODY, anchor='middle', wt=500)
    f.circle(X(0.01), y, 11, fill=TEAL, stroke='#FFFFFF', sw=3)
    f.line(X(0.01), y + 62, X(0.01), y + 80, stroke=TEAL, sw=1.6)
    f.text(X(0.01) - 6, y + 84, '0.01 requires justified independence', size=19, wt=600, fill=TEAL_D, anchor='start')
    f.y = y + 110
    return f


@figure('P1_F06')
def p1f6(nt):
    f = Fig(K + ' · Fig. 6', 'The tie on the known case opens the prospective test',
            'Prior capacity, adaptation and full cost are scored along the trajectory.', notitle=nt)
    y = f.y
    h, bx = f.cards_row(y, [
        dict(title='R2: repaired case', tone='n'),
        dict(title='Fix capacities', tone='n'),
        dict(title='R3: new context', tone='amber'),
    ], gap=64, tsize=22, bar='top', hmin=78, center=True)
    y += h + 48
    colw = 470
    xs = [64, 1200 - 64 - colw]
    cols = [('Before the change', ['General mechanism installed', 'Sources, permissions and rules fixed',
                                    'Preparation included in the cost'], BLUE),
            ('During operation', ['Legitimate evidence available', 'Recognition and targeted review',
                                   'Continuity and cost observed'], TEAL)]
    top = y
    for x, (hd, items, c) in zip(xs, cols):
        f.rect(x, y + 4, 36, 4, fill=c, rx=2)
        yy = y + 20
        yy += f.text(x, yy, hd, size=23, wt=600, fill=INK, fam='serif')
        yy += 8
        for it in items:
            yy += f.text(x, yy, it, size=18, fill=BODY, maxw=colw)
            yy += 4
    f.line(600, top + 4, 600, yy + 4, stroke='#B9C6D3', sw=1.4, dash='3 5')
    f.y = yy + 32
    f.takeaway('Preparing after R3 is known opens a different preparation and a different cost ledger.')
    return f
