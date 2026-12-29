# Same number of turns, different arrival times

A toy ray calculation near a place where two circular light orbits merge.

In some model geometries (no horizon, a parameter tuned to a special value) a stable and an unstable circular light orbit merge into one. A ray aimed close to that orbit winds around many times before leaving, and the closer the aim, the more turns. There is a critical aim, and rays on **either side** of it wind a lot.

So pick a number of turns n. One ray on the inner side and one on the outer side make exactly n turns. They do not take the same time. This note looks at how the delay between them compares with how far apart they were aimed.

Write S(b) for the total angle swept by a ray with impact parameter b, and N = 2πn. A short calculation gives the delay as an area under the curve of S:

```
delay = ∫ (S(b) − N) db,   taken between the two rays
```

Divide the delay by N and by the gap in b between the two rays. That gives a pure number.

![The number against turns for four geometries. Three head toward 0.2. The fourth sits near 0.43.](delay.svg)

| Geometry | How the orbits merge | Number at the most turns computed |
| --- | --- | ---: |
| Reissner–Nordström, no horizon | cubic | 0.2004 at 200 turns |
| Hayward | cubic | 0.2002 at 320 turns |
| Hayward with changed radial distances | cubic | 0.2004 at 320 turns |
| A purpose-built flatter example | quintic | 0.4274 at 320 turns |

If S blows up like a power law on each side of the critical aim, the area formula gives 1/5 for a cubic merger and 3/7 ≈ 0.4286 for a quintic one. The three cubic examples drift down toward 0.2. The quintic one is near 3/7 but not settled: it dips to 0.4266 at 80 turns and is rising again at 320.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**One worked number** (saved; the script redoes the division). In the quintic example at 20 turns the two rays are 0.001787783 apart in aim and 0.09625607 apart in time. Dividing by 40π and the gap gives 0.42845.

**How fast everything shrinks with the number of turns** (script, from a scaling estimate). Just off the merger, on the side with no circular orbit, a ray can sweep at most a finite angle. Call dₙ the offset at which that maximum equals n turns. At a fixed fraction of dₙ, the estimate gives these powers of n:

| Quantity | Cubic merger | Quintic merger |
| --- | ---: | ---: |
| Offset dₙ | −4 | −8/3 |
| Gap between the two turning radii | −2 | −2/3 |
| Gap in aim | −6 | −10/3 |
| Delay | −5 | −7/3 |

The saved offsets follow the first row to within 0.02.

**Off the merger the number changes** (saved). At half of dₙ the cubic example gives 0.0913, not 0.2. So the fraction of dₙ has to be stated along with the number.

**A weak cubic piece can hide for thousands of turns** (saved; the script checks the brackets). Build a geometry that is quintic except for a cubic piece of small size ε. At few turns it looks quintic and at many turns cubic. For ε = 0.001 the number passes halfway between 3/7 and 1/5 between 175 and 176 turns, and comes within 1% of 1/5 only between 9,706 and 9,707 turns. An estimate (argument) says the number of turns needed grows like ε to the power −3/4.

## Limits of this note

- The [ray numbers](rays.csv) are saved from an earlier calculation. The script does not trace rays.
- Four hand-picked geometries, plus one built to cross over between the two cases.
- These geometries are toys. Nothing here is about a real object.
- Light orbits that merge like this have been studied. The link below is one example, and this note may overlap with it.

```sh
python3 rings/check.py
```

The script recomputes the two fractions from the area formula and compares them with the last saved numbers.

Background reading: [Igata, Sasaki & Tsukamoto on marginal photon spheres](https://arxiv.org/abs/2603.08778).
