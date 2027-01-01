"""Section titles: small engraved letters, each title with its own sign."""
import json
import math
import random
from pathlib import Path

from art import *

LETTERING = json.loads(Path(__file__).with_name("lettering.json").read_text(encoding="utf-8"))   # letter outlines
W, H, CX, BASE = 520, 68, 260, 38


def moon_sign():
    """A moon that goes through its phases."""
    css = "@keyframes phase{0%{transform:translateX(0)}50%{transform:translateX(-46px)}50.010%{transform:translateX(46px)}100%{transform:translateX(0)}}"
    body = (f'<g clip-path="url(#disc)"><circle r="20" fill="{PAPER}"/><g fill="#c9b994" opacity=".55"><circle cx="-7" cy="-6" r="4"/><circle cx="6" cy="4" r="5"/><circle cx="-5" cy="9" r="2.5"/><circle cx="8" cy="-9" r="2"/></g>'
            f'<g transform="translate(-13 0)"><circle r="22" fill="#14101a" style="animation:phase 16s linear infinite"/></g></g><circle r="20" fill="none" stroke="{GOLD}" stroke-opacity=".7"/>')
    return body, css, '<clipPath id="disc"><circle r="20"/></clipPath>'


def stars_sign():
    """A constellation whose lines are drawn again and again."""
    points = [(-34, 10), (-16, -14), (4, 2), (20, -18), (36, 8), (14, 24)]
    css = "@keyframes join{0%{stroke-dashoffset:100}45%,80%{stroke-dashoffset:0;opacity:1}95%,100%{stroke-dashoffset:0;opacity:0}}@keyframes star{0%,100%{transform:scale(.75)}50%{transform:scale(1.25)}}"
    path = "M" + "L".join(f"{x},{y}" for x, y in points[:5]) + "M4,2L14,24L36,8"
    body = f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="1.3" pathLength="100" stroke-dasharray="100" style="animation:join 9s ease-in-out infinite"/>'
    for i, (x, y) in enumerate(points):
        r = (4.6, 5.6, 4, 6, 4.6, 4)[i]
        body += (f'<g transform="translate({x} {y})"><path d="M0,{-r * 1.7:.1f}L{r * .36:.1f},{-r * .36:.1f}L{r * 1.7:.1f},0L{r * .36:.1f},{r * .36:.1f}L0,{r * 1.7:.1f}L{-r * .36:.1f},{r * .36:.1f}L{-r * 1.7:.1f},0L{-r * .36:.1f},{-r * .36:.1f}Z" '
                 f'fill="{FLAME if i % 2 else PAPER}" style="animation:star {3 + i % 3}s -{i * .7:.1f}s ease-in-out infinite"/></g>')
    return body, css, ""


def planet_sign():
    """A planet with a ring and a moon that passes in front of it and behind it."""
    turn = [(100 * i / 24, f"transform:translate({36 * math.cos(math.tau * i / 24):.1f}px,{11 * math.sin(math.tau * i / 24):.1f}px)") for i in range(25)]
    css = keyframes("sat", turn) + "@keyframes near{0%,50%{opacity:1}50.010%,100%{opacity:0}}@keyframes away{0%,50%{opacity:0}50.010%,100%{opacity:1}}"
    sat = lambda side, seen: f'<g opacity="{seen}" style="animation:{side} 7s linear infinite"><g transform="translate(25 8)" style="animation:sat 7s linear infinite"><circle r="5" fill="{PAPER}"/></g></g>'
    half = lambda sweep: f'<path d="M-36,0A36,11 0 0 {sweep} 36,0" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-opacity=".8"/>'
    body = f'<g transform="rotate(-16)">{half(1)}{sat("away", 0)}<circle r="19" fill="url(#ball)"/>{half(0)}{sat("near", 1)}</g>'
    return body, css, '<radialGradient id="ball" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="#fff4dc"/><stop offset=".4" stop-color="#d9b679"/><stop offset=".8" stop-color="#b98a52"/><stop offset="1" stop-color="#3a1f1c"/></radialGradient>'


def twin_sign():
    """Two stars that turn around each other: work done for somebody else's project."""
    css = "@keyframes pair{to{transform:rotate(360deg)}}"
    body = (f'<ellipse rx="26" ry="26" fill="none" stroke="{GOLD}" stroke-width="1.3" stroke-opacity=".55"/>'
            f'<g style="animation:pair 18s linear infinite"><circle cx="-26" r="10" fill="{PAPER}"/><circle cx="26" r="6.5" fill="{FLAME}"/></g>')
    return body, css, ""


def title(name, sign, seed):
    """Small engraved letters between two small signs, over a thin line. The stars stay in the background."""
    rng, word = random.Random(seed), LETTERING[name]
    left, edge = CX - word["width"] / 2, word["width"] / 2 + 38
    body, css, defs = sign()
    css += STAR_CSS + (
        ".w{fill:url(#gold)}@media (prefers-color-scheme:light){.w{fill:url(#deep)}}"
        f"@keyframes sweep{{0%{{transform:translateX({-word['width'] / 2 - 60:.0f}px)}}45%,100%{{transform:translateX({word['width'] / 2 + 60:.0f}px)}}}}")
    sky = "".join(f'<circle cx="{CX + side * rng.uniform(20, W / 2 - 14):.0f}" cy="{rng.uniform(6, 58):.0f}" r="{rng.uniform(.5, 1.1):.1f}" style="animation:tw {rng.uniform(3, 7):.1f}s -{rng.uniform(0, 7):.1f}s infinite"/>' for side in (-1, 1) for _ in range(8))
    art = (
        f'<g fill="{GOLD}" opacity=".6">{sky}</g><use class="w" xlink:href="#t" x="{left:.1f}" y="{BASE}"/>'
        f'<g clip-path="url(#word)"><g transform="translate({CX} 0)"><rect x="-24" width="48" height="{H}" fill="url(#shine)" style="animation:sweep 11s ease-in-out infinite"/></g></g>'
        f'<g transform="translate({CX - edge:.0f} {BASE - 11}) scale(.5)">{body}</g><g transform="translate({CX + edge:.0f} {BASE - 11}) scale(-.5 .5)">{body}</g>'
        f'<path d="M{CX - 150},{BASE + 20}H{CX - 9}M{CX + 150},{BASE + 20}H{CX + 9}" stroke="{GOLD}" stroke-opacity=".45"/><path d="M{CX},{BASE + 16}l3,4l-3,4l-3,-4z" fill="{GOLD}"/>'
    )
    defs += (linear("gold", [(0, "#f6e3ba"), (1, "#bd9557")]) + linear("deep", [(0, "#8a6431"), (1, "#5d2f35")]) + linear("shine", [(0, "#fff", 0), (.5, "#fffbe9", .45), (1, "#fff", 0)], x2=1, y2=0)
             + f'<path id="t" d="{"".join(word["letters"])}"/><clipPath id="word"><use xlink:href="#t" x="{left:.1f}" y="{BASE}"/></clipPath>')
    return svg(W, H, name, art, css, defs)


TITLES = {
    "prologue": lambda: title("Prologue", moon_sign, 3),
    "projects": lambda: title("Projects", stars_sign, 5),
    "contributions": lambda: title("Contributions", twin_sign, 9),
    "languages-and-tools": lambda: title("Languages & Tools", planet_sign, 7),
}
