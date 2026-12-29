# How many walls surround the center of a hexagon?

A small exact count, and a zigzag in it.

Take a hexagon cut from the triangular lattice, with L bonds along each side. Put a spin, up or down, on every site, and ask that neighbors differ wherever possible. On a triangular lattice they cannot all differ, so every small triangle is left with exactly one bond joining equal spins. There are many ways to arrange this.

Fix the same alternating pattern on the rim. Pick two such arrangements independently and at random, and color each site by whether the two agree there. The borders between the colors form closed loops, the "walls". Count the walls W that go around the center.

## The first few sizes, exactly

| Side L | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mean of W | 0.500 | 0.200 | 0.508 | 0.313 | 0.524 | 0.377 | 0.539 | 0.419 |

**The mean does not grow steadily. It zigzags.** Going from side 1 to side 2 more than halves it. Odd sides sit high and even sides sit low.

These are exact fractions (for example 1/5 at side 2 and 249/490 at side 3). They come from a known identity for pairs of dimer arrangements, which reduces the mean of W to twice the variance of a simpler count made along the middle row of a single arrangement. The script lists the cases for sides 1 to 8, and separately evaluates a faster sum that agrees with the listing exactly.

## Larger sizes

![Mean wall count minus a smooth curve, for even and odd sides up to 128. Even sides lie below zero, odd sides above, and both close in on zero.](parity.svg)

The faster sum reaches large hexagons. The mean creeps up slowly, about like log L, as the continuum theory of such loops expects. In the plot a smooth curve has been subtracted:

```
(log(3L) + 1 + 0.5772) / π²
```

What is left is the zigzag, shrinking roughly like 1/L. The dashed lines are a guessed formula for it. The smooth curve and the dashed lines come from a calculation that nobody has checked. The dots are computed directly.

| Side | Mean of W | Smooth curve |
| ---: | ---: | ---: |
| 64 | 0.6802 | 0.6925 |
| 65 | 0.7062 | 0.6941 |
| 2,048 | 1.0430 | 1.0437 |

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**No wall at all** (script). The same identity gives the chance that no wall surrounds the center: 1/2 at side 1, 0.81 at side 2, 0.496 at side 3 and 0.712 at side 4. It zigzags too.

**The guessed formula for the zigzag** (argument; the script compares it with the direct sum). With γ ≈ 0.5772:

```
mean of W ≈ [log(3L) + 1 + γ] / π²  −  (−1)^L × 4 [log(3L) + γ] / (3π² L)
```

| Side | Direct sum | Smooth part only | With the zigzag term |
| ---: | ---: | ---: | ---: |
| 64 | 0.680197 | 0.692501 | 0.680185 |
| 65 | 0.706241 | 0.694072 | 0.706231 |
| 512 | 0.901104 | 0.903192 | 0.901104 |
| 2,048 | 1.04303999 | 1.04365348 | 1.04303998 |

The formula tracks the direct sum closely at these sizes. Its derivation has not been checked by anyone. The leading log L / π² is what the continuum theory of these loops (CLE₄) gives.

**The spread zigzags as well** (saved variances; the script redoes the two slopes). The continuum theory gives the variance of W a slope of 2/(3π²) ≈ 0.0675 against log L. Reading the slope from sides 128 and 1,024 alone gives 0.0626. Averaging each even side with its odd neighbor first (64 with 65, 2,048 with 2,049) gives 0.0676. So the zigzag can throw off a slope read from even sizes only. This is a comparison of two estimates and does not prove anything about the continuum limit.

## Limits of this note

- No simulation of spins. Everything goes through the identity above.
- The slow growth like log L is the known expectation, not something this note establishes.
- The zigzag at small sizes is exact. Its formula at large sizes is a guess.

```sh
python3 walls/check.py
```

Background reading: [Kenyon on double-dimer loops](https://arxiv.org/abs/1105.4158), [Wilson on nested loops](https://arxiv.org/abs/1102.3782).
