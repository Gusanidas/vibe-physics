# Closing a chain: real energies can leave and come back

A chain of N sites has real site energies V. Hopping one way has strength exp(g), the other way exp(−g). Join the two ends with a link of strength b, from 0 (open chain) to 1 (uniform ring).

On the open chain every energy is real. As b grows, two real energies can meet and turn into a complex pair. This note looks at one small thing: at a larger b the pair can come back to the real axis.

## Three sites, by hand

Take V = (0, 3/2, 0) and pick g so that 2 cosh(3g) = 9/4. The energies are the roots of

```
F(E, b) = E³ − (3/2)E² − (2 + b²)E + (3/2)b² − (9/4)b
```

| Link b | Roots |
| --- | --- |
| 0 | three real |
| 1/2 | one real, two complex |
| 1 | three real again |

Two roots coincide near b = 0.3068 and again near b = 0.8071. The script checks these signs with exact fractions.

## A scan in b can step over the whole trip

Random site energies, uniform on [−3, 3], with g = 0.05 and 384 chains per length. A "trip" is one pair leaving and coming back.

| Sites | Trips found | Median width in b | Chains with a trip | Of those, seen by a scan with step 0.00001 |
| ---: | ---: | ---: | ---: | ---: |
| 24 | 53 | 0.0182 | 46 | 46 |
| 48 | 122 | 0.000738 | 110 | 96 |
| 72 | 158 | 1.48 × 10⁻⁵ | 126 | 80 |
| 96 | 243 | 1.68 × 10⁻⁷ | 168 | 47 |
| 120 | 296 | 1.48 × 10⁻⁹ | 201 | 16 |
| 144 | 350 | 1.59 × 10⁻¹¹ | 224 | 3 |

The windows get narrow quickly, so a fixed step misses most of them on longer chains. These are saved numbers from an earlier run. The script prints them and does not recompute them.

## Same ends, new middle

![Four rows of eight dots. The second row averages 6.25 and the fourth 22.5, against 12.64 for all chains.](groups.svg)

*768 chains of 2,048 sites in 96 groups of eight. Chains in a group share the 96 sites at each end and have a freshly drawn middle. The plot shows the first four groups.*

The [number](counts.csv) plotted for each chain is an **estimate** made from the open chain, not a direct count. It can miss trips, and it can count a loss that never comes back. It agreed with direct counts on 192 shorter chains (128 or 256 sites). It was not checked that way at 2,048 sites.

Chains that share their ends give similar numbers. Splitting the variance in the usual way puts about **75%** of it between groups. Resampling the 96 groups moves that figure between roughly 68% and 80%. It belongs to this estimate, this length and this disorder. Nothing here says what it would be elsewhere.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**Why a pair can come back** (argument). Write P for the open chain's characteristic polynomial and D for the same with the two end sites removed. The ring's energies are where the curve P − b²D meets a horizontal line whose height grows with b. Raising b lifts the line and also moves the curve's peaks. A peak can sink below the line and rise above it again. That is one trip.

**Why the windows are so narrow** (argument). A mode that lives deep inside the chain has almost no weight at either end. The link can only reach it through those tiny tails, so the range of b over which it acts is tiny too.

**Why the ends matter so much** (argument). For true trips, not the estimate, a derivation behind this note says the following. On long chains the number of trips per site settles to a value fixed by the site energies near the two ends, provided more and more end sites are taken into account as the chain grows. The middle supplies the modes, and the ends decide which energies qualify. As a rough illustration only, take just the outermost site at each end into account. Then an energy E qualifies when

```
0 < (E − V₁)(E − V_N) < 1
```

That one-site version is an approximation. The full statement replaces the two single sites by the response of each whole disordered end. Either way, drawing new middles cannot average the selection away, because every middle is judged by the same two ends. Different ends give different values. This is the offered reason for the 75% above. The derivation is not reproduced here.

## Limits of this note

- No chain is diagonalized by the script.
- The script checks nothing about long chains in general or other kinds of disorder. The items tagged argument are exactly that.

```sh
python3 hopping/check.py
```

Background reading: [real energies in disordered rings](https://arxiv.org/abs/1707.02181), [chains with an adjustable end link](https://arxiv.org/abs/2102.03781).
