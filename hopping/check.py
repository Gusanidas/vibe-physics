"""Three small checks for the hopping note.

1. Group statistics from saved per-chain numbers.
2. Exact signs for the three-site example.
3. A printout of the saved scan comparison.

Each saved number is an estimate for one 2,048-site chain, made from the
open chain. With P the open chain's characteristic polynomial and D the same
with the two outermost sites removed, at each non-extreme root of P test

    0 < b² = P'/D' < 1,   D < 0,   -b D < 2 cosh(2048 × 0.05)

and count each passing pair once. This script starts from those numbers.
"""
import csv
import random
from fractions import Fraction
from pathlib import Path
from statistics import mean, variance

with Path(__file__).with_name("counts.csv").open() as source:
    reader = csv.reader(source)
    next(reader)
    groups = [list(map(int, row[1:])) for row in reader]

assert len(groups) == 96 and all(len(group) == 8 for group in groups)
pooled = [count for group in groups for count in group]
averages = [mean(group) for group in groups]
within = mean(variance(group) for group in groups)
# Each eight-chain mean still contains one eighth of the interior variance.
between = variance(averages) - within / 8
share = between / (within + between)

print(f"Pooled mean per chain: {mean(pooled):.2f}")
print(f"First four group means: {averages[:4]}")
print(f"Variance within groups: {within:.2f}, between groups: {between:.2f}")
print(f"Estimated share from the ends: {share:.1%}")
assert sum(pooled) == 9711 and round(100 * share, 1) == 74.9
assert averages[:4] == [11.625, 6.25, 12.625, 22.5]


def between_share(sample):
    inside = mean(variance(group) for group in sample)
    across = variance([mean(group) for group in sample]) - inside / 8
    return across / (inside + across)


# How much does the share move if the 96 groups are resampled?
rng = random.Random(1)
resampled = sorted(between_share(rng.choices(groups, k=len(groups)))
                   for _ in range(2000))
low, high = resampled[50], resampled[-51]
print(f"Middle 95% of resampled shares: {low:.0%} to {high:.0%}")
assert 0.6 < low < share < high < 0.85


def discriminant(b):
    # 16 times the cubic discriminant for the three-site example
    a, c, d = -Fraction(3, 2), -(2 + b*b), Fraction(3, 2)*b*b - Fraction(9, 4)*b
    result = 16 * (a*a*c*c - 4*c**3 - 4*a**3*d - 27*d*d + 18*a*c*d)
    assert result == 64*b**6 + 96*b**4 + 1944*b**3 + 345*b**2 - 2430*b + 656
    return result


assert discriminant(0) > 0 > discriminant(Fraction(1, 2))
assert discriminant(1) > 0
for k in (30679526, 80711108):
    lo, hi = Fraction(k, 10**8), Fraction(k + 1, 10**8)
    assert discriminant(lo) * discriminant(hi) < 0
    print(f"Contact between {float(lo):.8f} and {float(hi):.8f}")

# Sites, recovered pairs, median width, chains with recovery, chains missed
survey = [(24, 53, .0182, 46, 0), (48, 122, .000738, 110, 14),
          (72, 158, 1.48e-5, 126, 46), (96, 243, 1.68e-7, 168, 121),
          (120, 296, 1.48e-9, 201, 185), (144, 350, 1.59e-11, 224, 221)]
for n, pairs, width, recovered, missed in survey:
    assert 0 <= missed <= recovered <= min(384, pairs)
    print(n, pairs, width, recovered, recovered - missed)
print("Median width ratio:", survey[0][2] / survey[-1][2])
