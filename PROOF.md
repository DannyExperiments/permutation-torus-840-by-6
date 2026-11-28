# An 840 × 6 shorthand universal torus

**Theorem.** There is an array with row indices modulo 840, column indices modulo 6, and entries in {1,…,7} in which every ordered selection of six distinct symbols occurs exactly once in a two-row, three-column window. Read the top row left to right, then the bottom row left to right.

## Direct proof from the finite witness

Take the [attached grid](object/torus.txt). Form the set of all six-permutations of the seven symbols. For each row index and column index, read the window cyclically in the stated order and remove its tuple from the set. Removal requires membership, so it detects both an invalid word and a repeated word. The following complete check succeeds with the attached grid. There are 840 × 6 origins and 7! = 5,040 possible words. Exhausting the set proves existence.

```python
from itertools import permutations
from pathlib import Path

rows = [tuple(map(int, line.split())) for line in Path("object/torus.txt").read_text().splitlines()]
assert len(rows) == 840 and all(len(row) == 6 for row in rows)
remaining = set(permutations(range(1, 8), 6))
for i in range(840):
    for j in range(6):
        word = tuple(rows[(i + a) % 840][(j + b) % 6] for a in range(2) for b in range(3))
        remaining.remove(word)
assert not remaining
```

For example, the origin (839,5) reads columns 5,0,1 in rows 839,0. Its tuple is (5,6,4,3,1,2), so this window crosses both seams and omits 7. [Independent tuple verifier](verification/check_independent.py) · [Rank verifier](verification/check_rank.py)

## How to construct the witness

Regard each word as a two-by-three block. Interchanging the rows and rotating both rows simultaneously generates a group of order six acting freely on the words, since a nonidentity operation moves a symbol. There are therefore 840 classes.

Given a block B, form B′ by swapping the two entries of one column or replacing one entry there with the missing seventh symbol. Concatenate B and B′ horizontally. A three-column cyclic interval reads one column from each residue modulo three. Starts three positions apart give the same cyclic order and opposite versions of the changed column. Thus the six starts give three rotations of each version. Exchanging the rows gives the other three words in each class. Replacement changes the set of symbols. For a swap the four untouched entries fix their positions, which no nonidentity group element can do. Hence these two classes are distinct. One such strip has upper row (1,2,3,1,2,4) and lower row (6,5,4,6,5,3).

The [matching certificate](construction/matching14.txt) gives 420 pairs. Starting from the canonical block at the first endpoint of each pair, test the three columns and their allowed changes. The reconstructed strips attain the stated pairs and the endpoints cover all 840 classes once. Identify a length-six row with its rotations to obtain a necklace. A strip joins the necklaces of its upper and lower rows. The finite reconstruction checks that these 420 edges form a connected multigraph on 294 necklaces. [Reconstruction and checks](verification/run.sh)

Choose a row representative for each necklace. When the two rows of a strip are rotations by a and b of their representatives, label its forward arc by b−a modulo 6 and its reverse arc by a−b. Fix these choices even if a row has rotational symmetry. Doubling every edge this way gives a connected balanced digraph, hence an Euler circuit. Start at phase zero and emit the current necklace representative rotated by the current phase t. On the forward arc the new phase is t+b−a. The emitted rows on its ends are exactly the two strip rows given the same rotation by t−a. The reverse arc works with a and b exchanged.

Each strip is traversed once in each direction, so its labels cancel in the total increment. The circuit returns to the same representative at the same phase. Its 840 arcs therefore give a cyclic array of 840 rows, including the last-to-first strip. A common rotation preserves the set of windows. The two traversals supply all twelve words in the paired classes and the matching covers every class once. This proves the theorem and explains the direct witness.

Transposition gives the companion 6 × 840 array with 3 × 2 windows. The general dimension-classification problem remains open. [Paper](paper/manuscript.pdf) · [Scope and literature](audits/LITERATURE_AUDIT.md)
