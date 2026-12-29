"""What is left of a tagged particle's variance after the leading term,
plus two periodic starting patterns and the two-row formulas."""
import csv
from math import erf, exp, expm1, pi, sqrt
from pathlib import Path
from statistics import pvariance

# Saved variances for the infinite line at densities 1/3, 1/2 and 2/3.
with Path(__file__).with_name("variance.csv").open() as source:
    values = [list(map(float, row)) for row in list(csv.reader(source))[1:]]

for column, (label, k) in enumerate([("1/3", 3), ("1/2", 2), ("2/3", 1.5)], start=1):
    guess = (1/pi - .5)*(k-1)**2
    left = [(row[0], row[column] - (k-1)*sqrt(2*row[0]/pi)) for row in values]
    print(f"Density {label}: suggested constant {guess:.4f}")
    for t, residual in left:
        print(f"    t = {t:>6.0f}   leftover {residual:.4f}")
    # The leftover rises steadily toward the suggested constant from below.
    assert all(a < b < guess for (_, a), (_, b) in zip(left, left[1:]))
    assert abs(left[-1][1] - guess) < .01

# Two periodic starts at density 1/3 and their spread D.
for pattern in ("100100", "110000"):
    sites = [i for i, bit in enumerate(pattern) if bit == "1"]
    print(pattern, "D =", pvariance(x - 3*i for i, x in enumerate(sites)))


def f(z):
    if z == 0:
        return 1
    return .5*exp(-z) + sqrt(pi)*(1+2*z)*erf(sqrt(z))/(4*sqrt(z))


def initial(a, b, steps):
    # B = integral over 0<s,r<1 of exp[-a(s+r)-b|s-r|]/(8*(s+r)^1.5).
    # Set s+r=x^2 and integrate |s-r| from 0 to min(x^2, 2-x^2).
    result = 0
    for lo, hi in [(0, 1), (1, sqrt(2))]:
        dx = (hi-lo)/steps
        for i in range(steps):
            y = (lo + (i+.5)*dx)**2
            limit = min(y, 2-y)
            inner = -expm1(-b*limit)/b if b else limit
            result += dx*exp(-a*y)*inner/(4*y)
    return result


def equilibrium(rho, u, mobile):
    z = 2*u*(2-rho if mobile else 1)
    return (1/rho-1)*sqrt(2/pi)*(1+f(z))/2


rho, u = .5, 1
for mobile in (False, True):
    b = 2*(1-rho)*u if mobile else 0
    eq = equilibrium(rho, u, mobile)
    shared = equilibrium(rho, 2*u, mobile)/sqrt(2)
    for n in (1000, 4000):
        loss = initial(0, 0, n) + initial(2*u, b, n)
        periodic = eq - (1/rho-1)*sqrt(2/pi)*loss/2
        print("Mobile" if mobile else "Confined", eq, shared, periodic, shared-periodic)
        assert abs(shared-periodic - (.00491 if mobile else 0)) < 5e-6
print("Large-u ratio:", sqrt(2-rho))
