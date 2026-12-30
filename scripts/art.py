"""Shared drawing helpers for the project cards: palette, SVG shell, pixel pieces, keyframes."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

# Ash, bone, ember and blood: the same colours the night scenes are dithered with.
INK, SLATE_DARK, SLATE, SLATE_LIGHT, ASH = "#070709", "#0e1114", "#1b2126", "#343d42", "#606c6c"
STONE, BONE = "#9ea69b", "#dcd8c6"
RUST_DARK, RUST, COPPER, EMBER, GLOW = "#3a180e", "#6e2e14", "#b36124", "#e6a554", "#fbe2a6"
BLOOD_DARK, BLOOD = "#3a0f0d", "#8c1f18"

SERIF = "'Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"
PIXELS = json.loads(Path(__file__).with_name("pixels.json").read_text(encoding="utf-8"))


def n(value):
    """Compact number for SVG attributes."""
    return f"{value:.2f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)


def svg(w, h, label, body, css="", defs=""):
    label = escape(label, {'"': "&quot;"})
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
        f"<title>{label}</title><defs>{defs}</defs>"
        f"<style>text{{font-family:{SERIF}}}.o{{transform-box:fill-box;transform-origin:center}}"
        f".b{{transform-box:fill-box;transform-origin:center bottom}}{css}"
        f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n"
    )


def pixels(key, x, y, scale=2):
    """A finished pixel title from pixels.json."""
    return f'<g transform="translate({n(x)} {n(y)}) scale({scale})" shape-rendering="crispEdges">{PIXELS[key]["art"]}</g>'


def dither(id_, level, color):
    """An 8 x 8 ordered-dither tile: the share of filled pixels is level/16."""
    order = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]
    dots = "".join(f"M{i % 4 * 2},{i // 4 * 2}h2v2h-2z" for i, rank in enumerate(order) if rank < level)
    return f'<pattern id="{id_}" width="8" height="8" patternUnits="userSpaceOnUse"><path d="{dots}" fill="{color}"/></pattern>'


def wall(w, h, cx):
    """Damp stone, with a weak pool of lantern light behind the picture. Returns (body, defs)."""
    defs = (dither("dust", 2, SLATE) + dither("dots", 8, "#fff") + f'<mask id="grain"><rect width="{w}" height="{h}" fill="url(#dots)"/></mask>'
            + f'<radialGradient id="pool"><stop offset="0" stop-color="{RUST}" stop-opacity=".62"/><stop offset=".45" stop-color="{RUST_DARK}" stop-opacity=".62"/>'
            f'<stop offset="1" stop-color="{RUST_DARK}" stop-opacity="0"/></radialGradient>')
    joints = "".join(f"M0,{y}H{w}" + "".join(f"M{x},{y}v46" for x in range(54 + (y // 46 % 2) * 54, w, 108)) for y in range(0, h, 46))
    body = (f'<g shape-rendering="crispEdges"><rect width="{w}" height="{h}" fill="{INK}"/><rect x="10" y="10" width="{w - 20}" height="{h - 20}" fill="url(#dust)"/>'
            + f'<g mask="url(#grain)"><ellipse cx="{cx}" cy="{h / 2:.0f}" rx="380" ry="230" fill="url(#pool)"/></g>'
            + f'<path d="{joints}" stroke="{INK}" stroke-width="4" fill="none"/>'
            f'<rect x="9" y="9" width="{w - 18}" height="{h - 18}" fill="none" stroke="{SLATE_LIGHT}" stroke-width="2"/><rect x="13" y="13" width="{w - 26}" height="{h - 26}" fill="none" stroke="{SLATE_DARK}" stroke-width="2"/></g>')
    return body, defs


def text(x, y, content, size=16, fill=STONE, anchor="start", extra=""):
    return (f'<text x="{n(x)}" y="{n(y)}" font-size="{n(size)}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{escape(str(content))}</text>')


def caps(x, y, content, size=13, fill=ASH, anchor="start", spacing=4):
    return text(x, y, content, size, fill, anchor, f'letter-spacing="{spacing}"')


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
