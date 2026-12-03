"""Exact target pebbling on finite connected simple unicyclic graphs.

Keep this file next to cycle_transfer.py. Vertices are numbered from zero.
`solve(adjacency, demand)` returns the threshold, the maximizing normalized
cycle profiles, and a lazy generator of all largest failing configurations.

>>> graph = ((1, 2), (0, 2), (0, 1))
>>> result = solve(graph, (1, 0, 0))
>>> result.threshold, list(result.witnesses())
(3, [(0, 1, 1)])
>>> solve(graph, (0, 0, 0)).threshold
0

Command line: python unicyclic_extrema.py instance.json [--all]
The JSON object has keys "adjacency" and "demand". With --all, each line
after the summary gives one maximum failing configuration.

The cycle search visits boxes in decreasing upper bound on the total
number of pebbles. A successful corner removes a whole orthant through
a minimal successful subvector. A failed corner attains the bound, and
strict growth of the root tables excludes every smaller profile in its
box. The number of visited boxes and the sizes of the tree budget tables
can grow with the numerical demands. Witness generation uses an explicit
backtracking stack and emits a placement only after all local ties are fixed.
"""

from __future__ import annotations

import argparse
import heapq
import json
from collections import deque
from dataclasses import dataclass, field
from operator import index

from cycle_transfer import cycle_feasible


def _piles(values, n):
    piles = tuple(map(index, values))
    if len(piles) != n or any(p < 0 for p in piles):
        raise ValueError('Supply and demand must have one nonnegative integer per vertex.')
    return piles


class UnicyclicGraph:
    """Find the cycle and orient each attached tree away from the cycle."""

    def __init__(self, adjacency):
        adj = tuple(tuple(map(index, row)) for row in adjacency)
        n = len(adj)
        if n < 3 or sum(map(len, adj)) != 2 * n:
            raise ValueError('A unicyclic graph has at least three vertices and n edges.')
        sets = tuple(map(set, adj))
        for u, row in enumerate(adj):
            if len(sets[u]) != len(row) or u in sets[u]:
                raise ValueError('Loops and repeated neighbors are not allowed.')
            if any(v < 0 or v >= n or u not in sets[v] for v in row):
                raise ValueError('The adjacency lists must be symmetric and in range.')
        seen = {0}
        order = [0]
        for u in order:
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    order.append(v)
        if len(seen) != n:
            raise ValueError('The graph must be connected.')

        degree = list(map(len, adj))
        pending = deque(u for u in range(n) if degree[u] == 1)
        while pending:
            u = pending.popleft()
            degree[u] = 0
            for v in adj[u]:
                if degree[v]:
                    degree[v] -= 1
                    if degree[v] == 1:
                        pending.append(v)
        core = {u for u in range(n) if degree[u]}
        start = min(core)
        cycle = [start]
        previous, current = start, min(sets[start] & core)
        while current != start:
            cycle.append(current)
            previous, current = current, next(v for v in adj[current] if v in core and v != previous)

        order = list(cycle)
        seen = set(cycle)
        children = [[] for _ in range(n)]
        for u in order:
            for v in adj[u]:
                if v not in seen:
                    children[u].append(v)
                    order.append(v)
                    seen.add(v)
        self.n = n
        self.cycle = tuple(cycle)
        self.children = tuple(map(tuple, children))
        self.order = tuple(order)

    @classmethod
    def from_cycle(cls, k, parents):
        """Cycle 0,...,k-1, then one parent for each later vertex in order."""
        k = index(k)
        parents = tuple(map(index, parents))
        if k < 3:
            raise ValueError('The simple cycle must have at least three vertices.')
        adj = [[] for _ in range(k + len(parents))]
        for i in range(k):
            j = (i + 1) % k
            adj[i].append(j)
            adj[j].append(i)
        for u, v in enumerate(parents, k):
            if not 0 <= v < u:
                raise ValueError('Each added vertex must have an earlier parent.')
            adj[u].append(v)
            adj[v].append(u)
        return cls(adj)

    def feasible(self, supply, demand):
        """Can this supply simultaneously satisfy the demand?"""
        supply = _piles(supply, self.n)
        demand = _piles(demand, self.n)
        b = [c - d for c, d in zip(supply, demand)]
        for u in reversed(self.order):
            for v in self.children[u]:
                b[u] += b[v] // 2 if b[v] >= 0 else 2 * b[v]
        return cycle_feasible(b[u] for u in self.cycle)

    def solve(self, demand):
        return _solve(self, _piles(demand, self.n))


def _child_budget(a, cost):
    """Greatest normalized child budget affordable at the stated parent cost."""
    return cost // 2 if cost < 2 * a else 2 * cost - 3 * a + 1


class _TreeBudgets:
    """Maximum supply size at a bounded normalized root budget, plus ties."""

    def __init__(self, graph, demand):
        self.n = graph.n
        self.cycle = graph.cycle
        self.cost = list(demand)
        self.children = [None] * graph.n
        self.affine = [None] * graph.n
        self.cache = {}
        for v in reversed(graph.order):
            children = sorted(graph.children[v], key=lambda u: self.cost[u])
            self.children[v] = children
            self.cost[v] += 2 * sum(self.cost[u] for u in children)
            # Initially all budget is stored at v. A zero-demand child with
            # affine table a*q+b contributes (2*a)*s+(a+b) at edge cost s.
            prefix = [(1, 0)]
            for u in children:
                last, child = prefix[-1], self.affine[u][-1]
                if self.cost[u] == 0 and last is not None and child is not None:
                    prefix.append((max(last[0], 2 * child[0]), last[1] + sum(child)))
                else:
                    prefix.append(None)
            self.affine[v] = prefix

    def _known(self, state):
        v, j, q = state
        linear = self.affine[v][j]
        if linear is not None:
            slope, constant = linear
            return slope * q + constant
        return self.cache.get(state)

    def _splits(self, state, all_ties=False):
        v, j, q = state
        u = self.children[v][j - 1]
        a = self.cost[u]
        left, right = self.affine[v][j - 1], self.affine[u][-1]
        # Costs below 2a are even. At and above 2a every cost is attained.
        # On either progression, two affine tables make the objective linear.
        intervals = ((0, min(a - 1, q // 2) * 2, 2), (2 * a, q, 1))
        for start, end, stride in intervals:
            if start > end:
                continue
            if left is None or right is None:
                yield from range(start, end + 1, stride)
                continue
            slope = right[0] - 2 * left[0] if stride == 2 else 2 * right[0] - left[0]
            if slope > 0:
                yield end
            elif slope < 0 or not all_ties:
                yield start
            else:
                yield from range(start, end + 1, stride)

    def _substates(self, state, cost):
        v, j, q = state
        u = self.children[v][j - 1]
        return (v, j - 1, q - cost), (u, len(self.children[u]), _child_budget(self.cost[u], cost))

    def value(self, state):
        """Evaluate a maximum using a work stack, including for deep trees."""
        known = self._known(state)
        if known is not None:
            return known
        frames = [[state, self._splits(state), -1, None]]
        while frames:
            frame = frames[-1]
            current, splits, best, pair = frame
            if pair is None:
                cost = next(splits, None)
                if cost is None:
                    self.cache[current] = best
                    frames.pop()
                    continue
                pair = self._substates(current, cost)
                frame[3] = pair
            for sub in pair:
                if self._known(sub) is None:
                    frames.append([sub, self._splits(sub), -1, None])
                    break
            else:
                frame[2] = max(best, sum(self._known(sub) for sub in pair))
                frame[3] = None
        return self.cache[state]

    def mass(self, corner):
        return sum(self.value((v, len(self.children[v]), q)) for v, q in zip(self.cycle, corner))

    def winning_splits(self, state):
        best = self.value(state)
        for cost in self._splits(state, all_ties=True):
            pair = self._substates(state, cost)
            if sum(self.value(sub) for sub in pair) == best:
                yield pair

    def reconstruct(self, corner):
        # Every maximizing choice fixes the exact child root budget. Its tree
        # and the other processed children are disjoint, so placements are unique.
        todo = [(v, len(self.children[v]), q) for v, q in zip(self.cycle, corner)]
        choices = []
        config = [0] * self.n
        while True:
            while todo:
                state = todo.pop()
                v, j, q = state
                if j == 0:
                    config[v] = q
                else:
                    choices.append((tuple(todo), self.winning_splits(state)))
                    break
            else:
                yield tuple(config)
            while choices:
                remaining, splits = choices[-1]
                pair = next(splits, None)
                if pair is not None:
                    todo = [*remaining, *pair]
                    break
                choices.pop()
            else:
                return


@dataclass(frozen=True)
class PebblingResult:
    threshold: int
    cycle: tuple[int, ...]
    profiles: tuple[tuple[int, ...], ...]
    _tables: _TreeBudgets | None = field(repr=False, compare=False)

    def witnesses(self):
        """Yield each largest failing supply exactly once in original vertex order."""
        for corner in self.profiles:
            yield from self._tables.reconstruct(corner)


def _leq(x, y):
    return all(a <= b for a, b in zip(x, y))


def _solve(graph, demand):
    if not any(demand):
        return PebblingResult(0, graph.cycle, (), None)
    tables = _TreeBudgets(graph, demand)
    target = tuple(tables.cost[v] for v in graph.cycle)
    k = len(target)
    # A single stack at i pays for every cycle demand along shortest paths.
    # Any failing normalized profile is strictly below every such axis cap.
    cap = tuple(sum(d << min(abs(i - j), k - abs(i - j)) for j, d in enumerate(target)) - 1 for i in range(k))
    heap = [(-tables.mass(cap), cap)]
    pending = {cap}
    cycle_cache = {}
    best, winners = -1, []

    def attainable(profile):
        if profile not in cycle_cache:
            cycle_cache[profile] = cycle_feasible(p - d for p, d in zip(profile, target))
        return cycle_cache[profile]

    def add_corner(corner):
        if corner in pending or any(_leq(corner, other) for other in pending):
            return
        pending.difference_update([other for other in pending if _leq(other, corner)])
        pending.add(corner)
        heapq.heappush(heap, (-tables.mass(corner), corner))

    while heap:
        negative_mass, corner = heapq.heappop(heap)
        if corner not in pending:
            continue
        pending.remove(corner)
        mass = -negative_mass
        if mass < best:
            break
        if not attainable(corner):
            best = mass
            winners.append(corner)
            continue
        if mass == best:
            continue

        # Shrink a successful corner to a minimal successful vector. Removing
        # its whole upper orthant from every current box preserves all failures.
        generator = list(corner)
        for i in range(k):
            low, high = 0, generator[i]
            while low < high:
                mid = (low + high) // 2
                generator[i] = mid
                if attainable(tuple(generator)):
                    high = mid
                else:
                    low = mid + 1
            generator[i] = low
        affected = [corner] + [other for other in pending if _leq(generator, other)]
        pending.difference_update(affected)
        for old in affected:
            for i, pile in enumerate(generator):
                if pile:
                    add_corner(old[:i] + (pile - 1,) + old[i + 1:])

    return PebblingResult(best + 1, graph.cycle, tuple(sorted(winners)), tables)


def solve(adjacency, demand):
    """Return a PebblingResult for a symmetric zero-indexed adjacency list."""
    return UnicyclicGraph(adjacency).solve(demand)


def feasible(k, parents, supply, demand):
    """Convenience wrapper for the ordered cycle-plus-parents representation."""
    return UnicyclicGraph.from_cycle(k, parents).feasible(supply, demand)


def extrema(k, parents, demand):
    """Return (threshold, generator of all maximum failures) from ordered parents."""
    result = UnicyclicGraph.from_cycle(k, parents).solve(demand)
    return result.threshold, result.witnesses()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Exact target pebbling on a unicyclic graph.')
    parser.add_argument('instance', help='UTF-8 JSON file with adjacency and demand arrays')
    parser.add_argument('--all', action='store_true', help='emit all largest failing supplies')
    args = parser.parse_args()
    with open(args.instance, encoding='utf-8') as source:
        instance = json.load(source)
    result = solve(instance['adjacency'], instance['demand'])
    print(json.dumps({'threshold': result.threshold, 'cycle': result.cycle, 'profiles': result.profiles}))
    if args.all:
        for witness in result.witnesses():
            print(json.dumps(witness))
