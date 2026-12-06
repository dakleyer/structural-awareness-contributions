"""Render the adjacent English Markdown reading edition as a justified-text PDF.

Requirements: Python 3, ``markdown`` (``python -m pip install markdown``), and
Chrome or Chromium. Set CHROME_BIN if the browser is outside common paths.
Run from any directory: ``python render_05AA_reading_edition.py``.
"""

from __future__ import annotations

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
    "d2-fgtida-contribution-record-20261205/"
    "research/ecosystem-awareness/fg-tida/provenance/"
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


raw = SOURCE.read_text(encoding="utf-8")
parts = re.split(r"(?=^## )", raw, flags=re.MULTILINE)
assert len(parts) == 8, f"Expected seven reading sections, found {len(parts) - 1}"
section_names = ["question", "qava", "timeline", "contributions", "progress", "publications", "closing"]

rendered_sections: list[str] = []
for name, block in zip(section_names, parts[1:]):
    rendered = md(block)
    if name == "qava":
        before, rows, after, _ = table_parts(block)
        cards = "".join(
            f'<article class="work-card"><span>{inline(label)}</span><p>{inline(purpose)}</p></article>'
            for label, purpose in rows
        )
        rendered = md(before) + f'<div class="work-grid">{cards}</div>' + md(after)
    elif name == "timeline":
        before, rows, after, _ = table_parts(block)
        cards = "".join(
            '<article class="milestone">'
            f'<div class="milestone-date">{inline(date)}</div>'
            f'<div class="milestone-own"><b>Tegrity.AI</b>{inline(own)}</div>'
            f'<div class="milestone-response"><b>In FG-TIDA</b>{inline(response)}</div>'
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
preface = re.sub(r"^\*\*Tegrity\.AI[^\n]+\n[^\n]+\n", "", preface.lstrip())
preface = re.sub(r"\[Open the designed PDF\]\([^)]+\) · ", "", preface)
preface_html = md(preface)

architecture_map = """
<div class="architecture-map">
  <div class="source-results">
    <span>Authority</span><span>Attestation</span><span>Discovery</span>
    <span>Signals</span><span>Measurement</span><span>Human judgment</span>
  </div>
  <div class="flow-arrow">→</div>
  <div class="ea-core"><small>Tegrity.AI proposal</small><strong>Ecosystem Awareness</strong><em>qualify what the combination warrants</em></div>
  <div class="flow-arrow">→</div>
  <div class="receiving"><small>Receiving participant</small><strong>Qualified position</strong><em>then the action owner decides</em></div>
</div>
"""
rendered_sections[0] = rendered_sections[0].replace("</h2>", "</h2>" + architecture_map, 1)

css = r"""
@page {
  size: A4; margin: 17mm 18mm 18mm 18mm;
  @top-left { content: "TEGRITY.AI  /  FG-TIDA"; color: #647a80; font: 700 8pt Arial, sans-serif; letter-spacing: 1.5px; }
  @top-right { content: "05AA  /  READING EDITION"; color: #647a80; font: 700 8pt Arial, sans-serif; letter-spacing: 1.1px; }
  @bottom-left { content: "TEGRITY.AI  ·  06.12.2026"; color: #8ca0a3; font: 7.5pt Arial, sans-serif; }
  @bottom-right { content: counter(page); color: #0c7772; font: 700 9pt Arial, sans-serif; }
}
@page:first { margin: 0; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; color: #172d35; background: #fffdfa; font-family: Arial, Helvetica, sans-serif; font-size: 9.8pt; line-height: 1.47; }
a { color: #006f72; text-decoration: none; border-bottom: .65px solid rgba(0,111,114,.45); }
strong { color: #0e2d38; }
p { margin: 0 0 8.5pt; text-align: justify; text-align-last: left; text-justify: inter-word; hyphens: auto; orphans: 3; widows: 3; }
.cover { height: 297mm; padding: 26mm 25mm 21mm; overflow: hidden; position: relative; background: #0b2630; color: #f9f3e8; break-after: page; }
.cover::before { content: ""; position: absolute; width: 185mm; height: 185mm; border: 1px solid rgba(117,209,196,.24); border-radius: 50%; left: 102mm; top: -31mm; box-shadow: 0 0 0 21mm rgba(117,209,196,.035), 0 0 0 43mm rgba(117,209,196,.025); }
.cover::after { content: ""; position: absolute; width: 83mm; height: 83mm; border: 1px solid rgba(240,174,128,.34); border-radius: 50%; left: 155mm; bottom: 17mm; }
.cover-brand { position: relative; z-index: 1; display: flex; justify-content: space-between; gap: 12mm; align-items: flex-start; }
.cover-mark { font: 700 10.5pt Arial, sans-serif; letter-spacing: 2.4px; color: #9de0d1; }
.cover-code { font: 700 8pt Arial, sans-serif; letter-spacing: 1.2px; color: #b6c8c4; border: 1px solid rgba(182,200,196,.45); padding: 5px 8px; }
.cover-rule { width: 29mm; height: 3px; background: #e7a36f; margin: 45mm 0 11mm; }
.cover-kicker { color: #a7d6ca; font: 700 9pt Arial, sans-serif; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 12mm; }
.cover h1 { font-family: Georgia, 'Times New Roman', serif; font-weight: normal; font-size: 43pt; line-height: 1.06; letter-spacing: -.8px; max-width: 154mm; margin: 0 0 12mm; position: relative; z-index: 1; }
.cover .subtitle { color: #d6e0d9; font-size: 14pt; line-height: 1.38; max-width: 142mm; position: relative; z-index: 1; }
.cover-lanes { position: relative; z-index: 1; display: flex; flex-wrap: wrap; gap: 2.5mm; max-width: 150mm; margin-top: 21mm; }
.cover-lanes span { font-size: 8pt; color: #c9e6de; border: 1px solid rgba(145,215,198,.45); padding: 1.5mm 3mm; border-radius: 12mm; }
.cover-bottom { position: absolute; z-index: 1; bottom: 21mm; left: 25mm; right: 25mm; display: flex; justify-content: space-between; gap: 12mm; border-top: 1px solid rgba(194,216,205,.36); padding-top: 8mm; color: #b9d1c8; font-size: 8pt; line-height: 1.35; letter-spacing: .3px; }
.cover-bottom b { display: block; color: #e7a36f; font-size: 9pt; margin-bottom: 2mm; }
.intro-strip { margin: 0 0 11mm; padding: 5mm 7mm; background: #e8f1ed; border-left: 4px solid #0b7d77; font-size: 9.3pt; }
.intro-strip p { text-align: left; margin-bottom: 3mm; }
.intro-strip p:last-child { margin-bottom: 0; }
.section { margin-bottom: 10mm; }
.section h2 { font-family: Georgia, 'Times New Roman', serif; color: #0b303a; font-size: 21pt; font-weight: normal; line-height: 1.15; letter-spacing: -.2px; margin: 0 0 6mm; padding: 0 0 3mm; border-bottom: 2px solid #dcb28e; break-after: avoid; }
.section h3 { font-family: Georgia, 'Times New Roman', serif; font-size: 14.5pt; line-height: 1.2; color: #0e3540; font-weight: normal; margin: 9mm 0 4mm; break-after: avoid; }
.section h3 .lane-num { display: inline-block; vertical-align: middle; min-width: 12mm; color: #bd6a3f; font: 700 11pt Arial, sans-serif; letter-spacing: 1px; border-right: 1px solid #ddb69a; margin-right: 4mm; padding-right: 3mm; }
.section.question { break-after: page; }
.section.question p:first-of-type { font: 14pt/1.43 Georgia, serif; color: #153641; }
.section.qava h2::before, .section.timeline h2::before, .section.contributions h2::before, .section.publications h2::before { content: "READING  /  "; display: block; font: 700 7.5pt Arial, sans-serif; color: #ad6d49; letter-spacing: 2px; margin-bottom: 3mm; }
.section.contributions { margin-top: 10mm; }
.section.progress h2 { background: #0b303a; color: #fff9ee; padding: 6mm 6mm 5mm; border: none; }
.section.closing { position: relative; overflow: hidden; min-height: 235mm; padding: 25mm 18mm; background: #0b303a; color: #eaf5ee; border-top: 4px solid #dfa274; margin: 0; break-before: page; break-inside: avoid; display: flex; flex-direction: column; justify-content: center; }
.section.closing::before { content: ""; position: absolute; width: 140mm; height: 140mm; border: 1px solid rgba(144,214,198,.27); border-radius: 50%; left: 85mm; top: -38mm; }
.section.closing h2 { position: relative; color: #f9f3e8; font-size: 30pt; border: none; margin-bottom: 14mm; }
.section.closing p { position: relative; text-align: left; color: #d7e8e2; max-width: 130mm; }
.section.closing p:first-of-type { font: 20pt/1.35 Georgia, serif; margin-bottom: 28mm; }
.section.closing strong { color: #f9f3e8; }
.section.closing a { color: #9de0d1; border-color: rgba(157,224,209,.5); }
table { width: 100%; border-collapse: collapse; margin: 4mm 0 7mm; font-size: 8.55pt; line-height: 1.38; table-layout: fixed; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { text-align: left; background: #0c3c45; color: #fff9ee; padding: 3.2mm 3mm; font-size: 8pt; font-weight: 700; }
td { vertical-align: top; border-bottom: 1px solid #dce5e2; padding: 3.3mm 3mm; overflow-wrap: anywhere; text-align: left; }
tr:nth-child(even) td { background: #f1f6f3; }
.architecture-map { display: grid; grid-template-columns: 1.2fr 7mm 1fr 7mm 1fr; gap: 2mm; align-items: stretch; margin: 2mm 0 7mm; }
.architecture-map > div:not(.flow-arrow) { background: #e9f2ee; padding: 4mm; border-top: 2.5px solid #0e8078; }
.architecture-map .source-results { display: flex; flex-wrap: wrap; gap: 2mm; }
.architecture-map .source-results span { background: #fffdfa; padding: 1mm 2mm; font: 700 7.6pt Arial, sans-serif; color: #19444b; }
.architecture-map .flow-arrow { font: 21pt Georgia, serif; align-self: center; text-align: center; color: #cf865d; }
.architecture-map small { display: block; color: #a45e3b; text-transform: uppercase; font: 700 7pt Arial, sans-serif; letter-spacing: 1px; margin-bottom: 2mm; }
.architecture-map strong { display: block; font: 700 11pt Arial, sans-serif; color: #0c3841; }
.architecture-map em { display: block; font: 8pt/1.35 Arial, sans-serif; color: #456369; margin-top: 2mm; }
.work-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 3mm; margin: 5mm 0 7mm; }
.work-card { background: #edf4f0; border-top: 3px solid #0c7772; padding: 4mm; break-inside: avoid; }
.work-card span { font: 700 9pt Arial, sans-serif; color: #0c5358; }
.work-card p { margin: 2mm 0 0; font-size: 8.6pt; text-align: left; }
.timeline-track { margin: 4mm 0 6mm 4mm; border-left: 2px solid #9dcac0; }
.milestone { position: relative; display: grid; grid-template-columns: 27mm 1fr 1fr; gap: 4mm; background: #edf4f0; margin: 0 0 2.5mm 5mm; padding: 3.2mm 3.5mm; break-inside: avoid; font-size: 8.1pt; line-height: 1.35; }
.milestone::before { content: ""; position: absolute; width: 3mm; height: 3mm; border-radius: 50%; left: -7.5mm; top: 5mm; background: #e29b6b; border: 1mm solid #fffdfa; }
.milestone-date { color: #0c5358; font-weight: 700; font-size: 9.4pt; }
.milestone-own b, .milestone-response b { display: block; color: #a45e3b; font-size: 7pt; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 1.3mm; }
.progress-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; margin: 5mm 0 6mm; }
.progress-card { background: #edf4f0; padding: 4.5mm 4mm 5mm; border-top: 3px solid #0c7772; break-inside: avoid; }
.progress-number { font: 700 18pt Georgia, serif; color: #c7794d; line-height: 1; }
.progress-card h3 { font: 700 9.3pt Arial, sans-serif; color: #173c44; line-height: 1.25; margin: 3mm 0 2mm; }
.progress-card p { font-size: 8.3pt; line-height: 1.35; margin: 0; text-align: left; }
.contributions table td:first-child { width: 20%; }
.contributions table td:nth-child(2) { width: 37%; }
.contributions table td:nth-child(3) { width: 43%; }
.publications table td:first-child { width: 40%; }
.publications table { font-size: 8.4pt; }
"""

document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Making trust results work together — Tegrity.AI / FG-TIDA</title><style>{css}</style></head>
<body>
<div class="cover">
  <div class="cover-brand"><span class="cover-mark">TEGRITY.AI</span><span class="cover-code">05AA / FG-TIDA</span></div>
  <div class="cover-rule"></div>
  <div class="cover-kicker">From public contributions to architecture</div>
  <h1>Making trust results work together</h1>
  <div class="subtitle">Tegrity.AI's FG-TIDA contribution across authority, evidence, signals, human judgment and action — and the proposed QEA–QAVA Working Group.</div>
  <div class="cover-lanes"><span>Authority</span><span>Attestation</span><span>Signals</span><span>Human capacity</span><span>Composition</span><span>Action</span></div>
  <div class="cover-bottom"><div><b>29 AUG - 05 DEC 2026</b>First comment to latest contribution</div><div><b>IVÁN ABRIL PALMA</b>Tegrity.AI / Structural Awareness</div><div><b>ENGLISH READING EDITION</b>Source and PDF in GitHub</div></div>
</div>
<main class="article"><div class="intro-strip">{preface_html}</div>{''.join(rendered_sections)}</main>
</body></html>"""

document = document.replace('href="./', f'href="{PUBLIC_BASE}')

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
