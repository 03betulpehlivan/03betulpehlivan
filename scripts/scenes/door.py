"""Draws assets/exit.png: the door that old horror games made you watch between two rooms."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from engine import *

W, H = 400, 190
HW, SPRING, RISE, DEEP = 1.0, 1.95, 1.3, 15.0


def leaf(p, angle):
    """Coordinates on the door itself, which turns on hinges at x = -1."""
    c, s = np.cos(angle), np.sin(angle)
    x, z = p[0] + HW, p[2] - .12
    return x * c + z * s - HW, p[1], -x * s + z * c


def door(p, angle):
    x, y, z = leaf(p, angle)
    slab = np.maximum(arch(x, y, HW - .02, SPRING, RISE), np.maximum(np.abs(z) - .06, .02 - y))
    straps = np.minimum.reduce([np.maximum(np.maximum(np.abs(y - k) - .075, np.abs(z) - .085), np.maximum(x - .72, -HW - x)) for k in (.62, 1.9)])
    ring = np.sqrt((np.sqrt((x - .7) ** 2 + (y - 1.12) ** 2) - .1) ** 2 + (z + .1) ** 2) - .02
    plate = np.maximum(np.sqrt((x - .7) ** 2 + (y - 1.22) ** 2) - .07, np.abs(z) - .09)
    return np.minimum.reduce([slab, straps, ring, plate]) * .9


def walls(p):
    x, y, z = p
    out = np.full_like(x, 99)
    for i in range(3):                                                    # stepped stone frame
        hole = arch(x, y, HW + .24 * i, SPRING, RISE)
        out = np.minimum(out, np.maximum(-hole, np.maximum(-.1 - .22 * i - z, z - .1 - (i == 0) * .2)))
    shafts = np.maximum(np.sqrt((np.abs(x) - HW - .36) ** 2 + (z + .42) ** 2) - .11, y - SPRING)
    corridor = np.maximum(-arch(x, y, 1.75, 2.6, 1.15), .1 - z)
    zc = z - 2.6 * np.round(z / 2.6)
    rib = np.maximum(-arch(x, y, 1.5, 2.6, 1.15), np.maximum(np.abs(zc) - .14, .4 - z))
    return np.minimum.reduce([out, shafts, corridor, rib, y, DEEP - z])


def visitor(p, at):
    x, y, z = p[0] - .05, p[1], p[2] - at
    r = np.sqrt(x * x + (z * 1.2) ** 2)
    robe = np.maximum(r - (.42 - .24 * np.clip(y / 2.1, 0, 1)), np.maximum(-y, y - 2.12)) * .8
    shoulders = np.sqrt((x / 1.8) ** 2 + (y - 2.08) ** 2 + z * z) - .13
    head = np.sqrt((x - .04) ** 2 + ((y - 2.42) * .74) ** 2 + z * z) - .12
    arms = np.maximum(np.sqrt((np.abs(x) - .27 - .05 * (2 - y)) ** 2 + z * z) - .04, np.maximum(.6 - y, y - 2.05))
    return np.minimum.reduce([robe, shoulders * .6, head, arms])


def render(angle=0.0, lamp=1.0, dolly=0.0, at=9.0, aa=2):
    w, h = W * aa, H * aa
    eye = np.array([.25 - .2 * dolly, 1.5, -3.9 + 2.2 * dolly], F)
    o, d = rays(w, h, eye, (0, 1.62, 0), 52)
    light = np.array([.75, 1.55, eye[2] + 1.55], F)
    sdf = lambda p: np.minimum.reduce([walls(p), door(p, angle), visitor(p, at)])

    def pixels(o, d):
        t = march(sdf, o, d, 24, steps=100)
        p = o + d * t
        n = normal(sdf, p, .008)
        wood, ghost = door(p, angle) < .025, visitor(p, at) < .04
        x, y, z = leaf(p, angle)
        plank = np.floor((x + HW) / .235)
        grain = .3 + .2 * hash2(plank, plank + 3) + .22 * noise(x * 26 + plank * 9, y * 1.7)
        grain = np.where(np.abs((x + HW) % .235 - .117) > .103, .05, grain)
        iron = (np.abs(z) > .066) & (np.abs(z) < .2)
        studs = iron & (np.abs((x + HW) % .235 - .117) < .03)
        grain = np.where(iron, np.where(studs, .75, .2), grain)
        s = np.where(np.abs(n[0]) > .6, p[2], p[0])
        joint = (np.abs(p[1] % .46 - .23) > .2) | (np.abs((s + np.floor(p[1] / .46) % 2 * .4) % .8 - .4) > .37)
        stone = (.3 + .3 * noise(s * 2.2, p[1] * 2.2) + .15 * noise(s * 9, p[1] * 9)) * np.where(joint, .5, 1)
        flags = (.25 + .3 * hash2(np.floor(p[0] / .7), np.floor(p[2] / .7)))
        albedo = np.where(ghost, .035, np.where(wood, grain, np.where((p[1] < .02) & (n[1] > .7), flags, stone)))
        q = p + n * .03
        v = light[:, None] - q
        dist = np.linalg.norm(v, axis=0)
        warm = lamp * 3.4 * albedo * np.clip(np.sum(v / dist * n, 0) * .85 + .15, 0, 1) / (.5 + .75 * dist ** 2) * shadow(sdf, q, light, 10)
        v = np.array([[0], [2.6], [DEEP - .6]], F) - q
        dist = np.linalg.norm(v, axis=0)
        beyond = p[2] > .15
        cold = albedo * np.where(beyond, .9 * np.clip(np.sum(v / dist * n, 0) * .7 + .3, 0, 1) * np.exp(-dist / 8) + .02, .012)
        spill = np.sin(min(angle, 1.5))                                        # light that falls out over the threshold
        cold += albedo * spill * .3 * ((p[1] < .03) & (np.abs(p[0]) < .95 + .1 * -p[2]) & ~beyond) * np.exp(p[2] * .9)
        pane = arch(p[0], p[1], .85, 2.5, 1.5)
        window = (p[2] > DEEP - .1) & (pane < 0) & (p[1] > .9) & (np.abs(p[0]) > .05) & (np.abs(p[1] % .7 - .35) > .04)
        cold = np.where(window, .95, cold)
        for i in range(24):                                                    # mist in the corridor
            a = o + d * (t * (i + .5) / 24)
            cold += (a[2] > .2) * (.5 + noise(a[0] * 1.2 + a[2] * .4, a[1] * 1.3)) * np.exp(-(DEEP - a[2]) / 6) * t / 24 * .05
        return cold, warm

    cold, warm = in_tiles(pixels, o, d)
    X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h))
    vig = np.clip(1.25 - 1.25 * (X ** 2) - .35 * Y ** 2, 0, 1).ravel().astype(F)
    shrink = lambda a: (a * vig).reshape(H, aa, W, aa).mean((1, 3))
    return shrink(cold), shrink(warm)


def draw(args):
    return finish(*render(**args), W, H)


def smooth(t):
    return t * t * (3 - 2 * t)


# Closed (steady, dim), twelve steps of opening, then the visitor comes closer each time the lantern fails.
OPENING = [dict(angle=1.72 * smooth(k / 12), dolly=.8 * smooth(k / 12), lamp=1 - .42 * smooth(k / 12)) for k in range(1, 13)]
WIDE = dict(angle=1.72, dolly=.8)
FRAMES = [dict(), dict(lamp=.72)] + OPENING + [dict(WIDE, lamp=.3), dict(WIDE, lamp=.4, at=5.2), dict(WIDE, lamp=.06, at=5.2), dict(WIDE, lamp=.3, at=2.0)]


def build(views):
    views = views + [np.zeros((H, W), np.uint8)]
    low, far, nearer, dark, near, black = 14, 13, 15, 16, 17, 18
    beats = [(0, 0), (500, 1), (620, 0), (1500, 1), (1600, 0)] + [(2400 + k * 240, 2 + k) for k in range(12)]
    beats += [(6400, low), (6500, far), (6850, low), (7000, black), (7350, nearer), (8300, dark), (8420, nearer), (8900, dark), (9000, black), (9400, near), (10300, black), (12000, 0)]
    return [(views[shown], after - start) for (start, shown), (after, _) in zip(beats, beats[1:])]


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        save(Path(__file__).resolve().parents[2] / "assets" / "exit.png", build(list(pool.map(draw, FRAMES))))
