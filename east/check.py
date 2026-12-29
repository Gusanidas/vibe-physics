"""Exact low-density networks for two East rings."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations


def network(length, k):
    parent = list(range(1 << length))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    critical = []
    for state in range(1, 1 << length):
        count = bin(state).count("1")
        for i in range(length):
            if state >> i & 1 and state >> ((i-1) % length) & 1:
                lower = state ^ (1 << i)
                if count <= k:
                    parent[root(state)] = root(lower)
                if count == k+1:
                    critical.append((state, lower))

    graph = defaultdict(lambda: defaultdict(Q))

    def link(x, y, value):
        if x != y:
            graph[x][y] += value
            graph[y][x] += value

    for high, low in critical:
        link(root(high), root(low), Q(1))
    groups = defaultdict(list)
    for i in range(length):
        groups[root(1 << i)].append(i)

    # Eliminate every nonterminal, including those between terminals.
    for x in sorted(set(graph) - set(groups)):
        neighbors = graph.pop(x)
        total = sum(neighbors.values())
        for y, z in combinations(neighbors, 2):
            link(y, z, neighbors[y]*neighbors[z]/total)
        for y in neighbors:
            del graph[y][x]
    rows = [[sum(graph[x].values()) if x == y else -graph[x][y]
             for y in groups] for x in groups]
    for i, row in enumerate(rows):
        assert row == rows[0][-i:] + rows[0][:-i]
    print(length, k, list(groups.values()), list(map(str, rows[0])))
    return rows[0]


for n in (2, 3):
    length = 2**n
    first = network(length, n)
    assert first[0] == -first[length//2] == Q(1, length)
    assert sum(abs(v) for v in first) == Q(2, length)
    row = network(length, n+1)
    if n == 2:
        spectrum = [row[0]-row[1]]
    else:
        a, b, d, e = row
        assert b == e
        spectrum = [a-d, a-2*b+d, a-d]
    gap = min(spectrum)/2
    print("Gap coefficient:", gap)
    assert gap == (1 if n == 2 else Q(19, 6))
