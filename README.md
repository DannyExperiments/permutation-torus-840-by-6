# An 840 × 6 shorthand universal torus

[![Verify torus](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/verify.yml) [![Build manuscript](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/permutation-torus-840-by-6/actions/workflows/pdf.yml)

Every ordered six-permutation of the symbols 1 through 7 occurs exactly once among the cyclic 2 × 3 windows of this 840 × 6 grid. Read each window row by row and append the missing symbol to recover a permutation of seven symbols.

A worked example crosses both seams. At zero-based origin (839, 5), read columns 5, 0, 1 in rows 839 and 0. The window is `5 6 4 / 3 1 2`, so the full permutation is `5 6 4 3 1 2 7`.

[Manuscript (PDF)](paper/manuscript.pdf) · [Plain grid](object/torus.txt) · [Interactive guide](visualization/index.html) · [Offline guide ZIP](visualization/torus-explorer.zip) · [Replay](REPRODUCIBILITY.md)

![Rotation of the torus with its worked window marked](visualization/torus.gif)

The construction pairs window classes with overlapping width-six strips. A directed Euler circuit of adjacent row necklaces puts the strips in sequence. The horizontal offsets of that circuit sum to zero and close the board.

Run `sh verification/run.sh` with Python 3.9 or newer. The checker compares all 5,040 windows with the complete list, independently recomputes their mixed-radix ranks, rejects one-cell corruptions, runs a third checker based on pure tuple removal, and reconstructs the grid byte-for-byte from the matching certificate.

This gives a positive instance of the dimension question in Gerlach et al. for the tuple (840, 6; 2, 3). The paper’s Theorem 1 gives (2, 2520; 2, 3). Published cycle software also yields the width-three instance. The wider classification remains open. [Gerlach et al., arXiv:2609.27583v1](https://arxiv.org/abs/2609.27583) · [Sawada’s cycle software](https://debruijnsequence.org/db/perm)

[Claim scope](CLAIM_SCOPE_AND_LIMITATIONS.md) · [AI disclosure](AI_DISCLOSURE.md) · [Citation](CITATION.cff)
