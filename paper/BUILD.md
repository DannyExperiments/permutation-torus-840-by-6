# Build the manuscript

The LaTeX edition uses an ordinary article class with geometry, amsmath, amssymb, amsthm and hyperref.

```sh
cd paper
latexmk -pdf -halt-on-error manuscript.tex
```

The local PDF is generated from the same manuscript text with `python3 paper/render_preview.py` and ReportLab. It uses a distinct layout, based on the bundled ReportLab runtime. The local TeX resource cache lacks `article.cls`. The LaTeX build is specified in CI and is pending execution.
