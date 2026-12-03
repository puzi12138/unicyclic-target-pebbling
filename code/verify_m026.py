"""Independent exhaustive checks for target pebbling on small unicyclic graphs.

Run `python verify_m026.py` for the default named and exhaustive checks.
The reference oracle follows every legal first move, with no normal-form
assumptions. Graphs are represented by cycle vertices 0,...,k-1 (in order)
and each subsequent vertex's parent, in increasing order of vertex number.

Optional `--solver path/to/module.py`: provide feasible(k, parents, C, D)
and/or extrema(k, parents, D). The latter returns (threshold, iterable of
all largest failing configurations). All vectors and parents are tuples.
The release copy automatically checks unicyclic_extrema.py beside it.
"""

from __future__ import annotations

import argparse
from collections import deque
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb
from pathlib import Path


def configurations(n, size):
    """All nonnegative n-tuples summing to size."""
    if n == 1:
        yield (size,)
        return
    for first in range(size + 1):
        for tail in configurations(n - 1, size - first):
            yield (first,) + tail


def graph_edges(k, parents):
    return tuple((i, (i + 1) % k) for i in range(k)) + tuple(
        (k + j, parent) for j, parent in enumerate(parents)
    )


def neighbors(n, edges):
    result = [[] for _ in range(n)]
    for u, v in edges:
        result[u].append(v)
        result[v].append(u)
    return tuple(map(tuple, result))


def graph_key(k, parents):
    """Canonical unordered rooted-tree words, modulo rotations and reflection."""
    n = k + len(parents)
    branches = [[] for _ in range(n)]
    tree_words = [None] * n
    for v in reversed(range(n)):
        tree_words[v] = '(' + ''.join(sorted(branches[v])) + ')'
        if v >= k:
            branches[parents[v - k]].append(tree_words[v])
    cycle = tuple(tree_words[:k])
    return min(
        ring[i:] + ring[:i]
        for ring in (cycle, cycle[::-1])
        for i in range(k)
    )


def unicyclic_graphs(n_max):
    """Start with every possible cycle and attach one leaf at a time."""
    for k in range(3, n_max + 1):
        layer = [()]
        for n in range(k, n_max + 1):
            yield from ((k, parents) for parents in layer)
            if n == n_max:
                break
            larger = {}
            for parents in layer:
                for v in range(n):
                    new = parents + (v,)
                    larger.setdefault(graph_key(k, new), new)
            layer = list(larger.values())


def legal_move_oracle(adj, demand):
    """Exactly solve via legal moves, each reducing the total by one."""
    needed = sum(demand)

    @cache
    def reaches(config):
        if all(c >= d for c, d in zip(config, demand)):
            return True
        if sum(config) <= needed:
            return False
        for u, pile in enumerate(config):
            if pile < 2:
                continue
            for v in adj[u]:
                after = list(config)
                after[u] -= 2
                after[v] += 1
                if reaches(tuple(after)):
                    return True
        return False

    return reaches


def stack_costs(adj, demand):
    """A pile of this size at v suffices along independently chosen paths."""
    costs = []
    for v in range(len(adj)):
        distance = {v: 0}
        pending = deque([v])
        while pending:
            u = pending.popleft()
            for w in adj[u]:
                if w not in distance:
                    distance[w] = distance[u] + 1
                    pending.append(w)
        costs.append(sum(d << distance[u] for u, d in enumerate(demand)))
    return tuple(costs)


def to_parent(balance):
    return balance // 2 if balance >= 0 else 2 * balance


def cycle_balances(k, parents, config, demand):
    b = [c - d for c, d in zip(config, demand)]
    for u in reversed(range(k, len(b))):
        b[parents[u - k]] += to_parent(b[u])
    return tuple(b[:k])


@cache
def cycle_feasible(b):
    """Sweep maximal signed edge flows with a fixed value on the cut edge."""
    total_supply = sum(max(0, x) for x in b)
    for cut in range(-total_supply, total_supply + 1):
        flow = cut
        for x in b:
            available = x + min(flow, 2 * flow)
            flow = min(available, available // 2)
        if flow >= cut:
            return True
    return False


def split_at_zero(piece):
    """Split the integer interval where A*floor((s+C)/M)+d changes sign."""
    left, right, a, c, m, d = piece
    first_nonnegative = m * (-(d // a)) - c
    if left < first_nonnegative:
        yield False, (left, min(right, first_nonnegative - 1), a, c, m, d)
    if right >= first_nonnegative:
        yield True, (max(left, first_nonnegative), right, a, c, m, d)


def sweep_pieces(b, left, right):
    """Exact integer cut-flow sweep as a short list of floor formulas."""
    pieces = [(left, right, 1, 0, 1, 0)]
    for balance in b:
        after_input = []
        for piece in pieces:
            for nonnegative, (lo, hi, a, c, m, d) in split_at_zero(piece):
                if not nonnegative:
                    a, d = 2 * a, 2 * d
                after_input.append((lo, hi, a, c, m, d + balance))
        pieces = []
        for piece in after_input:
            for nonnegative, (lo, hi, a, c, m, d) in split_at_zero(piece):
                if nonnegative and a > 1:
                    a, d = a // 2, d // 2
                elif nonnegative:
                    c, m, d = c + m * d, 2 * m, 0
                pieces.append((lo, hi, a, c, m, d))
    assert len(pieces) <= 2 * len(b) + 1
    return pieces


@cache
def symbolic_cut(b):
    """A feasible integer cut, or None, in O(len(b)^2) arithmetic operations."""
    limit = sum(max(0, balance) for balance in b)
    for lo, hi, a, c, m, d in sweep_pieces(b, -limit, limit):
        first = lo + (-lo - c) % m
        last = hi - (hi + c) % m
        for cut in (lo, first, last):
            if lo <= cut <= hi and a * ((cut + c) // m) + d >= cut:
                return cut
    return None


def legal_move_extrema(n, reaches, demand, costs):
    if not any(demand):
        assert reaches((0,) * n)
        return 0, set()
    previous = set()
    bound = 1 + sum(cost - 1 for cost in costs)
    for size in range(bound + 1):
        failed = {c for c in configurations(n, size) if not reaches(c)}
        if not failed:
            return size, previous
        previous = failed
    raise AssertionError('Single-stack upper bound contradicted')


def profile_extrema(k, parents, demand, costs):
    """Compute full extrema by whole-tree enumeration within safe local caps.

    This deliberately uses no recurrence for the maximum mass attached to an
    individual root value, so it can audit more efficient profile formulas.
    """
    if not any(demand):
        return 0, set()
    n = len(demand)
    root = list(range(k))
    for p in parents:
        root.append(root[p])
    blocks = [[v for v in range(n) if root[v] == r] for r in range(k)]
    tables = []
    for vertices in blocks:
        table = {}
        for config in product(*(range(costs[v]) for v in vertices)):
            balance = {v: c - demand[v] for v, c in zip(vertices, config)}
            for v in reversed(vertices[1:]):
                balance[parents[v - k]] += to_parent(balance[v])
            b = balance[vertices[0]]
            count = sum(config)
            if b not in table or count > table[b][0]:
                table[b] = count, [config]
            elif count == table[b][0]:
                table[b][1].append(config)
        tables.append(table)

    best_size = -1
    best_balances = []
    for balances in product(*(table.keys() for table in tables)):
        size = sum(table[b][0] for table, b in zip(tables, balances))
        if size < best_size or cycle_feasible(balances):
            continue
        if size > best_size:
            best_size = size
            best_balances = []
        best_balances.append(balances)

    witnesses = set()
    for balances in best_balances:
        for pieces in product(*(t[b][1] for t, b in zip(tables, balances))):
            config = [0] * n
            for vertices, piece in zip(blocks, pieces):
                for vertex, pile in zip(vertices, piece):
                    config[vertex] = pile
            witnesses.add(tuple(config))
    return best_size + 1, witnesses


def load_solver(path):
    import sys
    path = path.resolve()
    spec = spec_from_file_location('extra_m026_solver', path)
    if spec is None or spec.loader is None:
        raise ValueError(f'Cannot import solver from {path}')
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)
    if not any(hasattr(module, name) for name in ('feasible', 'extrema')):
        raise ValueError('Solver must export feasible and/or extrema')
    return module


def named_checks():
    # Every one of the four cycle edges is needed to reach the target.
    edges = graph_edges(4, ())
    config, demand = (4, 1, 0, 1), (0, 0, 2, 0)
    assert legal_move_oracle(neighbors(4, edges), demand)(config)
    for i in range(4):
        assert not legal_move_oracle(neighbors(4, edges[:i] + edges[i+1:]), demand)(config)
    # The maximum failing state on the triangle splits across both nontargets.
    adj = neighbors(3, graph_edges(3, ()))
    demand = (1, 0, 0)
    assert legal_move_extrema(3, legal_move_oracle(adj, demand), demand, stack_costs(adj, demand)) == (3, {(0, 1, 1)})
    # Large binary entries in equal-length parallel paths. Each of the two
    # middle vertices has a single pebble available to pair with the input.
    target = 1 << 250
    assert symbolic_cut((4 * target - 4, 1, -target, 1)) is not None
    assert symbolic_cut((4 * target - 5, 1, -target, 1)) is None


def checked_witnesses(witnesses):
    result = set()
    for config in witnesses:
        config = tuple(config)
        assert config not in result, ('duplicate maximum configuration', config)
        result.add(config)
    return result


def larger_fixtures(solver):
    fixtures = (
        (6, (), (1, 0, 1, 0, 0, 0)),
        (3, (0, 0, 1), (0, 0, 0, 1, 0, 1)),
        (4, (0, 1, 1), (0, 0, 1, 0, 0, 1, 0)),
        (3, (0, 0, 1, 1, 2), (0, 0, 0, 1, 0, 0, 0, 1)),
        (3, (0, 1), (1, 1, 1, 1, 1)),
    )
    for k, parents, original_demand in fixtures:
        n = len(original_demand)
        # Original vertex i is renamed n-1-i; this puts leaves first and
        # tests public adjacency input independently of the cycle numbering.
        edges = [(n - 1 - u, n - 1 - v) for u, v in graph_edges(k, parents)]
        adj = neighbors(n, edges)
        demand = original_demand[::-1]
        reaches = legal_move_oracle(adj, demand)
        expected = legal_move_extrema(n, reaches, demand, stack_costs(adj, demand))
        if solver and hasattr(solver, 'solve'):
            result = solver.solve(adj, demand)
            assert (result.threshold, checked_witnesses(result.witnesses())) == expected, (k, parents, demand)
        reference = profile_extrema(k, parents, original_demand, stack_costs(adj, demand)[::-1])
        assert (reference[0], {c[::-1] for c in reference[1]}) == expected
        print(f'Fixture k={k}, parents={parents}, D={original_demand}: threshold {expected[0]}, {len(expected[1])} largest failures')
        reaches.cache_clear()


def verify(args):
    named_checks()
    solver = load_solver(args.solver) if args.solver else None
    graph_counts = {}
    pair_counts = {}
    target_counts = {}
    for k, parents in unicyclic_graphs(args.vertices):
        n = k + len(parents)
        graph_counts[n] = graph_counts.get(n, 0) + 1
        adj = neighbors(n, graph_edges(k, parents))
        configs = [c for size in range(args.budget + 1) for c in configurations(n, size)]
        for size in range(args.demand + 1):
            for demand in configurations(n, size):
                target_counts[n] = target_counts.get(n, 0) + 1
                reaches = legal_move_oracle(adj, demand)
                for c in configs:
                    expected = reaches(c)
                    b = cycle_balances(k, parents, c, demand)
                    assert cycle_feasible(b) == expected, (k, parents, c, demand, 'cut enumeration')
                    assert (symbolic_cut(b) is not None) == expected, (k, parents, c, demand, 'floor intervals')
                    if solver and hasattr(solver, 'feasible'):
                        assert solver.feasible(k, parents, c, demand) == expected, (k, parents, c, demand, 'external')
                pair_counts[n] = pair_counts.get(n, 0) + len(configs)
                if not args.skip_extrema:
                    costs = stack_costs(adj, demand)
                    direct = legal_move_extrema(n, reaches, demand, costs)
                    for c in direct[1]:
                        assert all(c[v] == 0 for v in range(k, n) if len(adj[v]) >= 2), ('support theorem', k, parents, c, demand)
                    assert profile_extrema(k, parents, demand, costs) == direct, (k, parents, demand, direct)
                    if solver and hasattr(solver, 'extrema'):
                        threshold, witnesses = solver.extrema(k, parents, demand)
                        actual = (threshold, checked_witnesses(witnesses))
                        assert actual == direct, (k, parents, demand, 'external', actual, direct)
                reaches.cache_clear()
    for n, graphs in sorted(graph_counts.items()):
        targets = graphs * comb(n + args.demand, n)
        assert targets == target_counts[n]
        assert pair_counts[n] == targets * comb(n + args.budget, n)
        print(f'n={n}: {graphs} graphs, {targets} targets, {pair_counts[n]} configuration-target pairs')
    print(f'All {sum(pair_counts.values())} feasibility comparisons agree.')
    if not args.skip_extrema:
        print(f'Thresholds and complete maximum-failure sets agree for all {sum(target_counts.values())} graph-target pairs.')
    if args.fixtures:
        larger_fixtures(solver)
    print('Named split-stack, four-essential-edges, and 251-bit demand examples passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vertices', type=int, default=5, help='maximum graph order, inclusive')
    parser.add_argument('--budget', type=int, default=8, help='maximum supply in fixed-configuration comparisons')
    parser.add_argument('--demand', type=int, default=2, help='maximum total demand')
    parser.add_argument('--skip-extrema', action='store_true', help='omit separate complete searches for all extrema')
    parser.add_argument('--fixtures', action='store_true', help='check five further complete instances, including 6-8 vertices')
    release_solver = Path(__file__).resolve().with_name('unicyclic_extrema.py')
    parser.add_argument('--solver', type=Path, default=release_solver if release_solver.is_file() else None,
                        help='optional module with feasible and/or extrema')
    options = parser.parse_args()
    if options.vertices < 3 or min(options.budget, options.demand) < 0:
        parser.error('vertices >= 3, budget >= 0, and demand >= 0 are required')
    verify(options)
