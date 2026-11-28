from itertools import permutations
from collections import Counter
from pathlib import Path
import sys

def windows(grid):
    if len(grid) != 840 or any(len(row) != 6 for row in grid):
        raise ValueError("Expected an 840 by 6 grid")
    return Counter(tuple(row[(j+b)%6] for row in (grid[i],grid[(i+1)%840]) for b in range(3))
                   for i in range(840) for j in range(6))

def verify(grid):
    required = Counter(permutations(range(1,8),6))
    observed = windows(grid)
    if observed != required:
        raise ValueError(f"Missing {sum((required - observed).values())} required windows")
    print("Verified all 5040 windows at their actual cyclic locations")
if __name__ == '__main__':
    grid=[list(map(int,s.split())) for s in Path(sys.argv[1]).read_text().splitlines()]
    verify(grid)
    for i,j in ((0,0),(-1,-1)):
        modified=[r.copy() for r in grid]
        modified[i][j] = modified[(i+1)%840][j]
        try: verify(modified)
        except ValueError: print("Rejected one-cell corruption at",i,j)
        else: raise RuntimeError("Mutation not detected")
