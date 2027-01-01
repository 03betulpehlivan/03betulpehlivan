"""The top of the page: two Gothic windows, one with the moon and one with a candle, and the name between them."""
import json
import random
from pathlib import Path

from art import *

LETTERING = json.loads(Path(__file__).with_name("lettering.json").read_text(encoding="utf-8"))
NAME, WORK = "Betül Pehlivan", "Computer Engineer · Data · Machine Learning"
W, H, CX = 900, 330, 450
PANE = "M-48,226V84C-48,46 -26,17 0,0C26,17 48,46 48,84V226Z"              # a lancet window, its tip at 0,0


def window(x, scene):
    lead = "".join(f"M{-60 + k * 24},-10L{120 + k * 24},236M{60 - k * 24},-10L{-120 - k * 24},236" for k in range(-5, 6))
    return (f'<g transform="translate({x} 52)"><g clip-path="url(#pane)">{scene}<path d="{lead}" stroke="{GOLD}" stroke-opacity=".13" fill="none"/></g>'
            f'<path d="{PANE}" fill="none" stroke="#0b0807" stroke-width="7"/><path d="{PANE}" fill="none" stroke="{GOLD}" stroke-width="2"/>'
            f'<path d="{PANE}" fill="none" stroke="{GOLD}" stroke-opacity=".4" transform="translate(0 -7) scale(1.140 1.055)"/><path d="M-60,232H60" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/></g>')


def moon_scene(rng):
    stars_ = "".join(f'<circle cx="{rng.uniform(-44, 44):.0f}" cy="{rng.uniform(24, 150):.0f}" r="{rng.uniform(.5, 1.2):.1f}" style="animation:tw {rng.uniform(2.5, 6):.1f}s -{rng.uniform(0, 6):.1f}s infinite"/>' for _ in range(16))
    craters = '<circle cx="-7" cy="-6" r="4.5"/><circle cx="6" cy="5" r="5.5"/><circle cx="-5" cy="9" r="3"/><circle cx="8" cy="-10" r="2.5"/>'
    cloud = lambda y, s, d: f'<g transform="translate(0 {y})"><path d="M0,0c6,-9 20,-10 28,-4c8,-10 30,-9 36,1c11,-4 22,0 26,7c-26,6 -76,6 -104,1c2,-4 8,-6 14,-5z" fill="#232748" opacity=".85" style="animation:cloud {s}s -{d}s linear infinite"/></g>'
    spire = lambda x: f"M{x - 6},230V158L{x},128L{x + 6},158V230z"
    town = f'<path d="M-50,230V196l8,-7l8,7v-6l9,-8l9,8V230zM50,230V198l-9,-7l-9,7v-4l-7,-6l-7,6V230z{spire(-9)}{spire(13)}M-4,230V176l6,-9l6,9V230z" fill="#080912"/>'
    lights = "".join(f'<rect x="{x}" y="{y}" width="2.6" height="4.5" fill="{FLAME}" style="animation:room {s}s -{d}s infinite"/>' for x, y, s, d in ((-10.3, 164, 9, 1), (11.7, 164, 11, 4), (-39, 204, 14, 6), (-22, 199, 12, 2), (36, 206, 13, 9), (.7, 184, 10, 5)))
    return (f'<rect x="-50" y="-4" width="100" height="236" fill="url(#night)"/><g fill="{PAPER}">{stars_}</g><circle cy="86" r="62" fill="url(#moonlight)" style="animation:breathe 7s ease-in-out infinite"/>'
            f'<g transform="translate(0 86)"><circle r="20" fill="{PAPER}"/><g fill="#c9b994" opacity=".5">{craters}</g></g>{cloud(98, 46, 20)}{cloud(64, 64, 50)}{town}{lights}')


def candle_scene():
    books = ('<path d="M-34,212h66v14h-66z" fill="#4a2026"/><path d="M-34,215.500h66M-34,222.500h66" stroke="#c6a56b" stroke-opacity=".5"/><path d="M-28,199h54v13h-54z" fill="#2c3a33"/><path d="M-28,202.500h54M-28,208.500h54" stroke="#c6a56b" stroke-opacity=".45"/>')
    return (f'<rect x="-50" y="-4" width="100" height="236" fill="url(#room)"/><circle cy="112" r="92" fill="url(#warm)" style="animation:breathe 3.400s ease-in-out infinite"/>{books}'
            f'<path d="M-15,199q1,-6 15,-6t15,6z" fill="{GOLD_DEEP}"/><path d="M-8,196V137h16V196z" fill="url(#wax)"/><path d="M-8,137h16v13q-1.500,5 -3,0v-4q-1.500,-3 -3,0v14q-2,5 -4,0v-15q-1.500,-3 -3,0v6q-1.500,4 -3,0z" fill="#fff6e0" opacity=".7"/>'
            f'<path d="M0,137v-7" stroke="#2a1a12" stroke-width="1.6"/><g transform="translate(0 133)"><g style="animation:flame 2.300s ease-in-out infinite"><path d="M0,-34C-11,-18 -9,-3 0,1C9,-3 11,-18 0,-34Z" fill="{CANDLE}"/><path d="M0,-25C-7,-13 -6,-3 0,0C6,-3 7,-13 0,-25Z" fill="{FLAME}"/><path d="M0,-14C-4,-7 -3,-2 0,-1C3,-2 4,-7 0,-14Z" fill="#fff3cf"/></g></g>')


def cover():
    rng = random.Random(14)
    shell, css, defs = frame(W, H)
    css += STAR_CSS + (
        "@keyframes breathe{0%,100%{opacity:.7}50%{opacity:1}}@keyframes flame{0%,100%{transform:scale(1,1) skewX(0)}25%{transform:scale(.94,1.06) skewX(2deg)}50%{transform:scale(1.04,.95) skewX(-2deg)}75%{transform:scale(.97,1.08) skewX(1deg)}}"
        "@keyframes cloud{from{transform:translateX(-150px)}to{transform:translateX(70px)}}@keyframes room{0%,60%{opacity:1}64%,84%{opacity:.1}88%,100%{opacity:1}}"
        "@keyframes sheen{0%{transform:translateX(-340px)}40%,100%{transform:translateX(340px)}}@keyframes haze{from{transform:translateX(-24px)}to{transform:translateX(24px)}}"
        "@keyframes fall{0%{transform:translate(0,0);opacity:0}1%{opacity:.9}6%{transform:translate(-190px,74px);opacity:0}100%{transform:translate(-190px,74px);opacity:0}}@keyframes open{from{transform:scaleX(0)}to{transform:scaleX(1)}}")
    band = lambda spread: (lambda t: (190 + t * 520, 236 - t * 150 + rng.gauss(0, spread)))(rng.random())
    haze = "".join('<ellipse cx="{:.0f}" cy="{:.0f}" rx="{:.0f}" ry="{:.0f}" fill="url(#{})"/>'.format(*band(12), rng.uniform(90, 150), rng.uniform(30, 52), rng.choice(["rose", "blue", "rose", "amber"])) for _ in range(13))
    dust = "".join("M{:.0f},{:.0f}h0".format(*band(24)) for _ in range(120))
    sky = "".join(f'<circle cx="{rng.uniform(186, 714):.0f}" cy="{rng.choice((rng.uniform(24, 108), rng.uniform(250, 306))):.0f}" r="{rng.uniform(.5, 1.4):.1f}" style="animation:tw {rng.uniform(3, 7):.1f}s -{rng.uniform(0, 7):.1f}s infinite"/>' for _ in range(38))
    meteor = '<g transform="translate(600 52)"><path d="M0,0L52,-20" stroke="url(#tail)" stroke-width="1.6" stroke-linecap="round" opacity="0" style="animation:fall 14s 2s linear infinite backwards"/></g>'
    name, work = LETTERING[NAME], LETTERING[WORK]
    x = CX - name["width"] / 2
    body = (
        f'{shell}<g style="animation:haze 30s ease-in-out infinite alternate">{haze}<path d="{dust}" stroke="{PAPER}" stroke-width="1.1" stroke-linecap="round" opacity=".45"/></g><g fill="{PAPER}" opacity=".85">{sky}</g>{meteor}'
        f'<ellipse cx="112" cy="290" rx="98" ry="17" fill="url(#moonlight)" opacity=".7"/><ellipse cx="788" cy="290" rx="98" ry="17" fill="url(#warm)" style="animation:breathe 3.400s ease-in-out infinite"/>'
        f'{window(112, moon_scene(rng))}{window(788, candle_scene())}'
        f'<use xlink:href="#name" x="{x:.1f}" y="173" fill="url(#ink)"/><g clip-path="url(#letters)"><g transform="translate({CX} 0)"><rect x="-40" y="90" width="80" height="110" fill="url(#shine)" style="animation:sheen 12s ease-in-out infinite"/></g></g>'
        f'<g transform="translate({CX} 204)"><g style="animation:open 2.400s ease-out"><path d="M-170,0H-10M170,0H10" stroke="{GOLD}" stroke-opacity=".7"/></g><path d="M0,-5l4,5l-4,5l-4,-5z" fill="{GOLD}"/></g>'
        f'<path transform="translate({CX - work["width"] * .46:.1f} 236) scale(.92)" d="{"".join(work["letters"])}" fill="{PAPER_DIM}"/>'
    )
    defs += (
        f'<path id="name" d="{"".join(name["letters"])}"/><clipPath id="letters"><use xlink:href="#name" x="{x:.1f}" y="173"/></clipPath><clipPath id="pane"><path d="{PANE}"/></clipPath>'
        + linear("ink", [(0, "#fffaf0"), (1, "#e3c894")]) + linear("shine", [(0, "#fff", 0), (.5, "#fff", .75), (1, "#fff", 0)], x2=1, y2=0) + linear("tail", [(0, "#fff8e0"), (1, "#fff8e0", 0)], x2=1, y2=0)
        + linear("night", [(0, "#0c1024"), (.6, "#1b2446"), (1, "#3a2f4c")]) + linear("room", [(0, "#140a0a"), (1, "#3a1a14")]) + linear("wax", [(0, "#f6e6c6"), (1, "#b99f74")])
        + radial("moonlight", "#9fb0ea", .5) + radial("warm", CANDLE, .6) + radial("rose", "#d08f96", .11) + radial("blue", "#8ba0e6", .12) + radial("amber", CANDLE, .08)
    )
    return svg(W, H, f"{NAME}. {WORK}", body, css, defs)


def tags():
    """The four topics, as thin gold outlines."""
    words, gap, pad, x, body = ["Computer Engineering", "Machine Learning", "Data Analysis", "Erasmus+ Hungary"], 12, 16, 1, []
    for word in words:
        w = round(len(word) * 7.5 + 2 * pad)
        last = word == words[-1]
        body.append(f'<rect x="{x}" y="1" width="{w}" height="28" rx="14" fill="{GOLD if last else "#1a0f11"}" fill-opacity="{.95 if last else .9}" stroke="{GOLD}" stroke-opacity=".7"/>'
                    + text(x + w / 2, 20, word, 15, "#1a0d10" if last else PAPER_DIM, "middle", f'textLength="{w - 2 * pad}"'))
        x += w + gap
    return svg(x - gap + 1, 30, ", ".join(words), "".join(body))
