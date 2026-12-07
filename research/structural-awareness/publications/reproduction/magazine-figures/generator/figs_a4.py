from build import *
K = 'A4-S1 · UC21 supplement'
def kk(n): return K + f' · Fig. {n}'


@figure('A4-S1_F01')
def a1(nt):
    f = Fig(kk(1), 'Controls stay green while one premise of the operation changes', notitle=nt)
    y = f.y
    specs = [dict(label='Authorization', title='Reference basis: v_0', lines=['Valid attestation and mandate'], tone='teal'),
             dict(label='Context change', title='Dependency moves to v_1', lines=['The source records the change'], tone='n'),
             dict(label='Receiving execution', title='Is the basis preserved?', lines=['Has the review been completed?'], tone='amber')]
    h, bx = f.cards_row(y, specs, gap=44, tsize=21, bsize=18, bar='top')
    y += h + 44
    t = TONES['amber']
    hh = f.need(1072, None, ['Additional work: relate the change to the conclusion and requalify the operation within its useful window.'], 20, 20)
    f.card(64, y, 1072, hh, None, ['Additional work: relate the change to the conclusion and requalify the operation within its useful window.'],
           'amber', bsize=20, center=True, bar='left')
    f.y = y + hh
    return f


@figure('A4-S1_F02')
def a2(nt):
    f = Fig(kk(2), 'Matching data do not decide admissibility',
            'Model contexts; each participant keeps its declared observation.', notitle=nt)
    y = f.y
    w, g = 312, 68
    xs = [64 + i * (w + g) for i in range(3)]
    specs = [('C_1: authorization', ['a, m, s_0', 'Attestation, mandate, basis'], 'teal'),
             ('C_2: dependency', ['c, s_0, s_1', 'Change and versions'], 'n'),
             ('C_3: execution', ['n, r_q, s_1, m', 'Signal and review'], 'amber')]
    h = max(f.need(w, t, l, 22, 18) for t, l, _ in specs)
    for x, (t, l, tone) in zip(xs, specs):
        f.card(x, y, w, h, t, l, tone, tsize=22, bsize=18, center=True, bar='top', gap=10)
    for i, lab in enumerate(['s_0', 's_1']):
        a, b = xs[i] + w, xs[i + 1]
        mx = (a + b) / 2
        f.line(a + 2, y + h / 2, b - 2, y + h / 2, stroke='#6B7C8C', sw=2.2)
        f.rect(mx - 24, y + h / 2 - 17, 48, 34, fill='#FFFFFF', stroke='#9FB0C0', sw=1.4, rx=17)
        f.text(mx, y + h / 2 - 12, lab, size=19, wt=600, fill=INK, anchor='middle', fam='serif', it=True)
    # shared m: arc under C1..C3
    by = y + h + 60
    a, b = xs[0] + w / 2, xs[2] + w / 2
    f.path(f'M{a:.1f} {y + h + 4:.1f} V{by - 14:.1f} Q{a:.1f} {by:.1f} {a + 16:.1f} {by:.1f} H{b - 16:.1f} Q{b:.1f} {by:.1f} {b:.1f} {by - 14:.1f} V{y + h + 4:.1f}',
           stroke='#6B7C8C', sw=2.2)
    mx = (a + b) / 2
    f.rect(mx - 24, by - 17, 48, 34, fill='#FFFFFF', stroke='#9FB0C0', sw=1.4, rx=17)
    f.text(mx, by - 12, 'm', size=19, wt=600, fill=INK, anchor='middle', fam='serif', it=True)
    f.y = by + 52
    f.note('s_1 is the real state; including it in C_3 does not imply that the receiver already knows it.', size=16)
    return f


@figure('A4-S1_F03')
def a3(nt):
    f = Fig(kk(3), 'A received signal and a completed review are not equivalent',
            'Valid attestation and mandate in all four controls.', notitle=nt)
    y = f.y
    xl = 64
    cols = [(450, 'No basis change'), (650, 'Change, no signal'), (850, 'Signal, not requalified'), (1030, 'Review completed')]
    f.line(xl, y + 58, 1136, y + 58, stroke='#6B7C8C', sw=1.6)
    for cx, t in cols:
        f.text(cx, y + 8, t, size=15, wt=600, fill=SLATE, anchor='middle', track=0.8, upper=True, maxw=170, lh=1.3)
    rows = [('State s_1', ['v_0', 'v_1', 'v_1', 'v_1']), ('Signal n', ['0', '0', '1', '1']), ('Review r_q', ['0', '0', '0', '1'])]
    rh = 70
    yy = y + 58
    for i, (lab, vals) in enumerate(rows):
        f.text(xl, yy + rh / 2 - 13, lab, size=20, wt=600, fill=INK)
        for (cx, _), v in zip(cols, vals):
            f.text(cx, yy + rh / 2 - 14, v, size=24, wt=500, fill=INK, anchor='middle', fam='serif')
        f.line(xl, yy + rh, 1136, yy + rh, stroke=HAIR, sw=1.2)
        yy += rh
    f.text(xl, yy + 28, 'Admissible A', size=20, wt=700, fill=INK)
    for (cx, _), ok in zip(cols, [True, False, False, True]):
        tone = TONES['teal'] if ok else TONES['red']
        f.rect(cx - 52, yy + 14, 104, 48, fill=tone['fill'], stroke=tone['bar'], sw=1.8, rx=24)
        f.text(cx, yy + 14 + (48 - 19 * 1.38) / 2, 'YES' if ok else 'NO', size=19, wt=700, fill=tone['ink'], anchor='middle', track=1.0)
    f.y = yy + 62 + 40
    f.takeaway('Recovery preserves the new state: it restores the justification for its use.', size=21)
    return f


@figure('A4-S1_F04')
def a4(nt):
    f = Fig(kk(4), 'The summary loses a difference the receiver needs', notitle=nt)
    y = f.y
    wl, wm, wr, g = 330, 300, 330, 56
    xl, xm, xr = 64, 64 + wl + g, 64 + wl + g + wm + g
    s1 = ('UC21-R', ['Change; review pending', 'Operation not justified'], 'amber')
    s2 = ("UC21-R′", ['Change; review completed', 'Operation justified'], 'teal')
    h1 = f.need(wl, s1[0], s1[1], 21, 18)
    gap = 40
    H = 2 * h1 + gap
    f.card(xl, y, wl, h1, s1[0], s1[1], s1[2], tsize=21, bsize=18, center=True)
    f.card(xl, y + h1 + gap, wl, h1, s2[0], s2[1], s2[2], tsize=21, bsize=18, center=True)
    hm = f.need(wm, 'Same local vector', ['PASS / PASS / PASS'], 22, 20) + 20
    my = y + (H - hm) / 2
    f.card(xm, my, wm, hm, 'Same local vector', ['PASS / PASS / PASS'], 'n', tsize=22, bsize=20, center=True, align='center', bar='top')
    f.arrow(xl + wl + 10, y + h1 / 2, xm - 10, my + hm / 2 - 20)
    f.arrow(xl + wl + 10, y + h1 + gap + h1 / 2, xm - 10, my + hm / 2 + 20)
    hr = f.need(wr, 'Sufficient interface', ['Keeps version, signal and applicable review'], 22, 18)
    f.card(xr, y + (H - hr) / 2, wr, hr, 'Sufficient interface', ['Keeps version, signal and applicable review'], 'teal', tsize=22, bsize=18, center=True, bar='top')
    f.arrow(xm + wm + 10, y + H / 2, xr - 10, y + H / 2)
    f.y = y + H + 40
    f.takeaway('An aggregate of the lost vector cannot reconstruct that distinction.', size=21)
    return f


@figure('A4-S1_F05')
def a5(nt):
    f = Fig(kk(5), 'One direct certificate; a mathematical extension with its own route', notitle=nt)
    y = f.y
    cols = [('Current certificate', ['Sections and overlaps', 'Unique gluing g', 'Material clause violated', 'Positive control restored'], 'teal'),
            ('Cohomological development', ['Support and abelian module', 'Restrictions and relative complex', 'Computation of the obstruction', 'Correspondence with the operation'], 'blue')]
    w, g = 520, 32
    h = 300
    for i, (t, items, tone) in enumerate(cols):
        x = 64 + i * (w + g)
        f.card(x, y, w, h, t, [], tone, tsize=24, bar='top', tfam='serif', twt=600)
        for j, it in enumerate(items):
            yy = y + 84 + j * 52
            f.circle(x + 40, yy + 13, 5.5, fill=TONES[tone]['bar'])
            f.text(x + 62, yy, it, size=19, fill=BODY, maxw=w - 90)
    f.y = y + h + 34
    f.takeaway('The admissibility proof is verified without presupposing an invariant that has not been computed.', size=21)
    return f


@figure('A4-S1_F06')
def a6(nt):
    f = Fig(kk(6), 'The known tie does not end the prospective comparison', notitle=nt)
    y = f.y
    h, bx = f.cards_row(y, [dict(title='R2: repaired case', tone='n'), dict(title='Freeze capacities', tone='n'),
                            dict(title='R3: new context', tone='amber')], gap=64, tsize=22, bar='top', hmin=78, center=True)
    y += h + 48
    colw = 470
    xs = [64, 1136 - colw]
    cols = [('Prior preparation', ['General mechanism, sources and permissions', 'Update rules and resources', 'Preparation cost recorded'], BLUE),
            ('Observable adaptation', ['Legitimate evidence that arrives later', 'Targeted review and continuity', 'New repair = new preparation'], TEAL)]
    top = y
    for x, (hd, items, c) in zip(xs, cols):
        f.rect(x, y + 4, 36, 4, fill=c, rx=2)
        yy = y + 20
        yy += f.text(x, yy, hd, size=23, wt=600, fill=INK, fam='serif') + 8
        for it in items:
            yy += f.text(x, yy, it, size=18, fill=BODY, maxw=colw) + 4
    f.line(600, top + 4, 600, yy + 4, stroke='#B9C6D3', sw=1.4, dash='3 5')
    f.y = yy + 32
    f.takeaway('Capacity before the change; adaptation and full cost along the trajectory.', size=21)
    return f
