# Magazine-quality figures (43)

Redrawn, English-language figures for articles P1–P4, A4-S1 and R1–R3 (P5–P7).
Naming: `{article}_F{nn}` — e.g. `P1_F03`, `R3_F05`, `A4-S1_F02`.

- `png/` — 2400 px wide, with title (stand-alone use, slides, web)
- `png_no_title/` — same figures without the title band (for use under a caption)
- `svg/`, `pdf/` — vector masters (fonts: Inter, Newsreader; install them to re-render the SVGs)

All numeric values in the figures were checked against the manuscripts; the generator is in [`generator/`](generator/README.md) (assertions on values in `figs_r.py` for R1–R3; the P1–P4 and A4-S1 figures are schematic and were checked by reading).
These files do not alter the versioned manuscripts; the editorial PDFs that use them are in `../../editorial-edition/`.
