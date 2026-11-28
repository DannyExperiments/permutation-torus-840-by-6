"""Check cyclic windows exhaustively using the mixed-radix rank of a partial permutation."""
from math import factorial
from pathlib import Path
import sys

def check(rows, alphabet, height, width):
    nrows, ncols = len(rows), len(rows[0])
    if nrows < height or ncols < width or any(len(row) != ncols for row in rows):
        raise ValueError("Wrong grid shape")
    length = height * width
    expected = factorial(alphabet) // factorial(alphabet - length)
    if nrows * ncols != expected:
        raise ValueError("Wrong number of windows")
    seen = bytearray(expected)
    for i in range(nrows):
        for j in range(ncols):
            available = list(range(1, alphabet + 1))
            rank = 0
            for a in range(height):
                for b in range(width):
                    value = rows[(i+a)%nrows][(j+b)%ncols]
                    if value not in available:
                        raise ValueError(f"Invalid symbol or repeat at window {(i,j)}")
                    rank = len(available) * rank + available.index(value)
                    available.remove(value)
            if seen[rank]:
                raise ValueError(f"Repeated window at {(i,j)}")
            seen[rank] = 1
    if not all(seen):
        raise ValueError("Missing window")
    return sum(seen)

def calibrate():
    # Six ordered pairs over three symbols, including the final wrap.
    rows = [[1, 2, 1, 3, 2, 3]]
    if check(rows, 3, 1, 2) != 6:
        raise RuntimeError("Calibration did not count all six pairs")
    rows[0][0] = rows[0][1]
    try:
        check(rows, 3, 1, 2)
    except ValueError:
        return
    raise RuntimeError("Corruption escaped calibration")
if __name__ == "__main__":
    calibrate()
    print("Three-symbol calibration: six windows. Corrupted control rejected.")
    if len(sys.argv)>1:
        rows = [list(map(int,line.split())) for line in Path(sys.argv[1]).read_text().splitlines()]
        if len(rows)!=840 or any(len(row)!=6 for row in rows):
            raise ValueError("Expected 840 rows of six cells")
        print("Distinct cyclic 2 by 3 windows:",check(rows,7,2,3))
    print("PASS")
