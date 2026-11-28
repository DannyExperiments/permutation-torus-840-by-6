"""Read a whitespace grid; map every six-permutation to its physical origin."""
import argparse
from collections import Counter
from itertools import permutations
from pathlib import Path

def verify(rows):
    if len(rows) != 840 or any(len(line) != 6 for line in rows):
        raise ValueError("wrong shape")
    words = set(permutations(range(1, 8), 6))
    for i in range(840):
        first = rows[i] + rows[i][:2]
        second = rows[(i+1) % 840] + rows[(i+1) % 840][:2]
        for col in range(6):
            word = first[col:col+3] + second[col:col+3]
            if word not in words:
                raise ValueError(f"invalid or repeated window at {i},{col}")
            words.remove(word)
    if words:
        raise ValueError("missing words")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('grid', type=Path)
    rows = [tuple(map(int, line.split())) for line in parser.parse_args().grid.read_text().splitlines()]
    verify(rows)
    print("Exactly 5040 words, including all 840 wrapped column-5 origins and six wrapped row-839 origins.")
    print("Distinct symbols per row:", sorted(Counter(len(set(row)) for row in rows).items()))
    for row, col in ((0,0), (839,5)):
        corrupt = rows[:]
        r = list(corrupt[row]); r[col] = r[(col+1)%6]; corrupt[row] = tuple(r)
        try: verify(corrupt)
        except ValueError: continue
        raise AssertionError("corruption accepted")
    print("Two one-symbol seam corruptions rejected.")
