# An 840 × 6 shorthand universal torus for seven-symbol permutations

[![Repository verification](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/verify.yml) [![Exact verifier replay](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/replay.yml) [![PDF build](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/pdf.yml) [![Version DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24627902)

Can a seven-symbol grid with 840 rows and six columns display every ordered selection of six distinct symbols in a cyclic two-by-three window? **Yes.** Each of the 5,040 origins displays a different word. This settles one dimension tuple in the classification question of Gerlach and coauthors. [Original question](https://arxiv.org/abs/2609.27583)

[**Read the full proof**](PROOF.md) · [Paper (PDF)](paper/manuscript.pdf) · [LaTeX source](paper/manuscript.tex) · [Bibliography](paper/references.bib) · [Mathematical review](audits/MATHEMATICAL_AUDIT.md) · [Literature review](audits/LITERATURE_AUDIT.md)

The construction groups the words into 840 classes under row exchange and cyclic rotation. A perfect matching pairs the classes into 420 strips. Traversing each strip in both directions on an Euler circuit lets the rows fit together, including the last row and the first. [Grid](object/torus.txt) · [Matching certificate](construction/matching14.txt)

## A window crossing both seams

![Rotating torus highlighting a window that crosses the horizontal and vertical seams](visualization/torus.gif)

Start at row 839, column 5, numbering from zero. Read columns 5, 0 and 1 of rows 839 and 0. They give **5, 6, 4** above **3, 1, 2**. The missing seventh symbol is 7. [Download the offline explorer](https://raw.githubusercontent.com/DannyExperiments/permutation-torus-840-by-6/v1.0.0/visualization/torus-explorer.zip) · [Illustrated guide](visualization/README.md)

[Reproduce the checks](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Scope](CLAIM_SCOPE_AND_LIMITATIONS.md) · [Citation](CITATION.cff)

Internally reviewed, not peer reviewed.
