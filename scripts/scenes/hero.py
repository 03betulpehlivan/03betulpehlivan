"""Draws assets/hero.png and the three menu entries below it. Every 14 seconds lightning shows that the person with the lantern is not alone."""
import math
import random
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import nave
from engine import *
from lettering import word

ASSETS = Path(__file__).resolve().parents[2] / "assets"
W, H = nave.W, nave.H
VIEWS = [dict(), dict(lamp=.84), dict(lamp=.7), dict(moon=2.3, storm=True), dict(moon=1.5, storm=True)]
STEP, STEPS = 125, 112
STORM = {69: 3, 70: 3, 71: 0, 72: 0, 73: 0, 74: 3, 75: 3, 76: 3, 77: 3, 78: 3, 79: 4, 80: 4, 81: 4, 82: 2, 83: 2, 84: 1}   # two slow flashes


def draw(args):
    return finish(*nave.render(**args), W, H)


def build(views):
    rng, lamp, hold, frames = random.Random(3), 0, 0, []
    dust = [(rng.randrange(150, 372), rng.randrange(70, 180), rng.randrange(-24, 25), rng.randrange(-22, 4), rng.choice([1, 1, 2]), rng.random(), rng.choice([4, 4, 11])) for _ in range(24)]
    name = word("BETÜL PEHLİVAN", 34, spacing=2.5)
    under = word("COMPUTER ENGINEERING", 12, font="bold", spacing=3, top=6, bottom=5.6)
    for i in range(STEPS):
        if hold == 0:
            lamp, hold = rng.choice([0, 0, 0, 1, 1, 2]), rng.choice([1, 2, 2, 3, 4])
        hold -= 1
        a = views[STORM.get(i, 0 if i == 0 else lamp)].copy()
        for x, y, dx, dy, turns, start, color in dust:
            t = (start + turns * i / STEPS) % 1
            if .1 < t < .85:
                a[int(y + dy * t), int(x + dx * t + 2 * math.sin(t * 9))] = color
        paste(a, name, (W - name.shape[1]) // 2, 47 - name.shape[0] // 2)
        paste(a, under, (W - under.shape[1]) // 2, 72 - under.shape[0] // 2)
        frames.append((a, STEP))
    return frames


def menu(text, delay):
    """One entry of the title menu. The ember marker wanders from entry to entry."""
    w, h, px, label = 400, 78, 3, word(text, 15, spacing=2.6, top=6, bottom=5)
    x, y = (w - label.shape[1] * px) // 2, (h - label.shape[0] * px) // 2
    arrow = "".join(f"M{c * px},{c * px}h{px}v{px * (9 - 2 * c)}h-{px}z" for c in range(5))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{text.capitalize()}"><title>{text.capitalize()}</title>'
            "<style>.m{opacity:0;animation:m 6s step-end infinite}@keyframes m{0%{opacity:1}7%{opacity:.35}8.5%{opacity:1}33%,100%{opacity:0}}@media (prefers-reduced-motion:reduce){.m{animation:none}}</style>"
            f'<rect width="{w}" height="{h}" fill="{COLD[0]}"/><path d="M{px * 4},{h - px * 2}H{w - px * 4}" stroke="{COLD[3]}" stroke-width="{px}" stroke-dasharray="{px} {px}"/>'
            f'<g transform="translate({x} {y}) scale({px})" shape-rendering="crispEdges">{outline(label)}</g>'
            f'<path class="m" d="{arrow}" transform="translate({x - 30} {(h - 27) // 2})" fill="{WARM[5]}" style="animation-delay:{delay}s"/></svg>\n')


if __name__ == "__main__":
    with ProcessPoolExecutor(5) as pool:
        save(ASSETS / "hero.png", build(list(pool.map(draw, VIEWS))))
    for i, name in enumerate(["ERASMUS", "PROJECTS", "RESEARCH"]):
        (ASSETS / f"menu-{name.lower()}.svg").write_text(menu(name, i * 2 - 6), encoding="utf-8", newline="\n")
