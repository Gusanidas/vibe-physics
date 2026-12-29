# Does a ray that crosses turn twice as far?

A toy ray calculation in a wormhole-shaped geometry.

The [Simpson–Visser geometry](https://arxiv.org/abs/1812.07114) has a throat of radius a (in units where the mass is 1). For a < 3 there is a circle on each side of the throat where light can orbit. A ray aimed just outside the critical line winds around the near circle and comes back. A ray aimed just inside winds around the near circle, crosses the throat, winds around the far circle and leaves on the other side.

Two circles instead of one. A natural guess is that the crossing ray turns through about twice the angle of the returning ray, and never more. This note checks that guess in one setting.

Compare a returning ray and a crossing ray that miss the critical line by the same small amount on either side (the script has the exact definition; the amount used is s = 0.001). Write r = 3/a − 1, so r = 0 is the throat radius where the two circles merge and larger r means a narrower throat.

![Crossing and returning angles against r. The crossing curve passes twice the returning curve near r = 0.00277.](rays.svg)

| r | Throat radius a | Returning ray turns | Crossing ray turns | Ratio |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 3.0000 | 113.4 | 162.0 | 1.43 |
| 0.00277 | 2.9917 | 80.6 | 161.2 | 2.00 |
| 0.01 | 2.9703 | 58.6 | 120.6 | 2.06 |
| 0.05 | 2.8571 | 35.1 | 74.0 | 2.11 |

Angles are in radians and count every turn. Each is the total angle swept minus π, so a ray that passes straight by counts as zero. **In this setting, twice is not a ceiling.** The ratio starts below two when the circles have just merged, reaches two near r = 0.00277 and goes a little above it for narrower throats.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**What the ratio tends to** (argument). Shrink the miss distance s with the throat radius fixed. The ratio of crossing to returning angle tends to 2 for a < 3 and to 1 for a > 3. Exactly at a = 3 it tends to √2 ≈ 1.41, which matches the 1.43 in the first row above.

**A pairing between narrow and wide throats** (script, at three values). Shrink s and the offset from a = 3 together, keeping η = (1 − 3/a)/s fixed. The limiting ratio P(η) then satisfies

```
P(η) × P(−η) = 2
```

The script checks this numerically at η = 0, 1 and 3.

**Why the ratio overshoots** (argument). Near a = 3 both angles contain the same finite piece. In "crossing minus twice returning" one copy of it survives with a plus sign, and that pushes the ratio above two. Its value is left out of this note until it has been checked against other work.

**Where the ratio reaches two** (script for s = 0.001, saved for s = 0.000001).

| Miss distance s | r where the ratio first reaches two |
| ---: | ---: |
| 0.001 | 0.00276541 |
| 0.000001 | 0.0000150302 |

An estimate (argument) says this shrinks like [s² log(1/s)] to the power 2/5.

**Tilting the throat** (argument and saved numbers). Add a small lopsided term to the geometry, of strength κ s². For the simplest such term the overshoot disappears once κ passes a threshold. For the next simplest, with a cubic profile, no fixed κ on this scale removes it. At s = 10⁻¹⁰ and κ right at the threshold, the ratio reaches two at r ≈ 2.04 × 10⁻⁷, about 13 times further out than at half the threshold.

## Limits of this note

- One geometry throughout. The figure and first table use one value of the miss distance s.
- "Twice as far" depends on subtracting π from both angles. With the raw swept angles the ratio reaches two at r ≈ 0.0068 instead of 0.00277.
- These are angles of idealized rays. There is no observer, no image and no claim about anything in the sky.
- Bending of light near such throats is an active subject. This is a small numerical example and may well repeat what is already known.

```sh
python3 throat/check.py
```

The script integrates both rays, finds where the ratio equals two and prints the table.

Background reading: [Shaikh et al. on lensing through wormholes](https://arxiv.org/abs/1905.06932).
