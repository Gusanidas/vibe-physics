# Across the ring before one step sideways

In the East model each site holds a spin, up or down, on a ring. A site may change only while its **left** neighbor is up. When it changes, it becomes up with a small probability c and down otherwise.

When c is small, the ring spends most of its time with a single up spin. Now and then that lone spin ends up somewhere else, after a detour through states with several up spins. On a ring of eight sites, where does it go first?

Not next door. This note works out the two smallest cases and finds that the lone spin reaches the **opposite** site first.

## Why the far site is cheaper

An up spin can easily switch on its right neighbor. Switching the original off needs help from behind. On four sites this sequence of up-spin sets moves the lone spin from site 0 to site 2 with never more than three spins up:

**{0} → {0,1} → {0,1,2} → {0,2} → {0,2,3} → {2,3} → {2}**

With that ceiling of three, site 0 can only trade places with site 2, and site 1 with site 3. Getting to a neighbor needs one more spin up, which costs another factor of c.

## The two cases worked out

Take c toward zero with the ring size fixed, and allow at most a given number of spins up at once. States that can reach each other with one spin fewer are lumped together, and the rest of the network is reduced exactly to the lone-spin states.

| Ring | Most spins up at once | What is left | Connections of the first one |
| ---: | ---: | --- | --- |
| 4 | 3 | four lone-spin states | only to the opposite site, strength 1/4 |
| 4 | 4 | two opposite pairs | to the other pair, strength 1 |
| 8 | 4 | eight lone-spin states | only to the opposite site, strength 1/8 |
| 8 | 5 | four opposite pairs | 8/3 to each neighboring pair, 1/2 to the far pair |

Each extra spin up costs a factor of c. So on eight sites the jump across, which needs four spins up at once, happens on a time scale of c⁻³, and anything else needs five and waits for c⁻⁴. In this reduced picture the slowest relaxation rate is c³ on four sites and (19/6)c⁴ on eight.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**At a small but finite c** (saved). A separate calculation of the full model at c = 0.002 gave a slowest rate of 0.999 × c³ on four sites and 3.131 × c⁴ on eight. The small-c values above are 1 and 19/6 ≈ 3.167.

**Longer rings** (argument). For a ring of 2ⁿ sites the same reasoning suggests that the lone spin first crosses to the opposite site, on a time scale c⁻ⁿ, and that the slowest rate goes like cⁿ⁺¹. The path is the one above, scaled up: with n helpers a spin can be carried all the way around. This rests on the claim that only opposite sites trade places on the c⁻ⁿ scale. The table confirms that claim for four and eight sites and for nothing longer.

**Could a crowded state hide something slower?** (argument). Any state with several up spins has two of them at most half the ring apart, and at most n − 1 helpers are needed to remove one. Repeating this gets back to a lone spin cheaply, which is why the lone-spin picture should capture the slowest rate. The bound worsens as the ring grows.

## Limits of this note

- Only rings of four and eight sites are worked out. Anything about longer rings is argument.
- This is the limit of small c. The script does not check any particular finite c.
- Time scales of the East model are well studied. This is a worked small example, not a new statement about the model.

```sh
python3 east/check.py
```

The script builds the four networks from the allowed flips, using exact fractions.

Background reading: [Chleboun, Faggionato & Martinelli on East time scales](https://arxiv.org/abs/1212.2399).
