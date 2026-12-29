"""Exact time moments and numerical inversion of the head light difference."""
import cmath
from fractions import Fraction as Q
from math import pi, tan


def moments(coeff):
    # A Laplace transform starts with mass - s*moment1 + s^2*moment2/2.
    mass, first, second = coeff
    mean = -first / mass
    return mass, mean, 2 * second / mass - mean**2


def pulse(b, rate, initially_bound=Q(0), lengths=None):
    # By default the two wide sections sit symmetrically about the middle.
    lengths = lengths or [2 - b, 1, 2 * b, 1, 2 - b]
    areas = [1, 4, 1, 4, 1]
    head, arrival = [], []
    previous = [[] for _ in lengths]
    bound = Q(0)

    # Work order by order in Laplace variable s. Conservation sets the
    # entrance flux J = 1 - s*H. First try zero free amount at this order.
    for n in range(3):
        flux = Q(1) if n == 0 else -head[-1]
        concentration = -flux / 2
        pieces = []
        for length, area, old in zip(lengths, areas, previous):
            # c''_n = c_(n-1). Integrate twice from the left edge, carrying
            # concentration and flux across each step. Local powers ascend.
            poly = [concentration, -flux / area]
            poly.extend(v / ((i + 1) * (i + 2)) for i, v in enumerate(old))
            pieces.append(poly)
            concentration = sum(v * length**i for i, v in enumerate(poly))
            flux = -area * sum(i * poly[i] * length**(i - 1)
                               for i in range(1, len(poly)))

        # A constant shift enforces the absorbing end and leaves flux intact.
        for poly in pieces:
            poly[0] -= concentration
        previous = pieces
        free = -8 * concentration
        source = initially_bound if n == 0 else Q(0)
        bound = free + (source - bound) / rate
        head.append(free + bound)
        arrival.append(flux)

    mass, mean, variance = moments(arrival)
    assert mass == 1
    return (*moments(head), mean, variance)


a = (Q(1, 3), Q(180, 1781))
b = (Q(5, 3), Q(180, 161))
matched = pulse(*a)
assert matched == pulse(*b) == (80, Q(17809, 180), Q(643750789, 64800),
                                107, Q(358559, 36))
print("Free pulse, head integral, mean and variance:", *matched[:3])
print("Free pulse, arrival mean and variance:", *matched[3:])
left, right = (pulse(*neck, initially_bound=Q(1, 2))[0] for neck in (a, b))
print("Half bound, head integrals:", left, right, "difference:", left - right)
assert left - right == Q(9, 2)

# With symmetric placement, the total and the mean arrival do not depend on
# where the wide sections sit or on the rate.
for offset, rate in [(Q(1, 2), Q(1)), (Q(1), Q(1, 7)), (Q(3, 2), Q(3))]:
    other = pulse(offset, rate)
    assert other[0] == 80 and other[3] == 107 and other != matched
print("Other symmetric necks tried: total 80 and mean arrival 107 every time")
# Without the symmetry the total stays and the mean arrival moves.
lopsided = pulse(Q(1), Q(1), lengths=[Q(1), Q(1), Q(1), Q(1), Q(2)])
assert lopsided[0] == 80 and lopsided[3] == Q(443, 4)
print("Lopsided neck 1,1,1,1,2: total", lopsided[0], "mean arrival", lopsided[3])

def response(neck, s):
    offset, rate = map(float, neck)
    lengths = [2-offset, 1, 2*offset, 1, 2-offset]
    z = 0j
    w = cmath.sqrt(s)
    for length, area in zip(reversed(lengths), (1, 4, 1, 4, 1)):
        d = 1/(area*w)
        reflection = cmath.exp(-2*w*length)*(z-d)/(z+d)
        z = d*(1+reflection)/(1-reflection)
    return 8*(1+rate/(s+rate))*(.5+z)


def difference(t, n=24):
    """Invert the transformed difference on a fixed Talbot contour."""
    radius = .4*n
    total = 0
    for j in range(n):
        theta = j*pi/n
        u = theta/tan(theta) if j else 1
        slope = (u*u-u)/theta + theta if j else 0
        q = radius*complex(u, theta)
        s = q/t
        x, y = response(a, s), response(b, s)
        delta = (y-x)/((1+s*x)*(1+s*y))
        total += (cmath.exp(q)*delta*complex(1, slope)).real * (1 if j else .5)
    return .4*total/t


for lo, hi, target in [(4, 5, 4.896), (22, 23, 22.343), (289, 291, 290.173)]:
    sign = difference(lo)
    assert sign*difference(hi) < 0
    for _ in range(24):
        mid = (lo+hi)/2
        if sign*difference(mid) > 0:
            lo = mid
        else:
            hi = mid
    assert abs(mid-target) < .0005
    print(f"Crossing near {mid:.3f}")
for nodes in (20, 24, 28):
    gap = difference(1.41043, nodes)
    assert abs(gap - .0015191) < 1e-7
    print(nodes, "nodes, gap at 1.41043:", gap)
