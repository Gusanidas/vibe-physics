# Does it matter where a sandpile drains?

A small check on the classic sandpile model.

Take a small rectangular grid. Each site holds a stack of grains. A site with z neighbors may hold 1 to z grains. One more and it topples, sending one grain to each neighbor. One site also has a **drain**: an extra edge that leads off the grid, which lets that site hold one grain more. Grains sent down the drain are gone.

Keep adding grains at random and letting the pile settle. After a while the pile wanders among a fixed set of stable piles, each equally likely. Count the total number of grains H in such a pile.

## One drain: position does not matter

For every position of the drain, the script lists every one of these piles and tallies H.

| Grid | Mean of H, drain at any site | With three drain edges at one site |
| --- | ---: | ---: |
| 2 by 2 | 8¼ | 9¼ |
| 2 by 3 | 13 7/15 | 14 7/15 |

Not only the mean. The whole tally of H is identical wherever the drain sits, a corner or the middle of a side. Tripling the drain at one site just adds a number of grains that is equally likely to be 0, 1 or 2.

The reason is short. A [known theorem](https://doi.org/10.1007/BF02558479) turns the tally of H into a count of certain sub-networks of the grid plus drain. A single drain edge belongs to every one of them, so it can be taken out, and what is left is the same grid wherever the drain was. So this is expected for any grid, and it follows from known work. The script only confirms it on the two grids above.

## Two drains: distance matters

Now a line of six sites with two drain edges, placed d sites apart.

| d | 0 (same site) | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Mean of H | 11½ | 11⅓ | 11¼ | 11⅕ | 11⅙ | 11 1/7 |

The mean is 11 + 1/(d + 2). Moving the two drains apart costs a little storage each step.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**The cost of edges and corners** (argument). For one drain on a large m by n grid, a calculation gives

```
mean of H ≈ (25/8) m n  −  2γ (m + n)  −  (9/(8π)) log √(m n)
```

The 25/8 per site is the known value far from any edge. Each unit of straight edge costs γ ≈ 0.47016 grains. The logarithm comes from the four right-angle corners. The script does not check this formula.

**A logarithm without corners?** (saved estimates; the script redoes the fits). Wrap the grid into a torus, w by 2w, with one drain. There are no corners now. Does a logarithm remain?

![Stored grains above the bulk value against torus width, with two fitted curves. The estimates fall from 0.557 at width 16 to −0.286 at width 96.](torus.svg)

*Eight [sampled estimates](torus.csv) with error bars, and two fits to them.*

| Fit | Coefficient of log w | Sampling error |
| --- | ---: | ---: |
| Constant + logarithm | −0.4779 | 0.0026 |
| Same, also allowing 1/w² | −0.4647 | 0.0076 |

A guess for this coefficient is −3/(2π) ≈ −0.4775. The first fit agrees with it. The second moves away by more than the first fit's error, so the fits do not settle it. It stays a guess.

## Limits of this note

- Only grids this small are checked exactly, because every pile is listed one by one.
- The two-drain formula is for a single line of sites. Wider grids were not tried.
- The single-drain statement is a consequence of the theorem linked above, seen on small cases. It is not new mathematics.
- The torus estimates come from random sampling done earlier. The script only refits them.

```sh
python3 sandpile/check.py
```

Background reading: [Dhar on these piles](https://doi.org/10.1103/PhysRevLett.64.1613).
