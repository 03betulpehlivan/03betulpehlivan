"""Shared drawing helpers: palette, SVG shell, calligraphy, small props."""
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

INK, NIGHT, WINE_DARK, WINE = "#0b0807", "#10131f", "#2a1216", "#75464b"
GOLD, GOLD_DEEP, CANDLE, FLAME = "#c6a56b", "#b8975a", "#e8b86a", "#ffd27a"
PAPER, PAPER_DIM, MOSS, SAGE = "#f3e9d7", "#d9c9a8", "#71836a", "#9fae96"

SERIF = "'Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"

_LETTERING = json.loads(Path(__file__).with_name("lettering.json").read_text(encoding="utf-8"))
_PATHS, _ART = _LETTERING["paths"], _LETTERING["art"]


def n(value):
    """Compact number for SVG attributes."""
    return f"{value:.2f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)


def svg(w, h, label, body, css="", defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">'
        f"<title>{escape(label)}</title><defs>{defs}</defs>"
        f"<style>text{{font-family:{SERIF}}}.o{{transform-box:fill-box;transform-origin:center}}"
        f".b{{transform-box:fill-box;transform-origin:center bottom}}{css}"
        f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n"
    )


def text(x, y, content, size=16, fill=PAPER_DIM, anchor="start", extra=""):
    return (f'<text x="{n(x)}" y="{n(y)}" font-size="{n(size)}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{escape(str(content))}</text>')


def caps(x, y, content, size=13, fill=GOLD_DEEP, anchor="start", spacing=4):
    return text(x, y, content, size, fill, anchor, f'letter-spacing="{spacing}"')


def lettering_width(key, size):
    return _ART[key]["w"] * size / 1000


def lettering(key, x, y, size, fill=PAPER, anchor="start", glyph_attrs=None, extra=""):
    """Draws a calligraphic phrase. glyph_attrs(i) can add attributes per letter."""
    art, scale = _ART[key], size / 1000
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * art["w"] * scale
    letters = "".join(
        f'<path transform="translate({gx})" d="{_PATHS[p]}" {glyph_attrs(i) if glyph_attrs else ""}/>'
        for i, (gx, p) in enumerate(art["run"])
    )
    return f'<g fill="{fill}" transform="translate({n(float(x))} {n(float(y))}) scale({scale:.4f})" {extra}>{letters}</g>'


def lettering_run(key):
    return _ART[key]


def shape(index):
    return _PATHS[index]


def keyframes(name, frames):
    """frames: list of (percent, css) pairs."""
    return f"@keyframes {name}{{" + "".join(f"{n(float(p))}%{{{css}}}" for p, css in frames) + "}"


def bezier(p0, p1, p2, p3, steps=12):
    out = []
    for i in range(steps + 1):
        t, u = i / steps, 1 - i / steps
        out.append(tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d
                         for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


def travel(name, points, start=0, end=100, fade=6):
    """Keyframes that carry an element (drawn at 0,0) along points, then hide it."""
    span, frames = end - start, []
    for i, (x, y) in enumerate(points):
        pct = start + span * i / (len(points) - 1)
        frames.append((pct, f"transform:translate({n(x)}px,{n(y)}px)"))
    x0, y0 = points[0]
    x1, y1 = points[-1]
    frames[0] = (start, f"transform:translate({n(x0)}px,{n(y0)}px);opacity:0")
    frames.insert(1, (start + span * fade / 100, "opacity:1"))
    frames.insert(-1, (end - span * fade / 100, "opacity:1"))
    frames[-1] = (end, f"transform:translate({n(x1)}px,{n(y1)}px);opacity:0")
    if start > 0:
        frames.insert(0, (0, f"transform:translate({n(x0)}px,{n(y0)}px);opacity:0"))
    if end < 100:
        frames.append((100, f"transform:translate({n(x1)}px,{n(y1)}px);opacity:0"))
    return keyframes(name, sorted(frames, key=lambda f: f[0]))


def radial(id_, color, inner=0.8, outer=0.0):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{color}" stop-opacity="{inner}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="{outer}"/></radialGradient>')


def linear(id_, stops, x2=0, y2=1):
    inner = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>" for o, c, *a in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{inner}</linearGradient>'


# ---------------------------------------------------------------- props

FLAME_CSS = (
    "@keyframes fl{0%,100%{transform:scale(1,1) rotate(0)}20%{transform:scale(.92,1.08) rotate(-2deg)}"
    "45%{transform:scale(1.05,.94) rotate(2deg)}70%{transform:scale(.95,1.1) rotate(-1deg)}}"
    "@keyframes gl{0%,100%{opacity:.75}30%{opacity:1}55%{opacity:.62}80%{opacity:.92}}"
    ".fl{animation:fl 1.7s ease-in-out infinite}.gl{animation:gl 2.6s ease-in-out infinite}"
)
FLAME_PATH = "M0,-26C-9,-14 -8,-3 0,0C8,-3 9,-14 0,-26Z"
FLAME_CORE = "M0,-15C-4,-8 -4,-2 0,-1C4,-2 4,-8 0,-15Z"

FLAME_COLORS = {
    "gold": ("#ffd27a", "#fff3cf", "#e8b86a"),
    "rose": ("#f09aa0", "#ffe3e0", "#c9656f"),
    "sage": ("#a9d6a0", "#ecfbe2", "#71a06a"),
}


def flame(x, y, scale=1.0, color="gold", delay=0.0, glow=46):
    outer, core, halo = FLAME_COLORS[color]
    return (
        f'<g transform="translate({n(x)} {n(y)}) scale({n(scale)})">'
        f'<circle cy="-12" r="{glow}" fill="url(#halo-{color})" class="gl" style="animation-delay:-{n(delay)}s"/>'
        f'<g class="b fl" style="animation-delay:-{n(delay)}s"><path d="{FLAME_PATH}" fill="{outer}"/>'
        f'<path d="{FLAME_CORE}" fill="{core}"/></g></g>'
    )


def flame_defs(*colors):
    return "".join(radial(f"halo-{c}", FLAME_COLORS[c][2], 0.6) for c in colors or ("gold",))


def candle_body(x, y, w, h, wax=PAPER_DIM):
    """Candle standing on y, with a couple of wax drips."""
    return (
        f'<rect x="{n(x - w / 2)}" y="{n(y - h)}" width="{w}" height="{h}" rx="2" fill="{wax}"/>'
        f'<path d="M{n(x - w / 2)},{n(y - h)}h{w}v{n(h * .3)}q-2,5 -4,0v-{n(h * .12)}q-2,-3 -3,0v{n(h * .25)}q-2,4 -4,0v-{n(h * .3)}z" fill="#fff" opacity=".22"/>'
        f'<rect x="{n(x + w / 2 - w * .3)}" y="{n(y - h)}" width="{n(w * .3)}" height="{h}" fill="#3a2418" opacity=".25"/>'
        f'<path d="M{n(x)},{n(y - h)}v-5" stroke="#2a1a12" stroke-width="1.6"/>'
    )


def moon(cx, cy, r, phase, lit=PAPER, dark="#1c2136"):
    """phase: 0 new, 0.25 first quarter, 0.5 full, 0.75 last quarter."""
    k = math.cos(2 * math.pi * phase)            # +1 new ... -1 full
    waxing = phase < 0.5
    outer = 1 if waxing else 0                   # lit limb on the right when waxing
    bulge = abs(k) * r
    inner = (0 if k > 0 else 1) if waxing else (1 if k > 0 else 0)
    crescent = (f"M{n(cx)},{n(cy - r)}A{r},{r} 0 0 {outer} {n(cx)},{n(cy + r)}"
                f"A{n(bulge)},{r} 0 0 {inner} {n(cx)},{n(cy - r)}Z")
    craters = "".join(
        f'<circle cx="{n(cx + dx * r)}" cy="{n(cy + dy * r)}" r="{n(cr * r)}"/>'
        for dx, dy, cr in [(-.35, -.3, .2), (.25, -.45, .12), (.38, .15, .22), (-.2, .35, .16), (.05, .02, .09), (-.6, .1, .1)])
    uid = f"m{int(cx)}{int(cy)}"
    return (
        f'<clipPath id="{uid}"><path d="{crescent}"/></clipPath>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dark}"/>'
        f'<path d="{crescent}" fill="{lit}"/>'
        f'<g clip-path="url(#{uid})" fill="#c9b994" opacity=".45">{craters}</g>'
    )


CAT_CSS = (
    "@keyframes tail{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(13deg)}}"
    "@keyframes ear{0%,91%,96%,100%{transform:rotate(0)}93%{transform:rotate(-14deg)}}"
    "@keyframes peek{0%,70%{opacity:0}71%,77%{opacity:1}77.6%{opacity:0}78.2%,84%{opacity:1}85%,100%{opacity:0}}"
)


def cat(x, y, scale=1.0, fur="#0a0709", rim="#8d98c4"):
    """Seen from behind on a ledge. Every now and then it looks back at you."""
    body = ("M-24,0C-33,-16 -29,-40 -16,-52C-22,-58 -23,-70 -17,-78L-19,-95L-6,-86C-2,-88 3,-88 7,-86"
            "L20,-95L18,-78C24,-70 23,-58 17,-52C30,-40 34,-16 25,0Z")
    return (
        f'<g transform="translate({n(x)} {n(y)}) scale({n(scale)})">'
        f'<path d="M20,-6C40,-2 46,14 38,30C33,41 43,50 52,44" fill="none" stroke="{fur}" stroke-width="8.5" stroke-linecap="round" '
        f'style="transform-origin:20px -6px;animation:tail 4.6s ease-in-out infinite"/>'
        f'<path d="{body}" fill="{fur}"/>'
        f'<path d="M-24,-2C-33,-16 -29,-40 -16,-52C-22,-58 -23,-70 -17,-78L-19,-95L-6,-86" fill="none" stroke="{rim}" stroke-width="1.6" opacity=".75"/>'
        f'<path d="M7,-86L20,-95L18,-78Z" fill="{fur}" style="transform-origin:12px -82px;animation:ear 7s infinite"/>'
        f'<g fill="{FLAME}" opacity="0" style="animation:peek 11s infinite">'
        f'<ellipse cx="-7" cy="-69" rx="3.6" ry="4.4"/><ellipse cx="8" cy="-69" rx="3.6" ry="4.4"/>'
        f'<g fill="{INK}"><ellipse cx="-7" cy="-69" rx="1" ry="3.8"/><ellipse cx="8" cy="-69" rx="1" ry="3.8"/></g></g></g>'
    )


def stars(rng, count, x0, y0, x1, y1, twinkle=0.5):
    still, out = [], []
    for _ in range(count):
        x, y, r = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(.5, 1.7)
        if rng.random() < twinkle:
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" style="animation:tw {rng.uniform(2.4, 6):.1f}s -{rng.uniform(0, 6):.1f}s infinite"/>')
        else:
            still.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" opacity="{rng.uniform(.3, .8):.1f}"/>')
    return f'<g fill="{PAPER}">{"".join(still + out)}</g>'


STAR_CSS = "@keyframes tw{0%,100%{opacity:.95}50%{opacity:.12}}"


def frame(w, h, accent=WINE_DARK, glint=14):
    """Dark leather panel with gold tooling and a light that runs along the edge."""
    defs = linear("bg", [(0, INK), (.55, "#160c0e"), (1, accent)], x2=.6)
    css = "@keyframes run{to{stroke-dashoffset:-100}}"
    corner = "M0,22V8Q0,0 8,0H22M5,17V9Q5,5 9,5H17"
    corners = "".join(
        f'<path d="{corner}" transform="translate({x} {y}) scale({sx} {sy})"/>'
        for x, y, sx, sy in [(14, 14, 1, 1), (w - 14, 14, -1, 1), (14, h - 14, 1, -1), (w - 14, h - 14, -1, -1)])
    body = (
        f'<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>'
        f'<rect x="7" y="7" width="{w - 14}" height="{h - 14}" rx="9" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".38"/>'
        f'<rect x="7" y="7" width="{w - 14}" height="{h - 14}" rx="9" fill="none" stroke="{FLAME}" stroke-width="1.8" '
        f'stroke-linecap="round" pathLength="100" stroke-dasharray="5 95" style="animation:run {glint}s linear infinite"/>'
        f'<g fill="none" stroke="{GOLD}" stroke-opacity=".8" stroke-width="1.3">{corners}</g>'
    )
    return body, css, defs


def fleuron(x, y, width=120):
    return (
        f'<g transform="translate({n(x)} {n(y)})" stroke="{GOLD_DEEP}" fill="none">'
        f'<path d="M{-width / 2},0H-14M14,0H{width / 2}" stroke-opacity=".7"/>'
        f'<path d="M0,-6L5,0L0,6L-5,0Z" fill="{GOLD}" stroke="none"/>'
        f'<circle cx="-10" r="1.5" fill="{WINE}" stroke="none"/><circle cx="10" r="1.5" fill="{WINE}" stroke="none"/></g>'
    )
