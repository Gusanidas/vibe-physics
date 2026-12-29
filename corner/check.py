"""Check the tracked center, the shear signs, the classical size factors
and the saved numbers for two specially driven rims."""
import cmath
import csv
from math import exp, pi, sqrt
from pathlib import Path

with Path(__file__).with_name("centers.csv").open() as source:
    reader = csv.reader(source)
    next(reader)
    track = [(float(a), float(x)) for a, x in reader]

# All lengths in units of cavity radius. The arc center lies sqrt(2)*a
# from the vertex because the half angle is 45 degrees.
def wall(a):
    return (sqrt(2) - 1) * a


sharp = track[0][1]
gaps = [x - wall(a) for a, x in track]
assert all(before > after > 0 for before, after in zip(gaps, gaps[1:]))
print(f"Gap from center to wall: {gaps[0]:.8f} to {gaps[-1]:.8f}")

# Saved endpoint measurements (radius, streamfunction shear, finite-element
# shear). Signs refer to minus the normal derivative of transverse velocity.
low = (0.09494618, -1.636e-8, -1.638e-8)
high = (0.09494622, 1.516e-8, 1.514e-8)
assert track[-1][0] < low[0] < high[0]
assert all(left < 0 < right for left, right in zip(low[1:], high[1:]))
allowance = 1e-9  # empirical uncertainty in the sharp center
lower = wall(low[0]) / (sharp + allowance)
upper = wall(high[0]) / (sharp - allowance)
print(f"Cutback at loss: {wall(low[0]):.9f} to {wall(high[0]):.9f}")
print(f"Fraction of original center distance: {lower:.8%} to {upper:.8%}")
assert round(100 * lower, 1) == round(100 * upper, 1) == 87.6

def exponent(z):
    """Newton iteration for the separated velocity exponents."""
    for _ in range(10):
        w = pi*z/2
        z -= (cmath.sin(w) + z) / (pi/2*cmath.cos(w) + 1)
    assert abs(cmath.sin(pi*z/2) + z) < 1e-12
    return z


for guess, expected in [(2.7+1.1j, 16.5674), (6.8+1.7j, 6.4765)]:
    z = exponent(guess)
    print("Exponent and spacing:", z, exp(pi/z.imag))
    assert round(exp(pi/z.imag), 4) == expected

# Sharp-sector modal amplitudes for u, u^2, u^3 (900-mode fit).
first = [-.03749785331715141+.9223696612995543j,
         -.04498997344742641+.782101683507652j,
         -.04597190937479458+.6898843535340452j]
second = [.03498552604703401+.08435023975233907j,
          .02517131456031815+.20694512800443574j,
          .014949554595967564+.25458750035636446j]
# Cross the real and imaginary rows, then normalize the bisector speed.
v = [(first[i-2].conjugate()*first[i-1]).imag for i in range(3)]
weights = [x/sum(v) for x in v]


def amplitude(row):
    return sum(x*b for x, b in zip(row, weights))


assert abs(amplitude(first)) < 1e-12 and abs(amplitude(second)) > 0.19
print("Rim weights and surviving amplitude:", weights, amplitude(second))
cap, inversion = .496380345229, .496380345214
gap = 1.00449489 - cap
assert abs(cap - inversion) < 1e-8 and gap > .5 and cap < .85898
print("Tuned cutback and gap:", cap, gap)
# Radius, positive angle, measured Hessian determinant in polar coordinates.
points = [(.072500007138, 0, 1.15225e-18),
          (.072642405094, .042658673461, -2.04830e-18),
          (.073715619343, .124278774392, 1.83899e-17)]
for r, theta, det in points:
    print(r, theta, "center" if det > 0 else "saddle", "x", 2 if theta else 1)
assert sum(2 if t else 1 for r, t, d in points if d > 0) == 3
