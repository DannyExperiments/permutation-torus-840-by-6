# Build the manuscript

The checked-in PDF is typeset from `manuscript.tex` and `references.bib`. It uses the AMS article class, 11-point text on A4 paper and one-inch margins.

From a fresh copy of this directory, run:

```sh
pdflatex -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -halt-on-error manuscript.tex
pdflatex -halt-on-error manuscript.tex
```

Tectonic with a compatible TeX Live bundle also runs BibTeX and the required cross-reference passes. The local review build uses Tectonic. GitHub Actions compiles the same sources using TeX Live and latexmk. The final log should contain no undefined citations or references and no overfull boxes.
