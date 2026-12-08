# Final paper (IEEE conference format, 4 pages of main text; references and AI Use Declaration after)

- `main.tex`, `refs.bib`: source. Class `IEEEtran.cls` and `IEEEtran.bst` from CTAN (conference mode, US letter)
- `fig_design.dot` → `fig_design.png`: Fig. 1 (`dot -Tpng -Gdpi=300 fig_design.dot -o fig_design.png`)
- `fig_drought.png`: Fig. 2, copied from `results/2026-12-07_drought_strain_rate/figure/drought_strain_rate.png` (`make_figure.py` there)
- `fig_zone.py` → `fig_zone.pdf`: growth-zone detection curve from `results/2026-11-23_zone_reference/curve.md`; no longer in the paper (cut for space 2026-12-07), its numbers are in the text
- Build: `pdflatex main; bibtex main; pdflatex main; pdflatex main`
- Every number comes from a committed results README (freeze v4, held-out compound and supplement, integrated run, auditor check, zone reference, drought strain rate)
