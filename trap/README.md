# One atom, two ramps

A toy calculation about squeezing a magnetic trap. Does it matter how the squeeze ends?

One atom moves in a model quadrupole trap under gravity, with no collisions. The trap is symmetric about the vertical axis, so the atom's angular momentum about that axis stays fixed. The atom's energy in the field first rises and then turns over, so there is a rim it can spill over. The exact potential and units are in the script.

The trap strength follows this schedule:

| Step | Field gradient | Duration |
| --- | --- | ---: |
| hold | 30 G/cm | 60 |
| squeeze | 30 → 100 G/cm | 80 |
| hold | 100 G/cm | 60 |
| release | 100 → 30 G/cm | 80 |
| hold | 30 G/cm | 60 |

Start the atom on the quietest orbit it can have at its angular momentum, a circle at the bottom of the well. Then run the schedule twice.

| How the gradient changes during a ramp | What happens to the atom |
| --- | --- |
| In a straight line | Lost, 1.86 time units into the 100 G/cm hold |
| Smoothly, with zero slope at both ends (3u² − 2u³) | Still trapped at the end |

Both ramps start and stop at the same values and take the same time. The difference is how they arrive. At full squeeze the well is very shallow for this orbit. The straight ramp stops abruptly and leaves the atom sloshing with energy 0.0066, in the script's units. The smooth ramp leaves 0.00009.

## More from the same investigation

*Each item says where it comes from. **Script**: recomputed when you run the script. **Saved**: a number from an earlier calculation, not redone here. **Argument**: reasoning that nobody has checked.*

**A simple test that this orbit defeats** (script for the orbit, saved for the rest). One way to guess survival compares two volumes at fixed angular momentum: the room the atom's motion takes up in the starting well, and the room available below the rim in the squeezed trap. Guess "survives" when the first is smaller. The circular orbit takes up no room at all, so the test says it survives. With the straight ramp it does not.

**Two measures of the orbit's shape do better than one** (saved; the script re-adds the tallies). An orbit in the frozen trap has two "actions", call them I and K, which measure the size of its motion in two different ways. Extend the volume test: also guess "survives" when the squeezed trap has an orbit whose I and K are both close to the starting ones. "Close" means |ΔK| ≤ 0.35 and |ΔI| ≤ 0.45 + 0.05 I. Those windows were picked by hand on the same starts they are scored on.

Wrong guesses out of 192 starts at each angular momentum L:

| L | Survivors | Volume test | Adding K only | Adding I only | Adding both |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 55 | 55 | 37 | 37 | 20 |
| 20 | 61 | 29 | 32 | 33 | 12 |
| 28 | 86 | 22 | 30 | 40 | 3 |
| **All 576** | **202** | **106** | **99** | **110** | **35** |

Starts with the same L and energy do not all share a fate. Even guessing the majority outcome for each of the 18 such groups, with hindsight, leaves 94 wrong.

**On a separate sample** (saved). Two clouds of 2,000 starts each, with random positions and velocities, had 565 survivors. The volume test missed 78 of them. Matching both actions recovered 38 and wrongly added 7 atoms that were lost, leaving 47 wrong. Three borderline orbits were settled as losses by a more precise integration.

## Limits of this note

- The script integrates one orbit. The tallies for many starts are saved numbers, and the script only adds them up.
- "Lost" means the atom reached a field 1.6 times the field at the top of the energy curve. That cutoff is a choice.
- That the well is shallow is taken from an earlier calculation. The script does not compute its depth.

```sh
python3 trap/check.py
```

The script integrates the orbit under both ramps at two step sizes and gets the same outcome. It can take a minute or two.

Background reading: [Surkov, Walraven & Shlyapnikov on collisionless motion in a trap](https://doi.org/10.1103/PhysRevA.53.3403).
