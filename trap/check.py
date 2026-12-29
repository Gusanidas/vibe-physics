"""Integrate one circular orbit under two kinds of ramp, then re-add saved tallies."""
from math import hypot, sqrt

unit = 1.380649e-29
mu = 9.2740100783e-24
delta = 6.62607015e-34 * 250e6
gravity = 40*1.66053906660e-27*9.81e-3/unit
factor = 2.0029*mu/delta
ratio = 2*.0006/2.0029
cutoff = 1.6*(.5 + sqrt(.75)*ratio/sqrt(1-ratio**2))/factor
L = 56.84


def rhs(state, b):
    r, z, v, w = state
    s = hypot(r, 2*z)
    q = factor*b*s
    derivative = (.0006*mu - .5*delta*factor*(q-.5)/sqrt(1-q+q*q))/unit
    force = -b*derivative/s
    return v, w, force*r+L*L/r**3, 4*force*z-gravity


def shift(state, step, velocity):
    return tuple(x+step*v for x, v in zip(state, velocity))


def run(smooth, step):
    state = (3.470064068824839, -.5295130369068219, 0, 0)
    assert max(map(abs, rhs(state, .0003))) < 1e-10
    for stage, (start, end, duration) in enumerate(
            [(30, 30, 60), (30, 100, 80), (100, 100, 60), (100, 30, 80), (30, 30, 60)]):
        steps = round(duration/step)

        def field(i):
            u = i/steps
            if smooth:
                u = u*u*(3-2*u)
            return 1e-5*(start+(end-start)*u)

        for i in range(steps):
            mid = field(i+.5)
            k1 = rhs(state, field(i))
            k2 = rhs(shift(state, step/2, k1), mid)
            k3 = rhs(shift(state, step/2, k2), mid)
            k4 = rhs(shift(state, step, k3), field(i+1))
            state = tuple(x+step*(a+2*b+2*c+d)/6
                          for x, a, b, c, d in zip(state, k1, k2, k3, k4))
            if field(i+1)*hypot(state[0], 2*state[1]) > cutoff:
                return stage, (i+1)*step
        if stage == 1:
            energy = sum(v*v for v in state[2:])/2
            print("Arrival kinetic energy:", energy)
            assert abs(energy - (.0000892 if smooth else .00662)) < (1e-7 if smooth else 5e-6)
    return None


for step in (.004, .002):
    stage, time = run(False, step)
    assert stage == 2 and abs(time-1.85673) < step
    assert run(True, step) is None
    print("Step", step, "linear loss in high hold by", time, "smooth survives")

# Survivors, volume errors, best shell vote, K errors, I errors, joint FP and FN
section = [(55, 55, 45, 37, 37, 2, 18), (61, 29, 27, 32, 33, 2, 10),
           (86, 22, 22, 30, 40, 3, 0)]
totals = list(map(sum, zip(*section)))
assert totals == [202, 106, 94, 99, 110, 7, 28]
print("Section totals:", totals, "joint errors", sum(totals[-2:]))
# After higher-precision decisions: survivors, volume FN (zero FP), joint FP, FN
cloud = [(277, 40, 6, 16), (288, 38, 1, 24)]
survived, missed, fp, fn = map(sum, zip(*cloud))
assert (survived, missed, fp+fn) == (565, 78, 47)
print("Cloud survivors, recovered, false positives:", survived, missed-fn, fp)
