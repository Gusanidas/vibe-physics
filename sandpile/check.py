"""List every recurrent pile on a few small grids, then refit saved torus estimates."""
import csv
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt
from pathlib import Path


def burn(m, n, sinks):
    sites = range(m*n)
    coords = [divmod(i, n) for i in sites]
    adj = [{j for j, (u, v) in enumerate(coords) if abs(x-u)+abs(y-v) == 1}
           for x, y in coords]
    choices = [range(1, 1+len(adj[i])+sinks.get(i, 0)) for i in sites]
    law = Counter()
    for heights in product(*choices):
        left = set(sites)
        while left:
            layer = {i for i in left if heights[i] > len(adj[i] & left)}
            if not layer:
                break
            left -= layer
        if not left:
            law[sum(heights)] += 1
    return law


def mean(law):
    return Q(sum(x*n for x, n in law.items()), sum(law.values()))


for m, n in [(2, 2), (2, 3)]:
    one = burn(m, n, {0: 1})
    wide = Counter(h+j for h in one.elements() for j in range(3))
    for site in range(m*n):
        assert burn(m, n, {site: 1}) == one
        assert burn(m, n, {site: 3}) == wide
    print(m, n, mean(one), mean(wide))
for d in range(6):
    mass = mean(burn(1, 6, Counter([0, d])))
    assert mass == 11 + Q(1, d+2)
    print("Distance, mean:", d, mass)

with Path(__file__).with_name("torus.csv").open() as source:
    data = [list(map(float, row)) for row in list(csv.reader(source))[1:]]


def fit(size):
    # Solve weighted normal equations with a second RHS for variance of slope.
    rows = [([1, log(w), w**-2][:size], value, se**-2)
            for w, count, value, se in data]
    matrix = [[sum(weight*x[i]*x[j] for x, y, weight in rows) for j in range(size)]
              + [sum(weight*x[i]*y for x, y, weight in rows), int(i == 1)]
              for i in range(size)]
    for i, row in enumerate(matrix):
        row[:] = [v/row[i] for v in row]
        for j, other in enumerate(matrix):
            if i != j:
                other[:] = [v-other[i]*a for v, a in zip(other, row)]
    return [row[-2] for row in matrix], sqrt(matrix[1][-1])


for size, target in [(2, -.477867), (3, -.464732)]:
    params, error = fit(size)
    print("Coefficients and slope SE:", params, error)
    assert abs(params[1]-target) < 1e-6
