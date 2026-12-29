# Two different necks, five timing numbers the same

A toy model of a dendritic spine, in made-up units.

- A well-mixed head of volume 8 holds fluorescent tracer. In the head the tracer binds and unbinds at equal rates. Free and bound tracer are equally bright.
- The head opens, through a mouth of conductance 2, into a neck of length 6. Tracer diffuses along the neck with diffusivity 1.
- The neck's cross-section is 1, 4, 1, 4, 1 along its length. The far end removes tracer.
- At time zero one unit of free tracer is released in the head. Record the light in the head and the arrivals at the far end.

![Area along two necks. Each has two wide sections of length one. The gap between them is 2/3 in A and 10/3 in B.](profiles.svg)

| Neck | Section lengths, head to far end | Binding rate = unbinding rate |
| --- | --- | ---: |
| A | 5/3, 1, 2/3, 1, 5/3 | 180/1781 |
| B | 1/3, 1, 10/3, 1, 1/3 | 180/161 |

Five numbers come out exactly the same for A and B.

| | Total | Mean time | Variance |
| --- | ---: | ---: | ---: |
| Head light | 80 | 17809/180 | 643750789/64800 |
| Arrivals at the far end | 1 | 107 | 358559/36 |

## Less of a coincidence than it looks

Two of the five were never in doubt.

- The total of 80 is the same wherever the wide sections sit, at any binding rate.
- The mean arrival time of 107 is the same for every neck whose two wide sections sit symmetrically about the middle, as they do in A and B, at any binding rate. Without that symmetry it changes. Section lengths 1, 1, 1, 1, 2 give 110.75.

The script checks both.

The other three were matched on purpose, by using mirror-image placements and tuning the two rates. Note that B needs a binding rate eleven times larger than A.

## The curves are close, not equal

![Head light of B minus head light of A against time. Positive at first, then negative, then positive again. The largest gap is about 0.15 percentage points near time 1.41.](difference.svg)

The two head-light curves differ by at most about 0.15% of the starting brightness (0.152% at the largest). The difference changes sign near times 4.9, 22.3 and 290.

## A different start separates them

Start with half the tracer bound. The totals become 30581/360 for A and 28961/360 for B, exactly 4½ apart. This is only the extra wait before bound tracer is released, which differs because the rates differ.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**Why the curves cross at least three times** (argument; the script finds the three crossings). Take the difference between the two head-light curves. Added up over time it gives zero. Weighted by time, and by time squared, it also gives zero. Those are the three head matches. A curve that changed sign only twice could not manage all three at once, so there must be at least three sign changes.

**A perfect recording would tell the necks apart** (argument). Suppose the whole head-light curve were known without noise, along with the head volume and the diffusivity. Then the very early part of the curve gives the mouth conductance, the first section's area and the two rates. After that each section's length and the next area can be read off in turn. So the five-number match is about summaries, not about the full curve. This peeling also magnifies any noise, and nothing here tests it.

**Seeing a widening is easier than placing it** (saved). Use rates 1/4 and a single widening of length one, area 4, starting at depth x in an otherwise uniform neck. The total head light is 104 for the uniform neck and 92 with the widening, wherever it sits. So the total shows that a widening exists and says nothing about where. With simulated photon noise (64 frames, about 1,000 counts per unit of light), the best possible two-way guess was wrong this often:

| Which two necks | Wrong guesses |
| --- | ---: |
| Uniform, or widening at x = 4 | 3.4% |
| Widening at x = 1.5, or at x = 2 | 4.9% |
| Widening at x = 2, or at x = 2.5 | 9.3% |

These leave out bleaching, drift and camera noise.

## Limits of this note

- Nothing about real spines. The numbers were chosen to make the arithmetic exact.
- No noise in the matched pair. Whether a 0.15% difference could be seen in a real recording was not looked at.
- Binding happens only in the head.

```sh
python3 spine/check.py
```

The script recomputes the five numbers with exact fractions, tries other necks, redoes the half-bound start and finds the three sign changes numerically.

Background reading: [Berezhkovskii, Barzykin & Zitserman on escape through a tunnel](https://pubmed.ncbi.nlm.nih.gov/19566185/).
