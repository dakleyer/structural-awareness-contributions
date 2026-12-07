import os, subprocess, sys, importlib
sys.path.insert(0, os.path.dirname(__file__))
from mag import *

import os
OUT = os.environ.get('MAG_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'))
REG = {}


def figure(key):
    def deco(fn):
        REG[key] = fn
        return fn
    return deco


def render(key, notitle=False, outdir=None):
    f = REG[key](notitle)
    d = os.path.join(outdir or OUT, 'for-papers' if notitle else '')
    os.makedirs(d, exist_ok=True)
    svg = f.svg()
    sp = os.path.join(d, key + '.svg')
    open(sp, 'w').write(svg)
    env = {**os.environ, 'HOME': '/root'}
    subprocess.run(['rsvg-convert', '-w', '2400', '-o', os.path.join(d, key + '.png'), sp], check=True, env=env)
    subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', os.path.join(d, key + '.pdf'), sp], check=True, env=env)
    return f.warn


def run(keys=None, notitle=True):
    for k in (keys or list(REG)):
        w = render(k, False)
        if notitle:
            w += render(k, True)
        if w:
            print(k, sorted(set(w)))
