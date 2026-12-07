"""Render the adjacent English Markdown reading edition as a justified-text PDF (JubAp Executive Edition).

Requirements: Python 3, ``markdown`` (``python -m pip install markdown``), and
Chrome or Chromium. Set CHROME_BIN if the browser is outside common paths.
Optional: set IMSV_LOGO_PATH to embed the official white IMSV/Tegrity.AI crest on the cover.
Run from any directory: ``python render_05AA_reading_edition.py``.
"""

from __future__ import annotations

import base64
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import markdown


HERE = Path(__file__).resolve().parent
STEM = "05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06"
SOURCE = HERE / f"{STEM}.md"
OUTPUT = HERE / f"{STEM}.pdf"
PUBLIC_BASE = (
    "https://github.com/dakleyer/structural-awareness-contributions/blob/"
    "main/"
    "research/ecosystem-awareness/fg-tida/provenance/"
)
PUBLIC_IFACE_BASE = (
    "https://github.com/dakleyer/structural-awareness-contributions/blob/"
    "main/"
    "research/ecosystem-awareness/fg-tida/interfaces/"
)


def md(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


def inline(text: str) -> str:
    rendered = md(text).strip()
    return rendered.removeprefix("<p>").removesuffix("</p>")


def table_parts(block: str) -> tuple[str, list[list[str]], str, str]:
    lines = block.splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith("|"))
    last = max(i for i, line in enumerate(lines) if line.startswith("|"))
    rows = [line for line in lines[first:last + 1] if line.startswith("|")]
    cells = [[part.strip() for part in row.strip("|").split("|")]
             for row in rows[2:]]
    return ("\n".join(lines[:first]), cells, "\n".join(lines[last + 1:]), lines[0])


def chrome_path() -> str:
    for candidate in [
        os.environ.get("CHROME_BIN"),
        shutil.which("chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]:
        if candidate and Path(candidate).exists():
            return str(candidate)
    raise SystemExit("Chrome/Chromium not found; set CHROME_BIN")


def cover_brand_html() -> str:
    logo_env = os.environ.get("IMSV_LOGO_PATH")
    if logo_env and Path(logo_env).exists():
        b64 = base64.b64encode(Path(logo_env).read_bytes()).decode("ascii")
        return f'<img class="cover-logo" src="data:image/png;base64,{b64}" alt="The Integral Management Society / Tegrity.AI">'
    return (
        '<div class="cover-mark-wrap">'
        '<span class="cover-mark">THE INTEGRAL MANAGEMENT SOCIETY</span>'
        '<span class="cover-submark">IMSV · TEGRITY.AI</span>'
        '</div>'
    )


raw = SOURCE.read_text(encoding="utf-8")
parts = re.split(r"(?=^## )", raw, flags=re.MULTILINE)
assert len(parts) == 8, f"Expected seven reading sections, found {len(parts) - 1}"
section_names = ["question", "qava", "timeline", "contributions", "progress", "publications", "closing"]

rendered_sections: list[str] = []
for name, block in zip(section_names, parts[1:]):
    rendered = md(block)
    if name == "qava":
        before, rows, after, _ = table_parts(block)
        reconcile_ribbon = """
<div class="metrics-ribbon">
  <div class="metric-box"><strong>372</strong><span>EA-related community contributions (in 501 census)</span></div>
  <div class="metric-box"><strong>49 / 178</strong><span>Theme #16 EA &amp; HID scope (129 unrelated excluded)</span></div>
  <div class="metric-box"><strong>151</strong><span>Cross-thread inputs across 30 distinct sources</span></div>
  <div class="metric-box"><strong>119 / 149</strong><span>Proposer entries (29 Nov census / 5 Dec sequence)</span></div>
</div>
"""
        cards = "".join(
            f'<article class="work-card"><span>{inline(label)}</span><p>{inline(purpose)}</p></article>'
            for label, purpose in rows
        )
        rendered = md(before) + reconcile_ribbon + f'<div class="work-grid">{cards}</div>' + md(after)
    elif name == "timeline":
        before, rows, after, _ = table_parts(block)
        cards = "".join(
            '<article class="milestone">'
            f'<div class="milestone-date">{inline(date)}</div>'
            f'<div class="milestone-own"><b>Proposer input (IMSV / Tegrity.AI)</b>{inline(own)}</div>'
            f'<div class="milestone-response"><b>Community &amp; WG response</b>{inline(response)}</div>'
            '</article>'
            for date, own, response in rows
        )
        rendered = md(before) + f'<div class="timeline-track">{cards}</div>' + md(after)
    elif name == "progress":
        before, rows, after, _ = table_parts(block)
        cards = "".join(
            f'<article class="progress-card"><div class="progress-number">0{i}</div>'
            f'<h3>{inline(label)}</h3><p>{inline(result)}</p></article>'
            for i, (label, result) in enumerate(rows, 1)
        )
        rendered = md(before) + f'<div class="progress-grid">{cards}</div>' + md(after)
    if name == "contributions":
        heading_number = iter(range(1, 100))
        rendered = re.sub(
            r"<h3>",
            lambda match: f'<h3><span class="lane-num">{next(heading_number):02d}</span>',
            rendered,
        )
    rendered_sections.append(f'<section class="section {name}">{rendered}</section>')

preface = parts[0]
preface = re.sub(r"^# [^\n]+\n", "", preface)
preface = re.sub(r"^\*\*[^\n]+\n[^\n]+\n", "", preface.lstrip())
preface = re.sub(r"\[Open the designed PDF[^\]]*\]\([^)]+\) · ", "", preface)
preface_html = md(preface)

architecture_map = """
<div class="architecture-map">
  <div class="source-results">
    <span>Authority</span><span>Attestation</span><span>Discovery</span>
    <span>Signals</span><span>Measurement</span><span>Human judgment</span>
  </div>
  <div class="flow-arrow">&rarr;</div>
  <div class="ea-core"><small>Proposed function</small><strong>Ecosystem Awareness</strong><em>qualify what the combination warrants</em></div>
  <div class="flow-arrow">&rarr;</div>
  <div class="receiving"><small>Receiving participant</small><strong>Qualified position</strong><em>then the action owner decides</em></div>
</div>
"""
rendered_sections[0] = rendered_sections[0].replace("</h2>", "</h2>" + architecture_map, 1)

# JubAp Sovereign Executive Design System (#102433 navy · #9C7C3C/#C9A861 brass · #F7F5F0 alabaster)
css = r"""
@page {
  size: A4; margin: 17mm 18mm 18mm 18mm;
  @top-left { content: "IMSV / TEGRITY.AI  ·  ITU-T FG-TIDA"; color: #9c7c3c; font: 700 7.6pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1.2px; }
  @top-right { content: "05AA  ·  PUBLIC PROVENANCE EDITION"; color: #5b6670; font: 700 7.6pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1.0px; }
  @bottom-left { content: "Iván Abril Palma  |  The Integral Management Society (IMSV) / Tegrity.AI  ·  07.12.2026"; color: #6c7680; font: 7.4pt 'IBM Plex Sans', Arial, sans-serif; }
  @bottom-right { content: counter(page); color: #102433; font: 700 8.8pt 'IBM Plex Mono', Consolas, monospace; }
}
@page:first { margin: 0; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; color: #1b2834; background: #f7f5f0; font-family: 'IBM Plex Sans', Arial, Helvetica, sans-serif; font-size: 9.6pt; line-height: 1.46; }
a { color: #1c3d5a; text-decoration: none; border-bottom: .7px solid rgba(156,124,60,.65); }
strong { color: #102433; }
p { margin: 0 0 8pt; text-align: justify; text-align-last: left; text-justify: inter-word; hyphens: auto; orphans: 3; widows: 3; }

.cover {
  height: 297mm; padding: 24mm 24mm 20mm; overflow: hidden; position: relative;
  background: radial-gradient(circle at 82% 24%, #1b364d 0%, #102433 56%, #0b1824 100%);
  color: #f7f5f0; break-after: page;
}
.cover-frame {
  position: absolute; inset: 8mm; border: 1px solid rgba(201,168,97,.55); pointer-events: none; z-index: 2;
}
.cover::before {
  content: ""; position: absolute; width: 185mm; height: 185mm;
  border: 1px solid rgba(201,168,97,.22); border-radius: 50%; left: 100mm; top: -32mm;
  box-shadow: 0 0 0 22mm rgba(201,168,97,.03), 0 0 0 46mm rgba(255,255,255,.018);
}
.cover::after {
  content: ""; position: absolute; width: 84mm; height: 84mm;
  border: 1px solid rgba(201,168,97,.32); border-radius: 50%; left: 152mm; bottom: 18mm;
}
.cover-brand { position: relative; z-index: 3; display: flex; justify-content: space-between; gap: 12mm; align-items: flex-start; }
.cover-logo { height: 19mm; width: auto; display: block; }
.cover-mark-wrap { display: flex; flex-direction: column; gap: 1.5mm; }
.cover-mark { font: 700 10.5pt Georgia, serif; letter-spacing: 1.8px; color: #f7f5f0; }
.cover-submark { font: 700 8pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 2px; color: #c9a861; }
.cover-code { font: 700 8pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1.2px; color: #c9a861; border: 1px solid rgba(201,168,97,.55); padding: 5px 9px; background: rgba(16,36,51,.55); }
.cover-rule { width: 32mm; height: 3px; background: #c9a861; margin: 38mm 0 10mm; position: relative; z-index: 3; }
.cover-kicker { color: #c9a861; font: 700 8.5pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1.8px; text-transform: uppercase; margin-bottom: 10mm; position: relative; z-index: 3; }
.cover h1 { font-family: Georgia, 'Times New Roman', serif; font-weight: normal; font-size: 42pt; line-height: 1.07; letter-spacing: -.6px; max-width: 156mm; margin: 0 0 11mm; position: relative; z-index: 3; color: #f7f5f0; }
.cover h1 em { color: #c9a861; font-style: italic; }
.cover .subtitle { color: #d7e0e8; font-size: 13.2pt; line-height: 1.42; max-width: 146mm; position: relative; z-index: 3; text-align: left; }
.cover-lanes { position: relative; z-index: 3; display: flex; flex-wrap: wrap; gap: 2.5mm; max-width: 152mm; margin-top: 16mm; }
.cover-lanes span { font: 600 7.8pt 'IBM Plex Mono', Consolas, monospace; color: #e8dec5; border: 1px solid rgba(201,168,97,.48); background: rgba(255,255,255,.04); padding: 1.6mm 3.2mm; border-radius: 2mm; }
.cover-metrics { position: relative; z-index: 3; display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; max-width: 154mm; margin-top: 16mm; }
.cover-metric { background: rgba(255,255,255,.05); border-top: 2px solid #c9a861; padding: 3.5mm 4mm; }
.cover-metric strong { display: block; font: 700 16pt Georgia, serif; color: #c9a861; line-height: 1.1; }
.cover-metric span { display: block; font-size: 7.6pt; color: #d3dde6; margin-top: 1.5mm; line-height: 1.3; }
.cover-bottom { position: absolute; z-index: 3; bottom: 18mm; left: 24mm; right: 24mm; display: flex; justify-content: space-between; gap: 10mm; border-top: 1px solid rgba(201,168,97,.38); padding-top: 7mm; color: #c8d4de; font-size: 7.8pt; line-height: 1.35; }
.cover-bottom b { display: block; color: #c9a861; font: 700 8pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: .8px; margin-bottom: 1.6mm; }

.intro-strip { margin: 0 0 9mm; padding: 4.5mm 6mm; background: #efece5; border-left: 3.5px solid #9c7c3c; font-size: 9pt; }
.intro-strip p { text-align: left; margin-bottom: 2.5mm; }
.intro-strip p:last-child { margin-bottom: 0; }

.section { margin-bottom: 9mm; }
.section h2 { font-family: Georgia, 'Times New Roman', serif; color: #102433; font-size: 20pt; font-weight: normal; line-height: 1.15; letter-spacing: -.2px; margin: 0 0 5.5mm; padding: 0 0 2.8mm; border-bottom: 1.8px solid #c9a861; break-after: avoid; }
.section h3 { font-family: Georgia, 'Times New Roman', serif; font-size: 13.8pt; line-height: 1.22; color: #102433; font-weight: normal; margin: 8mm 0 3.5mm; break-after: avoid; }
.section h3 .lane-num { display: inline-block; vertical-align: middle; min-width: 11mm; color: #9c7c3c; font: 700 10.5pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1px; border-right: 1px solid #d5c7a7; margin-right: 3.5mm; padding-right: 2.5mm; }
.section.question { break-after: page; }
.section.question p:first-of-type { font: 13.4pt/1.44 Georgia, serif; color: #102433; }
.section.timeline { break-before: page; }
.section.progress { break-before: page; }
.section.publications { break-before: page; }
.section.qava h2::before, .section.timeline h2::before, .section.contributions h2::before, .section.publications h2::before {
  content: "PUBLIC RECORD  ·  "; display: block; font: 700 7.3pt 'IBM Plex Mono', Consolas, monospace; color: #9c7c3c; letter-spacing: 1.8px; margin-bottom: 2.5mm;
}
.section.contributions { margin-top: 8mm; }
.section.progress h2 { background: #102433; color: #f7f5f0; padding: 5.5mm 6mm 5mm; border: none; border-top: 3px solid #c9a861; break-inside: avoid; }

.section.closing {
  position: relative; overflow: hidden; min-height: 225mm; padding: 24mm 18mm;
  background: radial-gradient(circle at 80% 20%, #1a354b 0%, #102433 60%, #0b1824 100%);
  color: #f7f5f0; border-top: 4px solid #c9a861; margin: 0; break-before: page; break-inside: avoid;
  display: flex; flex-direction: column; justify-content: center;
}
.section.closing::before { content: ""; position: absolute; width: 138mm; height: 138mm; border: 1px solid rgba(201,168,97,.26); border-radius: 50%; left: 86mm; top: -36mm; }
.section.closing h2 { position: relative; color: #c9a861; font-size: 27pt; border: none; margin-bottom: 12mm; }
.section.closing p { position: relative; text-align: left; color: #d8e1ea; max-width: 134mm; }
.section.closing p:first-of-type { font: 18.5pt/1.38 Georgia, serif; margin-bottom: 22mm; color: #f7f5f0; }
.section.closing strong { color: #f7f5f0; }
.section.closing a { color: #e2c57e; border-color: rgba(226,197,126,.55); }

table { width: 100%; border-collapse: collapse; margin: 3.5mm 0 6.5mm; font-size: 8.35pt; line-height: 1.38; table-layout: fixed; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { text-align: left; background: #102433; color: #f7f5f0; padding: 3mm 3mm; font-size: 7.9pt; font-weight: 700; border-bottom: 2px solid #c9a861; }
td { vertical-align: top; border-bottom: 1px solid #ddd6c7; padding: 3mm 3mm; overflow-wrap: anywhere; text-align: left; background: #ffffff; }
tr:nth-child(even) td { background: #f2efe8; }

.architecture-map { display: grid; grid-template-columns: 1.2fr 7mm 1fr 7mm 1fr; gap: 2mm; align-items: stretch; margin: 2mm 0 6.5mm; }
.architecture-map > div:not(.flow-arrow) { background: #efece5; padding: 3.8mm; border-top: 2.5px solid #102433; border-bottom: 1px solid #ddd6c7; }
.architecture-map .ea-core { border-top-color: #9c7c3c !important; background: #ffffff !important; }
.architecture-map .source-results { display: flex; flex-wrap: wrap; gap: 1.8mm; }
.architecture-map .source-results span { background: #ffffff; border: 1px solid #ddd6c7; padding: 1mm 2mm; font: 700 7.4pt 'IBM Plex Sans', Arial, sans-serif; color: #102433; }
.architecture-map .flow-arrow { font: 20pt Georgia, serif; align-self: center; text-align: center; color: #9c7c3c; }
.architecture-map small { display: block; color: #9c7c3c; text-transform: uppercase; font: 700 6.8pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: 1px; margin-bottom: 1.8mm; }
.architecture-map strong { display: block; font: 700 10.6pt Georgia, serif; color: #102433; }
.architecture-map em { display: block; font: 7.9pt/1.35 'IBM Plex Sans', Arial, sans-serif; color: #4a555f; margin-top: 1.8mm; }

.metrics-ribbon { display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.5mm; margin: 4mm 0 5mm; break-inside: avoid; }
.metric-box { background: #102433; color: #f7f5f0; padding: 3.2mm 3.2mm; border-top: 2.5px solid #c9a861; }
.metric-box strong { display: block; color: #c9a861; font: 700 13.5pt Georgia, serif; line-height: 1.1; }
.metric-box span { display: block; color: #d6dfe7; font-size: 7.2pt; line-height: 1.3; margin-top: 1.2mm; }

.work-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 3mm; margin: 4mm 0 6mm; }
.work-card { background: #ffffff; border: 1px solid #ddd6c7; border-top: 2.5px solid #9c7c3c; padding: 3.8mm; break-inside: avoid; }
.work-card span { font: 700 8.8pt 'IBM Plex Mono', Consolas, monospace; color: #102433; }
.work-card p { margin: 1.8mm 0 0; font-size: 8.5pt; text-align: left; }

.timeline-track { margin: 4mm 0 5.5mm 4mm; border-left: 2px solid #c9a861; }
.milestone { position: relative; display: grid; grid-template-columns: 26mm 1fr 1fr; gap: 3.8mm; background: #ffffff; border: 1px solid #e2dccf; margin: 0 0 2.4mm 5mm; padding: 3mm 3.4mm; break-inside: avoid; font-size: 8pt; line-height: 1.35; }
.milestone::before { content: ""; position: absolute; width: 3mm; height: 3mm; border-radius: 50%; left: -7.5mm; top: 4.5mm; background: #102433; border: 1mm solid #c9a861; }
.milestone-date { color: #102433; font: 700 8.8pt Georgia, serif; }
.milestone-own b, .milestone-response b { display: block; color: #9c7c3c; font: 700 6.7pt 'IBM Plex Mono', Consolas, monospace; letter-spacing: .8px; text-transform: uppercase; margin-bottom: 1.2mm; }

.progress-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; margin: 4.5mm 0 5.5mm; }
.progress-card { background: #ffffff; border: 1px solid #ddd6c7; padding: 4mm 3.8mm 4.5mm; border-top: 3px solid #9c7c3c; break-inside: avoid; }
.progress-number { font: 700 17pt Georgia, serif; color: #9c7c3c; line-height: 1; }
.progress-card h3 { font: 700 9.1pt 'IBM Plex Sans', Arial, sans-serif; color: #102433; line-height: 1.25; margin: 2.6mm 0 1.8mm; }
.progress-card p { font-size: 8.2pt; line-height: 1.35; margin: 0; text-align: left; }

.contributions table td:first-child { width: 20%; }
.contributions table td:nth-child(2) { width: 37%; }
.contributions table td:nth-child(3) { width: 43%; }
.publications table td:first-child { width: 52%; }
.publications table { font-size: 7.75pt; margin: 2.5mm 0 4mm; }
.publications table td, .publications table th { padding: 2.2mm 2.8mm; }
"""

document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Making trust results work together — Ecosystem Awareness &amp; Qualified Reliance (05AA)</title><style>{css}</style></head>
<body>
<div class="cover">
  <div class="cover-frame"></div>
  <div class="cover-brand">{cover_brand_html()}<span class="cover-code">05AA · ITU-T FG-TIDA</span></div>
  <div class="cover-rule"></div>
  <div class="cover-kicker">Public technical provenance · Supporting D1 v2.4</div>
  <h1>Making trust results<br><em>work together</em></h1>
  <div class="subtitle">Ecosystem Awareness &amp; Qualified Reliance across authority, attestation, signals, human judgment and action — public FG-TIDA community history, reconciled counts, and proposed Working Group interfaces.</div>
  <div class="cover-lanes"><span>Authority</span><span>Attestation</span><span>Signals</span><span>Human capacity</span><span>Composition</span><span>Action</span></div>
  <div class="cover-metrics">
    <div class="cover-metric"><strong>372</strong><span>EA-related community contributions (within 501-object census)</span></div>
    <div class="cover-metric"><strong>5 + 1</strong><span>DataTracker filings (Filing P1–P5 + separate UC72 / WG0-057)</span></div>
    <div class="cover-metric"><strong>7 + S1</strong><span>Published research articles permanently indexed at PUBLICATIONS.md</span></div>
  </div>
  <div class="cover-bottom">
    <div><b>29 AUG – 05 DEC 2026</b>Public FG-TIDA record cut</div>
    <div><b>IVÁN ABRIL PALMA</b>IMSV / Tegrity.AI · with GIUV QAVA (UV)</div>
    <div><b>JUBAP EXECUTIVE EDITION</b>Synchronised with D1 v2.4 &amp; GitHub main</div>
  </div>
</div>
<main class="article"><div class="intro-strip">{preface_html}</div>{''.join(rendered_sections)}</main>
</body></html>"""

document = document.replace('href="./', f'href="{PUBLIC_BASE}')
document = document.replace('href="../interfaces/', f'href="{PUBLIC_IFACE_BASE}')

with tempfile.TemporaryDirectory(prefix="05aa_render_") as temporary:
    temporary_path = Path(temporary)
    html_path = temporary_path / "reading.html"
    html_path.write_text(document, encoding="utf-8")
    profile = temporary_path / "chrome_profile"
    command = [
        chrome_path(), "--headless=new", "--disable-gpu", "--no-first-run",
        "--disable-extensions", "--no-pdf-header-footer",
        f"--user-data-dir={profile}", f"--print-to-pdf={OUTPUT}", html_path.as_uri(),
    ]
    result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    if result.returncode or not OUTPUT.exists():
        raise SystemExit(f"PDF render failed ({result.returncode}): {result.stderr[-1000:]}")

print(f"Wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
