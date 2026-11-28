"""Turn a perfect matching of window classes into a single cyclic array."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from model import gadgets, rot


def phase(necklace, row):
    return next(i for i in range(6) if rot(necklace, i) == row)


def construct(matching):
    classes, strips = gadgets()
    used = Counter(w for e in matching for w in e)
    assert set(used) == set(classes) and set(used.values()) == {1}
    graph = defaultdict(list)
    for edge_id, e in enumerate(matching):
        r, s, upper, lower = strips[e]
        delta = (phase(s, lower) - phase(r, upper)) % 6
        graph[r].append((r, s, delta, edge_id, 0))
        graph[s].append((s, r, -delta, edge_id, 1))
    root = min(graph)
    stack = [(root, None)]
    tour = []
    while stack:
        vertex, entering = stack[-1]
        if graph[vertex]:
            arc = graph[vertex].pop()
            stack.append((arc[1], arc))
        else:
            stack.pop()
            if entering is not None:
                tour.append(entering)
    assert len(tour) == 2 * len(matching) == 840
    rows = []
    vertex = root
    offset = 0
    for u, v, delta, _, _ in reversed(tour):
        assert vertex == u
        rows.append(rot(u, offset))
        vertex = v
        offset = (offset + delta) % 6
    assert vertex == root and offset == 0
    print(f"{len(used)} window classes paired in {len(matching)} strips, "
          f"{len(graph)} connected row necklaces, {len(tour)} directed arcs.")
    print(f"Initial and final necklace {tuple(x+1 for x in root)}, phase {offset}.")
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('matching', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    edges = []
    for line in args.matching.read_text().splitlines():
        words = tuple(int(x) - 1 for x in line.split())
        assert len(words) == 12
        edges.append((words[:6], words[6:]))
    rows = construct(edges)
    args.output.write_text(''.join(' '.join(str(x+1) for x in row)+'\n' for row in rows))

if __name__ == '__main__':
    main()
