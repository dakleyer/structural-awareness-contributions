"""Magazine-grade figure toolkit: SVG builder with real font metrics, wrapped text,
cards, connectors and chart helpers. All text measured with the actual font files."""
import re, html
from PIL import ImageFont

FD = '/root/.local/share/fonts/'
ID = '/usr/share/fonts/opentype/inter/'
FONTS = {
    ('sans', 400, False): ID + 'Inter-Regular.otf',
    ('sans', 500, False): ID + 'Inter-Medium.otf',
    ('sans', 600, False): ID + 'Inter-SemiBold.otf',
    ('sans', 700, False): ID + 'Inter-Bold.otf',
    ('sans', 400, True): ID + 'Inter-Italic.otf',
    ('serif', 400, False): FD + 'Newsreader-Regular.ttf',
    ('serif', 500, False): FD + 'NewsreaderMedium-Regular.ttf',
    ('serif', 600, False): FD + 'NewsreaderSemiBold-Regular.ttf',
    ('serif', 700, False): FD + 'Newsreader-Bold.ttf',
    ('serif', 400, True): FD + 'Newsreader-Italic.ttf',
    ('serif', 600, True): FD + 'Newsreader-Italic.ttf',
}
_cache = {}


def font(fam, wt, it, size):
    k = (fam, wt, it)
    if k not in FONTS:
        k = (fam, 400, it) if (fam, 400, it) in FONTS else (fam, 400, False)
    key = (k, round(size * 4))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONTS[k], int(round(size * 4)))
    return _cache[key]


FAM = {'sans': "Inter, 'IBM Plex Sans', Arial, sans-serif",
       'serif': "Newsreader, Georgia, 'Times New Roman', serif"}

# palette
INK = '#0B1F33'
BODY = '#2F4358'
SLATE = '#5B6C7D'
MUTE = '#8697A8'
HAIR = '#D5DEE7'
PAPER = '#FFFFFF'
TEAL = '#0A7C86'
TEAL_D = '#06555D'
AMBER = '#B4600F'
RED = '#A63D44'
BLUE = '#2456A0'
TONES = {
    'n': dict(fill='#F4F7FA', bar='#7E93A8', stroke='#D5DEE7', ink=INK, body=BODY),
    'teal': dict(fill='#E5F3F2', bar=TEAL, stroke='#BFE0DE', ink=TEAL_D, body=BODY),
    'amber': dict(fill='#FDF0E1', bar=AMBER, stroke='#F0D3AE', ink='#7A3F07', body=BODY),
    'red': dict(fill='#FBEBEC', bar=RED, stroke='#EFC6C9', ink='#7B232A', body=BODY),
    'blue': dict(fill='#EAF0F9', bar=BLUE, stroke='#C6D5EC', ink='#173B72', body=BODY),
    'navy': dict(fill=INK, bar=INK, stroke=INK, ink='#FFFFFF', body='#D5DEE7'),
    'white': dict(fill='#FFFFFF', bar='#7E93A8', stroke='#D5DEE7', ink=INK, body=BODY),
}

TOK = re.compile(r'([_^])(\{[^}]*\}|[A-Za-z0-9′\'+\-−])')


def parse(s):
    """split rich text into (text, mode) runs; mode in '', 'sub', 'sup'"""
    out, pos = [], 0
    for m in TOK.finditer(s):
        if m.start() > pos:
            out.append((s[pos:m.start()], ''))
        g = m.group(2)
        g = g[1:-1] if g.startswith('{') else g
        out.append((g, 'sub' if m.group(1) == '_' else 'sup'))
        pos = m.end()
    if pos < len(s):
        out.append((s[pos:], ''))
    return out


def tw(s, size, fam='sans', wt=400, it=False, track=0):
    """text width in px using real metrics (sub/sup at 70%)"""
    w = 0
    for t, mode in parse(s):
        sz = size * (0.7 if mode else 1)
        w += font(fam, wt, it, sz).getlength(t) / 4.0 + track * len(t)
    return w


def wrap(s, size, maxw, fam='sans', wt=400, it=False, track=0):
    lines = []
    for para in s.split('\n'):
        words = para.split(' ')
        cur = ''
        for w in words:
            t = (cur + ' ' + w) if cur else w
            if tw(t, size, fam, wt, it, track) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def esc(t):
    return html.escape(t, quote=False)


def rich(s):
    """SVG tspans for rich text"""
    parts, pend = [], 0.0
    for t, mode in parse(s):
        if mode == 'sub':
            parts.append(f'<tspan font-size="0.7em" dy="0.26em">{esc(t)}</tspan>'); pend = -0.26
        elif mode == 'sup':
            parts.append(f'<tspan font-size="0.7em" dy="-0.42em">{esc(t)}</tspan>'); pend = 0.42
        else:
            if pend:
                parts.append(f'<tspan dy="{pend}em">{esc(t)}</tspan>'); pend = 0
            else:
                parts.append(esc(t))
    return ''.join(parts)


class Fig:
    def __init__(self, kicker, title, subtitle=None, W=1200, notitle=False, M=64):
        self.W, self.M = W, M
        self.el = []
        self.kicker, self.title, self.subtitle = kicker, title, subtitle
        self.notitle = notitle
        self.warn = []
        self.y = 40 if not notitle else 30
        if not notitle:
            self.header()
        elif subtitle:
            h = self.text(M, 30, subtitle, size=16, wt=400, fill=SLATE, maxw=W - 2 * M, lh=1.4)
            self.y = 30 + h + 26

    # ---------- primitives
    def add(self, s):
        self.el.append(s)

    def text(self, x, y, s, size=17, wt=400, fill=BODY, anchor='start', fam='sans', it=False,
             maxw=None, lh=1.38, track=0, valign='top', upper=False):
        """draw (wrapped) text; y is the TOP of the first line box when valign=top;
        returns total height"""
        if upper:
            s = s.upper()
        lines = wrap(s, size, maxw, fam, wt, it, track) if maxw else s.split('\n')
        asc = size * 0.80
        step = size * lh
        out = []
        for i, ln in enumerate(lines):
            yy = y + asc + i * step + (size * (lh - 1) / 2)
            w = tw(ln, size, fam, wt, it, track)
            if maxw and w > maxw + 1:
                self.warn.append(f'overflow {w:.0f}>{maxw:.0f}: {ln[:40]}')
            ls = f' letter-spacing="{track}"' if track else ''
            ffam, fwt = FAM[fam], wt
            if fam == 'serif' and not it and wt in (500, 600):
                ffam = "'Newsreader Medium', Newsreader" if wt == 500 else "'Newsreader SemiBold', Newsreader"
                fwt = 400
            elif fam == 'serif' and it:
                fwt = 400
            out.append(f'<text xml:space="preserve" x="{x:.1f}" y="{yy:.1f}" font-family="{ffam}" font-size="{size}" '
                       f'font-weight="{fwt}" fill="{fill}" text-anchor="{anchor}"'
                       f'{" font-style=\"italic\"" if it else ""}{ls}>{rich(ln)}</text>')
        self.add('\n'.join(out))
        return step * len(lines)

    def th(self, s, size, maxw, fam='sans', wt=400, it=False, lh=1.38, track=0):
        return len(wrap(s, size, maxw, fam, wt, it, track)) * size * lh

    def rect(self, x, y, w, h, fill='none', stroke='none', sw=1.2, rx=10, extra=''):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def line(self, x1, y1, x2, y2, stroke=HAIR, sw=1.2, dash=None, cap='butt'):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
                 f'stroke-width="{sw}"{d} stroke-linecap="{cap}"/>')

    def circle(self, cx, cy, r, fill=TEAL, stroke='none', sw=2):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def arrow(self, x1, y1, x2, y2, color='#6B7C8C', sw=2.2, head=9, dash=None):
        import math
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        bx, by = x2 - ux * head, y2 - uy * head
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx + ux * 1.5:.1f}" y2="{by + uy * 1.5:.1f}" '
                 f'stroke="{color}" stroke-width="{sw}"{d} stroke-linecap="round"/>')
        px, py = -uy, ux
        hw = head * 0.52
        self.add(f'<path d="M{x2:.1f} {y2:.1f} L{bx + px * hw:.1f} {by + py * hw:.1f} '
                 f'L{bx - px * hw:.1f} {by - py * hw:.1f} Z" fill="{color}"/>')

    def path(self, d, stroke=TEAL, sw=3, fill='none', dash=None, join='round'):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da} '
                 f'stroke-linejoin="{join}" stroke-linecap="round"/>')

    # ---------- composite blocks
    def header(self):
        M = self.M
        self.rect(M, 34, 44, 4, fill=TEAL, rx=2)
        self.text(M, 50, self.kicker, size=12.5, wt=600, fill=TEAL, track=1.6, upper=True)
        y = 78
        h = self.text(M, y, self.title, size=35, wt=600, fill=INK, fam='serif', maxw=self.W - 2 * M, lh=1.16)
        y += h + 6
        if self.subtitle:
            h = self.text(M, y, self.subtitle, size=17, wt=400, fill=SLATE, maxw=self.W - 2 * M, lh=1.4)
            y += h
        self.y = y + 30

    def card(self, x, y, w, h, title=None, lines=(), tone='n', tsize=20, bsize=17, align='left',
             pad=24, bar='left', ttrack=0, tfam='sans', twt=600, gap=8, bfam='sans', bwt=400, center=False,
             label=None):
        t = TONES[tone]
        self.rect(x, y, w, h, fill=t['fill'], stroke=t['stroke'], rx=12)
        if bar == 'left':
            self.add(f'<path d="M{x + 12:.1f} {y:.1f} H{x + 6:.1f} A12 12 0 0 0 {x:.1f} {y + 12:.1f} V{y + h - 12:.1f} '
                     f'A12 12 0 0 0 {x + 6:.1f} {y + h:.1f} H{x + 12:.1f} Z" fill="{t["bar"]}" opacity="0"/>')
            self.rect(x, y + 14, 4.5, h - 28, fill=t['bar'], rx=2)
        elif bar == 'top':
            self.add(f'<path d="M{x:.1f} {y + 12:.1f} A12 12 0 0 1 {x + 12:.1f} {y:.1f} H{x + w - 12:.1f} '
                     f'A12 12 0 0 1 {x + w:.1f} {y + 12:.1f} V{y + 4.5:.1f} H{x:.1f} Z" fill="{t["bar"]}"/>')
        inner = w - 2 * pad - (6 if bar == 'left' else 0)
        x0 = x + pad + (6 if bar == 'left' else 0)
        total = self.card_content_h(title, lines, inner, tsize, bsize, tfam, twt, gap, bfam, bwt, label)
        yy = y + (h - total) / 2 if center else y + pad - 2 + (4 if bar == 'top' else 0)
        if center is False:
            yy = y + pad - 2 + (4 if bar == 'top' else 0)
        tx = x0 if align == 'left' else x + w / 2
        anc = 'start' if align == 'left' else 'middle'
        if label:
            yy += self.text(tx, yy, label, size=11.5, wt=600, fill=t['bar'] if tone != 'navy' else '#9FB2C6',
                            anchor=anc, track=1.3, upper=True, maxw=inner) + 4
        if title:
            yy += self.text(tx, yy, title, size=tsize, wt=twt, fill=t['ink'], anchor=anc, maxw=inner,
                            fam=tfam, track=ttrack, lh=1.25) + (gap if lines else 0)
        for ln in lines:
            yy += self.text(tx, yy, ln, size=bsize, wt=bwt, fill=t['body'], anchor=anc, maxw=inner, fam=bfam,
                            lh=1.42)
        return h

    def card_content_h(self, title, lines, inner, tsize, bsize, tfam='sans', twt=600, gap=8, bfam='sans', bwt=400,
                       label=None):
        h = 0
        if label:
            h += 11.5 * 1.38 + 4
        if title:
            h += self.th(title, tsize, inner, tfam, twt, lh=1.25) + (gap if lines else 0)
        for ln in lines:
            h += self.th(ln, bsize, inner, bfam, bwt, lh=1.42)
        return h

    def need(self, w, title, lines, tsize=20, bsize=17, pad=24, bar='left', tfam='sans', twt=600, gap=8, bfam='sans',
             bwt=400, label=None):
        inner = w - 2 * pad - (6 if bar == 'left' else 0)
        return self.card_content_h(title, lines, inner, tsize, bsize, tfam, twt, gap, bfam, bwt, label) + 2 * pad - 4 + (
            4 if bar == 'top' else 0)

    def cards_row(self, y, specs, xs=None, gap=48, x0=None, x1=None, arrows=True, hmin=0, tone_default='n', **kw):
        """specs: list of dict(title, lines, tone, w(optional weight)). Returns (h, boxes)"""
        x0 = self.M if x0 is None else x0
        x1 = self.W - self.M if x1 is None else x1
        n = len(specs)
        wts = [s.get('wt', 1) for s in specs]
        tot = (x1 - x0) - gap * (n - 1)
        ws = [tot * w / sum(wts) for w in wts]
        hs = []
        for s, w in zip(specs, ws):
            hs.append(self.need(w, s.get('title'), s.get('lines', ()), s.get('tsize', kw.get('tsize', 20)),
                                s.get('bsize', kw.get('bsize', 17)), pad=kw.get('pad', 24), bar=s.get('bar', kw.get('bar', 'left')),
                                tfam=s.get('tfam', kw.get('tfam', 'sans')), twt=s.get('twt', kw.get('twt', 600)),
                                gap=kw.get('gap', 8), label=s.get('label')))
        h = max(max(hs), hmin)
        boxes, x = [], x0
        for s, w in zip(specs, ws):
            self.card(x, y, w, h, s.get('title'), s.get('lines', ()), s.get('tone', tone_default),
                      tsize=s.get('tsize', kw.get('tsize', 20)), bsize=s.get('bsize', kw.get('bsize', 17)),
                      bar=s.get('bar', kw.get('bar', 'left')), align=s.get('align', kw.get('align', 'left')),
                      tfam=s.get('tfam', kw.get('tfam', 'sans')), twt=s.get('twt', kw.get('twt', 600)),
                      center=kw.get('center', False), label=s.get('label'), gap=kw.get('gap', 8), pad=kw.get('pad', 24))
            boxes.append((x, y, w, h))
            x += w + gap
        if arrows:
            for (a, b) in zip(boxes[:-1], boxes[1:]):
                ax1, ax2 = a[0] + a[2] + 9, b[0] - 9
                if ax2 - ax1 > 14:
                    self.arrow(ax1, y + h / 2, ax2, y + h / 2)
        return h, boxes

    def takeaway(self, s, y=None, size=23):
        y = self.y if y is None else y
        M = self.M
        h = self.th(s, size, self.W - 2 * M - 26, 'serif', 500, True, 1.3)
        self.rect(M, y + 3, 4, h - 6, fill=TEAL, rx=2)
        self.text(M + 22, y, s, size=size, wt=500, fill=INK, fam='serif', it=True, maxw=self.W - 2 * M - 26, lh=1.3)
        self.y = y + h + 8
        return h

    def note(self, s, y=None, size=14.5, x=None, maxw=None):
        y = self.y if y is None else y
        x = self.M if x is None else x
        maxw = maxw or (self.W - 2 * self.M)
        h = self.text(x, y, s, size=size, fill=SLATE, maxw=maxw, lh=1.4)
        self.y = y + h
        return h

    def label(self, x, y, s, size=13, color=SLATE, anchor='start', wt=600, track=1.2, upper=True, maxw=None):
        return self.text(x, y, s, size=size, wt=wt, fill=color, anchor=anchor, track=track, upper=upper, maxw=maxw)

    def chip(self, x, y, s, size=15, fill=TEAL, color='#FFFFFF', padx=11, h=None, wt=700, rx=7, track=0.4):
        w = tw(s, size, 'sans', wt, False, track) + 2 * padx
        h = h or size * 1.9
        self.rect(x, y, w, h, fill=fill, rx=rx)
        self.text(x + w / 2, y + (h - size * 1.38) / 2, s, size=size, wt=wt, fill=color, anchor='middle', track=track)
        return w, h

    def tick(self, cx, cy, r=13, fill=TEAL):
        self.circle(cx, cy, r, fill=fill)
        self.add(f'<path d="M{cx - r*0.42:.1f} {cy + r*0.02:.1f} L{cx - r*0.1:.1f} {cy + r*0.36:.1f} L{cx + r*0.46:.1f} {cy - r*0.34:.1f}" '
                 f'fill="none" stroke="#FFFFFF" stroke-width="{r*0.2:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    def elbow(self, pts, color='#6B7C8C', sw=2.2, head=9):
        """polyline with arrowhead on the last segment"""
        for a, b in zip(pts[:-2], pts[1:-1]):
            self.line(a[0], a[1], b[0], b[1], stroke=color, sw=sw, cap='round')
        a, b = pts[-2], pts[-1]
        self.arrow(a[0], a[1], b[0], b[1], color=color, sw=sw, head=head)
        # round the joints
        for p in pts[1:-1]:
            self.circle(p[0], p[1], sw / 2, fill=color)

    # ---------- output
    def svg(self, pad_bottom=40):
        H = self.y + pad_bottom
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {H:.0f}" width="{self.W}" '
                f'height="{H:.0f}" role="img" aria-label="{esc(self.title)}">'
                f'<rect width="{self.W}" height="{H:.0f}" fill="{PAPER}"/>')
        return head + '\n'.join(self.el) + '</svg>'


# ---------------- chart helper
class Chart:
    def __init__(self, fig, x, y, w, h, xr, yr, xticks, yticks, xfmt=str, yfmt=str, xlog=False,
                 xlabel=None, ylabel=None, tick=15, grid=True, yaxis_x=None):
        import math
        self.f, self.x, self.y, self.w, self.h = fig, x, y, w, h
        self.xr, self.yr, self.xlog = xr, yr, xlog
        self.math = math
        f = fig
        if grid:
            for t in yticks:
                f.line(x, self.py(t), x + w, self.py(t), stroke='#E6ECF1', sw=1.2)
        f.line(x, y + h, x + w, y + h, stroke='#6B7C8C', sw=1.6)
        f.line(x, y, x, y + h, stroke='#6B7C8C', sw=1.6)
        for t in yticks:
            f.text(x - 14, self.py(t) - tick * 0.69, yfmt(t), size=tick, fill=BODY, anchor='end')
        for t in xticks:
            px = self.px(t)
            f.line(px, y + h, px, y + h + 7, stroke='#6B7C8C', sw=1.4)
            f.text(px, y + h + 14, xfmt(t), size=tick, fill=BODY, anchor='middle')
        if xlabel:
            f.text(x + w / 2, y + h + 14 + tick * 1.5 + 8, xlabel, size=16, wt=500, fill=INK, anchor='middle')
        if ylabel:
            yy = y + h / 2
            f.add(f'<text transform="translate({x - 78:.1f},{yy:.1f}) rotate(-90)" text-anchor="middle" '
                  f'font-family="{FAM["sans"]}" font-size="16" font-weight="500" fill="{INK}">{rich(ylabel)}</text>')

    def px(self, v):
        a, b = self.xr
        if self.xlog:
            v, a, b = self.math.log10(v), self.math.log10(a), self.math.log10(b)
        return self.x + (v - a) / (b - a) * self.w

    def py(self, v):
        a, b = self.yr
        return self.y + self.h - (v - a) / (b - a) * self.h
