"""Exact wall counts for small hexagons and a faster sum for large ones."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import fsum, log, pi, prod


def enumerate_row(side):
    counts = Counter()
    for marks in combinations(range(2*side), side):
        n = sum(x < side for x in marks)
        counts[n] += prod(y-x for x, y in combinations(marks, 2))**2
    total = sum(counts.values())
    variance = sum(Q(weight, total)*(n-Q(side, 2))**2 for n, weight in counts.items())
    # Squared modulus of E[i^N]
    a, b = [sum((-1)**(n//2)*w for n, w in counts.items() if n % 2 == parity)
            for parity in [0, 1]]
    return 2*variance, Q(a*a+b*b, total*total)


def wall_mean(side, exact=False):
    # The half-row difference operators in the two parity sectors differ at
    # one endpoint. Their eigenvalues are E_i and O_j. The following weights
    # are residues of minus the odd/even characteristic ratio and its inverse.
    c = [Q(1) if exact else 1.]
    for k in range(1, 2*side+1):
        c.append(c[-1]*(2*k-1)/(2*k))
    even, odd = [], []
    for i in range(side):
        a = 2*(4*i+1)*(side-i)*c[i]**2*c[side-i]/c[side+i]
        b = 2*(4*i+3)*(i+1)**2*c[i+1]**2*c[side-i-1]/((side+i+1)*c[side+i+1])
        even.append((2*i*(2*i+1), a))
        odd.append(((2*i+1)*(2*i+2), b))
    # Only pairs across the degree cutoff contribute, with overlap squared
    # a_i b_j / (O_j - E_i)^2. The sum equals 4 Var(N).
    lo, hi = side//2, (side+1)//2
    terms = (a*b/(x-y)**2 for left, right in [(even[:hi], odd[lo:]),
                                               (even[hi:], odd[:lo])]
             for x, a in left for y, b in right)
    return (sum(terms) if exact else fsum(terms))/2


def prediction(side):
    # A smooth curve and a guessed zigzag correction. Neither is derived here.
    ell = log(3*side)+.5772156649015329
    base = (ell+1)/pi**2
    return base, base-(-1)**side*4*ell/(3*pi**2*side)


for side in range(1, 9):
    mean, zero = enumerate_row(side)
    assert mean == wall_mean(side, True)
    print(side, mean, "no wall:", zero)
for side in [64, 65, 512, 2048]:
    value = wall_mean(side)
    smooth, corrected = prediction(side)
    print(side, value, smooth, corrected)
    assert abs(value-corrected) < .1/side**2

# Variances from separate row projection computations, rounded to 12 places
var = {64: .475624790009, 65: .436390647365, 128: .517576364941,
       1024: .647708835876, 2048: .692776842301, 2049: .686454451202}
raw = (var[1024]-var[128])/log(8)
paired = (var[2048]+var[2049]-var[64]-var[65])/(2*log(2048.5/64.5))
print("Variance slopes:", raw, paired, 2/(3*pi**2))
