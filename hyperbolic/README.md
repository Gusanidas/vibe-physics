# A sandpile whose edge never goes away

A small look at a sandpile on a curved grid.

Tile a surface with seven-sided faces, three meeting at every corner. This cannot lie flat. It is a grid in the hyperbolic plane, and the number of sites grows by roughly a fixed factor with every step outward. Take all sites within R steps of a starting site and call that a ball.

## Most of a ball is near its edge

![Share of sites at each depth below the outer layer of a radius-22 ball. About 36 percent sit in the outer layer, 23 percent one level in, and less each level after.](shells.svg)

On a flat grid the outer layer of a large disc is a vanishing share of it. Here it is not. A ball of radius 22 has 152,254 sites, and 54,411 of them, about **36%**, are in the outermost layer. Each layer is about 1.556 times the one inside it, so that share stays the same however large the ball. On average a site is only about 1.8 layers from the edge.

The layer sizes come from a counting rule for this tiling (the script has it), starting 1, 3, 6, 12, 18, 30, 45.

## So "the middle" and "on average" are different questions

Put a sandpile on the ball. Each site holds 0, 1 or 2 grains. A site with three topples and sends one grain to each of its three neighbors. Grains sent out of the ball are gone. Look at the piles the model keeps returning to, all equally likely.

For the ball of radius 2, which has ten sites, the script lists all 15,876 such piles.

| Where you look | Mean number of grains per site |
| --- | ---: |
| At the center | 10/7 ≈ 1.43 |
| Averaged over the whole ball | 177/140 ≈ 1.26 |

The center is fuller than the average site. Most sites are at the edge, and they pull the average down. Since the edge never becomes a small share of the ball, there is no reason to expect the two numbers to agree for larger balls either. That is not checked here.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**How often the center is empty** (argument). In a very large ball the chance that the center holds 0 grains comes out as exactly 1/12. The reasoning goes through random spanning trees: the center must be a leaf of the tree, which has chance 1/4, and then its height is equally likely to be 0, 1 or 2. Nothing in this depends on the faces having seven sides. It does rely on the three edges at a site being equivalent to one another, which is true on a regular tiling. So the same 1/12 should hold on any regular tiling with three edges per site, including the flat honeycomb. Three edges per site is not enough by itself.

**The other heights need one more number** (saved; the script does the conversion). Call ξ the expected number of the center's neighbors whose tree path runs through the center. Then the chances of 0, 1 and 2 grains are 1/12, 1/3 − (ξ − 1)/2 and 7/12 + (ξ − 1)/2, and the mean is 1 + ξ/2.

| Faces | ξ − 1 | Chance of 1 grain | Chance of 2 grains | Mean at the center |
| --- | ---: | ---: | ---: | ---: |
| Seven-sided | 0.030014 | 0.3183 | 0.5983 | 1.5150 |
| Eight-sided | 0.013400 | 0.3266 | 0.5900 | 1.5067 |
| Nine-sided | 0.006315 | 0.3302 | 0.5865 | 1.5032 |
| Tree (no faces) | 0 | 1/3 | 7/12 | 1.5 |

A separate simulation at the center of radius-22 balls gave a mean of 1.514998 ± 0.000042 for seven-sided faces, against 1.515007 in the table.

**A faster way to get ξ** (argument and saved). The values of ξ come from a method that builds a ball out of repeating wedge-shaped pieces and keeps only what each piece does at its border. Its cost grows like R⁴. It agrees with a direct solution up to R = 19. Nobody has checked the general construction.

## Limits of this note

- The pile is listed only for radius 2. The numbers for very large balls are saved values and argument.
- The layer sizes use the counting rule. The script does not build the tiling to confirm them.
- Rapid growth of such grids is textbook material. The sandpile numbers are a small worked case.

```sh
python3 hyperbolic/check.py
```

Background reading: [Kassel & Wilson on sandpile density](https://arxiv.org/abs/1402.4169), [Levine & Peres on the looping constant](https://arxiv.org/abs/1106.2226).
