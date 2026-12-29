# Rounding a corner until one swirl is gone

Fill a quarter circle with very viscous fluid. The two straight walls stand still. The curved rim slides along itself with speed cos²(2θ), where θ is the angle from the middle of the wedge.

The rim drives one big swirl. Toward the sharp tip sits a chain of ever smaller, ever weaker swirls that turn in alternating directions. This is Moffatt's classical corner flow. In a 90° corner each one is about 16.6 times smaller than the one before, and the script re-solves the classical equation for that factor.

Now round the tip with a circular arc of radius a that touches both straight walls. The arc pushes the wall in along the middle of the wedge by (√2 − 1) × a. The smallest swirls go first.

This note follows a single swirl, the second one, counting the big rim-driven swirl as the first. Its center starts 0.04489 from the tip, in units of the rim radius.

![The center stays near its starting distance at first, then bends toward the advancing wall. They meet when the wall has covered 0.876 of the starting distance.](track.svg)

**In this one case, the swirl was gone when the wall had come 87.6% of the way to where its center started.** The center drifts slightly outward first and then moves toward the wall, so the wall reaches it a little early.

| Arc radius a | Second swirl | Shear at the middle of the arc, method 1 | Same, method 2 |
| ---: | --- | ---: | ---: |
| 0.09494618 | present | −1.636 × 10⁻⁸ | −1.638 × 10⁻⁸ |
| 0.09494622 | not found | +1.516 × 10⁻⁸ | +1.514 × 10⁻⁸ |

The shear at the middle of the arc tells which way the fluid just off the wall moves. Two separately written flow calculations both see it change sign between these two radii. A scan of the flow near the tip at the larger radius found no closed swirl left.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**Deeper swirls** (saved). For swirls further into the corner the same fraction came out as 0.87613, both for the rim speed above and for its square, cos⁴(2θ).

**A rim tuned to cancel the strongest corner pattern** (script for the weights and the size factor, saved for the rest). Write u = cos²(2θ) and drive the rim with approximately

```
8.888473 u − 29.889433 u² + 22.000960 u³
```

Parts of this rim move backwards. The weights are chosen so that the strongest pattern near the tip cancels. The three printed here are rounded, so by themselves they cancel it only approximately. The script works out the unrounded ones. The next pattern takes over, and its swirls shrink by a factor 6.4765 instead of 16.6. A deep swirl is then lost in a different way.

| Wall has come this fraction of the way | What happens |
| ---: | --- |
| 0.49638 | The center merges with two saddle points out in the fluid and stops being a center. It is still about half its starting distance (0.508) from the wall. |
| 0.85898 | Only now does the shear at the wall change sign. |

So in this case the wall-shear test used above would report the loss far too late. Two different numerical treatments of the rounded tip agree on 0.49638 to eight digits. The cancellation has to be exact: any leftover of the strongest pattern wins in the end, deep enough in the corner.

**A slightly detuned rim** (saved). In the sharp cavity, with weights (8.884109116917, −29.878877325421, 21.994768208504), the two patterns nearly cancel around r = 0.0725 and the flow there splits into three centers separated by two saddles.

| Point | Distance from tip | Angle from the middle (radians) |
| --- | ---: | ---: |
| Middle center | 0.072500 | 0 |
| Two saddles | 0.072642 | ±0.0427 |
| Two side centers | 0.073716 | ±0.1243 |

Two calculations agree on which points are centers and which are saddles. The quantities that decide it are as small as 10⁻¹⁸, so only their signs mean anything.

## Limits of this note

- The flow calculations are saved numbers. The script does not solve the flow.
- A scan on a grid can miss something between grid points.
- Everything is for one cavity shape and a 90° corner.

```sh
python3 corner/check.py
```

The script checks that the gap between [center and wall](centers.csv) shrinks steadily, the signs in the table, the 87.6%, the factors 16.6 and 6.4765, and that the tuned weights cancel the strongest pattern.

Background reading: [Moffatt (1964)](https://doi.org/10.1017/S0022112064000015).
