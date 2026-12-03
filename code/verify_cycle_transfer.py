"""Compare the dyadic cycle test with literal legal pebbling and scalar scans."""

from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random

from cycle_transfer import cycle_feasible, cycle_witness


def incoming(x):
    return min(x, 2 * x)


def outgoing(x):
    return max(x, 2 * x)


def transfer(s, x):
    z = s + incoming(x)
    return min(z, z // 2)


def inverse_threshold(s, y):
    z = outgoing(y) - s
    return max(z, -((-z) // 2))


def follow(balances, x):
    ys = [x]
    for supply in balances:
        ys.append(transfer(supply, ys[-1]))
    return ys


def best_fixed_point(balances):
    total = sum(balances)
    if total < 0:
        return None
    lower, stop = -total, total + 1
    thresholds = {lower, stop}
    for k in range(len(balances) + 1):
        threshold = 0
        for i in reversed(range(k)):
            threshold = inverse_threshold(balances[i], threshold)
        if lower < threshold < stop:
            thresholds.add(threshold)
    boundaries = sorted(thresholds)
    best = None
    for left, right in zip(boundaries, boundaries[1:]):
        right -= 1
        a = b = c = d = 0
        phases = follow(balances, left)
        for s, u, v in zip(balances, phases, phases[1:]):
            if u < 0 and v < 0:
                a += 1
                d = 2 * d + s
            elif u < 0:
                d += s // 2
            elif v < 0:
                d += s
            elif a:
                a -= 1
                d = (d + s) // 2
            else:
                c += (d + s) << b
                b += 1
                d = 0
        step = 1 << b
        candidates = [left]
        first = left + (-(left + c) % step)
        if first <= right:
            last = right - ((right + c) % step)
            candidates.extend([first, last])
        for x in candidates:
            value = (1 << a) * ((x + c) // step) + d - x
            assert value == follow(balances, x)[-1] - x
            if best is None or value > best[0]:
                best = (value, x)
    return best


def witness_succeeds(balances, x):
    fs = follow(balances, x)[:-1]
    fs.append(x)
    residuals = [s + incoming(u) - outgoing(v)
                 for s, u, v in zip(balances, fs, fs[1:])]
    return min(residuals) >= 0


def execute_signed_moves(balances, flows):
    """Execute each witness as a literal bulk-ordered move sequence."""
    k = len(balances)
    assert len(flows) == k
    adj = [[] for _ in balances]
    indegree = [0] * k
    for i, flow in enumerate(flows):
        if flow == 0:
            continue
        a, b = i, (i + 1) % k
        if flow < 0:
            a, b = b, a
        adj[a].append((b, abs(flow)))
        indegree[b] += 1
    counts = [max(s, 0) for s in balances]
    queue = [i for i, d in enumerate(indegree) if d == 0]
    seen = 0
    while queue:
        u = queue.pop()
        seen += 1
        for v, moves in adj[u]:
            assert counts[u] >= 2 * moves, (balances, flows)
            counts[u] -= 2 * moves
            counts[v] += moves
            indegree[v] -= 1
            if not indegree[v]:
                queue.append(v)
    assert seen == k, (balances, flows)
    assert all(p >= -s for p, s in zip(counts, balances)), (balances, flows)


def legal_reachability(balances, edges):
    target = tuple(max(-s, 0) for s in balances)
    start = tuple(max(s, 0) for s in balances)
    if sum(start) < sum(target):
        return False
    adj = [[] for _ in balances]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    @lru_cache(None)
    def visit(config):
        if all(x >= d for x, d in zip(config, target)):
            return True
        if sum(config) <= sum(target):
            return False
        for u, neighbors in enumerate(adj):
            if config[u] < 2:
                continue
            for v in neighbors:
                child = list(config)
                child[u] -= 2
                child[v] += 1
                if visit(tuple(child)):
                    return True
        return False

    return visit(start)


def main():
    samples = ((3, -2, 5), (4, -2, 5), (5, -1, 4), (6, -1, 3))
    for k, low, exclusive_high in samples:
        edges = [(i, (i + 1) % k) for i in range(k)]
        outcomes = Counter()
        for balances in product(range(low, exclusive_high), repeat=k):
            best = best_fixed_point(balances)
            succeeds = best is not None and best[0] >= 0
            assert succeeds == legal_reachability(balances, edges), balances
            flows = cycle_witness(balances)
            assert (flows is not None) == succeeds, balances
            if succeeds:
                assert witness_succeeds(balances, best[1]), balances
                execute_signed_moves(balances, flows)
            if best is not None:
                total = sum(balances)
                oracle = max(follow(balances, x)[-1] - x
                             for x in range(-total, total + 1))
                assert best[0] == oracle, (balances, best, oracle)
            outcomes[succeeds] += 1
        print(f"C{k}, [{low},{exclusive_high-1}]^{k}: {sum(outcomes.values())} cases, "
              f"{outcomes[True]} solvable, {outcomes[False]} unsolvable")
    rng = Random(26)
    for _ in range(600):
        k = rng.randint(3, 14)
        balances = [rng.randint(-50, 70) for _ in range(k)]
        best = best_fixed_point(balances)
        flows = cycle_witness(balances)
        assert (flows is not None) == (best is not None and best[0] >= 0)
        if flows is not None:
            execute_signed_moves(balances, flows)
        if best is not None:
            total = sum(balances)
            assert best[0] == max(follow(balances, x)[-1] - x
                                  for x in range(-total, total + 1))
    print("600 larger signed profiles checked against direct scalar maximization")
    for k in range(3, 23):
        for separation in sorted({1, k // 2}):
            demand = (1 << 1536) + 37
            cost = demand << separation
            for shift in [-2, -1, 0, 1, 2]:
                balances = [0] * k
                balances[0] = cost + shift
                balances[separation] = -demand
                flows = cycle_witness(iter(balances))
                assert (flows is not None) == (shift >= 0)
                if flows is not None:
                    execute_signed_moves(balances, flows)
    print("195 single-stack cases with a 1537-bit demand checked at the exact cost boundary")
    diamond = (4, 1, -2, 1)
    edges = [(i, (i + 1) % 4) for i in range(4)]
    assert legal_reachability(diamond, edges)
    assert cycle_witness(diamond) == (1, 1, -1, -1)
    assert cycle_feasible(diamond)
    assert all(not legal_reachability(diamond, edges[:i] + edges[i + 1:])
               for i in range(4))
    print("C4 (4,1,-2,1) solves and fails for each of the four single-edge deletions")


if __name__ == "__main__":
    main()
