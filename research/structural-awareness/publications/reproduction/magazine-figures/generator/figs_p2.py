from build import *
K = 'P2 · Decision validity'
def kk(n): return K + f' · Fig. {n}'


@figure('P2_F01')
def p2f1(nt):
    f = Fig(kk(1), 'Own responsibility: qualify the joint use', notitle=nt)
    y = f.y + 6
    wl, wm, wr, g = 300, 430, 250, 46
    xl, xm, xr = 64, 64 + wl + g, 64 + wl + g + wm + g
    specs = [('Origin sources', ['Valid results'], 'n'), ('Operating context', ['Question and dependencies'], 'n')]
    hs = [f.need(wl, t, l, 21, 18) for t, l, _ in specs]
    gap = 36
    H = sum(hs) + gap
    hm = f.need(wm, 'EA receiver', ['What justifies the set for this operation?', 'What changes its validity?'], 23, 18)
    Hm = max(H, hm)
    # left stack
    ys, yy = [], y + (Hm - H) / 2 if Hm > H else y
    for (t, l, tone), h in zip(specs, hs):
        f.card(xl, yy, wl, h, t, l, tone, tsize=21, bsize=18, center=True)
        ys.append((yy, h)); yy += h + gap
    f.card(xm, y, wm, Hm, 'EA receiver', ['What justifies the set for this operation?', 'What changes its validity?'],
           'teal', tsize=23, bsize=18, center=True, bar='top', gap=12)
    cm = y + Hm / 2
    for (yy_, h), d in zip(ys, (-18, 18)):
        f.arrow(xl + wl + 10, yy_ + h / 2, xm - 10, cm + d)
    f.card(xr, y, wr, Hm, 'Decider', ['Policy and authority', 'Decision on action'], 'blue', tsize=23, bsize=18,
           center=True, bar='top', gap=12)
    f.arrow(xm + wm + 10, cm, xr - 10, cm)
    f.y = y + Hm + 40
    f.takeaway('The source vouches for its result; the receiver for the composition; the decider authorizes.', size=22)
    return f


@figure('P2_F02')
def p2f2(nt):
    f = Fig(kk(2), 'Eight differentials that reinforce one another', notitle=nt)
    y = f.y
    items = [('D1', 'Composition', 'Relations between results'), ('D2', 'Current question', 'Valid basis for that use'),
             ('D3', 'Plasticity', 'Adapting to the context'), ('D4', 'Preserved distinction', 'Information to review'),
             ('D5', 'Continuity', 'Keeping what is justified'), ('D6', 'Operational sufficiency', 'Capacity within the deadline'),
             ('D7', 'Prospective advantage', 'Preparation and total cost'), ('D8', 'Situated quantum', 'Current problem and computation')]
    cw, ch, gx, gy = 520, 104, 32, 22
    for i, (d, t, s) in enumerate(items):
        x = 64 + (i % 2) * (cw + gx)
        yy = y + (i // 2) * (ch + gy)
        f.card(x, yy, cw, ch, None, [], 'n', bar='none')
        f.rect(x + 22, yy + 26, 58, 52, fill=TEAL, rx=10)
        f.text(x + 51, yy + 26 + (52 - 22 * 1.38) / 2, d, size=22, wt=700, fill='#FFFFFF', anchor='middle')
        f.text(x + 104, yy + 20, t, size=22, wt=600, fill=INK, maxw=cw - 124, fam='serif')
        f.text(x + 104, yy + 54, s, size=17, fill=SLATE, maxw=cw - 124)
    f.y = y + 4 * ch + 3 * gy
    return f


@figure('P2_F03')
def p2f3(nt):
    f = Fig(kk(3), 'Interoperate with existing guarantees; make the contract explicit',
            'The groups keep their own objects and owners. The map shows proposed interfaces.', notitle=nt)
    y = f.y
    items = [('Identity and evidence', 'IETF RATS / EAT / WIMSE'), ('Provenance and events', 'W3C PROV / VC; OpenID'),
             ('Management and assessment', 'NIST AI RMF; ISO/IEC SC42'), ('Quantum and transition', 'JSC3A; ITU; ETSI; NIST')]
    wl, ch, g = 460, 92, 18
    for i, (t, s) in enumerate(items):
        f.card(64, y + i * (ch + g), wl, ch, t, [s], 'n', tsize=21, bsize=17, center=True)
    H = 4 * ch + 3 * g
    sx = 64 + wl + 36
    mids = [y + i * (ch + g) + ch / 2 for i in range(4)]
    for m in mids:
        f.line(64 + wl + 2, m, sx, m, stroke='#9FB0C0', sw=2)
    f.line(sx, mids[0], sx, mids[-1], stroke='#9FB0C0', sw=2)
    xr = sx + 60
    wr = 1136 - xr
    hr = f.need(wr, 'EA receiving contract', ['Conclusion and basis identified', 'Material relations and limits',
                                              'Review, continuity and cost'], 24, 18, bar='top')
    ry = y + (H - hr) / 2 - 36
    f.card(xr, ry, wr, hr, 'EA receiving contract', ['Conclusion and basis identified', 'Material relations and limits',
                                                     'Review, continuity and cost'], 'teal', tsize=24, bsize=18, bar='top',
           center=True, gap=10)
    f.arrow(sx, (mids[0] + mids[-1]) / 2, xr - 10, (mids[0] + mids[-1]) / 2)
    h2 = f.text(xr, ry + hr + 24, 'Output: requirements, profiles and tests reusable across implementations.', size=18,
                wt=600, fill=INK, maxw=wr)
    f.y = y + H + 8
    return f


@figure('P2_F04')
def p2f4(nt):
    f = Fig(kk(4), 'Three quantum lines with different guarantees', notitle=nt)
    y = f.y
    specs = [dict(title='Formal foundation', lines=['Composition and questions', 'Quantum-like tools'], tag='Source: document D3'),
             dict(title='Quantum computation', lines=['Estimation and optimization', 'Model and access defined'], tag='QAE / QAOA'),
             dict(title='Quantum-safe guarantees', lines=['Cryptography and keys', 'Migration and agility'], tag='PQC / QKD')]
    g = 32
    w = (1072 - 2 * g) / 3
    ch = 190
    for i, s in enumerate(specs):
        x = 64 + i * (w + g)
        f.card(x, y, w, ch, s['title'], s['lines'], 'n', tsize=22, bsize=18, bar='top', gap=12)
        f.line(x + 26, y + ch - 58, x + w - 26, y + ch - 58, stroke=HAIR, sw=1.4)
        f.text(x + 26, y + ch - 46, s['tag'], size=17, wt=700, fill=BLUE)
        f.arrow(x + w / 2, y + ch + 8, x + w / 2, y + ch + 52, color=TEAL, sw=2.4)
    by = y + ch + 60
    f.rect(64, by, 1072, 78, fill=TONES['teal']['fill'], stroke=TONES['teal']['stroke'], rx=12)
    f.text(600, by + (78 - 24 * 1.3) / 2, 'Common question: which guarantee supports this decision now?', size=24, wt=500,
           fill=TEAL_D, anchor='middle', fam='serif', it=True)
    f.y = by + 78
    return f


@figure('P2_F05')
def p2f5(nt):
    f = Fig(kk(5), 'Three different tests for the same evidence',
            "Ximo's post-quantum profile and the receiver's qualification of use.", notitle=nt)
    y = f.y
    specs = [dict(label='1 · Integrity', title='Altered message', lines=['The signature does not validate', 'Reject the record'], tone='red'),
             dict(label='2 · Currency of use', title='Authentic and expired', lines=['Authenticity preserved', 'Requalify the conclusion'], tone='amber'),
             dict(label='3 · Verifiable history', title='After migrating the keys', lines=['Validation material', 'Check the historical act'], tone='teal')]
    h, bx = f.cards_row(y, specs, gap=40, tsize=23, bsize=18, bar='top', arrows=False, hmin=150)
    f.y = y + h + 40
    f.takeaway('Protecting a record and justifying its present use are connected obligations.', size=22)
    return f


@figure('P2_F06')
def p2f6(nt):
    f = Fig(kk(6), 'Ten requirements united by one verifiable responsibility', notitle=nt)
    y = f.y
    rows = [('Define the basis', 'RQ1–RQ3', ['Question, material relations,', 'limits and pending information']),
            ('Maintain validity', 'RQ4–RQ8', ['Review, continuity, capacity,', 'the quantum problem and preservation']),
            ('Interoperate and demonstrate', 'RQ9–RQ10', ['Owners and supported semantics;', 'prospective test and full cost'])]
    wl, ch, g = 380, 112, 34
    for i, (t, r, d) in enumerate(rows):
        yy = y + i * (ch + g)
        f.card(64, yy, wl, ch, t, [], 'n', tsize=23, bar='left', tfam='serif', twt=600)
        f.chip(64 + 30, yy + ch - 44, r, size=15)
        f.card(64 + wl + 56, yy, 1072 - wl - 56, ch, None, d, 'teal', bsize=21, bar='left', center=True)
        f.arrow(64 + wl + 8, yy + ch / 2, 64 + wl + 48, yy + ch / 2)
        if i < 2:
            f.arrow(64 + wl / 2, yy + ch + 6, 64 + wl / 2, yy + ch + g - 6, color='#9FB0C0')
    f.y = y + 3 * ch + 2 * g
    return f


@figure('P2_F07')
def p2f7(nt):
    f = Fig(kk(7), 'Separate the architectural contribution from the computing resource', notitle=nt)
    y = f.y
    xc0, cw, g = 290, 380, 86
    xs = [xc0, xc0 + cw + g]
    f.text(xs[0] + cw / 2, y, 'Classical computation', size=21, wt=600, fill=INK, anchor='middle', fam='serif')
    f.text(xs[1] + cw / 2, y, 'Quantum computation', size=21, wt=600, fill=INK, anchor='middle', fam='serif')
    y += 48
    ch, gy = 104, 74
    rows = [('Conventional baseline', 'Competent conventional', 'n'), ('EA capability', 'EA adaptation', 'teal')]
    for r, (rl, base, tone) in enumerate(rows):
        yy = y + r * (ch + gy)
        f.text(64, yy + ch / 2 - 12, rl, size=15, wt=600, fill=TEAL if tone == 'teal' else SLATE, track=1.0, upper=True,
               maxw=200, lh=1.3)
        for c, sol in enumerate(('classical', 'quantum')):
            f.card(xs[c], yy, cw, ch, None, [], tone, bar='none')
            f.text(xs[c] + cw / 2, yy + 20, base, size=21, wt=600, fill=INK, anchor='middle')
            f.text(xs[c] + cw / 2, yy + 54, f'+ {sol} solution', size=21, wt=600, fill=INK, anchor='middle')
    # difference arrows
    ay = y + ch + gy / 2
    f.arrow(xs[0] + cw / 2, y + ch + 8, xs[0] + cw / 2, y + ch + gy - 8, color=TEAL, sw=2.4)
    f.text(xs[0] + cw / 2 + 20, ay - 12, 'architectural contribution', size=15, wt=600, fill=TEAL_D)
    hy = y + ch / 2
    f.arrow(xs[0] + cw + 8, hy, xs[1] - 8, hy, color=AMBER, sw=2.4)
    f.text(xs[0] + cw + g / 2, hy - 46, 'computing', size=14, wt=600, fill='#7A3F07', anchor='middle')
    f.text(xs[0] + cw + g / 2, hy - 28, 'resource', size=14, wt=600, fill='#7A3F07', anchor='middle')
    f.y = y + 2 * ch + gy + 36
    f.takeaway('Same question and decision conditions; preparation and adaptation accounted for.', size=21)
    return f
