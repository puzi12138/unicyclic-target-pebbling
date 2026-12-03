"""Independent exact checks for the triangle residue construction."""

from functools import lru_cache
from itertools import product


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def compositions(total):
    for x in range(total + 1):
        for y in range(total - x + 1):
            yield x, y, total - x - y


def unit(v):
    return tuple(int(t == v) for t in range(3))


def build_lists():
    normals = [a for a in product((1, 2), repeat=3) if min(a) == 1 and max(a) == 2]
    generators = [unit(v) for v in range(3)]
    for u in range(3):
        for v in range(3):
            if u != v:
                generators.append(tuple(2 * (j == u) - (j == v) for j in range(3)))
    small = {(0, 0, 0)}
    for generator in generators:
        small.update({tuple(x + y for x, y in zip(b, generator)) for b in small})
    by_parity = {}
    for b in small:
        by_parity.setdefault(tuple(x % 2 for x in b), set()).add(tuple(dot(n, b) for n in normals))
    for parity, values in list(by_parity.items()):
        by_parity[parity] = [b for b in values if not any(
            a != b and all(x <= y for x, y in zip(a, b)) for a in values)]
    lists = {}
    for R in product(range(16), repeat=3):
        residues = tuple(dot(a, R) % 16 for a in normals)
        needed = [sum(1 << j for j in range(len(normals)) if residues[j] < b[j])
                  for b in by_parity[tuple(x % 2 for x in R)]]
        witnesses = [(a, -1) for a in normals]
        hits = []
        if 0 not in needed:
            for mask in range(1, 1 << len(normals)):
                if all(mask & subset for subset in needed) and not any(mask & h == h for h in hits):
                    hits.append(mask)
                    indices = [i for i in range(len(normals)) if mask & (1 << i)]
                    a = tuple(sum(normals[i][v] for i in indices) for v in range(3))
                    witnesses.append((a, sum(residues[i] for i in indices)))
        lists[R] = witnesses
    return lists, len(small), max(map(len, lists.values()))


def predicted(D, lists):
    best = -1
    solutions = set()
    for r in lists:
        R = tuple((x - y) % 16 for x, y in zip(r, D))
        for a, beta in lists[R]:
            q = (dot(a, D) - dot(a, r) + beta) // 16
            if q < 0:
                continue
            j = q // min(a)
            total = sum(r) + 16 * j
            if total < best:
                continue
            if total > best:
                best = total
                solutions.clear()
            for k in compositions(j):
                if dot(a, k) <= q:
                    solutions.add(tuple(x + 16 * y for x, y in zip(r, k)))
    return best, solutions


def verify_direct(D, best, expected):
    @lru_cache(maxsize=None)
    def can_meet(C):
        if all(x >= y for x, y in zip(C, D)):
            return True
        if sum(C) < sum(D):
            return False
        for u in range(3):
            if C[u] < 2:
                continue
            for v in range(3):
                if u != v:
                    next_C = list(C)
                    next_C[u] -= 2
                    next_C[v] += 1
                    if can_meet(tuple(next_C)):
                        return True
        return False

    matches = {c for c in compositions(best) if not can_meet(c)}
    assert matches == expected, (D, best, matches ^ expected)
    assert all(can_meet(c) for c in compositions(best + 1)), (D, best)
    return can_meet.cache_info().currsize


if __name__ == "__main__":
    lists, coefficient_remainders, max_witnesses = build_lists()
    targets = [d for d in product(range(3), repeat=3) if max(d)]
    targets.extend(((10, 0, 0), (8, 4, 0), (5, 6, 7), (20, 1, 0)))
    checked_configurations = 0
    maximum_failures = 0
    for D in targets:
        best, expected = predicted(D, lists)
        checked_configurations += verify_direct(D, best, expected)
        maximum_failures += len(expected)
        if max(D) >= 5:
            print(f"D={D}, pi={best + 1}, extremizers={len(expected)}")
    print(f"residue classes={len(lists)}, distinct coefficient remainders={coefficient_remainders}, "
          f"maximum witness count per class={max_witnesses}")
    print(f"targets={len(targets)}, all maximum failures={maximum_failures}, "
          f"legal-search configurations tested={checked_configurations}")
