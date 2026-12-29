# Vibe Physics

Eleven small physics notes. Each one asks a narrow question, works out one concrete case and comes with a short script you can run.

Each page opens with one worked case and then lists further numbers from the same investigation, each tagged by where it comes from.

These are not research results. AI models wrote the calculations, code, figures and text, and ran the checks. Nobody has reviewed them. Several repeat things that are already known, and some may be wrong. Each note says what its script does and does not check.

## Chains, flow and diffusion

| Note | What was tried | What came out |
| --- | --- | --- |
| [Hopping on a chain](hopping/) | Join the ends of a chain and watch its energies. | In a three-site example, two real energies turn complex and come back. |
| [Corner flow](corner/) | Round the tip of a corner until one small swirl is gone. | In one cavity, the swirl is gone when the wall has come 87.6% of the way to its center. |
| [Spine diffusion](spine/) | Compare two toy necks with different shapes. | Five timing numbers match exactly. Two of them match for every symmetric neck. |
| [Tagged particle](tracer/) | Subtract the known growth from a tagged particle's variance. | The leftover settles near a negative constant. |
| [East rings](east/) | Follow a lone up spin on rings of four and eight sites. | It reaches the opposite site before a neighboring one. |

## Orbits and rays

| Note | What was tried | What came out |
| --- | --- | --- |
| [One atom, two ramps](trap/) | Squeeze a model trap with a straight ramp and with a smooth one. | The same atom is lost with the first and kept with the second. |
| [Throat rays](throat/) | Compare a ray that crosses a model throat with one that turns back. | In one setting the crossing ray turns slightly more than twice as far. |
| [Ray delays](rings/) | Compare two rays that make the same number of turns. | In four toy geometries a scaled delay sits near 1/5 or 3/7. |

## Grids

| Note | What was tried | What came out |
| --- | --- | --- |
| [Sandpile drain](sandpile/) | Move the drain of a tiny sandpile, then split it in two. | Moving it changes nothing. Splitting it does. |
| [Walls in a hexagon](walls/) | Count loops around the center of small hexagons. | The mean count zigzags between odd and even sizes. |
| [Hyperbolic sandpile](hyperbolic/) | Count how much of a curved grid is edge. | About 36% of a large ball is its outer layer. |

## Run the scripts

Python 3.9 or newer, standard library only. Run one note, for example `python3 spine/check.py`, or all of them from this folder:

```sh
for check in */check.py
do
    python3 "$check" || exit 1
done
```

`python3 figures.py` redraws seven of the plots. Some scripts recompute everything on their page. Others only redo arithmetic on saved numbers from earlier calculations, and the page says so.
