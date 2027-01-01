"""Languages and tools as a small galaxy.

Every language is a planet: its size and the ring around it show its share of the code.
The frameworks and tools used with it are its moons.
"""
import json
import math
import random
from pathlib import Path

from art import *

LOGOS = json.loads(Path(__file__).with_name("logos.json").read_text(encoding="utf-8"))   # outlines from Simple Icons (CC0)

# language: logo, colour, moons (logo, name), the projects it is used in (one string per line)
LANGUAGES = {
    "Python": ("python", "#d9b679", [("pytorch", "PyTorch"), ("pandas", "pandas"), ("apachespark", "Spark")], ["Gold Price Forecast, Climate Data,", "Breast Cancer, TuringLab"]),
    "C#": ("csharp", "#c98a90", [("dotnet", "ASP.NET Core")], ["WedSync,", "Health Center Automation"]),
    "Dart": ("dart", "#9fb7a0", [("flutter", "Flutter")], ["Roastify"]),
    "JavaScript": ("javascript", "#e0a063", [("firebase", "Firebase")], ["Gold Price website,", "Roastify backend"]),
    "Kotlin": ("kotlin", "#9aa6d6", [("springboot", "Spring Boot"), ("docker", "Docker")], ["EUDI Wallet benchmarks"]),
}
W, H, CX, CY = 900, 772, 450, 330
STEPS, YEAR = 48, 110                                                     # key positions on an orbit, seconds for one turn
# rank in the table of shares: where the planet starts (degrees), horizontal and vertical radius of its orbit
ORBITS = [(0, 312, 213), (143, 303, 203), (200, 299, 189), (279, 303, 184), (91, 298, 177)]
NEBULA = {"rose": "#d08f96", "blue": "#8ba0e6", "gold": CANDLE, "wine": "#9a5a62"}
HALO = 'paint-order="stroke" stroke="#0b0807" stroke-width="4" stroke-opacity=".75" stroke-linejoin="round"'


def logo(key, size, color, name=""):
    """A logo centred on 0,0. Languages without one get their first letters."""
    if key not in LOGOS:
        return text(0, size * .33, "C#" if key == "csharp" else name[:2], size * .95, color, "middle", 'font-weight="bold"')
    return f'<path transform="scale({n(size / 24)}) translate(-12 -12)" d="{LOGOS[key]}" fill="{color}"/>'


def radius(share):
    """The area of a planet follows the share, with a smallest size that can still hold a logo."""
    return max(60 * math.sqrt(share / .63), 21)


def place(rank, turn):
    """Position and scale of a planet after part of a turn (0 to 1). Planets in front are a little bigger."""
    start, rx, ry = ORBITS[rank]
    angle = math.radians(start) + 2 * math.pi * turn
    return CX + rx * math.cos(angle), CY + ry * math.sin(angle), 1 + .06 * math.sin(angle)


def moons(name, items, rx, ry, seconds, r):
    """Moons that pass in front of their planet and then behind it. Returns (behind, in front, css)."""
    css = keyframes(name, [(100 * i / 24, f"transform:translate({rx * math.cos(2 * math.pi * i / 24):.1f}px,{ry * math.sin(2 * math.pi * i / 24):.1f}px)") for i in range(25)])
    sides = {"behind": [], "front": []}
    for i, (key, label) in enumerate(items):
        turn = (i + .15) / len(items)
        x, y = rx * math.cos(2 * math.pi * turn), ry * math.sin(2 * math.pi * turn)
        for side, out in sides.items():
            when = f"{seconds}s -{seconds * turn:.2f}s linear infinite"
            seen = (y >= 0) == (side == "front")
            out.append(f'<g opacity="{int(seen)}" style="animation:{side} {when}"><g transform="translate({x:.1f} {y:.1f})" style="animation:{name} {when}">'
                       f'<circle r="{r}" fill="#1f1214" stroke="{GOLD}" stroke-width="1.3"/>{logo(key, r * 1.15, PAPER)}{label}</g></g>')
    path = lambda sweep: f'<path d="M{-rx},0A{rx},{ry} 0 0 {sweep} {rx},0" fill="none" stroke="{GOLD}" stroke-opacity=".45" stroke-dasharray="1 5" stroke-width="1.6" stroke-linecap="round"/>'
    return path(1) + "".join(sides["behind"]), path(0) + "".join(sides["front"]), css


def milky_way(rng):
    """Two bright and two faint arms of stars, turning together with the planets."""
    def along(arm, spread, near=40, far=430):
        r = near + (far - near) * rng.random() ** .85
        a = arm - 2.3 * math.log(r / near) + rng.gauss(0, spread)
        return r * math.cos(a), r * math.sin(a), r

    clouds, out = [], []
    for arm, tint, strength in ((0, "rose", 1), (math.pi, "blue", 1), (math.pi / 2, "gold", .6), (-math.pi / 2, "wine", .8)):
        for _ in range(34):
            x, y, r = along(arm, .1)
            clouds.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(30, 52) + r * .07:.0f}" fill="url(#{tint})" opacity="{strength * rng.uniform(.5, 1):.2f}"/>')
        for width, count, opacity in ((1.3, 170, .65), (2.1, 60, .8), (3.2, 11, .9)):
            path = "".join("M{:.0f},{:.0f}h0".format(*along(arm, .17)[:2]) for _ in range(round(count * strength)))
            out.append(f'<path d="{path}" stroke="{PAPER if width != 2.1 else NEBULA[tint]}" stroke-width="{width}" opacity="{opacity}"/>')
    return (f'<g transform="translate({CX} {CY}) scale(1 .62)"><circle r="200" fill="url(#halo)" opacity=".5"/><g style="animation:galaxy {YEAR}s linear infinite">{"".join(clouds)}<g fill="none" stroke-linecap="round">{"".join(out)}</g></g></g>')


def caption(name, share, r):
    """Name, share, tools and projects, written under the planet."""
    _, _, tools, projects = LANGUAGES.get(name, ("", "", [], []))
    y = r + 29
    out = [f'<text y="{y:.0f}" text-anchor="middle" font-size="23" fill="{PAPER}" {HALO}>{escape(name)} <tspan fill="{FLAME}" font-weight="bold">{share:.0%}</tspan></text>']
    lines = [(" · ".join(label for _, label in tools), SAGE, "")] * bool(tools) + [(line, PAPER_DIM, 'font-style="italic"') for line in projects]
    for i, (line, color, extra) in enumerate(lines):
        out.append(text(0, y + 20 + i * 18, line, 15, color, "middle", f"{extra} {HALO}"))
    return "".join(out)


def galaxy(shares):
    rng = random.Random(8)
    shell, css, defs = frame(W, H)
    css += STAR_CSS + ("@keyframes galaxy{to{transform:rotate(360deg)}}@keyframes moon{0%,100%{opacity:.6}50%{opacity:1}}"
                       "@keyframes front{0%,50%{opacity:1}50.010%,100%{opacity:0}}@keyframes behind{0%,50%{opacity:0}50.010%,100%{opacity:1}}")
    out = [shell, stars(rng, 60, W, H), milky_way(rng)]
    for _, rx, ry in ORBITS[:1] + ORBITS[3:4]:
        out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".3" stroke-dasharray="1 7" stroke-width="2" stroke-linecap="round"/>')

    # The moon of the banner is the centre. Git goes round it, because every project uses it.
    behind, front, more = moons("git", [("git", text(0, 27, "Git", 14, PAPER, "middle", HALO))], 62, 17, 16, 12)
    css += more
    out.append(f'<g transform="translate({CX} {CY})"><circle r="92" fill="url(#halo)" style="animation:moon 6s ease-in-out infinite"/>{behind}'
               f'<circle r="29" fill="{PAPER}"/><circle cx="12" cy="-8" r="26.500" fill="#160d0e"/>{front}</g>')

    for rank, (name, share) in enumerate(shares):
        key, color, tools, _ = LANGUAGES.get(name, ("", GOLD, [], []))
        r = radius(share)
        css += keyframes(f"p{rank}", [(100 * i / STEPS, "transform:translate({:.1f}px,{:.1f}px) scale({:.3f})".format(*place(rank, i / STEPS))) for i in range(STEPS + 1)])
        behind, front = "", ""
        if tools:
            behind, front, more = moons(f"m{rank}", [(k, "") for k, _ in tools], round(r + 30), round(r * .74 if r > 40 else r), 15 + 2 * rank, 14 if r > 40 else 11)
            css += more
        defs += (f'<radialGradient id="s{rank}" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="#fff4dc"/><stop offset=".35" stop-color="{color}"/>'
                 f'<stop offset=".8" stop-color="{color}"/><stop offset="1" stop-color="#3a1f1c"/></radialGradient>')
        ring = r + 6
        out.append('<g transform="translate({:.1f} {:.1f}) scale({:.3f})"'.format(*place(rank, 0)) + f' style="animation:p{rank} {YEAR}s linear infinite"><circle r="{r * 1.7:.0f}" fill="url(#halo)" opacity=".55"/>{behind}'
                   f'<circle r="{r:.1f}" fill="url(#s{rank})"/><circle r="{ring:.1f}" fill="none" stroke="#5a3f37" stroke-width="4"/>'
                   f'<circle r="{ring:.1f}" fill="none" stroke="{FLAME}" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="{share * 100:.1f} 100" transform="rotate(-90)"/>'
                   f'{logo(key, r * (.95 if r > 40 else 1.1), "#1a0d10", name)}{front}{caption(name, share, r)}</g>')
    out.append(text(W / 2, H - 42, "The size of a planet and the ring around it show how much of my code is in that language. Its moons are the tools I use with it.", 14, PAPER_DIM, "middle", HALO))
    out.append(text(W / 2, H - 23, "Measured in my public repositories, without notebooks and markup", 13, MUTED, "middle", HALO))
    label = "Languages as planets, sized by their share of my code: " + "; ".join(
        f"{name} {share:.0%}" + (f" with {', '.join(t for _, t in LANGUAGES[name][2])}" if name in LANGUAGES else "") for name, share in shares) + ". Git goes round the moon in the centre."
    return svg(W, H, label, "".join(out), css, defs + radial("halo", CANDLE, .5) + "".join(radial(name, color, .2) for name, color in NEBULA.items()))
