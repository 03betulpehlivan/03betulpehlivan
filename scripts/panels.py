"""Panels that change over time: almanac, language flasks, visitors' candles. Plus divider and footer."""
import math
import random

from art import *
from cards import pretty_date
from texts import MOTTOS

W = 1000


def almanac(today, moon_info, commits, motto_index):
    h = 306
    shell, css, defs = frame(W, h, "#1a1830", 17)
    latin, english = MOTTOS[motto_index]
    size = min(38, 250 / (lettering_width(f"motto.{motto_index}", 1000) / 1000))
    rows = ""
    for i, (repo, date) in enumerate(commits[:4]):
        y = 122 + i * 40
        name = repo if len(repo) <= 27 else repo[:26] + "…"
        rows += (f'<g class="row" style="animation-delay:{.3 + i * .25:.2f}s"><path d="M372,{y - 5}l4,-5l4,5l-4,5z" fill="{GOLD}"/>{text(390, y, name, 16.5, PAPER)}'
                 f'{text(390, y + 17, pretty_date(date), 12.5, SAGE)}</g>')
    css += STAR_CSS + (
        "@keyframes halo{0%,100%{transform:scale(1);opacity:.7}50%{transform:scale(1.12);opacity:1}}@keyframes row{from{opacity:0;transform:translateX(-14px)}}"
        ".row{animation:row 1s ease-out both}@keyframes orbit{to{transform:rotate(360deg)}}@keyframes tick{0%,100%{transform:rotate(-16deg)}50%{transform:rotate(16deg)}}")
    defs += radial("mg", "#dfe4ff", .5)
    dial = "".join(f'<path d="M0,-88V-{82 if a % 45 else 78}" transform="rotate({a})"/>' for a in range(0, 360, 15))
    body = (
        f'{shell}{stars(random.Random(12), 34, 24, 24, 316, 280)}'
        f'<g transform="translate(170 138)"><circle r="104" fill="url(#mg)" class="o" style="animation:halo 7s ease-in-out infinite"/>'
        f'<g stroke="{GOLD_DEEP}" stroke-opacity=".7" style="animation:orbit 120s linear infinite">{dial}<circle r="90" fill="none"/><circle cy="-90" r="4" fill="{FLAME}" stroke="none"/></g></g>{moon(170, 138, 58, moon_info["phase"])}'
        f'{lettering("phase.%d" % moon_info["index"], 170, 264, 32, PAPER, "middle")}{text(170, 285, "%d%% lit tonight" % moon_info["lit"], 13.5, SAGE, "middle")}'
        f'<path d="M340,40V266M660,40V266" stroke="{GOLD_DEEP}" stroke-opacity=".32"/>'
        f'{lettering("title.ink", 372, 78, 38, GOLD)}{rows}'
        f'<g transform="translate(822 56)" style="transform-origin:822px 40px"><g style="animation:tick 4s ease-in-out infinite;transform-origin:0 -18px"><path d="M0,-18V26" stroke="{GOLD_DEEP}" stroke-width="1.5"/><circle cy="33" r="8" fill="{GOLD}"/><circle cy="33" r="3.5" fill="{INK}"/></g></g>'
        f'{caps(822, 134, "MOTTO OF THE DAY", 12.5, GOLD_DEEP, "middle", 3)}'
        f'{lettering(f"motto.{motto_index}", 822, 184, size, PAPER, "middle")}{fleuron(822, 206, 150)}'
        f'{text(822, 236, english, 16, PAPER_DIM, "middle", "font-style=" + chr(34) + "italic" + chr(34))}{text(822, 268, pretty_date(today), 13, SAGE, "middle")}'
    )
    ink = ", ".join(f"{r} ({pretty_date(d)})" for r, d in commits[:4])
    return svg(W, h, f"Library almanac for {pretty_date(today)}. Moon: {moon_info['name']}, {moon_info['lit']}% lit. Latest work: {ink}. Motto: {latin}, {english}.", body, css, defs)


LIQUIDS = {
    "Python": ("#4f8fc0", "#a9d5f2"), "C#": ("#7c5cb8", "#cdb9f0"), "Dart": ("#2fa39a", "#a5ebe2"), "Kotlin": ("#c4577f", "#f6bcd0"),
    "JavaScript": ("#d2a63a", "#ffe9a6"), "C++": ("#b4574a", "#f3b9ab"), "TypeScript": ("#3f6fc0", "#b5cff5"), "Java": ("#b8743a", "#f0cba4"),
}
SPARE = [("#5f9a62", "#c6eec2"), ("#b4574a", "#f3b9ab"), ("#8a8f9e", "#dfe3ee")]


def flasks(languages):
    """One flask per language. The level follows the share of code (square-root scale, so small ones stay visible)."""
    h = 330
    shell, css, defs = frame(W, h, "#1d2a1f", 15)
    css += ("@keyframes wave{to{transform:translateX(-80px)}}@keyframes bub{0%{transform:translateY(0) scale(.4);opacity:0}15%{opacity:.95}90%{opacity:.8}100%{transform:translateY(var(--u)) scale(1.1);opacity:0}}"
            "@keyframes steam{0%{transform:translate(0,0) scale(.6);opacity:0}25%{opacity:.4}100%{transform:translate(8px,-46px) scale(1.7);opacity:0}}@keyframes slosh{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}")
    rng, out = random.Random(9), ""
    top = max(share for _, share in languages)
    step = 940 / len(languages)
    glass = "M-15,-96V-52C-15,-40 -52,-22 -52,14C-52,44 -30,56 0,56C30,56 52,44 52,14C52,-22 15,-40 15,-52V-96Z"
    for i, (name, share) in enumerate(languages):
        color, light = LIQUIDS.get(name, SPARE[i % 3])
        cx, level = 30 + step * (i + .5), 20 + 66 * math.sqrt(share / top)
        surface = 54 - level
        wave = f"M-120,{surface:.0f}" + "".join(f"q10,-5 20,0t20,0" for _ in range(7)) + "V70H-120Z"
        defs += f'<clipPath id="f{i}"><path d="{glass}"/></clipPath>' + linear(f"q{i}", [(0, light), (.35, color), (1, color)]) + radial(f"g{i}", color, .38) + radial(f"s{i}", light, .9)
        bubbles = "".join(
            f'<circle cx="{rng.randint(-30, 30)}" cy="46" r="{rng.uniform(2, 4.6):.1f}" fill="{light}" opacity="0" style="--u:-{level - 8:.0f}px;animation:bub {rng.uniform(2.4, 4.8):.1f}s -{rng.uniform(0, 4):.1f}s linear infinite"/>' for _ in range(6))
        steam = "".join(f'<circle cx="{rng.randint(-5, 5)}" cy="-104" r="11" fill="url(#s{i})" opacity="0" style="transform-box:fill-box;transform-origin:center;animation:steam {4 + j}s -{j * 1.6:.1f}s ease-out infinite"/>' for j in range(3))
        label = "under 1%" if share < .01 else f"{share * 100:.0f}%"
        out += (
            f'<g transform="translate({cx:.0f} 176)">{steam}<ellipse cy="60" rx="60" ry="9" fill="#000" opacity=".4"/><ellipse cy="16" rx="86" ry="80" fill="url(#g{i})"/>'
            f'<g style="transform-origin:0 56px;animation:slosh {4 + i * .3:.1f}s ease-in-out infinite"><path d="{glass}" fill="#dfe8f5" fill-opacity=".07"/>'
            f'<g clip-path="url(#f{i})"><path d="{wave}" fill="{color}" opacity=".55" transform="translate(12 -3)" style="animation:wave {5 + i * .4:.1f}s linear infinite reverse"/><path d="{wave}" fill="url(#q{i})" opacity=".93" style="animation:wave {3.4 + i * .3:.1f}s linear infinite"/>{bubbles}</g>'
            f'<path d="{glass}" fill="none" stroke="#e8eef8" stroke-opacity=".65" stroke-width="2"/><path d="M-38,4C-36,-8 -24,-20 -14,-28M-9,-88V-58" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round" fill="none"/>'
            f'<rect x="-20" y="-102" width="40" height="8" rx="4" fill="#e8eef8" fill-opacity=".55"/></g>'
            f'{text(0, 90, name, 19, PAPER, "middle")}{text(0, 111, label, 15, SAGE, "middle")}</g>')
    listing = ", ".join(f"{a} {'under 1%' if b < .01 else str(round(b * 100)) + '%'}" for a, b in languages)
    body = (f'{shell}{lettering("title.flasks", 500, 56, 40, GOLD, "middle")}<rect x="30" y="234" width="940" height="9" rx="3" fill="#4a2f1f"/><path d="M30,234.500H970" stroke="{GOLD_DEEP}" stroke-opacity=".6"/>{out}'
            + text(500, 311, "Measured from the code in my own public repositories. Notebooks and markup are left out.", 12.5, SAGE, "middle", 'font-style="italic"'))
    return svg(W, h, f"Languages in my public repositories: {listing}.", body, css, defs)


SLOTS = 11


def candles(guests):
    """The altar of visitors' candles; the newest visitors are kept burning."""
    h = 326
    shell, css, defs = frame(W, h, "#2a1216", 13)
    css += FLAME_CSS + ("@keyframes smoke{0%{transform:translate(0,0) scale(.5);opacity:0}25%{opacity:.6}100%{transform:translate(9px,-52px) scale(1.8);opacity:0}}"
                        "@keyframes hint{0%,100%{opacity:.35}50%{opacity:1}}")
    defs += flame_defs("gold", "rose", "sage") + radial("puff", "#d9d0c2", 1) + linear("stone", [(0, "#4a3a30"), (.2, "#2e211b"), (1, "#150d0a")])
    recent, rng, out, front = guests[-SLOTS:], random.Random(31), "", ""
    order = sorted(range(SLOTS), key=lambda i: abs(i - SLOTS // 2) - (.1 if i > SLOTS // 2 else 0))  # fill from the centre
    for rank, slot in enumerate(order):
        x, tall = 80 + slot * 84, 62 + rng.randint(0, 46)
        base = 232 - (6 if slot % 2 else 0)
        guest = recent[::-1][rank] if rank < len(recent) else None
        out += f'<ellipse cx="{x}" cy="{base + 1}" rx="21" ry="5" fill="{GOLD_DEEP}"/>' + candle_body(x, base, 24, tall, PAPER_DIM if guest else "#8d8069")
        if guest:
            out += flame(x, base - tall - 5, 1.25, guest["flame"], rank * .43, 48)
            name = guest["user"] if len(guest["user"]) <= 12 else guest["user"][:11] + "…"
            front += text(x, 262 + (16 if slot % 2 else 0), name, 13.5, PAPER, "middle")
        else:
            out += f'<circle cx="{x}" cy="{base - tall - 8}" r="8" fill="url(#puff)" opacity="0" class="o" style="animation:smoke {4 + rank % 3}s -{rank * .7:.1f}s ease-out infinite"/>'
    if guests:
        total = len(guests)
        line = f"{total} candle{'s' if total != 1 else ''} lit so far. The newest visitors stand in the middle."
    else:
        line = "The candles are waiting for their first visitor. Will it be you?"
    body = (
        f'{shell}{lettering("title.candles", 500, 60, 42, GOLD, "middle")}<rect x="26" y="238" width="948" height="54" rx="4" fill="url(#stone)"/><path d="M26,238.500H974" stroke="{GOLD}" stroke-opacity=".6"/>{out}{front}'
        f'<g style="animation:hint 4s ease-in-out infinite">{text(500, 312, line, 13.5, "#d8c08c", "middle", "font-style=" + chr(34) + "italic" + chr(34))}</g>'
    )
    names = ", ".join(g["user"] for g in reversed(recent)) or "none yet"
    return svg(W, h, f"Candles lit by visitors: {names}.", body, css, defs)


def candle_button(flame_name):
    """A button that is itself a small burning candle."""
    w, h, (outer, _, halo) = 264, 84, FLAME_COLORS[flame_name]
    body = (
        f'<rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{h / 2 - 1.5}" fill="#160d0d" stroke="{halo}" stroke-width="2"/>'
        f'<g clip-path="url(#pill)">{flame(48, 42, 1, flame_name, .3, 44)}</g>{candle_body(48, 68, 15, 22)}'
        f'{text(82, 50, f"{flame_name.capitalize()} flame", 24, outer)}'
    )
    defs = flame_defs(flame_name) + f'<clipPath id="pill"><rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="{h / 2 - 2}"/></clipPath>'
    return svg(w, h, f"Light a {flame_name} candle", body, FLAME_CSS, defs)


def divider():
    css = ("@keyframes go{0%{transform:translateX(0);opacity:0}12%,88%{opacity:1}100%{transform:translateX(640px);opacity:0}}"
           "@keyframes turn{0%,60%{transform:rotate(0)}80%,100%{transform:rotate(180deg)}}@keyframes tw{0%,100%{opacity:1}50%{opacity:.3}}")
    vine = lambda s: (f'<g transform="scale({s} 1)" fill="none" stroke="{GOLD}"><path d="M26,0C60,-15 88,15 122,0S184,-9 214,0H330" stroke="url(#v)" stroke-width="1.4"/>'
                      f'<path d="M58,-5C64,-15 76,-16 82,-13C76,-6 68,-2 58,-5ZM96,5C102,15 114,16 120,13C114,6 106,2 96,5ZM146,-5C152,-13 162,-14 168,-11C162,-5 155,-2 146,-5Z" fill="{MOSS}" stroke="none"/>'
                      f'<circle cx="88" cy="-7" r="2.2" fill="{WINE}" stroke="none"/><circle cx="134" cy="7" r="2" fill="{WINE}" stroke="none"/><circle cx="216" cy="-6" r="1.7" fill="{GOLD}" stroke="none"/></g>')
    body = (f'<g transform="translate(500 28)">{vine(1)}{vine(-1)}<g class="o" style="animation:turn 8s ease-in-out infinite"><path d="M0,-15L4.5,-4.500L15,0L4.5,4.500L0,15L-4.5,4.500L-15,0L-4.5,-4.500Z" fill="{GOLD}"/>'
            f'<circle r="3" fill="#2a1216"/></g><g transform="translate(-320 0)"><g style="animation:go 6s ease-in-out infinite"><circle r="9" fill="url(#spark)"/><circle r="2.2" fill="{FLAME}"/></g></g></g>')
    defs = radial("spark", FLAME, .8) + f'<linearGradient id="v" gradientUnits="userSpaceOnUse" x1="26" y1="0" x2="330" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
    return svg(1000, 56, "Ornamental divider", body, css, defs)


def footer():
    """The town at closing time. The cat has fallen asleep by the last candle."""
    h, rng = 230, random.Random(17)
    css = FLAME_CSS + STAR_CSS + (
        "@keyframes breathe{0%,100%{transform:scale(1,1)}50%{transform:scale(1.02,1.07)}}@keyframes zed{0%{transform:translate(0,0) scale(.5);opacity:0}20%{opacity:.9}100%{transform:translate(26px,-54px) scale(1.25);opacity:0}}"
        "@keyframes smoke{0%{transform:translate(0,0) scale(.5);opacity:0}25%{opacity:.4}100%{transform:translate(16px,-44px) scale(2);opacity:0}}"
        "@keyframes tailtip{0%,80%,100%{transform:rotate(0)}88%{transform:rotate(-12deg)}94%{transform:rotate(6deg)}}")
    town = ("M0,230V170H40V146L52,112L64,146V170H112V152H134V170H196V138L212,92L228,138V170H286V156H316V170H372V144L386,108L400,144V170H452V160H560V170H604V150H634V170H690V140L706,96L722,140V170H790V152H816V170H872V146L884,114L896,146V170H948V156H1000V230Z")
    windows = "".join(f'<rect x="{x}" y="{y}" width="4" height="8" rx="2" style="animation:tw {rng.uniform(5, 13):.1f}s -{rng.uniform(0, 9):.1f}s infinite"/>'
                      for x, y in [(50, 152), (90, 182), (120, 162), (160, 184), (210, 144), (210, 170), (250, 186), (300, 166), (340, 186), (384, 150), (420, 184), (616, 160), (650, 186), (704, 146), (704, 172), (750, 184), (802, 162), (840, 186), (882, 152), (920, 184), (970, 166)])
    smoke = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="url(#puff)" opacity="0" class="o" style="animation:smoke {5 + j}s -{j * 2}s ease-out infinite"/>' for x, y in [(123, 148), (625, 146), (803, 148)] for j in range(3))
    sleeper = (
        f'<g transform="translate(566 181)"><g class="b" style="animation:breathe 3.800s ease-in-out infinite"><path d="M-44,0C-50,-20 -30,-37 -4,-37C24,-37 44,-22 42,0Z" fill="#0a0709"/><path d="M-41,-13C-34,-29 -18,-36.5 -4,-36.500C12,-36.5 26,-31 34,-22" fill="none" stroke="#c08a4e" stroke-width="1.5"/></g>'
        f'<path d="M-52,0C-60,-9 -56,-21 -47,-24L-46,-34L-37,-27C-33,-28 -30,-28 -27,-26L-18,-32L-19,-20C-14,-12 -17,-3 -24,0Z" fill="#0a0709"/><path d="M-46,-11q3.5,3.5 7,0M-32,-11q3.5,3.5 7,0" stroke="#c08a4e" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
        f'<path d="M38,-5C52,-3 50,3 30,2C8,1 -10,4 -22,0" stroke="#0a0709" stroke-width="8" stroke-linecap="round" fill="none" style="transform-origin:38px -5px;animation:tailtip 9s infinite"/></g>'
        + "".join(f'<text x="516" y="146" font-size="18" fill="{PAPER_DIM}" font-style="italic" opacity="0" class="o" style="animation:zed 5.400s {j * 1.8:.1f}s ease-out infinite both">z</text>' for j in range(3)))
    body = (
        f'<g clip-path="url(#r)"><rect width="1000" height="{h}" fill="url(#night)"/>{stars(rng, 60, 10, 8, 990, 120)}{smoke}<path d="{town}" fill="#0b0810"/><g fill="{CANDLE}">{windows}</g>'
        f'<rect x="436" y="181" width="190" height="49" fill="#2a1a14"/><rect x="428" y="176" width="206" height="9" rx="2" fill="url(#shelf)"/><path d="M428,176.500H634" stroke="{GOLD}" stroke-opacity=".8"/>'
        f'<path d="M448,176h40l-5,-7h-30z" fill="{GOLD_DEEP}"/>{candle_body(468, 170, 15, 40)}{flame(468, 125, 1.1, "gold", .3, 74)}{sleeper}'
        f'{lettering("title.finis", 531, 214, 30, GOLD, "middle")}<rect x="1" y="1" width="998" height="{h - 2}" rx="14" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".45" stroke-width="1.5"/></g>'
    )
    defs = (flame_defs("gold") + radial("puff", "#b9b0c8", .9) + linear("night", [(0, "#0a0c18"), (.55, "#201a35"), (1, "#54303f")]) + linear("shelf", [(0, "#6b4a30"), (1, "#2a1710")])
            + f'<clipPath id="r"><rect width="1000" height="{h}" rx="14"/></clipPath>')
    return svg(1000, h, "Finis coronat opus: the end crowns the work. The cat has fallen asleep beside the last candle.", body, css, defs)
