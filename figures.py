"""Regenerate seven SVG plots using only Python's standard library."""
from contextlib import redirect_stdout
from html import escape
from io import StringIO
from math import log, pi, sqrt
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
INK, MUTED, GRID = "#132e43", "#405b70", "#cddce3"
TEAL, RUST, BLUE, PURPLE = "#006c68", "#ad4318", "#28599a", "#78478b"
PAPER = "#f7fafb"


def study(name):
    with redirect_stdout(StringIO()):
        return run_path(str(ROOT / name / "check.py"))


def axis(low, high, start, end, logarithmic=False):
    def scale(v):
        return log(v) if logarithmic else v

    return lambda v: start+(end-start)*(scale(v)-scale(low))/(scale(high)-scale(low))


class Figure:
    def __init__(self, title, description, xlabel, xticks, yticks, legend=(), logx=False,
                 xlim=None, ylim=None):
        self.items = [
            '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="402" '
            'viewBox="0 0 800 402" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            f'<rect width="800" height="402" fill="{PAPER}"/>',
            '<g font-family="Arial, Helvetica, sans-serif">']
        self.text(24, 33, title, 22, INK, "start", 700)
        self.text(420, 383, xlabel, 18)
        self.x = axis(*(xlim or (xticks[0], xticks[-1])), 86, 754, logx)
        self.y = axis(*(ylim or (yticks[0], yticks[-1])), 320, 95)
        for t in yticks:
            y = self.y(t)
            self.line(86, y, 754, y, MUTED if t == 0 else GRID, 1)
            self.text(73, y+5, f"{t:g}".replace("-", "−"), 16, MUTED, "end")
        for t in xticks:
            x = self.x(t)
            self.line(x, 321, x, 327, MUTED, 1)
            self.text(x, 348, f"{t:g}", 16)
        for x, label, color, dash in legend:
            self.line(x, 63, x+30, 63, color, 3, dash)
            self.text(x+39, 69, label, 17, color, "start", 600)

    def text(self, x, y, label, size=17, color=MUTED, anchor="middle", weight=400):
        self.items.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" '
                          f'font-size="{size}" fill="{color}" font-weight="{weight}">'
                          f'{escape(str(label))}</text>')

    def line(self, x, y, xx, yy, color, width=2, dash=""):
        self.path([(x, y), (xx, yy)], color, width, dash)

    def path(self, points, color, width=3, dash=""):
        coords = " L".join(f"{x:.2f} {y:.2f}" for x, y in points)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<path d="M{coords}" fill="none" stroke="{color}" '
                          f'stroke-width="{width}" stroke-linejoin="round"{style}/>')

    def series(self, pairs, color, dash="", marker="", width=3):
        points = [(self.x(x), self.y(y)) for x, y in pairs]
        self.path(points, color, width, dash)
        for x, y in points:
            style = f'fill="{color}" stroke="{PAPER}" stroke-width="1.2"'
            if marker == "dot":
                self.items.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" {style}/>')
            if marker == "square":
                self.items.append(f'<rect x="{x-5:.2f}" y="{y-5:.2f}" width="10" height="10" {style}/>')

    def save(self, path):
        (ROOT / path).write_text("\n".join(self.items+["</g>", "</svg>", ""]), encoding="utf-8")


def pulses():
    gap = study("spine")["difference"]
    f = Figure("Head light difference in percentage points",
               "B starts brighter. The curves cross near times 4.9, 22.3 and 290.2.",
               "Time since release (log scale)", [.01, .1, 1, 10, 100, 1000],
               [-.08, -.04, 0, .04, .08, .12, .16],
               [(86, "B minus A", TEAL, ""), (315, "Equal brightness", MUTED, "4 4")], True)
    f.series([(.01, 0), (1000, 0)], MUTED, "4 4", width=1.5)
    times = [10**(-2+i/70) for i in range(351)]
    f.series([(t, 100*gap(t)) for t in times], TEAL)
    for t in [4.896, 22.343, 290.173]:
        x, y = f.x(t), f.y(0)
        f.line(x, y-28, x, y-5, RUST, 1.5)
        f.text(x+19 if t < 5 else x, y-36, f"{t:g}", 16, RUST)
        f.series([(t, 0)], RUST, marker="dot")
    f.save("spine/difference.svg")


def torus():
    study_data = study("sandpile")
    f = Figure("Stored grains above the bulk value",
               "Eight estimates of total height minus 25/8 times area and two fitted curves.",
               "Width w of the w by 2w torus (log scale)", [16, 24, 32, 40, 48, 64, 80, 96],
               [-.3, -.15, 0, .15, .3, .45, .6],
               [(86, "Tree samples", INK, ""), (298, "Log fit", TEAL, ""),
                (484, "Log fit with 1/w²", RUST, "9 5")], True, ylim=(-.35, .63))
    for k, color, dash in [(2, TEAL, ""), (3, RUST, "9 5")]:
        a, b, *other = study_data["fit"](k)[0]
        c = sum(other)
        f.series([(w, a+b*log(w)+c/w**2) for w in range(16, 97)], color, dash, width=2.5)
    for w, _, val, se in study_data["data"]:
        x = f.x(w)
        f.line(x, f.y(val-se), x, f.y(val+se), INK)
        for y in (f.y(val-se), f.y(val+se)):
            f.line(x-5, y, x+5, y, INK, 2)
        f.series([(w, val)], INK, marker="dot")
    f.save("sandpile/torus.svg")


def lens():
    angles = study("throat")["rays"]
    f = Figure("Unwrapped deflection in radians",
               "The crossing ray overtakes twice the reflected deflection at r about 0.00277.",
               "Displacement from merger   r = 3/a − 1", [0, .002, .004, .006, .008, .01],
               [50, 80, 110, 140, 170, 200, 230],
               [(86, "Transmitted", TEAL, ""), (306, "Reflected", BLUE, ""),
                (503, "Twice reflected", RUST, "8 5")])
    data = [(i/16000, *angles(i/16000, n=2048)) for i in range(161)]
    f.series([(r, x) for r, x, y in data], BLUE)
    f.series([(r, y) for r, x, y in data], TEAL)
    f.series([(r, 2*x) for r, x, y in data], RUST, "8 5", width=2)
    root = .0027654095
    y = angles(root)[1]
    f.series([(root, y)], INK, marker="dot")
    f.line(f.x(root)+3, f.y(y)-7, 316, 126, INK, 1.5)
    f.text(327, 130, "r ≈ 0.00277", 17, INK, "start", 600)
    f.save("throat/rays.svg")


def delays():
    runs = study("rings")["runs"]
    f = Figure("Delay divided by sweep and impact width",
               "Three cubic examples head toward one fifth. A quintic example sits near three sevenths.",
               "Full turns n (log scale)", [2, 5, 10, 20, 40, 80, 160, 320],
               [.2, .25, .3, .35, .4, .45, .5],
               [(31, "Reissner–Nordström", TEAL, ""), (281, "Hayward", BLUE, "8 4"),
                (450, "Deformed", PURPLE, "3 3"), (621, "Quintic", RUST, "")],
               True, ylim=(.18, .5))
    for target, label in [(3/7, "3/7"), (.2, "1/5")]:
        f.series([(2, target), (320, target)], MUTED, "4 4", width=1.5)
        f.text(690, f.y(target)-14, label, 17, INK, weight=700)
    for series, color, dash, marker in zip(runs.values(), [TEAL, BLUE, PURPLE, RUST],
                                           ["", "8 4", "3 3", ""], ["dot", "square", "", "dot"]):
        f.series([(n, val) for n, d, val in series], color, dash, marker, 2.5)
    f.save("rings/delay.svg")


def parity():
    walls = study("walls")
    f = Figure("Mean wall count minus a smooth curve",
               "Even sides fall below the smooth curve and odd sides rise above it.",
               "Side length L (log scale)", [4, 8, 16, 32, 64, 128],
               [-.1, -.05, 0, .05, .1],
               [(85, "Even L", TEAL, ""), (280, "Odd L", RUST, ""), (476, "Guessed correction", INK, "4 4")],
               True, xlim=(3.8, 138), ylim=(-.12, .12))
    for offset, color in [(0, TEAL), (1, RUST)]:
        def correction(side):
            return (2*offset-1)*4*(log(3*side)+.5772156649)/(3*pi*pi*side)

        f.series([(s, correction(s)) for s in range(4+offset, 130)], INK, "4 4", width=2)
        values = []
        for side in range(4+offset, 130, 2):
            residual = walls["wall_mean"](side)-walls["prediction"](side)[0]
            if side <= 20 or side-offset in (24, 32, 40, 48, 64, 80, 96, 128):
                values.append((side, residual))
        f.series(values, color, marker="square" if offset else "dot", width=0)
    f.save("walls/parity.svg")


def shells():
    model = study("hyperbolic")
    g, counts = model["g"], model["shells"][:23][::-1]
    f = Figure("Share of sites at each depth (%)",
               "The outer shell accounts for nearly 36 percent of a radius-22 ball.",
               "Levels inward from the outer shell", list(range(8)), [0, 10, 20, 30, 40],
               [(86, "Radius 22", TEAL, ""), (319, "Geometric limit", RUST, "")], xlim=(-.6, 8.6))
    f.text(f.x(8), 348, "8+", 16)
    for i in range(9):
        share = 100*(counts[i] if i < 8 else sum(counts[8:]))/sum(counts)
        limit = 100*g**(-i)*(1-1/g if i < 8 else 1)
        x = f.x(i)
        f.line(x, f.y(0), x, f.y(share), TEAL, 38)
        f.line(x-23, f.y(limit), x+23, f.y(limit), RUST, 3)
        f.text(x, f.y(share)-10, f"{share:.1f}", 16, INK)
    f.save("hyperbolic/shells.svg")


def offsets():
    values = study("tracer")["values"]
    f = Figure("Variance after subtracting the leading term",
               "The remaining variance tends to a negative, density-dependent constant.",
               "Time t (log scale)", [30, 100, 300, 1000, 3000, 10000, 30000],
               [-1.2, -1, -.8, -.6, -.4, -.2, 0],
               [(86, "Density 1/3", RUST, ""), (320, "Density 1/2", TEAL, ""),
                (550, "Density 2/3", BLUE, "")], True)
    for i, (k, color) in enumerate([(3, RUST), (2, TEAL), (1.5, BLUE)]):
        limit = (1/pi-.5)*(k-1)**2
        f.series([(30, limit), (30000, limit)], color, "5 5", width=1.5)
        f.series([(t, row[i]-(k-1)*sqrt(2*t/pi)) for t, *row in values], color, marker="dot")
    f.save("tracer/offsets.svg")


if __name__ == "__main__":
    for draw in (pulses, torus, lens, delays, parity, shells, offsets):
        draw()
