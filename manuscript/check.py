"""Run with Python 3.9 or later. Exact checks for 6 <= a <= 7."""
from collections import Counter


def partitions(n, bound):
    if not n:
        yield ()
    for i in range(1, min(n, bound) + 1):
        for rest in partitions(n - i, i):
            yield (i,) + rest


def check(a, j, tail):
    m = len(tail) + 2
    n = 2 * a
    adj = [0] * n

    def edge(u, v):
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    sizes = [2 + sum(x > i for x in tail) for i in range(tail[0])]
    start = 0
    for size in sizes + [1] * (j - 2 * len(sizes)):
        if start:
            edge(0, start)
        for i in range(start, start + size):
            for h in range(start, i):
                edge(i, h)
        start += size
    assert start == a
    for i in range(a):
        edge(i, i + a)

    seen = 1
    for _ in range(n):
        for i in range(n):
            if seen >> i & 1:
                seen |= adj[i]
    assert seen == (1 << n) - 1

    # A coloring splits off an independent class containing the least vertex.
    chi = [0] * (1 << n)
    for s in range(1, 1 << n):
        v = (s & -s).bit_length() - 1
        rest = s ^ (1 << v)
        if chi[rest] <= 1 and not (rest & adj[v]):
            chi[s] = 1
            continue
        available = rest & ~adj[v]
        subset = available
        best = chi[rest]
        while subset:
            if chi[subset] == 1:
                best = min(best, chi[rest ^ subset])
            subset = (subset - 1) & available
        chi[s] = 1 + best
    assert chi[-1] == m
    for k in range(1, m + 1):
        orders = Counter(bin(s).count("1") for s, c in enumerate(chi)
                         if c <= k and all(chi[s | (1 << v)] > k
                                           for v in range(n) if not s >> v & 1))
        assert set(orders) == {sum(((a, j) + tail)[:k])}
        print(f"a={a} j={j} tail={tail} k={k} order:count={dict(orders)}")


if __name__ == "__main__":
    for a in (6, 7):
        for j in range(4, a - 1):
            for tail in partitions(a - j, j // 2):
                check(a, j, tail)
