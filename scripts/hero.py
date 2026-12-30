"""The opening scene: a library at night, under tonight's real moon."""
import random

from art import *

W, H = 1200, 620
WIN = "M300,548V262Q300,112 600,34Q900,112 900,262V548Z"
BOOKS = ["#4a2328", "#5e2f34", "#75464b", "#2f3d33", "#3f5145", "#56664f", "#283044", "#394260",
         "#6b5130", "#8a6c3e", "#3a2a22", "#54392b", "#241a1c"]


def bookshelves(rng, x0, x1, rows):
    by_color, bands, shine, boards, props = {}, [], [], [], []
    for row, base in enumerate(rows):
        x = x0
        gap = rng.choice([0.25, 0.6]) if row in (1, 3) else None
        while x < x1 - 8:
            if gap and (x - x0) / (x1 - x0) > gap:
                props.append((row, x + 26, base))
                x, gap = x + 54, None
                continue
            w = min(rng.choice([9, 11, 13, 15, 18, 21]), x1 - x)
            h = rng.randint(66, 98)
            by_color.setdefault(rng.choice(BOOKS), []).append(f"M{x:.0f},{base}v-{h}h{w:.0f}v{h}z")
            shine.append(f"M{x + 1.5:.1f},{base}v-{h}")
            if rng.random() < .75:
                t = rng.randint(8, 16)
                bands.append(f"M{x + 2:.0f},{base - h + t}h{w - 4:.0f}M{x + 2:.0f},{base - t}h{w - 4:.0f}")
            if w >= 15 and rng.random() < .5:
                bands.append(f"M{x + w / 2:.1f},{base - h / 2 - 9:.0f}l3,6l-3,6l-3,-6z")
            x += w + rng.choice([.6, .6, 1, 2])
        boards.append(f'<rect x="{x0 - 12}" y="{base}" width="{x1 - x0 + 24}" height="11" fill="url(#wood)"/>'
                      f'<path d="M{x0 - 12},{base + .5}h{x1 - x0 + 24}" stroke="{GOLD_DEEP}" stroke-opacity=".45"/>')
    art = "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())
    art += f'<path d="{"".join(bands)}" stroke="{GOLD}" stroke-opacity=".6" stroke-width="1.2" fill="none"/>'
    art += f'<path d="{"".join(shine)}" stroke="#fff" stroke-opacity=".09" stroke-width="1.6"/>'
    return art + "".join(boards), props


def wandering_book(x, base, color, name, delay):
    """A book that slides off the shelf by itself, glows, and returns."""
    css = keyframes(name, [(0, "transform:translateY(0)"), (6, "transform:translateY(-15px)"),
                           (22, "transform:translateY(-15px)"), (28, "transform:translateY(0)"), (100, "transform:translateY(0)")])
    css += keyframes(name + "g", [(0, "opacity:0"), (6, "opacity:.9"), (22, "opacity:.9"), (28, "opacity:0"), (100, "opacity:0")])
    art = (
        f'<ellipse cx="{x + 11}" cy="{base - 48}" rx="46" ry="70" fill="url(#halo-gold)" opacity="0" style="animation:{name}g 16s {delay}s infinite"/>'
        f'<g style="animation:{name} 16s {delay}s ease-in-out infinite"><rect x="{x}" y="{base - 96}" width="22" height="96" rx="1.5" fill="{color}"/>'
        f'<path d="M{x + 3},{base - 84}h16M{x + 3},{base - 78}h16M{x + 3},{base - 14}h16M{x + 11},{base - 60}l5,11l-5,11l-5,-11z" '
        f'stroke="{FLAME}" stroke-width="1.4" fill="none"/></g>'
    )
    return art, css


def owl(x, y):
    return (
        f'<g transform="translate({x} {y})"><path d="M-17,0C-24,-22 -20,-46 -14,-56L-15,-66L-6,-59Q0,-61 6,-59L15,-66L14,-56C20,-46 24,-22 17,0Z" fill="#6a5038"/>'
        f'<path d="M-9,-4C-13,-18 -10,-30 0,-33C10,-30 13,-18 9,-4Z" fill="#b79a6c"/>'
        f'<path d="M-6,-24q3,4 6,0q3,4 6,0M-7,-17q3.5,4 7,0q3.5,4 7,0M-6,-10q3,4 6,0q3,4 6,0" stroke="#6a5038" fill="none" stroke-width="1.4"/>'
        f'<g style="animation:owl 9s ease-in-out infinite;transform-origin:0 -46px"><circle cx="-7" cy="-47" r="8" fill="#d9c9a8"/><circle cx="7" cy="-47" r="8" fill="#d9c9a8"/>'
        f'<circle cx="-7" cy="-47" r="5" fill="{FLAME}"/><circle cx="7" cy="-47" r="5" fill="{FLAME}"/>'
        f'<circle cx="-7" cy="-47" r="2.6" fill="{INK}"/><circle cx="7" cy="-47" r="2.6" fill="{INK}"/>'
        f'<g fill="#6a5038" class="o" style="animation:blink 5.3s infinite"><circle cx="-7" cy="-47" r="8.3"/><circle cx="7" cy="-47" r="8.3"/></g>'
        f'<path d="M0,-45l-3,3l3,6l3,-6z" fill="{GOLD}"/></g></g>'
    )


def hourglass(x, y):
    return (
        f'<g transform="translate({x} {y})"><path d="M-14,-58H14M-14,-2H14" stroke="{GOLD}" stroke-width="4.5" stroke-linecap="round"/>'
        f'<path d="M-10,-56C-10,-38 -2,-36 -2,-30C-2,-24 -10,-22 -10,-4H10C10,-22 2,-24 2,-30C2,-36 10,-38 10,-56Z" fill="#cfd8ea" fill-opacity=".16" stroke="{PAPER_DIM}" stroke-opacity=".7"/>'
        f'<path d="M-7,-46C-6,-39 -1,-36 0,-32C1,-36 6,-39 7,-46Z" fill="{CANDLE}" style="transform-origin:0 -32px;animation:sandup 18s linear infinite"/>'
        f'<path d="M-9,-5Q0,-20 9,-5Z" fill="{CANDLE}" style="transform-origin:0 -5px;animation:sanddn 18s linear infinite"/>'
        f'<path d="M0,-32V-6" stroke="{CANDLE}" stroke-width="1.2" stroke-dasharray="2 2" style="animation:pour .5s linear infinite"/></g>'
    )


def skyline():
    """Far town, near town, and the twin spires of Szeged in between."""
    far = ("M290,560V470H330V455L338,440L346,455V470H380V448H392V470H430V462L440,436L450,462V470H520V458H540V470H640"
           "V452L648,428L656,452V470H700V460H716V470H760V446L770,418L780,446V470H830V458H850V470H910V560Z")
    spire = lambda x: (f"M{x - 13},560V446H{x - 11}V424H{x - 9}L{x},352L{x + 9},424H{x + 11}V446H{x + 13}V560Z")
    church = spire(438) + spire(502) + "M451,560V462L470,440L489,462V560Z"
    crosses = "M438,352V338M433,343H443M502,352V338M497,343H507"
    near = ("M290,560V512H318V498L330,480L342,498V512H372V520H402V500H424V560H516V506H548V516H590V500L600,474L610,500V516H660V506H684V516H716"
            "V488L730,452L744,488V516H790V504H812V516H846V494L858,472L870,494V516H910V560Z")
    rng, windows = random.Random(5), []
    for x, y in [(330, 506), (384, 530), (410, 512), (532, 518), (560, 530), (600, 512), (672, 518), (730, 500), (730, 524),
                 (770, 530), (800, 516), (858, 506), (824, 530), (700, 530), (345, 528), (438, 440), (502, 440), (470, 478)]:
        style = f'style="animation:tw {rng.uniform(5, 12):.1f}s -{rng.uniform(0, 9):.1f}s infinite"' if rng.random() < .55 else ""
        windows.append(f'<rect x="{x - 2}" y="{y}" width="4" height="7" rx="2" {style}/>')
    return (f'<path d="{far}" fill="#2b2640"/><path d="{church}" fill="#1c1830"/><path d="{crosses}" stroke="#1c1830" stroke-width="2.2"/>'
            f'<circle cx="470" cy="466" r="7" fill="none" stroke="{CANDLE}" stroke-opacity=".7" stroke-width="1.4"/>'
            f'<ellipse cx="480" cy="520" rx="260" ry="26" fill="url(#mist)" style="animation:mist 24s ease-in-out infinite alternate"/>'
            f'<path d="{near}" fill="#0f0c18"/><g fill="{CANDLE}">{"".join(windows)}</g>'
            f'<ellipse cx="720" cy="545" rx="280" ry="22" fill="url(#mist)" style="animation:mist 18s ease-in-out -7s infinite alternate-reverse"/>')


def weather(season, rng):
    """Snow in winter, petals in spring, fireflies in summer, leaves in autumn."""
    out = []
    if season == "summer":
        css = "@keyframes fly{0%{transform:translate(0,0);opacity:0}20%{opacity:1}50%{transform:translate(26px,-34px);opacity:.3}75%{opacity:1}100%{transform:translate(-12px,-70px);opacity:0}}"
        for _ in range(20):
            out.append(f'<circle cx="{rng.randint(320, 880)}" cy="{rng.randint(400, 540)}" r="{rng.uniform(1.6, 2.8):.1f}" fill="{FLAME}" '
                       f'style="animation:fly {rng.uniform(5, 10):.1f}s -{rng.uniform(0, 10):.1f}s infinite"/>')
        return "".join(out), css
    css = ("@keyframes fall{0%{transform:translate(0,-20px) rotate(0)}25%{transform:translate(22px,120px) rotate(80deg)}"
           "50%{transform:translate(-8px,260px) rotate(170deg)}75%{transform:translate(20px,400px) rotate(260deg)}100%{transform:translate(0,540px) rotate(350deg)}}")
    count = {"winter": 46, "spring": 24, "autumn": 20}[season]
    for i in range(count):
        x, dur = rng.randint(290, 900), rng.uniform(9, 19)
        style = f'style="animation:fall {dur:.1f}s -{rng.uniform(0, dur):.1f}s linear infinite"'
        if season == "winter":
            item = f'<circle r="{rng.uniform(1, 2.9):.1f}" fill="#eef1ff" opacity="{rng.uniform(.45, .95):.2f}"/>'
        elif season == "spring":
            item = f'<path d="M0,-5C4,-3 4,3 0,5C-4,3 -4,-3 0,-5Z" fill="{rng.choice(["#e9b7bd", "#f3d6d6", "#cf8f98"])}" opacity=".9"/>'
        else:
            item = f'<path d="M0,-7C5,-3 5,3 0,8C-5,3 -5,-3 0,-7ZM0,-7V10" fill="{rng.choice(["#b5652f", "#c6a56b", "#8a3b32"])}" stroke="#4a2318" stroke-width=".500"/>'
        out.append(f'<g transform="translate({x} 40)"><g {style}>{item}</g></g>')
    return "".join(out), css


def constellation(points, links, name, delay):
    line = "".join(f"M{points[a][0]},{points[a][1]}L{points[b][0]},{points[b][1]}" for a, b in links)
    css = keyframes(name, [(0, "stroke-dashoffset:1"), (22, "stroke-dashoffset:0"), (72, "stroke-dashoffset:0;opacity:.75"),
                           (84, "stroke-dashoffset:0;opacity:0"), (100, "stroke-dashoffset:1;opacity:0")])
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="2.3"/>' for x, y in points)
    return (f'<path d="{line}" pathLength="1" stroke-dasharray="1 1" fill="none" stroke="{PAPER}" stroke-width="1" opacity=".75" '
            f'style="animation:{name} 14s {delay}s ease-in-out infinite both"/><g fill="{PAPER}">{dots}</g>'), css


def floating_candle(x, y, s, i):
    return (f'<g transform="translate({x} {y}) scale({s})"><g style="animation:bob {4.6 + i * .5:.1f}s -{i * 1.3:.1f}s ease-in-out infinite">'
            f'{candle_body(0, 46, 13, 46)}<path d="M-6,46l3,7l3,-3l3,6l3,-10z" fill="{PAPER_DIM}"/>{flame(0, -4, 1, "gold", i * .37, 58)}</g></g>')


def name_art():
    # Each letter is first drawn as a gold pen line, then filled with ink.
    css = ("@keyframes pen{0%{stroke-dashoffset:1;stroke-opacity:1;fill-opacity:0}62%{stroke-dashoffset:0;stroke-opacity:1;fill-opacity:0}"
           "100%{stroke-dashoffset:0;stroke-opacity:0;fill-opacity:1}}"
           ".nm path{stroke-dasharray:1 1;animation:pen 2.3s ease-out both}")
    attrs = lambda i: f'pathLength="1" style="animation-delay:{.5 + i * .17:.2f}s"'
    size = 122
    shadow = lettering("name", 602, 376, size, "#05060c", "middle", None, 'opacity=".55" class="in" style="animation-delay:2.2s"')
    art = lettering("name", 600, 373, size, PAPER, "middle", attrs, f'class="nm" stroke="{FLAME}" stroke-width="9" stroke-opacity="0"')
    return shadow + art, css


def spellbook():
    """An open book on the ledge, with ideas rising from its pages."""
    rng, css, out = random.Random(11), "", []
    css += ("@keyframes rise{0%{transform:translate(0,0) scale(.5) rotate(0);opacity:0}12%{opacity:1}70%{opacity:.8}"
            "100%{transform:translate(var(--d),-84px) scale(1.1) rotate(var(--r));opacity:0}}")
    marks = ["λ", "∑", "{ }", "π", "∂", "01", "∞", "</>", "σ", "∫", "μ", "f(x)", "∇", "#"]
    for i, mark in enumerate(marks):
        out.append(f'<text x="{rng.randint(566, 634)}" y="{rng.randint(528, 540)}" text-anchor="middle" font-size="{rng.randint(14, 20)}" class="o" '
                   f'style="--d:{rng.randint(-70, 70)}px;--r:{rng.randint(-40, 40)}deg;animation:rise 9s -{i * 9 / len(marks):.2f}s linear infinite" opacity="0">{escape(mark)}</text>')
    book = (
        '<ellipse cx="600" cy="540" rx="120" ry="46" fill="url(#halo-gold)" class="gl"/>'
        f'<path d="M600,566C578,554 548,552 520,558V546C548,540 580,543 600,556C620,543 652,540 680,546V558C652,552 622,554 600,566Z" fill="#5e2f34"/>'
        f'<path d="M600,558C580,545 550,542 524,547V538C552,532 584,536 600,550C616,536 648,532 676,538V547C650,542 620,545 600,558Z" fill="{PAPER}"/>'
        f'<path d="M600,550C584,536 552,532 524,538" fill="none" stroke="{GOLD}" stroke-width=".8"/>'
        f'<path d="M540,541Q568,539 590,550M610,550Q632,539 660,541" stroke="#a08a62" stroke-width="1.2" fill="none" opacity=".7"/>'
    )
    return f'<g fill="{FLAME}">{"".join(out)}</g>{book}', css


def render(phase, season, phase_label):
    rng = random.Random(2026)
    left, lp = bookshelves(rng, 24, 262, [136, 262, 388, 514])
    right, rp = bookshelves(rng, 938, 1176, [136, 262, 388, 514])
    props = "".join([owl(lp[0][1], lp[0][2]), hourglass(lp[1][1], lp[1][2]),
                     globe(rp[0][1], rp[0][2]), brass_candle(rp[1][1], rp[1][2])])
    b1, c1 = wandering_book(120, 136, "#7a2e36", "wa", 3)
    b2, c2 = wandering_book(1068, 388, "#2f4d58", "wb", 9)
    b3, c3 = wandering_book(70, 514, "#4d5f3a", "wc", 14)
    snow, csnow = weather(season, random.Random(7))
    dipper, cd = constellation([(362, 236), (392, 214), (414, 219), (441, 214), (449, 240), (489, 232), (484, 200)],
                               [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)], "cda", 2)
    cassio, cc = constellation([(556, 142), (577, 166), (601, 150), (622, 174), (645, 146)],
                               [(0, 1), (1, 2), (2, 3), (3, 4)], "cdb", 8)
    title, ct = name_art()
    book, cb = spellbook()

    css = STAR_CSS + FLAME_CSS + CAT_CSS + csnow + cd + cc + ct + cb + c1 + c2 + c3 + (
        "@keyframes shoot{0%{transform:translate(0,0);opacity:0}1.5%{opacity:1}7%{transform:translate(-330px,150px);opacity:0}100%{transform:translate(-330px,150px);opacity:0}}"
        "@keyframes halo{0%,100%{transform:scale(1);opacity:.75}50%{transform:scale(1.14);opacity:1}}"
        "@keyframes mist{from{transform:translateX(-60px)}to{transform:translateX(70px)}}"
        "@keyframes bob{0%,100%{transform:translateY(-6px)}50%{transform:translateY(8px)}}"
        "@keyframes owl{0%,30%,100%{transform:rotate(0)}38%,60%{transform:rotate(13deg)}68%,88%{transform:rotate(-9deg)}}"
        "@keyframes blink{0%,93%,100%{transform:scaleY(0)}95.5%,96.5%{transform:scaleY(1)}}"
        "@keyframes sandup{from{transform:scale(1)}to{transform:scale(.25)}}@keyframes sanddn{from{transform:scale(1,.35)}to{transform:scale(1,1.5)}}"
        "@keyframes pour{to{stroke-dashoffset:-4}}@keyframes spin{to{transform:translateX(-46px)}}"
        "@keyframes beam{0%,100%{opacity:.5}50%{opacity:.85}}"
        "@keyframes mote{0%{transform:translate(0,0);opacity:0}30%{opacity:.8}100%{transform:translate(-40px,-120px);opacity:0}}"
        "@keyframes in{from{opacity:0;transform:translateY(8px)}}"
        ".in{animation:in 1.6s ease-out both}"
    )
    defs = (
        flame_defs("gold") + radial("mg", "#dfe4ff", .55) + radial("mist", "#8f86a8", .42)
        + linear("wall", [(0, "#0d0908"), (.6, "#1a0d10"), (1, "#241014")])
        + linear("sky", [(0, "#070a17"), (.45, "#151c39"), (.8, "#3b2d4e"), (1, "#6a4150")])
        + linear("wood", [(0, "#4a2f1f"), (1, "#22140d")]) + linear("ledge", [(0, "#6b4a30"), (.25, "#3b2519"), (1, "#170d09")])
        + linear("ray", [(0, "#cdd6ff", .2), (1, "#cdd6ff", 0)]) + linear("tail", [(0, "#fff"), (1, "#fff", 0)], 1, 0)
        + linear("shade", [(0, "#05060c", 0), (.35, "#05060c", .5), (.75, "#05060c", .5), (1, "#05060c", 0)])
        + f'<clipPath id="win"><path d="{WIN}"/></clipPath><clipPath id="card"><rect width="{W}" height="{H}" rx="16"/></clipPath>'
    )
    motes = "".join(
        f'<circle cx="{rng.randint(290, 900)}" cy="{rng.randint(420, 610)}" r="{rng.uniform(1, 2.1):.1f}" style="animation:mote {rng.uniform(8, 15):.1f}s -{rng.uniform(0, 14):.1f}s linear infinite"/>'
        for _ in range(16))
    panes = "M300,262H900M300,404H900M450,548V92M750,548V92M600,548V34"
    # textLength keeps the line inside the window whatever serif the visitor has.
    role = text(600, 449, "COMPUTER ENGINEERING · DATA · MACHINE LEARNING", 15.5, "#c9d3bf", "middle", 'textLength="530"')
    body = (
        f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="url(#wall)"/>'
        # window
        f'<g clip-path="url(#win)"><rect x="290" y="20" width="620" height="540" fill="url(#sky)"/>{stars(random.Random(3), 95, 300, 50, 900, 420, .42)}'
        f'{dipper}{cassio}<circle cx="752" cy="188" r="104" fill="url(#mg)" class="o" style="animation:halo 7s ease-in-out infinite"/>{moon(752, 188, 42, phase)}'
        f'<g stroke="url(#tail)" stroke-width="2.4" stroke-linecap="round">'
        f'<path d="M850,96l74,-33.6" style="animation:shoot 11s 2s infinite" opacity="0"/><path d="M700,70l60,-27.3" style="animation:shoot 17s 7s infinite" opacity="0"/></g>'
        f'{skyline()}{snow}</g>'
        f'<path d="{panes}" stroke="#0d0a12" stroke-width="2.2" opacity=".3" clip-path="url(#win)"/>'
        f'<path d="{WIN}" fill="none" stroke="#1d110d" stroke-width="20"/><path d="{WIN}" fill="none" stroke="{GOLD_DEEP}" stroke-width="2.2"/>'
        f'<path d="M288,548V260Q288,102 600,21Q912,102 912,260V548" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".45"/>'
        f'<g transform="translate(600 21)"><circle r="11" fill="#1d110d" stroke="{GOLD}"/><path d="M0,-7L2,-2L7,0L2,2L0,7L-2,2L-7,0L-2,-2Z" fill="{GOLD}"/></g>'
        # shelves
        f'<rect x="0" y="0" width="280" height="620" fill="#0a0605"/><rect x="920" y="0" width="280" height="620" fill="#0a0605"/>{b1}{b2}{b3}{left}{right}{props}'
        f'<path d="M0,0h12v620h-12zM268,0h12v620h-12zM920,0h12v620h-12zM1188,0h12v620h-12z" fill="url(#wood)"/>'
        f'<path d="M280,0V620M920,0V620" stroke="{GOLD_DEEP}" stroke-opacity=".5"/>'
        f'<rect x="12" y="525" width="256" height="95" fill="#1b0f0b"/><rect x="932" y="525" width="256" height="95" fill="#1b0f0b"/>'
        f'<g fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".45"><rect x="26" y="542" width="106" height="62" rx="3"/><rect x="146" y="542" width="106" height="62" rx="3"/>'
        f'<rect x="948" y="542" width="106" height="62" rx="3"/><rect x="1068" y="542" width="106" height="62" rx="3"/></g>'
        # ledge and moonlight
        f'<rect x="280" y="556" width="640" height="64" fill="#140b0a"/><rect x="272" y="550" width="656" height="16" rx="3" fill="url(#ledge)"/><path d="M272,551H928" stroke="{GOLD}" stroke-opacity=".7"/>'
        f'<path d="M752,188L540,620H300L690,240Z" fill="url(#ray)" style="animation:beam 8s ease-in-out infinite"/>'
        f'<g fill="{CANDLE}">{motes}</g>'
        f'<rect x="300" y="262" width="600" height="200" fill="url(#shade)"/>'
        # words
        f'<g class="in" style="animation-delay:.2s">{caps(604, 224, "EX LIBRIS", 19, GOLD, "middle", 10)}</g>{title}'
        f'<g class="in" style="animation-delay:3.4s">{fleuron(600, 418, 340)}</g>'
        f'<g class="in" style="animation-delay:3.7s">{role}</g>'
        f'{book}{cat(830, 552, .92)}'
        f'<g class="in" style="animation-delay:4.2s">{lettering("title.aspera", 600, 604, 34, GOLD, "middle")}</g>'
        f'{floating_candle(326, 128, .95, 0)}{floating_candle(884, 92, .85, 1)}{floating_candle(246, 40, .7, 2)}{floating_candle(962, 210, .8, 3)}{floating_candle(290, 330, .72, 4)}{floating_candle(918, 372, .78, 5)}'
        f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="15" fill="none" stroke="{GOLD_DEEP}" stroke-opacity=".55" stroke-width="2"/></g>'
    )
    return svg(W, H, f"Betül Pehlivan. A library at night: bookshelves, floating candles, a cat on the window ledge, and tonight's moon ({phase_label}).", body, css, defs)


def globe(x, y):
    land = "M-20,-6q8,-9 15,-2t9,8q-6,6 -14,2zM12,2q8,-8 14,0t-4,9zM26,-6q8,-9 15,-2t9,8q-6,6 -14,2zM58,2q8,-8 14,0t-4,9z"
    return (f'<g transform="translate({x} {y})"><path d="M-14,0H14M0,0V-10" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
            f'<clipPath id="gl"><circle cy="-34" r="20"/></clipPath><circle cy="-34" r="20" fill="#33506a"/>'
            f'<g clip-path="url(#gl)"><g transform="translate(0 -36)"><path d="{land}" fill="{MOSS}" style="animation:spin 12s linear infinite"/></g></g>'
            f'<path d="M-15,-20A20,20 0 0 0 15,-20" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="5"/>'
            f'<path d="M-9,-57A25,25 0 1 0 9,-11" fill="none" stroke="{GOLD}" stroke-width="2.2"/></g>')


def brass_candle(x, y):
    """A stub of candle in a brass holder."""
    return (f'<g transform="translate({x} {y})"><path d="M-17,-3Q0,5 17,-3L13,0H-13Z" fill="{GOLD}"/><path d="M-17,-4H17" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="21" cy="-9" r="5" fill="none" stroke="{GOLD}" stroke-width="2.2"/>{candle_body(0, -5, 14, 32)}{flame(0, -41, .9, "gold", .8, 60)}</g>')
