"""Decide target pebbling on a cycle from its integer balances.

Use clockwise vertex order. Each balance is the available supply minus
the demand, possibly after compressing a tree attached to that vertex.
Only the Python standard library is needed.

>>> cycle_witness([4, 1, -2, 1])
(1, 1, -1, -1)
>>> cycle_feasible([1, 1, -1, 0])
False
>>> cycle_witness([0, 0, 0])
(0, 0, 0)
"""

from collections.abc import Iterable, Iterator
from operator import index


def _arrival(flow: int) -> int:
    """Contribution of a preceding clockwise edge to this vertex."""
    return min(flow, 2 * flow)


def _largest_outgoing(balance: int, incoming_flow: int) -> int:
    available = balance + _arrival(incoming_flow)
    return min(available, available // 2)


def _inverse_threshold(balance: int, target_flow: int) -> int:
    """Least input for which the largest outgoing flow reaches target_flow."""
    needed = max(target_flow, 2 * target_flow) - balance
    return max(needed, (needed + 1) // 2)


def _cell_boundaries(balances: tuple[int, ...], total: int) -> list[int]:
    """Split [-total, total] where a successive greedy flow becomes >= 0."""
    lower = -total
    stop = total + 1
    boundaries = {lower, stop}
    for prefix_length in range(len(balances) + 1):
        threshold = 0
        for i in reversed(range(prefix_length)):
            threshold = _inverse_threshold(balances[i], threshold)
        if lower < threshold < stop:
            boundaries.add(threshold)
    return sorted(boundaries)


def _cell_formula(balances: tuple[int, ...], left: int) -> tuple[int, int, int, int]:
    """Return a,b,c,d giving F(x)=2**a * floor((x+c)/2**b)+d on a cell."""
    a = b = c = d = 0
    previous = left
    for balance in balances:
        current = _largest_outgoing(balance, previous)
        if previous < 0 and current < 0:
            a += 1
            d = 2 * d + balance
        elif previous < 0:
            d += balance // 2
        elif current < 0:
            d += balance
        elif a > 0:
            a -= 1
            d = (d + balance) // 2
        else:
            # floor((floor((x+c)/2**b)+d+balance)/2) combines two floors.
            c += (d + balance) << b
            b += 1
            d = 0
        previous = current
    return a, b, c, d


def _candidate_seeds(left: int, right: int, modulus: int, offset: int) -> Iterator[int]:
    """The left endpoint and the first/last floor jumps in this interval."""
    yield left
    first_jump = left + (-(left + offset) % modulus)
    if first_jump <= right:
        yield first_jump
        yield right - ((right + offset) % modulus)


def _find_seed(balances: tuple[int, ...], total: int) -> int | None:
    boundaries = _cell_boundaries(balances, total)
    for left, stop in zip(boundaries, boundaries[1:]):
        a, b, c, d = _cell_formula(balances, left)
        modulus = 1 << b
        for seed in _candidate_seeds(left, stop - 1, modulus, c):
            final = (((seed + c) // modulus) << a) + d
            if final >= seed:
                return seed
    return None


def cycle_witness(balances: Iterable[int]) -> tuple[int, ...] | None:
    """Return signed edge move counts, or None if the cycle is infeasible.

    Entry i counts clockwise moves from i to (i+1) mod k. Negative entries
    count moves in the reverse direction. The returned moves have acyclic
    support, so they are executable in topological order. When a hanging tree
    has been compressed at a vertex, expand its moves by the tree recurrence.

    The algorithm uses O(k**2) arithmetic operations on integers having
    O(k + log(2 + sum(abs(balance)))) bits. The input cycle must have at
    least three vertices.
    """
    values = tuple(index(value) for value in balances)
    if len(values) < 3:
        raise ValueError("A simple cycle has at least three vertices.")
    if min(values) >= 0:
        return (0,) * len(values)
    total = sum(values)
    if total < 0:
        return None
    seed = _find_seed(values, total)
    if seed is None:
        return None

    # Edge k-1 keeps the chosen seed. F(seed) >= seed pays its full cost.
    flow = seed
    flows = []
    for balance in values[:-1]:
        flow = _largest_outgoing(balance, flow)
        flows.append(flow)
    flows.append(seed)

    # Removing a circulation leaves extra pebbles at every cycle vertex.
    minimum, maximum = min(flows), max(flows)
    if minimum > 0:
        return tuple(flow - minimum for flow in flows)
    if maximum < 0:
        return tuple(flow - maximum for flow in flows)
    return tuple(flows)


def cycle_feasible(balances: Iterable[int]) -> bool:
    """Return whether this signed cycle balance is feasible."""
    return cycle_witness(balances) is not None
