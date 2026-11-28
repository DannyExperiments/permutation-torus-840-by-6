"""Search for an exact cover of window classes with a connected row graph."""
import argparse
from collections import Counter
import random

from model import quotient


def components(graph):
    neighbors = {}
    for u, v in graph:
        neighbors.setdefault(u, set()).add(v)
        neighbors.setdefault(v, set()).add(u)
    components_found = []
    pending = set(neighbors)
    while pending:
        root = pending.pop()
        stack = [root]
        component = {root}
        while stack:
            new = neighbors[stack.pop()] & pending
            pending -= new
            component.update(new)
            stack.extend(new)
        components_found.append(component)
    return components_found


def search(symmetry, trials, seed, output):
    rng = random.Random(seed)
    multipliers = {7: [1], 14: [1, 6], 21: [1, 2, 4], 42: range(1, 7)}
    _, edges, class_orbits, _, strips = quotient(multipliers[symmetry])
    candidates = [set() for _ in class_orbits]
    for index, (_, covered_classes, _) in enumerate(strips):
        for vertex in covered_classes:
            candidates[vertex].add(index)
    print("degrees", Counter(map(len, candidates)), flush=True)
    if any(not options for options in candidates):
        raise ValueError("Symmetry leaves at least one class orbit uncovered")

    def exact_cover(remaining, eligible, picked, vertices):
        if not remaining:
            return picked
        vertex = min(remaining, key=lambda v: len(candidates[v] & eligible))
        choices = list(candidates[vertex] & eligible)
        scores = {
            e: rng.gammavariate(1, 1) + bonus[e] + reuse * len(set(strips[e][2]) & vertices)
            for e in choices
        }
        for e in sorted(choices, key=scores.get, reverse=True):
            covered = strips[e][1]
            forbidden = set.union(*(candidates[v] for v in covered))
            result = exact_cover(remaining - set(covered), eligible - forbidden,
                                 picked + [e], vertices | set(strips[e][2]))
            if result is not None:
                return result
        return None

    best_count = None
    best_solution = None
    for trial in range(trials):
        if best_solution and trial % 4:
            bonus = [rng.random() + (i in best_solution) * rng.uniform(0, 3)
                     for i in range(len(strips))]
        else:
            bonus = [rng.random() for _ in strips]
        reuse = rng.uniform(0, 4)
        solution = exact_cover(set(range(len(class_orbits))), set(range(len(strips))), [], set())
        if solution is None:
            raise ValueError("No exact cover exists for these strip orbits")
        chosen = [edge for i in solution for edge in strips[i][0]]
        parts = components([edges[e][:2] for e in chosen])
        count = len(parts)
        if best_count is None or count < best_count:
            best_count, best_solution = count, solution
            print("trial", trial, "components", count, "sizes",
                  sorted(map(len, parts), reverse=True), flush=True)
        if count == 1:
            with open(output, "w", encoding="ascii") as stream:
                for edge in chosen:
                    print(*(symbol + 1 for word in edge for symbol in word), file=stream)
            return
    raise ValueError(f"No connected matching found in {trials} trials")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sym", type=int, default=14, choices=[7, 14, 21, 42])
    parser.add_argument("--trials", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--output", default="matching.txt")
    args = parser.parse_args()
    search(args.sym, args.trials, args.seed, args.output)


if __name__ == "__main__":
    main()
