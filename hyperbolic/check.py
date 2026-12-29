"""A small sandpile on a heptagonal ball, and how much of a ball is edge."""
from fractions import Fraction as Q
from itertools import product

# Radius two is a tree: root 0, three children and six boundary leaves.
adj = [set() for _ in range(10)]
for i, parent in enumerate((0, 0, 0, 1, 1, 2, 2, 3, 3), start=1):
    adj[parent].add(i)
    adj[i].add(parent)
count = central = total = 0
for h in product(range(3), repeat=10):
    left = set(range(10))
    while left:
        burn = {i for i in left if h[i] >= len(adj[i] & left)}
        if not burn:
            break
        left -= burn
    if not left:
        count += 1
        central += h[0]
        total += sum(h)
assert count == 15876 and Q(central, count) == Q(10, 7)
assert Q(total, 10*count) == Q(177, 140)
print("R=2 states, center and ball means:", count, Q(central, count), Q(total, 10*count))

leaf = 3*(Q(1, 3)**2-Q(1, 6)**2)
assert leaf == Q(1, 4)
for faces, excess in [(7, .03001412480333), (8, .013400322766), (9, .006315445672)]:
    descendants = [float(leaf), .5-excess, .25+excess]
    heights = [sum(descendants[m]/(3-m) for m in range(k+1)) for k in range(3)]
    mean = heights[1]+2*heights[2]
    print(faces, heights, mean)
    assert abs(mean-1.5-excess/2) < 1e-12

shells = [1, 3, 6, 12, 18, 30, 45]
for r in range(7, 101):
    a, b, c, d, e, f = shells[-6:]
    shells.append(f+e-d+c+b-a)
assert sum(shells[:23]) == 152254
assert [sum(shells[:r+1]) for r in range(7, 11)] == [187, 298, 472, 742]
g = shells[-1]/shells[-2]
print("Growth, outer share, mean depth:", g, 1-1/g, 1/(g-1))
assert abs(g-1.5560301913) < 1e-9
ball = shells[:23]
print("Radius 22: sites", sum(ball), "outer layer", ball[-1],
      f"share {ball[-1]/sum(ball):.1%}")
assert abs(ball[-1]/sum(ball) - .3574) < 1e-4
