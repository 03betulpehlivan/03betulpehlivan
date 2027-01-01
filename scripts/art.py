"""Shared drawing helpers: the colours of the banner, the card shell, keyframes."""
from html import escape

INK, NIGHT, WINE_DARK, WINE = "#0b0807", "#10131f", "#2a1216", "#75464b"
GOLD, GOLD_DEEP, CANDLE, FLAME = "#c6a56b", "#b8975a", "#e8b86a", "#ffd27a"
PAPER, PAPER_DIM, MUTED, MOSS, SAGE = "#f3e9d7", "#d9c9a8", "#b3a187", "#71836a", "#9fae96"

SERIF = "'Cormorant Garamond',Georgia,'Times New Roman',serif"


def n(value):
    """Compact number for SVG attributes."""
    return f"{value:.2f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)


def svg(w, h, label, body, css="", defs=""):
    label = escape(label)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
        f"<title>{label}</title><defs>{defs}</defs>"
        f"<style>text{{font-family:{SERIF}}}.o{{transform-box:fill-box;transform-origin:center}}"
        f".b{{transform-box:fill-box;transform-origin:center bottom}}{css}"
        f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n"
    )


def text(x, y, content, size=16, fill=PAPER_DIM, anchor="start", extra=""):
    return (f'<text x="{n(x)}" y="{n(y)}" font-size="{n(size)}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{escape(str(content))}</text>')


def caps(x, y, content, size=13, fill=GOLD_DEEP, anchor="start", spacing=4):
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


def stars(rng, count, w, h):
    out = []
    for _ in range(count):
        x, y, r = rng.uniform(20, w - 20), rng.uniform(20, h - 20), rng.uniform(.5, 1.5)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" style="animation:tw {rng.uniform(2.4, 6):.1f}s -{rng.uniform(0, 6):.1f}s infinite"/>')
    return f'<g fill="{PAPER}" opacity=".8">{"".join(out)}</g>'


STAR_CSS = "@keyframes tw{0%,100%{opacity:.9}50%{opacity:.12}}"


def frame(w, h, accent=WINE_DARK, glint=14):
    """Night sky in a thin gold line, and a light that slowly runs along it. Returns (body, css, defs)."""
    line = f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="2" fill="none"'
    body = (f'<rect width="{w}" height="{h}" rx="4" fill="url(#bg)"/>{line} stroke="{GOLD}" stroke-opacity=".4"/>'
            f'{line} stroke="{FLAME}" stroke-width="1.6" stroke-linecap="round" pathLength="100" stroke-dasharray="5 95" style="animation:run {glint}s linear infinite"/>')
    return body, "@keyframes run{to{stroke-dashoffset:-100}}", linear("bg", [(0, INK), (.55, "#160c0e"), (1, accent)], x2=.6)
