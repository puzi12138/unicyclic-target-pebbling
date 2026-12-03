"""Verify target pebbling on small unicyclic graphs using only the Python standard library.

Run `python code/verify_moves.py` with Python 3.10 or later.  Cycle labels
are 0,...,m-1 in order.  Each subsequent vertex has one specified parent.
The exact comparison enumerates all initial configurations and all targets
within the printed limits.  The reference search uses literal pebbling moves
and has no dependency on the signed reduction.
"""

from collections import deque
from dataclasses import dataclass


Configuration = tuple[int, ...]


@dataclass(frozen=True)
class Graph:
    name: str
    cycle_size: int
    parents: tuple[int, ...] = ()

    @property
    def order(self) -> int:
        return self.cycle_size + len(self.parents)

    def arcs(self) -> list[tuple[int, int]]:
        m = self.cycle_size
        edges = [(i, (i + 1) % m) for i in range(m)]
        edges.extend((m + i, p) for i, p in enumerate(self.parents))
        return edges + [(v, u) for u, v in edges]


def placements(vertices: int, pebbles: int):
    """All weak compositions of the specified total."""
    if vertices == 1:
        yield (pebbles,)
        return
    for first in range(pebbles + 1):
        for tail in placements(vertices - 1, pebbles - first):
            yield (first,) + tail


class MoveSearch:
    """Reverse breadth-first search in the legal-move graph, up to a total cap."""

    def __init__(self, graph: Graph, cap: int):
        self.states = []
        self.levels = []
        for total in range(cap + 1):
            start = len(self.states)
            self.states.extend(placements(graph.order, total))
            self.levels.append(range(start, len(self.states)))
        indices = {state: i for i, state in enumerate(self.states)}
        self.predecessors = [[] for _ in self.states]
        arcs = graph.arcs()
        for i, state in enumerate(self.states):
            for u, v in arcs:
                if state[u] >= 2:
                    after = list(state)
                    after[u] -= 2
                    after[v] += 1
                    self.predecessors[indices[tuple(after)]].append(i)

    def solve(self, target: Configuration) -> bytearray:
        seen = bytearray(len(self.states))
        queue = deque()
        for i, state in enumerate(self.states):
            if all(a >= b for a, b in zip(state, target)):
                seen[i] = 1
                queue.append(i)
        while queue:
            for previous in self.predecessors[queue.popleft()]:
                if not seen[previous]:
                    seen[previous] = 1
                    queue.append(previous)
        return seen


def transfer(balance: int) -> int:
    return balance // 2 if balance >= 0 else 2 * balance


def cycle_balances(graph: Graph, state: Configuration, target: Configuration) -> Configuration:
    balance = [a - b for a, b in zip(state, target)]
    m = graph.cycle_size
    for i in range(graph.order - 1, m - 1, -1):
        balance[graph.parents[i - m]] += transfer(balance[i])
    return tuple(balance[:m])


def path_surplus(order: Configuration, crossing_moves: int) -> int:
    """The last vertex pays two per crossing move, the first receives one."""
    amount = order[0] + crossing_moves
    for local in order[1:]:
        amount = local + transfer(amount)
    return amount - 2 * crossing_moves


def crossing_feasible(order: Configuration, move_budget: int) -> bool:
    if move_budget < 0:
        return False
    if path_surplus(order, 0) >= 0:
        return True
    reverse = order[::-1]
    for k in range(1, move_budget + 1):
        if path_surplus(order, k) >= 0 or path_surplus(reverse, k) >= 0:
            return True
    return False


def verify_rectangle(graph: Graph, cap: int, target_cap: int) -> tuple[int, int]:
    """Try every edge as the distinguished edge, in every pair of placements."""
    search = MoveSearch(graph, cap)
    pairs = 0
    all_edges_needed = 0
    feasible_count = 0
    for units in range(target_cap + 1):
        for target in placements(graph.order, units):
            actual = search.solve(target)
            for total, level in enumerate(search.levels):
                for idx in level:
                    state = search.states[idx]
                    ring = cycle_balances(graph, state, target)
                    cut_works = False
                    for i in range(graph.cycle_size):
                        order = ring[i:] + ring[:i]
                        computed = crossing_feasible(order, total - units)
                        if computed != bool(actual[idx]):
                            raise ValueError((graph, state, target, i, computed, actual[idx]))
                        if path_surplus(order, 0) >= 0:
                            cut_works = True
                    pairs += 1
                    feasible_count += actual[idx]
                    all_edges_needed += bool(actual[idx]) and not cut_works
    seams = pairs * graph.cycle_size
    print(f"{graph.name:19} {cap:3} {target_cap:4} {pairs:8} {seams:9}"
          f" {feasible_count:8} {all_edges_needed:12}")
    return pairs, seams


def verify_threshold(graph: Graph, target: Configuration, threshold: int,
                     expected_failures: set[Configuration]) -> None:
    search = MoveSearch(graph, threshold)
    actual = search.solve(target)
    for total in (threshold - 1, threshold):
        level = search.levels[total]
        failures = set()
        for idx in level:
            state = search.states[idx]
            ring = cycle_balances(graph, state, target)
            computed = crossing_feasible(ring, total - sum(target))
            if computed != bool(actual[idx]):
                raise ValueError((graph, state, target, computed, actual[idx]))
            if not actual[idx]:
                failures.add(state)
        expected = expected_failures if total == threshold - 1 else set()
        if failures != expected:
            raise ValueError((graph, target, total, failures, expected))
        print(f"{graph.name}, target {target}, total {total}: "
              f"{len(failures)} failures among {len(level)} placements")
        for state in sorted(failures):
            print(f"  {state}")


def verify_boundary_cases() -> None:
    c4 = Graph("C4", 4)
    diamond = (4, 1, 0, 1)
    target = (0, 0, 2, 0)
    ring = cycle_balances(c4, diamond, target)
    for i in range(4):
        order = ring[i:] + ring[:i]
        if path_surplus(order, 0) >= 0 or not crossing_feasible(order, 4):
            raise ValueError(("indispensable edge", i))
    allowed = [k for k in range(5) if path_surplus(ring[::-1], k) >= 0]
    if allowed != [1]:
        raise ValueError(("integer crossing", allowed))
    parity = cycle_balances(c4, (0, 0, 0, 4), (0, 1, 0, 0))
    residues = [path_surplus(parity, k) for k in range(4)]
    if residues != [0, -2, 0, -2]:
        raise ValueError(("noninterval crossing counts", residues))
    cases = [
        (c4, (4, 2, 0, 1), (0, 1, 2, 0), True),
        (c4, (4, 1, 0, 1), (0, 1, 2, 0), False),
        (Graph("C3 + path", 3, (0, 3)), (2, 0, 0, 1, 0), (0, 0, 0, 0, 1), True),
        (Graph("C3 + path", 3, (0, 3)), (1, 0, 0, 1, 0), (0, 0, 0, 0, 1), False),
        (c4, (0, 0, 0, 0), (0, 0, 0, 0), True),
    ]
    for graph, state, demand, expected in cases:
        search = MoveSearch(graph, sum(state))
        actual = bool(search.solve(demand)[search.states.index(state)])
        ring = cycle_balances(graph, state, demand)
        computed = crossing_feasible(ring, sum(state) - sum(demand))
        if (actual, computed) != (expected, expected):
            raise ValueError((graph, state, demand, actual, computed, expected))
    print("Boundary cases passed. The four-cycle example needs every edge"
          " and exactly one 0->3 crossing.")
    print("A second four-cycle example permits exactly k=0 or k=2 across 3->0.")


def main() -> None:
    fixtures = [
        (Graph("C3", 3), 7, 3),
        (Graph("C4", 4), 7, 3),
        (Graph("C5", 5), 7, 3),
        (Graph("C6", 6), 6, 2),
        (Graph("C3 + leaf", 3, (0,)), 7, 3),
        (Graph("C3 + path", 3, (0, 3)), 6, 3),
        (Graph("C3 + two leaves", 3, (0, 0)), 6, 3),
        (Graph("C3 + fork", 3, (0, 3, 3)), 6, 2),
        (Graph("C4 + two leaves", 4, (0, 2)), 6, 2),
        (Graph("C5 + leaf", 5, (0,)), 6, 2),
    ]
    print("Graph               Ccap Dcap    pairs     seams feasible all-edges-needed")
    pairs = seams = 0
    for graph, cap, target_cap in fixtures:
        p, s = verify_rectangle(graph, cap, target_cap)
        pairs += p
        seams += s
    print(f"Agreements: {pairs} configuration/target pairs, {seams} distinguished edges.")
    verify_boundary_cases()
    verify_threshold(Graph("C5", 5), (1, 0, 1, 0, 0), 7,
                     {(0, 1, 0, 0, 5), (0, 1, 0, 5, 0)})
    verify_threshold(Graph("C5 + leaf", 5, (0,)), (0, 0, 1, 0, 0, 1), 11,
                     {(0, 1, 0, 9, 0, 0)})


if __name__ == "__main__":
    main()
