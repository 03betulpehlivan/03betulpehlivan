"""Animated project cards. Every figure comes from the project's own repository."""
import math
import random

from art import *

W, H = 1000, 372
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def pretty_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def card(key, lines, stats, tags, scene, css, defs, label, flip=False):
    """Title, two lines, the numbers, and the animation. flip puts the picture on the left."""
    tx, sx = (560, 34) if flip else (46, 462)
    stone, stone_defs = wall(W, H, 290 if flip else 710)
    out, y = [stone], 48
    for part in (f"{key}.1", f"{key}.2"):
        if part in PIXELS:
            out.append(pixels(part, tx - 4, y))
            y += PIXELS[part]["h"] * 2 + 6
    y += 32
    for line in lines:
        out.append(text(tx, y, line, 18, BONE))
        y += 26
    x = tx
    for value, name in stats:
        out.append(text(x, 286, value, 27, EMBER))
        out.append(text(x, 307, name, 13.5, STONE))
        x += 396 / len(stats)
    out.append(f'<path d="M{tx},322h392" stroke="{ASH}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="2 4"/>')
    out.append(text(tx, 343, tags, 13.5, STONE))
    return svg(W, H, label, f'{"".join(out)}<g transform="translate({sx} 30)">{scene}</g>', css, stone_defs + defs)


# ------------------------------------------------------------- tissue

def breast():
    rng, cells, strands = random.Random(21), [], []
    clusters = [(95, 215, 52), (205, 120, 40)]
    for _ in range(230):
        x, y = rng.uniform(-30, 330), rng.uniform(-30, 330)
        dense = any(math.hypot(x - a, y - b) < r for a, b, r in clusters)
        if not dense and rng.random() < .45:
            continue
        r = rng.uniform(5.5, 9) if dense else rng.uniform(3, 5.2)
        color = rng.choice(["#3a1018", "#4a161f", "#2b0b12"]) if dense else rng.choice(["#6b2b30", "#7a3b3a", "#57262b"])
        cells.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.1f}" ry="{r * rng.uniform(.6, .95):.1f}" transform="rotate({rng.randint(0, 180)} {x:.0f} {y:.0f})" fill="{color}"/>')
    for a, b, r in clusters:
        for _ in range(26):
            t, d = rng.uniform(0, 6.283), r * math.sqrt(rng.random())
            cells.append(f'<circle cx="{a + d * math.cos(t):.0f}" cy="{b + d * math.sin(t):.0f}" r="{rng.uniform(5.5, 8.5):.1f}" fill="#360d15" fill-opacity=".9"/>')
    for i in range(9):
        y = i * 38 - 10
        strands.append(f"M-40,{y}C60,{y - 34} 140,{y + 40} 220,{y}S330,{y - 20} 350,{y + 8}")
    # A 4x4 patch grid is read one patch at a time, as the pipeline does.
    patches = []
    for i in range(16):
        c, r = i % 4, i // 4
        x, y = 44 + c * 53, 48 + r * 53
        hot = any(math.hypot(x + 26 - a, y + 26 - b) < rr + 14 for a, b, rr in clusters)
        patches.append(f'<rect x="{x}" y="{y}" width="53" height="53" fill="{BLOOD if hot else SLATE_DARK}" stroke="{BONE}" stroke-width="1.5" fill-opacity=".34" opacity="0" '
                       f'style="animation:patch 9.600s {i * .42:.2f}s infinite both"/>')
    css = ("@keyframes drift{from{transform:translate(-14px,-10px)}to{transform:translate(16px,14px)}}"
           "@keyframes patch{0%{opacity:0}1.5%{opacity:1}7%{opacity:.75}62%{opacity:.5}72%,100%{opacity:0}}"
           "@keyframes seal{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}@keyframes flow{to{stroke-dashoffset:-22}}")
    nodes, wires = [], []
    for i, (name, sub) in enumerate([("ViT", "global attention"), ("Swin", "shifted windows"), ("ConvNeXt", "texture")]):
        y = 62 + i * 94
        a, b = bezier((272, 156), (300, 156), (290, y), (316, y)), bezier((420, y), (446, y), (430, 156), (456, 156))
        wires += [f"M272,156C300,156 290,{y} 316,{y}", f"M420,{y}C446,{y} 430,156 452,156"]
        for j in range(2):
            css += travel(f"p{i}{j}", a + [(368, y)] + b, 0, 100, 5)
            nodes.append(f'<circle r="3.6" fill="{EMBER}" opacity="0" style="animation:p{i}{j} 3.600s {i * .4 + j * 1.8:.1f}s linear infinite both"/>')
        nodes.append(f'<rect x="314" y="{y - 25}" width="108" height="50" rx="8" fill="#0e1114" stroke="{STONE}" stroke-opacity=".8"/>'
                     + text(368, y - 2, name, 18, BONE, "middle") + text(368, y + 15, sub, 11.5, STONE, "middle"))
    scene = (
        f'<circle cx="150" cy="156" r="146" fill="url(#lensglow)"/><g clip-path="url(#lens)"><rect width="320" height="320" fill="#a97f6c"/>'
        f'<g style="animation:drift 14s ease-in-out infinite alternate"><path d="{"".join(strands)}" stroke="#c4a18a" stroke-width="11" fill="none" opacity=".75"/>{"".join(cells)}</g>'
        f'{"".join(patches)}<circle cx="150" cy="156" r="122" fill="url(#vig)"/></g>'
        f'<circle cx="150" cy="156" r="124" fill="none" stroke="#0e1114" stroke-width="13"/><circle cx="150" cy="156" r="130" fill="none" stroke="{STONE}" stroke-width="2.5"/>'
        f'<circle cx="150" cy="156" r="118" fill="none" stroke="{ASH}" stroke-width="1.5"/><circle cx="150" cy="156" r="124" fill="none" stroke="{STONE}" stroke-width="6" stroke-dasharray="1 11.98" stroke-opacity=".7"/>'
        f'<path d="M66,96A104,104 0 0 1 122,56" stroke="#fff" stroke-opacity=".4" stroke-width="6" stroke-linecap="round" fill="none"/>'
        f'<path d="{"".join(wires)}" fill="none" stroke="{ASH}" stroke-opacity=".6" stroke-width="1.5" stroke-dasharray="5 6" style="animation:flow 1.400s linear infinite"/>{"".join(nodes)}'
        f'<g class="o" style="animation:seal 3.600s ease-in-out infinite"><circle cx="480" cy="156" r="29" fill="#8c1f18"/><circle cx="480" cy="156" r="22" fill="none" stroke="#dcd8c6" stroke-opacity=".6"/>'
        f'{text(480, 161, "IDC", 15, BONE, "middle")}</g>{text(480, 204, "fusion", 13, STONE, "middle")}'
    )
    defs = ('<clipPath id="lens"><circle cx="150" cy="156" r="120"/></clipPath>' + radial("lensglow", COPPER, .22)
            + '<radialGradient id="vig"><stop offset=".6" stop-color="#070709" stop-opacity="0"/><stop offset="1" stop-color="#070709" stop-opacity=".7"/></radialGradient>')
    return card(
        "breast", ["Finds invasive carcinoma in tissue images by", "fusing three vision backbones into one decision."],
        [("91.46%", "test accuracy"), ("96.82%", "ROC-AUC"), ("4,974", "held-out images")],
        "Python · PyTorch · timm · RBF-SVM · Grad-CAM · Streamlit", scene, css, defs,
        "Breast Cancer Histopathology: a microscope scans tissue patch by patch while ViT, Swin and ConvNeXt features are fused. 91.46% test accuracy, 96.82% ROC-AUC on 4,974 held-out images.")


# ------------------------------------------------------------- wallet

def eudi():
    lanes = [("1 at a time", 145.23), ("100 at once", 29.66), ("500 at once", 434.04), ("1,000 at once", 706.78)]
    css, out = "@keyframes ring{to{transform:rotate(360deg)}}", []
    x0, x1 = 112, 392
    for i, (name, rate) in enumerate(lanes):
        y, best = 92 + i * 56, i == 3
        # Speed on screen is proportional to the measured throughput.
        duration = 640 / rate
        css += (f"@keyframes l{i}{{0%{{transform:translateX(0);opacity:0}}6%,92%{{opacity:1}}100%{{transform:translateX({x1 - x0 - 26}px);opacity:0}}}}")
        out.append(text(x0 - 12, y + 5, name, 14.5, BONE if best else STONE, "end"))
        out.append(f'<path d="M{x0},{y + 14}H{x1}" stroke="{ASH}" stroke-opacity=".4" stroke-dasharray="2 6"/>')
        for j in range(3):
            out.append(f'<g transform="translate({x0} {y - 10})"><g opacity="0" style="animation:l{i} {duration:.2f}s -{duration * j / 3:.2f}s linear infinite"><use xlink:href="#{"cardb" if best else "carda"}"/></g></g>')
        out.append(text(x1 + 14, y + 6, f"{rate:,.0f}", 25 if best else 21, EMBER if best else BONE) )
        out.append(text(x1 + 14 + (46 if best else 41), y + 6, "req/s", 12, STONE))
    ring = "".join(f'<path fill="{EMBER}" transform="rotate({a}) translate(0 -116)" d="M0,-10L2.9,-3L10,-3L4.3,1.500L6.5,9L0,4.600L-6.5,9L-4.3,1.500L-10,-3L-2.9,-3Z"/>' for a in range(0, 360, 30))
    scene = (
        f'<g transform="translate(252 174)"><circle r="170" fill="url(#eu)"/><g opacity=".34" style="animation:ring 90s linear infinite">{ring}</g></g>'
        + caps(252, 32, "CREDENTIALS ISSUED PER SECOND", 13.5, STONE, "middle", 3) + "".join(out)
        + text(252, 306, "Tokens move at speeds proportional to the measured rate.", 13, STONE, "middle", 'font-style="italic"')
    )
    token = lambda id_, fill, edge: (f'<g id="{id_}"><rect width="32" height="21" rx="3.5" fill="{fill}" stroke="{edge}"/><circle cx="8.5" cy="8" r="3.2" fill="{edge}"/>'
                                     f'<path d="M4,16q4.5,-6 9,0M17,7h10M17,11.500h10M17,16h6" stroke="{edge}" stroke-width="1.5" fill="none"/></g>')
    defs = radial("eu", COPPER, .16) + token("carda", "#1b2126", "#9ea69b") + token("cardb", "#6e2e14", "#fbe2a6")
    return card(
        "eudi", ["Measures the issuer's own logic under load,", "from one request at a time to a thousand at once."],
        [("707 /s", "peak issuance"), ("1.41 ms", "average at the peak"), ("4", "load levels")],
        "Kotlin · Coroutines · Docker · HAProxy · WalletCore", scene, css, defs,
        "EUDI Wallet Performance Benchmark: measured credential issuance, 145 requests per second one at a time, 30 with 100 at once, 434 with 500 at once and 707 with 1,000 at once.", flip=True)


# ------------------------------------------------------------- gold

def gold(live):
    days = live["days"]
    x0, x1, y0, y1 = 14, 352, 66, 268
    horizon = {h["days"]: h for h in live["horizons"]}
    lows = [d["lo"] for d in days] + [h["lo95"] for h in live["horizons"]]
    highs = [d["hi"] for d in days] + [h["hi95"] for h in live["horizons"]]
    lo, hi = min(lows), max(highs)
    px = lambda i: x0 + (x1 - x0) * i / (len(days) - 1)
    fx = lambda k: x1 + 20 * k
    py = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    band = "M" + "L".join(f"{px(i):.1f},{py(d['hi']):.1f}" for i, d in enumerate(days)) + "L" + "L".join(
        f"{px(i):.1f},{py(d['lo']):.1f}" for i, d in reversed(list(enumerate(days)))) + "Z"
    line = "M" + "L".join(f"{px(i):.1f},{py(d['close']):.1f}" for i, d in enumerate(days))
    last = py(live["close"])

    def cone(a, b):
        ks = sorted(horizon)
        up = "L".join(f"{fx(k):.1f},{py(horizon[k][b]):.1f}" for k in ks)
        down = "L".join(f"{fx(k):.1f},{py(horizon[k][a]):.1f}" for k in reversed(ks))
        return f"M{x1},{last:.1f}L{up}L{down}Z"

    grid = "".join(f'<path d="M{x0},{y0 + (y1 - y0) * g / 4:.0f}H{x1 + 104}" stroke="{ASH}" stroke-opacity=".13"/>' for g in range(5))
    ticks = "".join(f'<path d="M0,-37V-{31 if a % 90 else 27}" transform="rotate({a})"/>' for a in range(0, 360, 30))
    d1 = horizon[1]
    css = (
        "@keyframes draw{0%{stroke-dashoffset:1}32%,100%{stroke-dashoffset:0}}@keyframes cone{0%,30%{opacity:0;transform:scaleX(.1)}42%,100%{opacity:1;transform:scaleX(1)}}"
        "@keyframes needle{0%{transform:rotate(-60deg)}14%{transform:rotate(38deg)}26%{transform:rotate(-14deg)}38%{transform:rotate(22deg)}52%{transform:rotate(4deg)}70%{transform:rotate(16deg)}86%{transform:rotate(-8deg)}100%{transform:rotate(-60deg)}}"
        "@keyframes ping{0%{transform:scale(.4);opacity:.9}80%,100%{transform:scale(3.4);opacity:0}}@keyframes live{0%,100%{opacity:1}50%{opacity:.25}}"
        f".cone{{transform-origin:{x1}px {last:.0f}px;animation:cone 13s ease-out infinite}}"
    )
    scene = (
        f'{grid}<path d="{band}" fill="{STONE}" fill-opacity=".2"/><path class="cone" d="{cone("lo95", "hi95")}" fill="{COPPER}" fill-opacity=".2"/>'
        f'<path class="cone" d="{cone("lo80", "hi80")}" fill="{COPPER}" fill-opacity=".45"/>'
        f'<path d="M{x1},{y0 - 8}V{y1 + 6}" stroke="{ASH}" stroke-dasharray="3 5" stroke-opacity=".6"/>'
        f'<path d="{line}" fill="none" stroke="{BONE}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" style="animation:draw 13s ease-in-out infinite"/>'
        f'<circle cx="{x1}" cy="{last:.1f}" r="5" fill="none" stroke="{EMBER}" class="o" style="animation:ping 2.400s ease-out infinite"/><circle cx="{x1}" cy="{last:.1f}" r="4.6" fill="{EMBER}"/>'
        + text(x0, y1 + 28, pretty_date(days[0]["date"]), 12.5, STONE) + text(x1, y1 + 28, pretty_date(live["date"]), 12.5, STONE, "middle")
        + text(x1 + 100, y1 + 28, "+5 days", 12.5, STONE, "middle")
        + f'<circle cx="{x0 + 6}" cy="25" r="5" fill="{EMBER}" style="animation:live 1.800s infinite"/>' + caps(x0 + 20, 30, "UPDATED EVERY BUSINESS DAY", 12.5, STONE, spacing=2.4)
        + f'<g transform="translate(446 36)"><circle r="42" fill="#0e1114" stroke="{STONE}" stroke-width="2.5"/><circle r="37" fill="none" stroke="{ASH}" stroke-opacity=".6"/>'
        f'<g stroke="{STONE}" stroke-width="1.5">{ticks}</g><g style="animation:needle 13s ease-in-out infinite"><path d="M0,-27L5.5,0H-5.500Z" fill="{EMBER}"/><path d="M0,27L5.5,0H-5.500Z" fill="{BLOOD}"/></g><circle r="3.5" fill="{BONE}"/></g>'
    )
    return card(
        "gold", ["Forecasts the Turkish gram gold price and", "records every forecast before the result is known."],
        [(f'{d1["lo80"]:,.0f} – {d1["hi80"]:,.0f}', "next close in TL, 80% range"), (f'{live["held95"]} of {live["scored"]}', "live 95% ranges held")],
        "Python · ARIMA-GARCH · Chronos · not investment advice", scene, css, "",
        f'Altın Pusulası, the Gold Compass: last close {live["close"]:,.0f} TL per gram on {pretty_date(live["date"])}. 80% range for the next close: {d1["lo80"]:,.0f} to {d1["hi80"]:,.0f} TL. '
        f'{live["held95"]} of {live["scored"]} live 95% ranges held. Not investment advice.')


# ------------------------------------------------------------- wedding

def wedsync():
    rng = random.Random(8)
    size, module, cells = 21, 3.7, []
    finder = lambda r, c: any(a <= r < a + 7 and b <= c < b + 7 for a, b in [(0, 0), (0, 14), (14, 0)])
    for r in range(size):
        for c in range(size):
            if not finder(r, c) and rng.random() < .47:
                cells.append(f"M{c * module:.1f},{r * module:.1f}h{module}v{module}h-{module}z")
    for r, c in [(0, 0), (0, 14), (14, 0)]:
        x, y, m = c * module, r * module, module
        cells.append(f"M{x:.1f},{y:.1f}h{7 * m:.1f}v{7 * m:.1f}h-{7 * m:.1f}zM{x + m:.1f},{y + m:.1f}v{5 * m:.1f}h{5 * m:.1f}v-{5 * m:.1f}zM{x + 2 * m:.1f},{y + 2 * m:.1f}h{3 * m:.1f}v{3 * m:.1f}h-{3 * m:.1f}z")
    bulbs = []
    for i in range(17):
        x = 12 + i * 30
        sag = 16 + 26 * math.sin(math.pi * ((i % 8) / 8))
        color = EMBER
        bulbs.append(f'<g style="animation:bulb {2 + i % 5 * .5:.1f}s -{i * .37:.2f}s ease-in-out infinite"><circle cx="{x}" cy="{sag + 9:.0f}" r="13" fill="{color}" opacity=".2"/><circle cx="{x}" cy="{sag + 9:.0f}" r="4.6" fill="{color}"/></g>')
    wire = "M12,16Q132,68 252,16Q372,68 492,16"
    couple = (f'<circle cx="0" cy="-26" r="26" fill="{EMBER}" opacity=".5"/><path d="M-13,26V-2Q-13,-10 -7,-10Q-1,-10 -1,-2V26Z" fill="#070709"/><circle cx="-7" cy="-17" r="6" fill="#070709"/>'
              f'<path d="M7,-9C2,-8 3,4 -1,26H22C17,4 13,-8 7,-9Z" fill="{BONE}"/><circle cx="7" cy="-16" r="5.6" fill="#1b2126"/><path d="M9,-21C18,-14 19,2 20,14C13,4 10,-8 9,-21Z" fill="#fff" opacity=".55"/>')
    bouquet = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in [(-13, -10, 10, "#8c1f18"), (5, -18, 11, "#5a120d"), (17, -4, 9, "#8c1f18"), (0, -2, 10, "#a8281f"), (-9, 6, 8, "#5a120d"), (11, 8, 8, "#dcd8c6")]) + \
        f'<path d="M-6,14L-12,34M0,14V36M6,14L12,34" stroke="{ASH}" stroke-width="3.5"/><path d="M-9,20H9" stroke="{STONE}" stroke-width="4"/>'
    toast = (f'<g stroke="{BONE}" stroke-width="2" fill="{EMBER}"><path d="M-22,-20L-6,-24C-4,-8 -8,-2 -13,0C-20,-2 -24,-8 -22,-20Z" transform="rotate(8)"/><path d="M22,-20L6,-24C4,-8 8,-2 13,0C20,-2 24,-8 22,-20Z" transform="rotate(-8)"/>'
             f'<path d="M-13,1L-17,26M-24,27H-9M13,1L17,26M9,27H24" fill="none"/></g><path d="M0,-38V-30M-9,-36L-5,-30M9,-36L5,-30" stroke="{EMBER}" stroke-width="2.5"/>')
    photos = [(SLATE_LIGHT, couple), ("#241a16", bouquet), (RUST_DARK, toast)]
    path = bezier((118, 172), (150, 60), (210, 70), (322, 150), 14)
    css = (
        "@keyframes bulb{0%,100%{opacity:1}50%{opacity:.3}}@keyframes scan{0%,100%{transform:translateY(0)}50%{transform:translateY(78px)}}"
        "@keyframes slide{0%,8%{opacity:0;transform:scale(.8)}12%,38%{opacity:1;transform:scale(1)}43%,100%{opacity:0;transform:scale(1.06)}}"
        "@keyframes ok{0%,3%{transform:scale(0)}5%,9%{transform:scale(1.15)}12%,100%{transform:scale(0)}}"
    )
    css += travel("toss", path, 0, 10.5, 12)
    flying, slides, ok = "", "", ""
    for i, (color, art) in enumerate(photos):
        delay = i * 4
        slides += (f'<g transform="translate(325 158)"><g opacity="{1 if i == 0 else 0}" style="animation:slide 12s {delay}s infinite both"><rect x="-122" y="-74" width="244" height="148" fill="{color}"/>'
                   f'<g transform="scale(1.7)">{art}</g></g></g>')
        flying += (f'<g opacity="0" style="animation:toss 12s {delay}s linear infinite both"><g transform="rotate(-9)"><rect x="-21" y="-23" width="42" height="48" rx="2" fill="{BONE}"/><rect x="-17" y="-19" width="34" height="32" fill="{color}"/>'
                   f'<g transform="scale(.42) translate(0 -6)">{art}</g></g></g>')
        ok += (f'<g transform="translate(186 88)"><g transform="scale(0)" style="animation:ok 12s {delay}s infinite both"><circle r="16" fill="#6e2e14" stroke="{BONE}" stroke-width="2"/><path d="M-7,0L-2,6L8,-6" stroke="{BONE}" stroke-width="3.5" fill="none" stroke-linecap="round"/></g></g>')
    scene = (
        f'<path d="{wire}" stroke="#343d42" stroke-width="2" fill="none"/>{"".join(bulbs)}'
        f'<path d="M203,84H447V232H203Z" fill="url(#beam2)" transform="translate(0 0) scale(1)" opacity=".5"/><rect x="195" y="76" width="260" height="164" rx="5" fill="#070709" stroke="{STONE}" stroke-width="3"/>'
        f'<clipPath id="screen"><rect x="203" y="84" width="244" height="148"/></clipPath><g clip-path="url(#screen)">{slides}</g>'
        f'<path d="M325,240V276M285,280H365" stroke="{ASH}" stroke-width="5" stroke-linecap="round"/>'
        f'<g transform="translate(16 112)"><rect width="106" height="188" rx="14" fill="#070709" stroke="{ASH}" stroke-width="2.5"/><rect x="8" y="14" width="90" height="160" rx="5" fill="{BONE}"/>'
        f'<path d="{"".join(cells)}" transform="translate(14 26)" fill="#0e1114" fill-rule="evenodd"/>'
        f'<path d="M10,26H96" stroke="#8c1f18" stroke-width="3" style="animation:scan 3.200s ease-in-out infinite"/>{text(53, 127, "scan", 14, "#1b2126", "middle")}'
        f'<rect x="20" y="138" width="66" height="24" rx="12" fill="{RUST}"/>{text(53, 154.5, "share", 13.5, BONE, "middle")}</g>{ok}{flying}'
        + text(325, 300, "live on the venue screen", 13.5, STONE, "middle", 'font-style="italic"')
    )
    return card(
        "wedsync", ["Wedding guests scan a code and share a photo.", "The hosts approve it, and it appears on the", "venue screen at once. No app to install."],
        [("SignalR", "real-time channel"), ("QR", "one scan to join"), ("0", "apps to install")],
        "C# · ASP.NET Core 8 · SignalR · EF Core · SQL Server", scene, css, linear("beam2", [(0, EMBER, .4), (1, EMBER, 0)]),
        "WedSync: a guest scans a QR code, a photo flies from the phone, is approved, and appears live on the venue screen.", flip=True)


# ------------------------------------------------------------- roast

def roastify():
    css = (
        "@keyframes lick{0%,100%{transform:scale(1,1) skewX(0)}25%{transform:scale(.97,1.09) skewX(2deg)}50%{transform:scale(1.03,.92) skewX(-2deg)}75%{transform:scale(.98,1.06) skewX(1deg)}}"
        "@keyframes scan2{0%,100%{transform:translateY(0)}50%{transform:translateY(126px)}}@keyframes ember{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(var(--d),-250px);opacity:0}}"
        "@keyframes joy{0%,46%{opacity:1}50%,96%{opacity:0}100%{opacity:1}}@keyframes sad{0%,46%{opacity:0}50%,96%{opacity:1}100%{opacity:0}}"
        "@keyframes pop{0%{transform:scale(0) translateY(10px);opacity:0}5%{transform:scale(1.15) translateY(0);opacity:1}8%,28%{transform:scale(1);opacity:1}33%,100%{transform:scale(1) translateY(-26px);opacity:0}}"
        "@keyframes rock{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}"
    )
    rng = random.Random(4)
    fire = lambda color, s, d, o: (f'<g transform="translate(106 296) scale({s})"><path class="b" d="M-104,0C-112,-46 -86,-62 -88,-104C-66,-84 -62,-70 -58,-56C-50,-92 -58,-120 -34,-152C-28,-116 -12,-104 -8,-78C2,-112 0,-150 22,-178C24,-138 44,-118 42,-82C56,-96 58,-116 56,-132C84,-104 112,-58 100,0Z" fill="{color}" opacity="{o}" style="animation:lick {d}s ease-in-out infinite"/></g>')
    embers = "".join(f'<circle cx="{rng.randint(20, 190)}" cy="{rng.randint(230, 290)}" r="{rng.uniform(1.4, 3):.1f}" fill="{rng.choice([EMBER, "#d9803a"])}" opacity="0" style="--d:{rng.randint(-30, 40)}px;animation:ember {rng.uniform(3, 6):.1f}s -{rng.uniform(0, 6):.1f}s linear infinite"/>' for _ in range(18))
    bars = ""
    for i, (name, a, b, c) in enumerate([("Style", .82, .38, .64), ("Aura", .46, .93, .7), ("Vibe", .68, .57, .97)]):
        y = 176 + i * 38
        css += f"@keyframes bar{i}{{0%,100%{{transform:scaleX({a})}}33%{{transform:scaleX({b})}}66%{{transform:scaleX({c})}}}}"
        bars += (text(252, y + 11, name, 16, BONE) + f'<rect x="306" y="{y}" width="174" height="12" rx="6" fill="#000" fill-opacity=".45" stroke="{ASH}" stroke-opacity=".5"/>'
                 f'<rect x="308" y="{y + 2}" width="170" height="8" rx="4" fill="url(#heat)" style="transform-origin:308px 0;animation:bar{i} 9s cubic-bezier(.6,0,.3,1) infinite"/>')
    mask = lambda mouth, brow, anim, op: (f'<g opacity="{op}" style="animation:{anim} 6s infinite"><path d="M-33,-30Q0,-42 33,-30C36,8 22,36 0,44C-22,36 -36,8 -33,-30Z" fill="{BONE}" stroke="{STONE}" stroke-width="2"/>'
                                          f'<path d="{brow}" stroke="#0e1114" stroke-width="3" fill="none" stroke-linecap="round"/><path d="{mouth}" fill="#0e1114"/></g>')
    masks = (mask("M-17,12Q0,18 17,12Q12,33 0,33Q-12,33 -17,12Z", "M-22,-10Q-14,-20 -6,-10M6,-10Q14,-20 22,-10", "joy", 1)
             + mask("M-15,30Q0,8 15,30Q0,22 -15,30Z", "M-22,-12L-7,-16M7,-16L22,-12M-20,-3Q-14,-9 -8,-3M8,-3Q14,-9 20,-3", "sad", 0))
    pills = ""
    for i, (word, color) in enumerate([("RIP", "#9ea69b"), ("BOOM", "#e6a554"), ("FIRE", "#b3341f")]):
        pills += (f'<g transform="translate({388 + i * 16} {60 + (i % 2) * 34})"><g opacity="0" class="o" style="animation:pop 6s {i * 2}s infinite both"><rect x="-38" y="-17" width="82" height="34" rx="17" fill="#070709" stroke="{color}" stroke-width="2"/>'
                  + text(3, 6, word, 17, color, "middle", 'letter-spacing="1.5"') + "</g></g>")
    scene = (
        f'<circle cx="106" cy="200" r="170" fill="url(#heatglow)"/>{fire("#5a160c", 1.18, 1.9, .85)}{fire("#a8401a", 1, 1.5, .9)}'
        f'<g><rect x="50" y="34" width="112" height="208" rx="15" fill="#070709" stroke="{STONE}" stroke-width="2.5"/><rect x="58" y="48" width="96" height="172" rx="5" fill="#14191d"/>'
        f'<circle cx="106" cy="106" r="23" fill="#9ea69b"/><path d="M82,104C78,76 134,74 130,106C124,92 98,90 90,94Z" fill="#343d42"/><path d="M66,220C66,160 80,142 106,142C132,142 146,160 146,220Z" fill="#606c6c"/>'
        f'<path d="M94,106h8M110,106h8M99,118q7,5 14,0" stroke="#343d42" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        f'<path d="M68,74V60H82M130,60H144V74M144,184V198H130M82,198H68V184" stroke="{EMBER}" stroke-width="2.5" fill="none"/>'
        f'<path d="M64,66H148" stroke="{EMBER}" stroke-width="2.5" opacity=".85" style="animation:scan2 3.400s ease-in-out infinite"/></g>'
        f'{fire("#d9803a", .62, 1.3, .95)}{fire(EMBER, .36, 1.1, 1)}{embers}'
        f'<g transform="translate(290 84) scale(1.12)"><g style="animation:rock 5s ease-in-out infinite">{masks}</g></g>{pills}{bars}'
    )
    defs = radial("heatglow", "#b3341f", .5) + linear("heat", [(0, "#a8401a"), (.6, "#e6a554"), (1, EMBER)], 1, 0)
    return card(
        "roastify", ["A mobile app where an AI persona roasts your", "photo. In battle mode two photos are scored", "and one of them wins."],
        [("20+", "personas"), ("3", "battle scores"), ("< 90 KB", "per upload")],
        "Flutter · BLoC · Firebase Functions · Gemini 2.5 Flash", scene, css, defs,
        "Roastify: a phone scans a marble bust over open flames while a theatre mask changes mood and the Style, Aura and Vibe scores move.")


# ------------------------------------------------------------- turing

def run_machine(start, rounds):
    """Really runs a binary-increment Turing machine and records each step."""
    rules = {("right", "0"): ("right", "0", 1), ("right", "1"): ("right", "1", 1), ("right", "_"): ("carry", "_", -1),
             ("carry", "1"): ("carry", "0", -1), ("carry", "0"): ("home", "1", -1), ("carry", "_"): ("home", "1", -1),
             ("home", "0"): ("home", "0", -1), ("home", "1"): ("home", "1", -1), ("home", "_"): ("right", "_", 1)}
    tape, head, state, steps, count = ["_"] + list(start) + ["_"], 1, "right", [], 0
    while True:
        steps.append((state, head, tuple(tape), count))
        state2, write, move = rules[state, tape[head]]
        tape[head] = write
        if state == "home" and state2 == "right":
            count += 1
            if count == rounds:
                return steps
        state, head = state2, head + move


def turing():
    start = "01011"
    steps = run_machine(start, 3)
    total, tick, cell, x0 = len(steps), .46, 62, 34
    duration = total * tick
    pct = lambda i: 100 * i / total

    def discrete(name, values, css_for):
        frames, previous = [], None
        for i, v in enumerate(values):
            if v != previous:
                frames.append((pct(i), css_for(v)))
                previous = v
        return keyframes(name, frames + [(100, css_for(values[-1]))])

    css = discrete("headx", [s[1] for s in steps], lambda v: f"transform:translateX({v * cell}px);animation-timing-function:step-end")
    # Glide between cells instead of jumping.
    frames = []
    for i, s in enumerate(steps):
        frames += [(pct(i), f"transform:translateX({s[1] * cell}px)"), (pct(i + .55), f"transform:translateX({s[1] * cell}px)")]
    css = keyframes("headx", frames + [(100, f"transform:translateX({steps[0][1] * cell}px)")])
    tape_art = ""
    for c in range(len(steps[0][2])):
        x, values = x0 + c * cell, [s[2][c] for s in steps]
        tape_art += f'<rect x="{x}" y="164" width="{cell}" height="66" fill="{"#0e1114" if c % 2 else "#14191d"}" stroke="{ASH}" stroke-opacity=".75" stroke-width="1.5"/>'
        for symbol in sorted(set(values)):
            glyph, color = ("·", ASH) if symbol == "_" else (symbol, EMBER if symbol == "1" else BONE)
            on = values[0] == symbol
            anim = ""
            if len(set(values)) > 1:
                css += discrete(f"c{c}{'b' if symbol == '_' else symbol}", [v == symbol for v in values], lambda v: f"opacity:{int(v)};animation-timing-function:step-end")
                anim = f'style="animation:c{c}{"b" if symbol == "_" else symbol} {duration:.2f}s infinite"'
            tape_art += text(x + cell / 2, 210, glyph, 36, color, "middle", f'opacity="{int(on)}" {anim}')
    states, out = [("right", "scan", 96), ("carry", "carry", 252), ("home", "return", 408)], ""
    for key, name, x in states:
        css += discrete(f"s{key}", [s[0] == key for s in steps], lambda v: f"opacity:{int(v)};animation-timing-function:step-end")
        out += (f'<circle cx="{x}" cy="52" r="31" fill="#0e1114" stroke="{ASH}" stroke-width="2"/><g opacity="{int(key == steps[0][0])}" style="animation:s{key} {duration:.2f}s infinite">'
                f'<circle cx="{x}" cy="52" r="44" fill="url(#on)"/><circle cx="{x}" cy="52" r="31" fill="#3a180e" stroke="{EMBER}" stroke-width="2.5"/></g>' + text(x, 57, name, 15, BONE, "middle"))
    out += (f'<g fill="none" stroke="{STONE}" stroke-opacity=".8" stroke-width="1.6"><path d="M130,46H216M286,46H372M392,82C360,122 144,122 112,82"/></g>'
            f'<g fill="{STONE}"><path d="M222,46l-9,-4v8zM378,46l-9,-4v8zM109,78l1,10l7,-5z"/></g>')
    counters = ""
    for k in range(4):
        shown = [s[3] == k for s in steps]
        if k < 3:
            css += discrete(f"n{k}", shown, lambda v: f"opacity:{int(v)};animation-timing-function:step-end")
            value = int(start, 2) + k
            counters += f'<g opacity="{int(k == 0)}" style="animation:n{k} {duration:.2f}s infinite">{text(252, 294, f"{value} + 1 = {value + 1}", 25, BONE, "middle")}</g>'
    head = (f'<g transform="translate({x0} 0)"><g style="animation:headx {duration:.2f}s ease-in-out infinite;transform:translateX({cell}px)">'
            f'<path d="M4,132H{cell - 4}V150L{cell / 2},163L4,150Z" fill="{STONE}"/><path d="M9,136H{cell - 9}" stroke="#fff" stroke-opacity=".5" stroke-width="2"/><circle cx="{cell / 2}" cy="145" r="5" fill="{EMBER}"/>'
            f'<rect x="1.5" y="165" width="{cell - 3}" height="64" fill="none" stroke="{EMBER}" stroke-width="3"/><path d="M4,163L-10,232H{cell + 10}L{cell - 4},163Z" fill="url(#lamp)"/></g></g>')
    scene = f'{out}<path d="M{x0 - 30},164H{x0 + 7 * cell + 30}M{x0 - 30},230H{x0 + 7 * cell + 30}" stroke="{ASH}" stroke-opacity=".4" stroke-dasharray="3 5"/>{tape_art}{head}{counters}'
    return card(
        "turing", ["A Turing machine simulator. Machines are written", "in YAML and run step by step. The one shown", "here really computes n + 1."],
        [("YAML", "defines a machine"), ("Multi", "tape machines"), ("GIF", "replay of each run")],
        "Python · YAML · pytest · GIF visualiser", scene, css, radial("on", EMBER, .5) + linear("lamp", [(0, EMBER, .28), (1, EMBER, 0)]),
        "TuringLab: a Turing machine moves along its tape and increments a binary number, step by step.", flip=True)


# ------------------------------------------------------------- thyroid

def thyroid():
    """An X-ray plate with the thyroid lit up, and a gauge with the project's three risk bands."""
    bones = ""
    for i in range(7):
        y, w = 64 + i * 25, 27 + i * 1.7
        bones += (f'<path d="M{108 - w:.0f},{y}q{w:.0f},7 {2 * w:.0f},0l-3,17q-{w - 3:.0f},6 -{2 * w - 6:.0f},0z" fill="{STONE}" fill-opacity="{.62 - i * .03:.2f}"/>'
                  f'<path d="M{108 - w - 13:.0f},{y + 5}l14,1v9l-10,-2zM{108 + w + 13:.0f},{y + 5}l-14,1v9l10,-2z" fill="{ASH}" fill-opacity=".7"/>')
    lobe = "M-5,8C-12,-2 -14,-26 -24,-34C-38,-40 -44,-14 -38,8C-33,26 -18,30 -10,18L-5,17Z"
    gland = f'<path d="{lobe}"/><path d="{lobe}" transform="scale(-1 1)"/><path d="M-7,7H7V18H-7Z"/>'
    arcs = "".join(f'<path d="M{104 * math.cos(math.radians(a)):.1f},{-104 * math.sin(math.radians(a)):.1f}A104,104 0 0 1 {104 * math.cos(math.radians(b)):.1f},{-104 * math.sin(math.radians(b)):.1f}" stroke="{c}"/>'
                   for a, b, c in [(178, 122, ASH), (118, 62, COPPER), (58, 2, BLOOD)])
    ticks = "".join(f'<path d="M-90,0h-{9 if i % 3 else 15}" transform="rotate({i * 15})"/>' for i in range(13))
    css = ("@keyframes needle{0%{transform:rotate(-78deg)}16%{transform:rotate(-34deg)}20%{transform:rotate(-41deg)}38%{transform:rotate(12deg)}43%{transform:rotate(3deg)}"
           "62%{transform:rotate(63deg)}64%{transform:rotate(57deg)}66%{transform:rotate(66deg)}69%{transform:rotate(59deg)}72%{transform:rotate(64deg)}90%,100%{transform:rotate(-78deg)}}"
           "@keyframes gland{0%,90%,100%{opacity:.28}38%{opacity:.6}62%,72%{opacity:1}}@keyframes plate{0%,100%{transform:translateY(0)}50%{transform:translateY(224px)}}"
           "@keyframes tube{0%,91%,94%,100%{opacity:1}92%{opacity:.72}95%{opacity:.86}}")
    scene = (
        f'<g style="animation:tube 7s step-end infinite"><rect x="0" y="16" width="216" height="280" fill="{INK}" stroke="{SLATE_LIGHT}" stroke-width="4"/><rect x="8" y="24" width="200" height="264" fill="{SLATE_DARK}"/>'
        f'<clipPath id="film"><rect x="8" y="24" width="200" height="264"/></clipPath><g clip-path="url(#film)"><ellipse cx="108" cy="170" rx="92" ry="190" fill="url(#xr)"/>'
        f'<path d="M22,8C26,52 58,82 108,84C158,82 190,52 194,8L174,8C170,42 148,62 108,64C68,62 46,42 42,8Z" fill="{BONE}" fill-opacity=".62"/>'
        f'<path d="M58,66V236Q46,256 -4,270V300H220V270Q170,256 158,236V66" fill="none" stroke="{ASH}" stroke-opacity=".6" stroke-width="3"/>'
        f'<path d="M-6,262Q60,236 100,258M222,262Q156,236 116,258" fill="none" stroke="{STONE}" stroke-opacity=".6" stroke-width="11"/>{bones}'
        f'<path d="M97,70h22v190h-22z" fill="{INK}" fill-opacity=".45"/><g transform="translate(108 186)" fill="{EMBER}" style="animation:gland 9s ease-in-out infinite"><circle r="66" fill="url(#hot)"/>{gland}</g>'
        f'<path d="M8,30H208" stroke="{BONE}" stroke-opacity=".5" stroke-width="2" style="animation:plate 9s ease-in-out infinite"/></g>{text(18, 282, "R", 17, BONE)}</g>'
        f'<g transform="translate(372 196)"><path d="M-126,12A126,126 0 0 1 126,12V34H-126Z" fill="{INK}" stroke="{SLATE_LIGHT}" stroke-width="4"/><g fill="none" stroke-width="11">{arcs}</g><g stroke="{BONE}" stroke-width="2">{ticks}</g>'
        f'<g style="animation:needle 9s ease-in-out infinite;transform:rotate(-78deg)"><path d="M0,-84L4,0H-4Z" fill="{BONE}"/></g><circle r="9" fill="{STONE}"/></g>'
        + text(276, 262, "Low", 16, STONE, "middle") + text(276, 280, "1–10%", 13, ASH, "middle") + text(372, 262, "Medium", 16, EMBER, "middle") + text(372, 280, "11–30%", 13, ASH, "middle")
        + text(468, 262, "High", 16, "#c4402c", "middle") + text(468, 280, "31% +", 13, ASH, "middle") + text(372, 52, "estimated risk", 15, STONE, "middle")
    )
    return card(
        "thyroid", ["Estimates thyroid cancer risk after medical", "imaging. My part: planning, and collecting,", "cleaning and preparing the data."],
        [("2209-A", "TÜBİTAK grant"), ("2024", "accepted"), ("3", "risk levels")],
        "Python · Random Forest · XGBoost · SHAP · LIME", scene, css, radial("xr", ASH, .5) + radial("hot", COPPER, .6),
        "Radiation exposure and thyroid cancer risk, a TÜBİTAK 2209-A student research project: an X-ray plate with a glowing thyroid beside a gauge with low, medium and high risk.")


# ------------------------------------------------------------- climate

def climate():
    """Rows of data fall like rain. Bad ones stop at the grate."""
    rng, rain, css = random.Random(17), "", ""
    css += ("@keyframes good{0%{transform:translateY(0);opacity:0}6%,94%{opacity:1}100%{transform:translateY(226px);opacity:0}}"
            "@keyframes bad{0%{transform:translateY(0);opacity:0}6%{opacity:1}62%{transform:translateY(120px);opacity:1}66%{transform:translateY(116px)}80%{transform:translateY(120px);opacity:1}100%{transform:translateY(120px);opacity:0}}"
            "@keyframes vane{0%,100%{transform:scaleX(1)}22%{transform:scaleX(.35)}38%{transform:scaleX(-.8)}55%{transform:scaleX(-1)}74%{transform:scaleX(.2)}88%{transform:scaleX(.9)}}")
    for i in range(74):
        x, bad = 210 + (i * 29 % 74) * 3.8 + rng.uniform(-1, 1), i % 9 == 4
        d = rng.uniform(1.5, 2.5) * (1.7 if bad else 1)
        rain += (f'<path d="M{x:.0f},46v{rng.choice([10, 14, 18])}" stroke="{"#c4402c" if bad else rng.choice([ASH, STONE, STONE, BONE])}" stroke-width="{3.4 if bad else 2}" opacity="0" '
                 f'style="animation:{"bad" if bad else "good"} {d:.2f}s -{rng.uniform(0, d):.2f}s linear infinite"/>')
    grate = "".join(f'<path d="M{x},182v14"/>' for x in range(206, 500, 12))
    roof = (f'<path d="M4,300V214L30,180V150L62,70L94,150V180L120,214V300Z" fill="{INK}" stroke="{SLATE_LIGHT}" stroke-width="2"/><path d="M52,186q10,-20 20,0v26h-20zM26,240q9,-18 18,0v26h-18zM80,240q9,-18 18,0v26h-18z" fill="{EMBER}" fill-opacity=".75"/>'
            f'<path d="M62,70V26M46,44H78" stroke="{STONE}" stroke-width="2.5"/><g transform="translate(62 30)"><g style="animation:vane 11s ease-in-out infinite" fill="{BONE}">'
            f'<path d="M-30,-2H16V-7L30,0L16,7V2H-22L-32,9V-9Z"/><path d="M-10,-3C-14,-14 -6,-18 -2,-13C2,-22 10,-24 13,-18L18,-16L12,-13C12,-7 7,-3 2,-3Z"/></g></g>')
    scene = (roof + caps(352, 32, "24,026,971 ROWS IN", 14, STONE, "middle", 2) + rain
             + f'<g stroke="{STONE}" stroke-width="2.5"><path d="M200,182H504M200,196H504"/>{grate}</g>' + caps(352, 300, "23,983,762 CLEAN ROWS OUT", 14, EMBER, "middle", 2))
    return card(
        "climate", ["31 years of daily weather, 1995 to 2025.", "My part in the team: cleaning the data and", "checking its quality."],
        [("24 M", "rows"), ("3,536", "stations"), ("52", "columns")],
        "Python · Parquet · Apache Spark · Meteostat", scene, css, "",
        "Climate big data analysis: rows of weather data fall like rain, and the faulty ones are stopped at an iron grate. 24,026,971 rows in, 23,983,762 clean rows out.", flip=True)


# ------------------------------------------------------------- tools

WHERE = {
    "Python": "Gold Compass, Breast Cancer, TuringLab, Climate", "Dart": "Roastify", "C#": "WedSync, Health Centre Automation",
    "JavaScript": "Gold Compass website, Roastify backend", "Kotlin": "EUDI Wallet benchmarks",
}
KIT = [
    ("MACHINE LEARNING", "PyTorch · timm · scikit-learn · XGBoost", ["Breast Cancer", "Gold Compass"]),
    ("DATA", "pandas · NumPy · PyArrow · Spark", ["Gold Compass", "Breast Cancer", "Climate"]),
    ("BACKEND", "ASP.NET Core · SignalR · FastAPI · Spring Boot", ["WedSync", "Gold Compass", "EUDI Wallet"]),
    ("DATABASES", "SQL Server · EF Core · Firestore", ["WedSync", "Roastify", "Health Centre Automation"]),
    ("MOBILE", "Flutter · BLoC · Firebase · Android", ["Roastify", "EUDI Wallet"]),
    ("OPERATIONS", "Docker · HAProxy · GitHub Actions", ["EUDI Wallet", "Gold Compass"]),
]
LANCET = "M0,24V10Q1,4 7,0Q13,4 14,10V24Z"


def tools(languages):
    """How much I use what: every lit window is 5% of my code, or one project."""
    height, rng = 560, random.Random(9)
    stone, defs = wall(W, height, 250)
    out = [stone, pixels("languages.1", 42, 40), pixels("frameworks.1", 536, 40)]

    def windows(x, y, lit, total, scale=1.0):
        for i in range(total):
            glow = min(max(lit - i, 0), 1)
            place = f'transform="translate({n(x + i * 19.6 * scale)} {y}) scale({scale})"'
            out.append(f'<path d="{LANCET}" {place} fill="{SLATE_DARK}" stroke="{SLATE_LIGHT}"/>')
            if glow > .08:
                out.append(f'<g opacity="{glow:.2f}"><g {place}><path class="w" d="{LANCET}" fill="url(#lit)" style="animation-delay:{i * .09:.2f}s,{2 + rng.uniform(0, 9):.1f}s"/>'
                           f'<path d="M7,1V24M0,14H14" stroke="{RUST_DARK}" stroke-width="1.4"/></g></g>')

    for i, (name, share) in enumerate(languages[:5]):
        y = 124 + i * 82
        out.append(text(46, y, name, 21, BONE))
        out.append(text(436, y, f"{share:.0%}", 21, EMBER, "end"))
        windows(46, y + 10, share * 20, 20)
        out.append(text(46, y + 52, WHERE.get(name, ""), 13.5, STONE))
    for i, (job, names, projects) in enumerate(KIT):
        y = 118 + i * 68.5
        out.append(caps(540, y, job, 12.5, STONE, spacing=2.5))
        out.append(text(954, y, f"{len(projects)} projects", 13.5, EMBER, "end"))
        windows(954 - 74 - len(projects) * 11.8, y - 14, len(projects), len(projects), .6)
        out.append(text(540, y + 21, names, 17.5, BONE))
        out.append(text(540, y + 40, ", ".join(projects), 13.5, STONE))
    out.append(f'<path d="M490,44V{height - 62}" stroke="{ASH}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="2 4"/>')
    out.append(text(W / 2, height - 24, "One lit window on the left is 5% of the code in my public repositories. Notebooks, markup and generated files are not counted.", 13, STONE, "middle"))
    css = "@keyframes on{from{opacity:0}to{opacity:1}}@keyframes fl{0%,93%,96%,100%{opacity:1}94.5%{opacity:.45}97.5%{opacity:.75}}.w{animation:on .4s steps(3) backwards,fl 9s linear infinite}"
    listing = ", ".join(f"{name} {share:.0%}" for name, share in languages[:5])
    kit = ". ".join(f"{job.capitalize()}: {names.replace(' · ', ', ')} ({', '.join(projects)})" for job, names, projects in KIT)
    return svg(W, height, f"Share of code by language: {listing}. {kit}.", "".join(out), css, defs + linear("lit", [(0, GLOW), (.5, EMBER), (1, COPPER)]))
