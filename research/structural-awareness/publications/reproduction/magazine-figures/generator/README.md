# Generator of the magazine figures

Python source that draws the 43 figures in `../png`, `../png_no_title`, `../svg` and `../pdf`.

- `mag.py` — drawing primitives and typography (Inter, Newsreader). Font paths are set at the top of the file; install the fonts and adjust `FD`/`ID` to re-render.
- `build.py` — renders every registered figure to SVG, PNG (with and without title band) and PDF. Output folder: `$MAG_OUT`, default `./out`.
- `figs_p1.py` … `figs_a4.py`, `figs_r.py` — one module per article. Only `figs_r.py` (R1–R3) contains assertions on the numerical values; the P1–P4 and A4-S1 figures are schematic redrawings whose labels were checked against the manuscripts by reading.
- `run_all.py modules [keys]` — e.g. `python run_all.py figs_r R1_F02,R3_F05`.

Published 7 December 2026 after the QEA-T094 audit noted that the generator was not in the repository. Only paths were made relative; drawing code is unchanged.
