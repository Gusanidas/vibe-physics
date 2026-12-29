"""Fractions from the area formula, compared with saved ray numbers."""
import csv
from collections import defaultdict
from fractions import Fraction as Q
from math import log, pi
from pathlib import Path

for p in (3, 5):
    beta = Q(p-2, 2*p)
    width = -1/beta
    print("Order, cutoff, radius, width, time, ratio:",
          p, (p-1)*width/p, width/p, width, width+1, 1/(1-beta)-1)
    assert 1/(1-beta)-1 == Q(p-2, p+2)

ratio = .09625607402/(40*pi*.001787783169)
print("20 turns, quintic:", ratio)
assert abs(ratio - .4284532445) < 1e-9

runs = defaultdict(list)
with Path(__file__).with_name("rays.csv").open() as source:
    for name, n, cutoff, value in list(csv.reader(source))[1:]:
        runs[name].append((int(n), float(cutoff), float(value)))
for name, series in runs.items():
    (n, d, _), (m, e, r) = series[-2:]
    power = log(d/e)/log(m/n)
    quintic = name.startswith("Quintic")
    print(name, "last cutoff exponent magnitude and ratio:", power, r)
    assert abs(power - (8/3 if quintic else 4)) < .02
    assert abs(r - (3/7 if quintic else .2)) < .002

# Direct flight-time comparisons at epsilon=0.001 and zero detuning
for n, left, right, level in [(175, .31446612803275, .31397753053679, (.2+3/7)/2),
                               (9706, .20200015827064, .20199995132741, .202)]:
    assert left > level > right
    print(n, n+1, "offsets from level", left-level, right-level)
