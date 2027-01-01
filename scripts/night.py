"""The last picture of the page: a night train crosses a viaduct under the moon."""
import math
import random

from art import *

W, H, WATER, DECK = 900, 360, 276, 222
EDGE = "#6f7fb8"                                                          # moonlight on dark shapes


def tree(rng, x, y, size, lean):
    """A bare tree, grown branch by branch. Returns one path per thickness."""
    layers = {}

    def grow(x, y, angle, length, depth):
        x2, y2 = x + length * math.cos(angle), y + length * math.sin(angle)
        bend = rng.uniform(-.16, .16) * length
        layers.setdefault(depth, []).append(f"M{x:.0f},{y:.0f}Q{(x + x2) / 2 - bend * math.sin(angle):.0f},{(y + y2) / 2 + bend * math.cos(angle):.0f} {x2:.0f},{y2:.0f}")
        if depth < 6:
            for turn in ((-.42, .38) if depth % 2 else (-.5, .05, .46)):
                if depth < 2 or rng.random() < .86:
                    grow(x2, y2, angle + turn + rng.uniform(-.18, .18) + lean * .05, length * rng.uniform(.62, .8), depth + 1)

    grow(x, y, -math.pi / 2 + lean * .12, size, 0)
    return "".join(f'<path d="{"".join(parts)}" stroke-width="{max(11 * .6 ** depth, .8):.1f}"/>' for depth, parts in layers.items())


def train():
    """A steam engine with four carriages. The front is at x=0 and the rails are at y=0."""
    body, lights = [], []
    for car in range(4):
        x = -146 - car * 66
        body.append(f'<path d="M{x},-7V-27q0,-4 4,-4h52q4,0 4,4V-7zM{x + 60},-9h6v-3h-6z"/><path d="M{x + 3},-31q27,-6 54,0z"/>')
        lights += [(x + 5 + k * 10.6, -25, 7.5, 9) for k in range(5)]
    body.append('<path d="M-144,-7V-22h36V-7zM-80,-9h-28v-3h28z"/>'                                                  # tender
                '<path d="M-106,-7V-38h-4v-4h34v4h-4V-7z"/>'                                                         # cab
                '<path d="M-80,-7V-27h62q7,0 7,7V-7z"/><path d="M-30,-27v-15h-3v-4h14v4h-3v15z"/>'                   # boiler, chimney
                '<path d="M-62,-27a6,7 0 0 1 12,0zM-46,-27v-6h5v6z"/><path d="M-11,-10H-4L4,0H-11z"/>')              # domes, cowcatcher
    lights.append((-101, -33, 15, 11))
    wheel = lambda x, r: (f'<g transform="translate({x} {-r})"><g style="animation:roll {r * .085:.2f}s linear infinite"><circle r="{r}" fill="#0a0709" stroke="{EDGE}" stroke-opacity=".7"/>'
                          f'<path d="M{-r},0H{r}M0,{-r}V{r}" stroke="{EDGE}" stroke-opacity=".6"/></g></g>')
    wheels = "".join(wheel(x, 7.5) for x in (-70, -52, -34)) + wheel(-17, 4.5) + "".join(wheel(x, 4) for x in (-98, -136, -114))
    wheels += "".join(wheel(-146 - car * 66 + dx, 4) for car in range(4) for dx in (10, 20, 40, 50))
    panes = "".join(f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{h}" rx="1"/>' for x, y, w, h in lights)
    smoke = "".join(f'<g transform="translate(-26 -48)"><circle r="{10 + k % 3 * 2}" fill="url(#smoke)" opacity="0" style="animation:puff 3.600s {k * .3 - 3.6:.1f}s linear infinite"/></g>' for k in range(12))
    picture = (f'{smoke}<path d="M-9,-19L210,-44V16L-9,-15z" fill="url(#beam)"/><g fill="#0a0709" stroke="{EDGE}" stroke-opacity=".55" stroke-width=".9">{"".join(body)}</g>'
               f'<g fill="{FLAME}">{panes}</g>{wheels}<circle cx="-9" cy="-17" r="9" fill="url(#lamp)"/><circle cx="-9" cy="-17" r="3" fill="#fff3cf"/>')
    return picture, f'<g fill="{FLAME}">{panes}<circle cx="-9" cy="-17" r="4"/></g>'


def night():
    rng = random.Random(31)
    css = STAR_CSS + (
        "@keyframes train{0%{transform:translateX(-40px)}92%,100%{transform:translateX(1440px)}}@keyframes roll{to{transform:rotate(360deg)}}"
        "@keyframes puff{0%{transform:translate(0,0) scale(.35);opacity:.75}60%{opacity:.34}100%{transform:translate(-270px,-52px) scale(3.4);opacity:0}}"
        "@keyframes fall{0%{transform:translate(0,0) scaleX(.2);opacity:0}1%{opacity:1}7%{transform:translate(-250px,118px) scaleX(1);opacity:0}100%{transform:translate(-250px,118px);opacity:0}}"
        "@keyframes flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(-.55)}}@keyframes turn{to{transform:rotate(360deg)}}"
        "@keyframes room{0%,46%{opacity:1}50%,88%{opacity:.08}92%,100%{opacity:1}}@keyframes lamp{0%,100%{opacity:1}30%{opacity:.7}34%{opacity:1}62%{opacity:.8}}"
        "@keyframes cloud{from{transform:translateX(-340px)}to{transform:translateX(980px)}}@keyframes wave{0%,100%{transform:translateX(-9px);opacity:.25}50%{transform:translateX(9px);opacity:.8}}"
        "@keyframes sway{0%,100%{transform:rotate(-.7deg)}50%{transform:rotate(.9deg)}}@keyframes mist{from{transform:translateX(-70px)}to{transform:translateX(70px)}}"
        "@keyframes fly{0%,100%{transform:translate(0,0);opacity:0}25%{opacity:1}50%{transform:translate(14px,-26px);opacity:.3}75%{transform:translate(-8px,-40px);opacity:1}}"
        "@keyframes milky{from{transform:translateX(-45px)}to{transform:translateX(45px)}}")
    flight = bezier((960, 150), (760, 10), (600, 120), (-60, 30), steps=20)
    css += travel("bats", flight, 0, 62, 4)

    # sky
    sky = "".join(f'<circle cx="{rng.uniform(5, 895):.0f}" cy="{rng.uniform(6, 190):.0f}" r="{rng.uniform(.5, 1.7):.1f}" style="animation:tw {rng.uniform(2, 6):.1f}s -{rng.uniform(0, 6):.1f}s infinite"/>' for _ in range(85))
    band = lambda spread: (lambda t: (t * 1040 - 70, 168 - t * 150 + rng.gauss(0, spread)))(rng.random())
    milky = "".join('<ellipse cx="{:.0f}" cy="{:.0f}" rx="{:.0f}" ry="{:.0f}" fill="url(#{})"/>'.format(*band(12), rng.uniform(70, 130), rng.uniform(26, 46), rng.choice(["rose", "blue", "amber"])) for _ in range(22))
    dust = "".join("M{:.0f},{:.0f}h0".format(*band(20)) for _ in range(260))
    meteors = "".join(f'<g transform="translate({x} {y})"><path d="M0,0L70,-33" stroke="url(#tail)" stroke-width="2" stroke-linecap="round" opacity="0" style="animation:fall {s}s {d}s linear infinite backwards"/></g>'
                      for x, y, s, d in ((420, 34, 9, 1), (820, 20, 13, 5), (250, 50, 17, 9), (620, 26, 11, 7)))
    craters = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((-12, -10, 7), (9, -15, 4), (13, 6, 8), (-7, 13, 6), (2, 0, 3), (-22, 4, 4)))
    moon = f'<g transform="translate(704 84)"><circle r="105" fill="url(#lamp)" opacity=".55"/><circle r="35" fill="{PAPER}"/><g fill="#c9b994" opacity=".5">{craters}</g></g>'
    cloud = lambda y, s, d, o: (f'<g transform="translate(0 {y})" opacity="{o}"><g style="animation:cloud {s}s -{d}s linear infinite"><path d="M0,0c10,-16 40,-20 58,-10c16,-20 62,-20 76,-2c22,-10 52,-4 60,12c30,-4 60,2 74,12c-34,10 -92,5 -138,9s-122,1 -182,-9c4,-8 14,-12 26,-12z" fill="#1d1a31"/></g></g>')
    bat = "M0,0C-3,-5 -9,-7 -17,-4C-13,-3 -11,0 -10,4C-7,1 -3,1 0,5C3,1 7,1 10,4C11,0 13,-3 17,-4C9,-7 3,-5 0,0Z"
    bats = "".join(f'<g transform="translate({x} {y}) scale({s})"><path class="o" d="{bat}" fill="#050307" style="animation:flap {.34 + i * .03:.2f}s -{i * .1:.1f}s ease-in-out infinite"/></g>' for i, (x, y, s) in enumerate(((0, 0, 1), (30, -14, .8), (44, 10, .9), (72, -6, .65), (18, 20, .6), (94, 14, .7))))

    # town: the roofs of the old footer, a clock tower and the cathedral of Szeged
    far = "M0,276V196" + "".join(f"L{x},{190 - 26 * math.sin(x / 90) - 12 * math.sin(x / 37):.0f}" for x in range(0, 901, 30)) + "V276Z"
    town, lit = "M0,276V212", []
    x = 0
    while x < 900:
        b, t = rng.choice((22, 26, 32, 38)), rng.uniform(14, 44)
        top = 222 - t
        if rng.random() < .28 and not any(a < x + b and x < z for a, z in ((180, 248), (440, 532))):   # keep the view of the towers free
            town += f"H{x}V{top - 16:.0f}L{x + b / 2},{top - 62:.0f}L{x + b},{top - 16:.0f}V222"
            lit.append((x + b / 2 - 2, top - 4))
        else:
            town += f"H{x}V{top:.0f}L{x + b / 2},{top - b * .45:.0f}L{x + b},{top:.0f}V222"
            lit += [(x + b * k - 2, top + 6) for k in (.3, .7)]
        x += b + rng.choice((0, 0, 5, 10))
    town += "H900V276Z"
    rooms = "".join(f'<rect x="{x:.0f}" y="{y:.0f}" width="4" height="6" rx="1" style="animation:room {rng.uniform(7, 19):.1f}s -{rng.uniform(0, 19):.1f}s infinite"/>' for x, y in lit)
    stone = f'fill="#0d0b16" stroke="{EDGE}" stroke-opacity=".55" stroke-width="1"'
    tower = (f'<g transform="translate(214 0)"><path d="M-21,276V126h42V276zM-25,126h50l-5,-9h-40zM-17,117L0,48L17,117zM0,48v-14M-4,39h8M-21,117l-3,-16l6,16zM21,117l3,-16l-6,16z" {stone}/>'
             f'<circle cy="147" r="34" fill="url(#lamp)" style="animation:lamp 5s infinite"/><circle cy="147" r="15" fill="{FLAME}"/><circle cy="147" r="15" fill="none" stroke="#3a2418" stroke-width="2"/>'
             f'<g transform="translate(0 147)" stroke="#2a1216" stroke-linecap="round"><path d="M0,-12v2M12,0h-2M0,12v-2M-12,0h2" stroke-width="1.5"/><path d="M0,1V-7" stroke-width="2.4" style="animation:turn 96s linear infinite"/><path d="M0,2V-11" stroke-width="1.6" style="animation:turn 8s linear infinite"/></g>'
             f'<path d="M-4,190v-9a4,4 0 0 1 8,0v9z" fill="{FLAME}" style="animation:room 12s infinite"/></g>')
    spire = lambda x: f'<path d="M{x - 11},276V116h22V276zM{x - 13},116L{x},70L{x + 13},116zM{x},70v-10M{x - 3},64h6"/>'
    arch = lambda x, y, b, t: f"M{x - b / 2},{y}v{-t}a{b / 2},{b / 2} 0 0 1 {b},0v{t}z"
    bells = "".join(f'<path d="{arch(x, y, 5, 10)}" style="animation:lamp {3 + i % 3}s -{i}s infinite"/>' for i, (x, y) in enumerate([(s + d, 136) for s in (-31, 31) for d in (-4, 4)] + [(-31, 168), (31, 168)]))
    church = (f'<g transform="translate(486 0)"><circle cy="140" r="90" fill="url(#night)"/><g {stone}><path d="M-15,132a15,17 0 0 1 30,0zM0,115v-11M-3,108h6"/><path d="M-21,276V152L0,130L21,152V276z"/>{spire(-31)}{spire(31)}</g>'
              f'<g fill="{FLAME}">{bells}<circle cy="166" r="8" style="animation:lamp 4s infinite"/></g><path d="M-8,166h16M0,158v16M-5.700,160.300l11.400,11.400M5.700,160.300l-11.400,11.400" stroke="#0d0b16" stroke-width="1.2"/></g>')

    # viaduct, water and what the water shows
    arches = "".join(f"M{x + 9},{WATER + 2}V{DECK + 32}a21,21 0 0 1 42,0V{WATER + 2}z" for x in range(-30, 900, 60))
    bridge = (f'<path fill-rule="evenodd" d="M0,{DECK}H900V{WATER + 2}H0z{arches}" fill="#1a111b"/><path d="{arches}" fill="none" stroke="{EDGE}" stroke-opacity=".3"/><path d="M0,{DECK}H900M0,{DECK + 7}H900" stroke="{EDGE}" stroke-opacity=".55"/>')
    lamps = "".join(f'<g transform="translate({x} {DECK})"><path d="M0,0v-19" stroke="#0a0709" stroke-width="2"/><circle cy="-21" r="13" fill="url(#lamp)" style="animation:lamp {3 + i % 3}s -{i}s infinite"/><circle cy="-21" r="2.4" fill="{FLAME}"/></g>' for i, x in enumerate(range(60, 900, 120)))
    picture, mirror = train()
    move = 'style="animation:train 19s -3s linear infinite"'
    gleams = [(704, 26, PAPER, .5), (214, 9, FLAME, .55), (486, 11, FLAME, .45)] + [(x, 4, FLAME, .4) for x in range(60, 900, 120)]
    shine = "".join(f'<path d="M{x + rng.uniform(-w, w) * .4:.0f},{WATER + 8 + k * 7}h{rng.uniform(.5, 1) * w:.0f}" stroke="{c}" stroke-opacity="{o}" style="animation:wave {rng.uniform(2.4, 4.6):.1f}s -{rng.uniform(0, 4):.1f}s ease-in-out infinite"/>' for x, w, c, o in gleams for k in range(10))
    ripples = "".join(f'<path d="M{rng.uniform(0, 860):.0f},{rng.uniform(WATER + 6, H - 8):.0f}h{rng.uniform(16, 60):.0f}" style="animation:wave {rng.uniform(3, 6):.1f}s -{rng.uniform(0, 5):.1f}s ease-in-out infinite"/>' for _ in range(46))
    water = (f'<rect y="{WATER}" width="900" height="{H - WATER}" fill="url(#river)"/><g transform="translate(0 {WATER * 1.62 - DECK * .62:.1f}) scale(1 -.62)" opacity=".4"><g transform="translate(300 0)" {move}>{mirror}</g></g>'
             f'<g stroke="{EDGE}" stroke-opacity=".5" stroke-width="1.2" stroke-linecap="round">{ripples}</g><g stroke-width="2" stroke-linecap="round">{shine}</g>')

    # the near bank
    bank = f'<path d="M0,{H}V318C60,306 120,326 190,346L230,{H}zM900,{H}V312C850,304 790,322 730,344L690,{H}z" fill="#050306"/>'
    wood = (f'<g stroke="#050306" fill="none" stroke-linecap="round"><g style="transform-origin:52px 330px;animation:sway 9s ease-in-out infinite">{tree(rng, 52, 332, 56, 1)}</g>'
            f'<g style="transform-origin:858px 330px;animation:sway 11s -4s ease-in-out infinite">{tree(rng, 858, 328, 50, -1)}</g></g>')
    fence = '<path d="M96,338V306l3,-6l3,6V338M116,342V309l3,-6l3,6V342M136,344V313l3,-6l3,6V344M156,348V318l3,-6l3,6V348M92,316L166,328M92,326L166,339" fill="none" stroke="#050306" stroke-width="3"/>'
    mist = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="15" fill="url(#fog)" style="animation:mist {s}s -{d}s ease-in-out infinite alternate"/>' for x, y, rx, s, d in ((160, 280, 230, 17, 3), (480, 288, 280, 23, 9), (780, 279, 220, 19, 14)))
    sparks = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" style="animation:fly {s}s -{d}s ease-in-out infinite"/>' for x, y, r, s, d in ((120, 330, 1.8, 7, 1), (176, 336, 1.5, 9, 4), (210, 344, 1.7, 8, 6), (772, 332, 1.8, 8, 2), (730, 340, 1.5, 7, 5), (812, 322, 1.6, 10, 7), (84, 300, 1.4, 9, 2), (836, 296, 1.4, 8, 3)))

    body = (
        f'<g clip-path="url(#all)"><rect width="{W}" height="{H}" fill="url(#sky)"/><g style="animation:milky 50s ease-in-out infinite alternate">{milky}<path d="{dust}" stroke="{PAPER}" stroke-width="1.2" stroke-linecap="round" opacity=".6"/></g>'
        f'<g fill="{PAPER}">{sky}</g>{meteors}{moon}{cloud(70, 95, 62, .75)}{cloud(112, 130, 30, .6)}{cloud(44, 150, 120, .5)}<g opacity="0" style="animation:bats 21s linear infinite both">{bats}</g>'
        f'<path d="{far}" fill="#17142a"/>{tower}{church}<path d="{town}" fill="#0d0b16" stroke="{EDGE}" stroke-opacity=".3"/><g fill="{FLAME}">{rooms}</g>'
        f'{bridge}{lamps}<g transform="translate(0 {DECK})"><g transform="translate(300 0)" {move}>{picture}</g></g>'
        f'{water}{mist}{bank}{wood}{fence}<g fill="{FLAME}">{sparks}</g></g>'
    )
    defs = (
        linear("sky", [(0, INK), (.4, "#12132a"), (.68, "#35202f"), (.77, "#5a2f2c")]) + linear("river", [(0, "#1d1526"), (1, "#080609")]) + linear("beam", [(0, FLAME, .55), (1, FLAME, 0)], x2=1, y2=0)
        + linear("tail", [(0, "#fff8e0"), (1, "#fff8e0", 0)], x2=1, y2=0) + radial("lamp", CANDLE, .75) + radial("night", "#3d5aa8", .5) + radial("fog", "#b9b4d6", .26) + radial("smoke", "#b3aecb", .8)
        + radial("rose", "#d08f96", .2) + radial("blue", "#8ba0e6", .22) + radial("amber", CANDLE, .16) + f'<clipPath id="all"><rect width="{W}" height="{H}" rx="4"/></clipPath>'
    )
    return svg(W, H, "A night train crosses a stone viaduct over a river. Behind it a clock tower and the cathedral of Szeged stand under the moon and the Milky Way.", body, css, defs)
