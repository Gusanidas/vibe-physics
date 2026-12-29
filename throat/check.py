"""Turning angles of a returning ray and a crossing ray near a throat."""
from math import pi, sqrt, cos, sin, fsum


def integrate(function, n=4096):
    return fsum(function((i+.5)/n) for i in range(n))/n


def bisect(func, lo, hi):
    assert func(lo) < 0 < func(hi)
    for _ in range(45):
        mid = (lo+hi)/2
        if func(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def rays(r, s=.001, n=4096):
    # u = 1-3/R. Square the integration coordinate at the lower end.
    assert r >= 0
    turn = bisect(lambda u: u*u*(1-2*u/3)-s*s, 0, 1)

    def reflection(t):
        u = turn + (1-turn)*t*t
        # Factor F(u)-F(turn) to avoid cancellation at the turning point.
        slope = (u+turn)-2*(u*u+turn*u+turn*turn)/3
        return sqrt((1-turn)/((u+r)*(2+r-u)*slope))

    def transmission(t):
        u = -r + (1+r)*t*t
        return sqrt((1+r)/((2+r-u)*(u*u*(1-2*u/3)+s*s)))

    return tuple(4*(1+r)*integrate(f, n)-pi for f in (reflection, transmission))


def ratio(eta):
    # z = tan(theta) on transmission and z = sqrt(A)/cos(theta) on reflection.
    a = sqrt(1+max(eta, 0)**2) - eta
    b = -a-2*eta

    def transmitted(t):
        c, s = cos(t*pi/2), sin(t*pi/2)
        return 1/sqrt((s*s+eta*c*c)**2 + (1-max(eta, 0)**2)*c**4)

    return integrate(transmitted)/integrate(lambda t: 1/sqrt(a-b*cos(t*pi/2)**2))


for eta in [0, 1, 3]:
    p, q = ratio(eta), ratio(-eta)
    print(eta, p, q, p*q)
    assert abs(p*q-2) < 1e-10


def excess(r):
    reflected, transmitted = rays(r)
    return transmitted - 2*reflected


root = bisect(excess, 0, .05)
print("Crossing at s=.001:", root)
assert abs(root - .0027654095) < 2e-8
# The angles above have pi subtracted. With raw swept angles the crossing moves.
raw = bisect(lambda r: excess(r) - pi, 0, .05)
print("Crossing with raw swept angles:", raw)
assert abs(raw - .0068058) < 1e-6
# Repeat at higher resolution.
reflected, transmitted = rays(.0027654095, n=16384)
assert abs(transmitted - 2*reflected) < 1e-6
# Saved asymmetric results at s=1e-10, full versus half cutoff
print("Distance ratio:", 2.0357065266e-7 / 1.5652979024e-8)

print("     r        a   returning  crossing  ratio")
for r in (0, .0027654095, .01, .05):
    reflected, transmitted = rays(r)
    print(f"{r:.5f}  {3/(1+r):.4f}  {reflected:9.1f}  {transmitted:8.1f}  {transmitted/reflected:.2f}")
