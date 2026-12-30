"""Draws assets/erasmus.png: arriving at night in front of the twin-towered Votive Church of Szeged. One unit is four metres."""
import random
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from engine import *
from lettering import word

W, H = 400, 180
MAN, POST = np.array([-3.96, 0, -21.05], F), np.array([-6.5, 0, -19.7], F)
LAMP = POST + np.array([0, 1.12, -.05], F)
DOOR = np.array([0, .7, -4.2], F)
MOON = np.array([-.17, .47, .87], F)
MOON /= np.linalg.norm(MOON)
TX, TW, TOP, TIP = 3.7, 1.35, 14.2, 22.4


def box(x, y, z, bx, by, bz):
    a, b, c = np.abs(x) - bx, np.abs(y) - by, np.abs(z) - bz
    return np.minimum(np.maximum.reduce([a, b, c]), 0) + np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2 + np.maximum(c, 0) ** 2)


def spire(x, y, z, base, tip, r):
    k = np.clip((tip - y) / (tip - base), 0, 1) * r
    a, c = np.abs(x), np.abs(z)
    return np.maximum(np.maximum(np.maximum(a, c), (a + c) * .74) - k, base - y) * .93


def church(p):
    x, y, z = p
    ax = np.abs(x) - TX
    shaft = box(ax, y - TOP / 2, z, TW, TOP / 2, TW)
    for level in (2.0, 4.6, 7.2):                                         # blind arcades
        niche = np.maximum(arch(np.abs(ax) - .5, y, .3, level + 1.1, 1), level - y)
        shaft = np.maximum(shaft, -np.maximum(niche, np.abs(np.abs(z) - TW) - .16))
    bell = np.maximum(arch(np.abs(ax) - .45, y, .33, 12.6, 1), 10.9 - y)
    bell2 = np.maximum(arch(np.abs(z) - .45, y, .33, 12.6, 1), 10.9 - y)
    shaft = np.maximum(shaft, -np.minimum(bell, bell2))
    ledge = np.minimum.reduce([box(ax, y - k, z, TW + .1, .09, TW + .1) for k in (1.7, 4.3, 6.9, 10.4, TOP)])
    top = spire(ax, y, z, TOP, TIP, 1.2)
    pin = spire(np.abs(ax) - 1.12, y, np.abs(z) - 1.12, TOP, TOP + 2.1, .22)
    nave = np.maximum(box(x, y - 5, z - 5, 2.5, 5, 6), 0 * x)
    gable = np.maximum(np.maximum((np.abs(x) * .78 + y - 11.6) * .79, np.abs(z - 5) - 6), 9.5 - y)
    porch = np.maximum(box(x, y - 1.8, z + 1.4, 1.7, 1.8, .8), (np.abs(x) * .8 + y - 4.1) * .78)
    portal = np.maximum(arch(x, y, .95, 1.5, 1), -y - 1)
    porch = np.maximum(porch, -np.maximum(portal, np.abs(z + 2.2) - .75))
    for i in range(3):
        rim = np.abs(arch(x, y, .95 - i * .16, 1.5, 1)) - .05
        porch = np.minimum(porch, np.maximum(rim, np.abs(z + 2.0 - i * .2) - .07))
    dome = np.maximum(np.sqrt(x * x + ((y - 11) * .8) ** 2 + (z - 11) ** 2) - 3.1, 9 - y)
    lantern = spire(x, y, z - 11, 14.4, 18, .55)
    return np.minimum.reduce([shaft, ledge, top, pin, nave, gable, porch, dome, lantern])


def wings(p):
    """The arcaded buildings that close the square."""
    x, y, z = p
    out = np.full_like(x, 99)
    for side, face in ((-1, 14.5), (1, 11.5)):
        inside = face + 3 - side * x
        zc = z - 2.4 * np.round(z / 2.4)
        wall = box(side * x - face - 3, y - 2.6, z + 12, 3, 2.6, 18)
        wall = np.maximum(wall, -np.maximum(np.maximum(arch(zc, y, .82, 1.15, 1), -y - 1), side * x - face - 1.6))
        roof = np.maximum((side * x - face) * -.55 + y - 5.3, np.maximum(4.9 - y, np.abs(z + 12) - 18)) * .85
        roof = np.maximum(roof, face - .25 - side * x)
        out = np.minimum.reduce([out, wall, roof])
    back = box(np.abs(x) - 13, y - 2.4, z - 8, 7.5, 2.4, 1.5)
    return np.minimum(out, back)


def person(p):
    x, y, z = (p[0] - MAN[0]) * 4, p[1] * 4, (p[2] - MAN[2]) * 4
    r = np.sqrt(x * x + (z * 1.25) ** 2)
    coat = np.maximum(r - (.33 - .15 * np.clip(y / 1.4, 0, 1)), np.maximum(.35 - y, y - 1.42)) * .8
    shoulders = np.sqrt((x / 1.6) ** 2 + ((y - 1.36) / .8) ** 2 + z * z) - .15
    head = np.sqrt(x * x + ((y - 1.66) * .85) ** 2 + z * z) - .13
    legs = np.maximum(np.sqrt((np.abs(x) - .11) ** 2 + z * z) - .075, y - .5)
    case = np.minimum(box(x - .52, y - .3, z, .3, .23, .1), np.maximum(np.abs(np.sqrt((x - .52) ** 2 + (y - .55) ** 2) - .1) - .025, np.abs(z) - .03))
    arm = np.maximum(np.sqrt((x - .3 - (1.3 - y) * .22) ** 2 + z * z) - .055, np.maximum(.6 - y, y - 1.35))
    return np.minimum.reduce([coat, shoulders * .7, head, legs, case, arm]) / 4


def post(p):
    x, y, z = p[0] - POST[0], p[1], p[2] - POST[2]
    r = np.sqrt(x * x + z * z)
    pole = np.maximum(r - .018 - .03 * (y < .16), y - 1.0)
    cap = np.maximum(np.maximum(r - np.clip((1.36 - y) * .5, 0, .1), 1.2 - y), y - 1.35) * .8
    cage = np.maximum(np.abs(np.maximum(np.abs(x), np.abs(z)) - .07) - .008, np.maximum(np.maximum(1.0 - y, y - 1.2), .055 - np.minimum(np.abs(x), np.abs(z))))
    return np.minimum.reduce([pole, cap, cage])


def scene(p):
    return np.minimum.reduce([church(p), wings(p), person(p), post(p), p[1]])


def sky(d):
    k = 1 / np.maximum(d[1] + .12, .05)
    u, v = d[0] * k, d[2] * k
    cloud = .5 * noise(u * 1.1 + 3, v * 1.6) + .3 * noise(u * 2.6, v * 3.7 + 9) + .2 * noise(u * 6, v * 8)
    m = d[0] * MOON[0] + d[1] * MOON[1] + d[2] * MOON[2]
    glow = np.exp((m - 1) * 34) * .34 + np.exp((m - 1) * 5) * .11
    spots = noise(d[0] * 60 + 5, d[1] * 60) * .55 + noise(d[0] * 130, d[1] * 130 + 4) * .2
    disc = (m > .99915) * (1.05 - .75 * np.clip(spots - .22, 0, 1))
    veil = np.clip((cloud - .38) * 2.6, 0, 1)
    return np.clip(disc * (1 - veil * .55) + glow * (.45 + 1.1 * veil) + .012 + .03 * veil, 0, 1.2)


def surface(p, n):
    x, y, z = p
    s = np.where(np.abs(n[0]) > .6, z, x)
    brick = (np.abs(y % .24 - .12) > .1) | (np.abs((s + np.floor(y / .24) % 2 * .3) % .6 - .3) > .28)
    wall = (.42 + .3 * noise(s * 2, y * 2)) * np.where(brick, .72, 1)
    paving = (.3 + .35 * hash2(np.floor(x / .5), np.floor(z / .5))) * np.where((np.abs(x % .5 - .25) > .22) | (np.abs(z % .5 - .25) > .22), .5, 1)
    return np.where((y < .03) & (n[1] > .7), paving, wall).astype(F)


def lit(p):
    """Windows, clocks and lanterns that shine by themselves."""
    x, y, z = p
    ax = np.abs(x) - TX
    front = (z < -TW + .05) & (z > -TW - .3) & (np.abs(ax) < TW)
    r = np.hypot(ax, y - 9.55)
    clock = front & (r < .55) & ~((np.abs(ax) < .05) & (y > 9.55)) & ~((np.abs(y - 9.55) < .05) & (ax > 0) & (r < .38))
    rx, ry = x, y - 7.4
    rr, t = np.hypot(rx, ry), np.arctan2(ry, rx)
    rose = (np.abs(x) < 2) & (z < -.8) & (z > -1.3) & (rr < 1.15) & (rr > .25) & (np.abs(np.sin(t * 4)) * rr > .13) & (np.abs(rr - .72) > .06)
    inside = (np.abs(x) < .62) & (y < 2.1) & (z > -1.75) & (z < -.5)
    wing = (np.abs(x) > 11.2) & (np.abs(y - 3.5) < .42) & (z < 5) & (np.abs((z % 1.2) - .6) < .2)
    lived = hash2(np.floor(z / 1.2), np.sign(x) * 3 + 5) > .72
    return .8 * clock + .75 * rose + .85 * inside + .55 * (wing & lived)


def shade(o, d, lamp, bounce=True):
    t = march(scene, o, d, 75, steps=120, eps=.006)
    p = o + d * t
    out = t > 74
    n = normal(scene, p, .012)
    dark = (person(p) < .015) | (post(p) < .01)
    albedo = np.where(dark, .05, surface(p, n))
    q = p + n * .03
    rim = np.clip(MOON @ n, 0, 1)
    cold = albedo * (.02 + .035 * np.clip(n[1], 0, 1) + .22 * rim + .035 * np.abs(n[0]))
    warm = np.zeros_like(cold)
    v = LAMP[:, None] - q
    dist = np.linalg.norm(v, axis=0)
    warm += lamp * .95 * np.clip(np.sum(v / dist * n, 0) * .85 + .15, 0, 1) / (.12 + .42 * dist ** 2) * shadow(scene, q, LAMP, 12) * np.where(post(p) < .02, .3, 1)
    v = DOOR[:, None] - q
    dist = np.linalg.norm(v, axis=0)
    warm += 2.6 * np.clip(np.sum(v / dist * n, 0) * .7 + .3, 0, 1) / (1.2 + .22 * dist ** 2)
    for sx in (-1, 1):                                                     # floodlights at the foot of the towers
        v = np.array([[sx * TX], [.3], [-4.6]], F) - q
        dist = np.linalg.norm(v, axis=0)
        warm += 1.55 * np.clip(np.sum(v / dist * n, 0) * .9 + .1, 0, 1) / (1 + .03 * dist ** 2) * (np.abs(p[0]) < 6)
    warm = warm * albedo * .8 + lit(p) * ~dark
    cold, warm = np.where(out, sky(d), cold), np.where(out, 0, warm)
    if bounce:
        wet = (p[1] < .02) & (n[1] > .7) & ~out
        dr = d[:, wet].copy()
        dr[1] *= -1
        dr[0] += (noise(p[0, wet] * 7, p[2, wet] * 2.2) - .5) * .05
        dr[1] += (noise(p[0, wet] * 3 + 5, p[2, wet] * 5) - .5) * .03
        c2, w2, _ = shade(p[:, wet] + np.array([[0], [.02], [0]], F), dr, lamp, False)
        puddle = .25 + .6 * (noise(p[0, wet] * .8, p[2, wet] * .8) > .45)
        cold[wet] += c2 * puddle * .75
        warm[wet] += w2 * puddle * .75
    return cold, warm, t


def render(lamp=1.0, aa=2):
    o, d = rays(W * aa, H * aa, (-4.2, .42, -25), (-3.9, 7.7, -2), 50)

    def pixels(o, d):
        cold, warm, t = shade(o, d, lamp)
        mist = 1 - np.exp(-np.minimum(t, 60) * .006)
        low = np.exp(-np.maximum(o[1] + d[1] * np.minimum(t, 40), 0) / 3.2)
        cold = cold * (1 - mist * .5) + mist * (.02 + .09 * low * noise(d[0] * 9 + 4, d[1] * 22))
        close = o + d * np.maximum(np.sum((LAMP[:, None] - o) * d, 0), 0)
        r2 = np.sum((close - LAMP[:, None]) ** 2, 0)
        seen = np.linalg.norm(LAMP - o[:, 0]) < t + .2
        return cold, warm + lamp * seen * (1.5 * (r2 < .0022) + .012 / (.02 + r2 * 2.2))

    shrink = lambda a: a.reshape(H, aa, W, aa).mean((1, 3))
    return [shrink(a) for a in in_tiles(pixels, o, d)]


def draw(args):
    return finish(*render(**args), W, H)


BATS = [np.array([[0, 1, 0, 0, 0, 1, 0], [1, 1, 1, 0, 1, 1, 1], [1, 0, 1, 1, 1, 0, 1], [0, 0, 0, 1, 0, 0, 0]]),
        np.array([[0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 1, 0, 0], [1, 1, 1, 1, 1, 1, 1], [1, 0, 0, 1, 0, 0, 1]])]
STEP, STEPS = 125, 96


def build(views):
    rng, frames = random.Random(11), []
    flock = [(rng.randrange(200, 266), rng.randrange(22, 62), rng.randrange(40, 110), rng.randrange(8, 20), rng.uniform(0, 6.28), rng.choice([1, -1]), rng.randrange(2)) for _ in range(7)]
    blinks = {start + k * 2 for start in (17, 41, 48, 79) for k in range(rng.choice([1, 2, 3]))}
    place = word("SZEGED, HUNGARY", 17, spacing=1.6, top=6, bottom=5.4)
    when = word("17 JUNE TO 11 AUGUST 2026", 11, font="bold", spacing=1.6, top=6, bottom=5.4)
    for i in range(STEPS):
        a = views[i in blinks].copy()
        for cx, cy, rx, ry, turn, way, beat in flock:
            t = turn + way * 2 * np.pi * i / STEPS
            x, y = int(cx + rx * np.cos(t)), int(cy + ry * np.sin(2 * t))
            if 0 <= y < H - 4 and 0 <= x < W - 7:
                paste(a, np.where(BATS[(i // 2 + beat) % 2], 0, CLEAR), x, y)
        paste(a, place, 9, 8)
        paste(a, when, 9, 25)
        frames.append((a, STEP))
    return frames


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as pool:
        save(Path(__file__).resolve().parents[2] / "assets" / "erasmus.png", build(list(pool.map(draw, [dict(), dict(lamp=.35)]))))
