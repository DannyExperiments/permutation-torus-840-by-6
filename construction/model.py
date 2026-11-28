"""Enumerate six-column strips and their orbits under affine symbol relabelling."""
from collections import Counter
from itertools import permutations


def rot(row, offset):
    return row[offset:] + row[:offset]


def canonrow(row):
    return min(rot(row, i) for i in range(len(row)))


def canonclass(word):
    upper, lower = word[:3], word[3:]
    return min(rot(a, i) + rot(b, i)
               for a, b in [(upper, lower), (lower, upper)]
               for i in range(3))


def gadgets():
    classes = sorted({canonclass(w) for w in permutations(range(7), 6)})
    edges = {}
    for word in classes:
        upper, lower = word[:3], word[3:]
        missing = next(iter(set(range(7)) - set(word)))
        for i in range(3):
            replacements = [(missing, lower[i]), (upper[i], missing),
                            (lower[i], upper[i])]
            for a, b in replacements:
                new_upper = upper[:i] + (a,) + upper[i+1:]
                new_lower = lower[:i] + (b,) + lower[i+1:]
                other_class = canonclass(new_upper + new_lower)
                if other_class <= word:
                    continue
                top, bottom = upper + new_upper, lower + new_lower
                edges[word, other_class] = (canonrow(top), canonrow(bottom), top, bottom)
    return classes, edges


def relabel(multiplier, shift, word):
    return tuple((multiplier * value + shift) % 7 for value in word)


def quotient(multipliers):
    classes, edges = gadgets()
    transformations = [(a, b) for a in multipliers for b in range(7)]

    def orbits(objects, transform):
        lookup = {}
        orbit_list = []
        for obj in objects:
            if obj in lookup:
                continue
            elements = {transform(a, b, obj) for a, b in transformations}
            for element in elements:
                lookup[element] = len(orbit_list)
            orbit_list.append(sorted(elements))
        return lookup, orbit_list

    class_index, class_orbits = orbits(
        classes, lambda a, b, word: canonclass(relabel(a, b, word)))
    vertices = sorted({row for top, bottom, _, _ in edges.values() for row in (top, bottom)})
    row_index, row_orbits = orbits(
        vertices, lambda a, b, row: canonrow(relabel(a, b, row)))

    def transform_edge(a, b, edge):
        return tuple(sorted(canonclass(relabel(a, b, word)) for word in edge))

    _, edge_orbits = orbits(sorted(edges), transform_edge)
    candidates = []
    for orbit in edge_orbits:
        endpoint_counts = Counter(word for edge in orbit for word in edge)
        if max(endpoint_counts.values()) > 1:
            continue
        source, target = orbit[0]
        upper, lower, _, _ = edges[orbit[0]]
        covered = tuple(sorted({class_index[source], class_index[target]}))
        endpoints = row_index[upper], row_index[lower]
        candidates.append((orbit, covered, endpoints))
    return classes, edges, class_orbits, row_orbits, candidates
