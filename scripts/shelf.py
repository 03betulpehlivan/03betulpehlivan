"""The clickable shelf (one image per book) and the writing quill."""
from art import *

W, H = 150, 430
VOLUMES = [
    # key, numeral, title drawing, leather, dark leather, height, foil
    ("breast", "I", "title.breast2", "#7a3742", "#451c25", 340, FLAME),
    ("eudi", "II", "title.eudi1", "#33466f", "#1a2440", 318, "#d8dff2"),
    ("gold", "III", "title.gold2", "#8a6a2f", "#4a3614", 352, "#ffe7ae"),
    ("wedsync", "IV", "title.wedsync", "#8d6068", "#4d2f36", 306, "#ffe3e0"),
    ("roastify", "V", "title.roastify", "#8a3f22", "#46190c", 330, FLAME),
    ("turing", "VI", "title.turing", "#44584a", "#222f27", 314, "#dbeccb"),
]
CYCLE = 15


def emblem(key, c):
    line = f'fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    return {
        "breast": f'<g {line}><circle r="17"/><circle cx="-5" cy="-4" r="4.5"/><circle cx="6" cy="4" r="5.5"/><circle cx="6" cy="-8" r="2.2"/><circle cx="-6" cy="8" r="2.8"/></g>',
        "eudi": "".join(f'<path fill="{c}" transform="rotate({a}) translate(0 -17)" d="M0,-3.600L1,-1L3.6,-1L1.5,.7L2.3,3.400L0,1.800L-2.3,3.400L-1.5,.7L-3.6,-1L-1,-1Z"/>' for a in range(0, 360, 30))
                + f'<rect x="-8" y="-5.5" width="16" height="11" rx="2" {line}/><path d="M-5,2h5" {line}/>',
        "gold": f'<g {line}><circle r="17"/><path d="M0,-21V-14M0,14V21M-21,0H-14M14,0H21"/></g><path fill="{c}" d="M8,-10L3,2L-8,10L-3,-2Z"/>',
        "wedsync": f'<g {line}><circle cx="-6" cy="3" r="11"/><circle cx="7" cy="3" r="11"/></g><path fill="{c}" d="M0,-12C-5,-18 -10,-11 0,-5C10,-11 5,-18 0,-12Z"/>',
        "roastify": f'<path fill="{c}" d="M0,-21C4,-10 15,-6 12,7C10,16 3,18 0,18C-5,18 -13,14 -12,4C-11,-3 -6,-5 -6,-11C-2,-9 -1,-6 -1,-3C2,-8 2,-15 0,-21Z"/>',
        "turing": f'<g {line}><rect x="-22" y="-7" width="44" height="15" rx="1.5"/><path d="M-7.5,-7V8M7.5,-7V8M0,-10L-5,-17H5Z"/></g>'
                  f'<path d="M-16.5,-3h3v7h-3zM13.5,-3h3v7h-3z" fill="{c}"/>',
    }[key]


def alcove():
    return (
        f'<rect width="{W}" height="{H}" fill="#0c0706"/><rect width="{W}" height="{H}" fill="url(#deep)"/>'
        f'<rect width="{W}" height="16" fill="url(#top)"/><path d="M0,16.500H{W}" stroke="{GOLD_DEEP}" stroke-opacity=".5"/>'
        f'<rect y="396" width="{W}" height="34" fill="url(#board)"/><path d="M0,396.500H{W}" stroke="{GOLD}" stroke-opacity=".75"/><path d="M0,418.500H{W}" stroke="{GOLD_DEEP}" stroke-opacity=".3"/>'
    )


SHELF_DEFS = (linear("deep", [(0, "#000", .5), (.5, "#2a1510", .35), (1, "#3b2014", .5)]) + linear("top", [(0, "#4a2f1f"), (1, "#22140d")])
              + linear("board", [(0, "#6b4a30"), (.2, "#452c1c"), (1, "#1b0f0a")]))


def book(position):
    key, numeral, title, leather, dark, height, foil = VOLUMES[position]
    w, x, top, delay = 118, 16, 396 - height, position * CYCLE / 6
    css = (
        "@keyframes pull{0%,16%,100%{transform:translateY(0)}4%,11%{transform:translateY(-20px)}}"
        "@keyframes aura{0%,17%,100%{opacity:.12}4%,11%{opacity:1}}"
        f"@keyframes foil{{0%,2%{{transform:translateX(0)}}13%,100%{{transform:translateX({W * 2 + 60}px)}}}}"
        f".p{{animation:pull {CYCLE}s {delay}s ease-in-out infinite both}}.a{{animation:aura {CYCLE}s {delay}s ease-in-out infinite both}}"
        f".s{{animation:foil {CYCLE}s {delay}s ease-in-out infinite both}}"
    )
    defs = SHELF_DEFS + radial("aura", foil, .5) + linear("hide", [(0, dark), (.18, leather), (.5, leather), (.86, dark), (1, "#0d0605")], 1, 0) + linear(
        "sheen", [(0, "#fff", 0), (.5, "#fff", .42), (1, "#fff", 0)], 1, 0)
    ribs = "".join(
        f'<rect x="{x - 2}" y="{y}" width="{w + 4}" height="9" rx="3" fill="{dark}"/><path d="M{x},{y + 2}h{w}" stroke="#fff" stroke-opacity=".16"/>'
        f'<path d="M{x + 3},{y - 4}h{w - 6}M{x + 3},{y + 13}h{w - 6}" stroke="{foil}" stroke-opacity=".75" stroke-width="1.1"/>'
        for y in (top + 22, top + 88, 396 - 74, 396 - 26))
    space = (396 - 74) - (top + 100)
    size = min(50, 0.9 * space / (lettering_width(title, 1000) / 1000))
    mid_y = top + 100 + space / 2
    shape_ = f"M{x},396V{top + 9}Q{x},{top} {x + 11},{top}H{x + w - 11}Q{x + w},{top} {x + w},{top + 9}V396Z"
    defs += f'<clipPath id="hidec"><path d="{shape_}"/></clipPath>'
    body = (
        alcove()
        + f'<ellipse class="a" cx="75" cy="{396 - height / 2}" rx="110" ry="{height * .62:.0f}" fill="url(#aura)" opacity=".12"/>'
        + f'<g class="p"><path d="{shape_}" fill="url(#hide)"/>{ribs}'
        + f'<g transform="translate(75 {top + 61})">{emblem(key, foil)}</g>'
        + f'<g transform="translate({75 + size * .16:.1f} {mid_y:.1f}) rotate(-90)">{lettering(title, 0, 0, size, foil, "middle")}</g>'
        + text(75, 396 - 38, numeral, 23, foil, "middle", 'letter-spacing="2"')
        + f'<g clip-path="url(#hidec)"><rect class="s" x="-60" y="{top - 20}" width="46" height="{height + 60}" fill="url(#sheen)" transform="skewX(-12)"/></g></g>'
        + f'<path d="M0,396.500H{W}" stroke="{GOLD}" stroke-opacity=".75"/>'
    )
    names = ["Breast Cancer Histopathology", "EUDI Wallet Benchmark", "Altın Pusulası, the Gold Compass", "WedSync", "Roastify", "TuringLab"]
    return svg(W, H, f"Volume {numeral}: {names[position]}", body, css, defs)


def bookend(side):
    css = FLAME_CSS + CAT_CSS + "@keyframes curl{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(9deg)}}"
    if side == "left":
        prop = (f'<path d="M36,396h78l-8,-13h-62z" fill="{GOLD_DEEP}"/><path d="M36,395.500h78" stroke="{FLAME}" stroke-opacity=".5"/>'
                f'{candle_body(75, 384, 30, 150)}{flame(75, 230, 1.75, "gold", .4, 42)}'
                f'<g opacity=".9">{candle_body(116, 396, 15, 62, "#b99f77")}{flame(116, 330, .95, "gold", 1.1, 34)}</g>')
    else:
        prop = (f'<rect x="20" y="368" width="108" height="28" rx="2" fill="#2f3d33"/><path d="M28,368v28M120,368v28M40,382h68" stroke="{GOLD}" stroke-opacity=".6"/>'
                f'<rect x="28" y="344" width="96" height="24" rx="2" fill="#5e2f34"/><path d="M36,344v24M116,344v24M46,356h60" stroke="{GOLD}" stroke-opacity=".6"/>'
                f'<circle cx="75" cy="250" r="74" fill="url(#halo-gold)" opacity=".5"/>{cat(62, 345, 1.18, "#060404", "#c08a4e")}')
    label = "Candles at the end of the shelf" if side == "left" else "The library cat, sitting on two old books"
    return svg(W, H, label, alcove() + prop, css, SHELF_DEFS + flame_defs("gold"))


def quill():
    """Four sentences, written one after another by a feather pen."""
    w, h, size, slot = 1000, 96, 47, 6.5
    total, defs, rows, seen, frames = slot * 4, [], [], {}, []
    css = keyframes("ink", [(0, "opacity:0"), (.7, "opacity:1"), (45, "opacity:1"), (46, "opacity:0"), (100, "opacity:0")])
    css += keyframes("page", [(0, "opacity:1"), (22.5, "opacity:1"), (24.6, "opacity:0"), (99.9, "opacity:0"), (100, "opacity:1")])
    css += f".k use{{animation:ink {total}s linear infinite both}}"
    for q in range(4):
        run = lettering_run(f"quote.{q}")
        scale = size / 1000
        left = (w - run["w"] * scale) / 2
        step = 3.1 / len(run["run"])
        letters = []
        for i, (gx, p) in enumerate(run["run"]):
            if p not in seen:
                seen[p] = f"g{p}"
                defs.append(f'<path id="g{p}" d="{shape(p)}"/>')
            letters.append(f'<use xlink:href="#g{p}" x="{gx}" style="animation-delay:{q * slot + .5 + i * step:.2f}s"/>')
        rows.append(f'<g class="k" fill="{GOLD}" opacity="{int(q == 0)}" style="animation:page {total}s {q * slot}s linear infinite both" transform="translate({left:.1f} 62) scale({scale:.4f})">{"".join(letters)}</g>')
        t0, t1 = q * slot + .45, q * slot + .5 + 3.1
        frames.append((100 * t0 / total, f"transform:translate({left:.0f}px,58px)"))
        for j in range(1, 24):
            f = j / 23
            frames.append((100 * (t0 + (t1 - t0) * f) / total, f"transform:translate({left + run['w'] * scale * f:.0f}px,{58 + (-7 if j % 2 else 3)}px)"))
        frames.append((100 * (t1 + .5) / total, "transform:translate(936px,50px)"))
        frames.append((100 * (q * slot + slot - .25) / total, "transform:translate(936px,50px)"))
    css += keyframes("write", [(0, "transform:translate(936px,50px)")] + frames + [(100, "transform:translate(936px,50px)")])
    feather = (
        f'<g style="animation:write {total}s linear infinite" transform="translate(936 50)"><g transform="rotate(9)">'
        f'<path d="M0,0C5,-17 12,-34 27,-52C35,-60 46,-62 52,-60C53,-48 45,-34 33,-24C23,-15 12,-9 0,0Z" fill="{PAPER}"/>'
        f'<path d="M0,0C12,-20 28,-42 50,-59" stroke="{WINE}" stroke-width="1.4" fill="none"/>'
        f'<path d="M18,-27l12,1M24,-35l13,0M31,-43l12,-2M20,-30l1,-12M28,-39l2,-12" stroke="{GOLD_DEEP}" stroke-width=".9"/></g></g>'
    )
    well = (f'<path d="M914,92C908,76 916,70 922,68V62H952V68C958,70 966,76 960,92Z" fill="#1c2136" stroke="{GOLD_DEEP}" stroke-opacity=".8"/>'
            f'<rect x="919" y="57" width="36" height="7" rx="2.5" fill="{GOLD_DEEP}"/><path d="M919,75q-4,6 -2,12" stroke="#fff" stroke-opacity=".35" fill="none" stroke-width="2"/>')
    background = f'<rect width="{w}" height="{h}" rx="12" fill="#0f0a0a"/><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".3"/>'
    from texts import QUOTES
    return svg(w, h, "A quill writes: " + " ".join(QUOTES), background + "".join(rows) + feather + well, css, "".join(defs))
