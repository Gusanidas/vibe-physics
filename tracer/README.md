# A tagged particle in a single file: the constant left over

Particles sit on a line of sites. Each tries to hop one site left or right, at rate 1/2 each way, and a hop onto an occupied site is refused. Fill the sites independently with probability ρ, tag the particle at the origin and follow how far it gets.

Particles cannot pass each other, so the tag's variance grows like √t instead of t. That is a classical fact about single-file motion. With k = 1/ρ the leading term is (k − 1)√(2t/π).

This note looks at one small thing: what is left after subtracting that leading term.

![At densities one third, one half and two thirds the leftover variance rises toward three different negative constants.](offsets.svg)

*Dots are [saved variances](variance.csv) minus the leading term. Dashed lines mark the suggested constants.*

The leftover settles toward a negative constant. A lattice calculation behind this note suggests

```
(1/π − 1/2) × (k − 1)²
```

| Density ρ | Suggested constant | Leftover at t = 30 | Leftover at t = 30,000 |
| --- | ---: | ---: | ---: |
| 1/3 | −0.727 | −1.145 | −0.736 |
| 1/2 | −0.182 | −0.264 | −0.184 |
| 2/3 | −0.045 | −0.066 | −0.046 |

So at the longest time the leftover is within about 0.01 of the suggested value and still moving toward it.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**Run the same start twice** (argument). Draw one starting arrangement and run two independent histories from it. How much do the two tags' displacements differ? Reverse the first history and append the second, and the pair becomes a single history of twice the length. So the variance for a fixed start, averaged over starts, is exactly half the ordinary variance at twice the time. The growth term drops by a factor √2 and the constant halves, to −0.363 at density 1/3.

**A regular starting pattern** (argument; the script computes D). Start from a repeating pattern instead of a random one, and measure each tag around its own mean. The calculation gives

```
(k − 1)√(t/π)  −  (k − 1)(k − 2)/12  −  [(k − 1)(2k − 1)/48 + D/2] / √(πt)
```

where D measures how unevenly the pattern is spaced. At density 1/3 the patterns 100100 and 110000 have the same constant, −1/6. They differ only in the last term, with D = 0 and D = 1.

**Two rows** (script evaluates the formulas). Add a second identical row and let particles change rows at a small rate ε, when the facing site is empty. Compare a tag that may change rows with one that may not. With u = ε × time held fixed, the coefficient of √time is

```
A [1 + f(a + b)] / 2,   f(z) = e^(−z)/2 + √π (1 + 2z) erf(√z) / (4√z)
```

with A = (k − 1)√(2/π), a = 2u, and b = 0 for the tag that stays or 2(1 − ρ)u for the tag that may change rows.

- For large u the ratio between the two tags tends to √(2 − ρ), about 1.225 at half filling.
- For a tag that may change rows, a regular start gives a coefficient smaller by about 0.00491 than a shared random start, at half filling and u = 1. Particle simulations did not resolve a gap that small.
- The curve for the tag that may change rows is already implicit in [Kutner, van Beijeren & Kehr (1984)](https://doi.org/10.1103/PhysRevB.30.4382).

## Limits of this note

- The variances are saved numbers from a numerical integration for an infinite line. The script only subtracts and compares. It does not simulate particles.
- The formula for the constant is not derived or checked here beyond this table.
- The constant may already be known. No careful search of the literature was made.

```sh
python3 tracer/check.py
```

Background reading: [single-file diffusion on a lattice (1983)](https://doi.org/10.1103/PhysRevB.28.5711).
