# Replay the construction and certificate

From the repository root, run `sh verification/run.sh` using Python 3.9 or newer. All required proof checks use its standard library. The initial window checkers compare by explicit tuple histogram and by mixed-radix ranking. The independent audit checker extracts contiguous slices from extended rows and removes each word from a set. The construction replay checks the matching exhausts all classes and the selected row graph admits a connected circuit. It then compares the reconstructed grid with the shipped grid byte-for-byte.

The optional search implementation can seek a connected matching from scratch.

```sh
python3 construction/search.py --sym 14 --seed 17 --trials 10000 --output /tmp/torus-matching.txt
python3 construction/lift.py /tmp/torus-matching.txt /tmp/rebuilt-torus.txt
python3 verification/check_tuples.py /tmp/rebuilt-torus.txt
```

The saved matching is the reproducible certificate. An optional search may find a different certificate depending on the runtime. See the [manuscript build notes](paper/BUILD.md) and [guide build notes](visualization/README.md).

From a clean checkout, run `python3 scripts/verify_repository.py` to check the full tracked inventory and hashes, then `python3 scripts/check_presentation.py` to check the manuscript receipt, document links and offline guide.
