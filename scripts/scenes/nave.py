"""The title screen: a Gothic library at night, and one person with a lantern."""
import numpy as np

from engine import *

BAY, HALF, END = 5.0, 4.0, 37.5
ARCADE, SILL, CLERE, VAULT = 3.7, 7.0, 9.2, 9.6       # heights of arches, window sills, window arches, vault
MOON = np.array([-.60, .60, -.53], F)
MOON /= np.linalg.norm(MOON)
MAN = np.array([.25, 0, 8.6], F)
LAMP = np.array([-.33, .92, 8.2], F)
GHOST = np.array([1.75, 0, 15.0], F)
GREAT = np.array([0, 7.5, END - 1.5], F)              # the great window works as a soft lamp


def wrap(z):
    return z - BAY * np.round(z / BAY)


def building(p):
    x, y, z = p
    ax, zc, zb = np.abs(x), wrap(z), wrap(z - BAY / 2)  # zc from the nearest pier, zb from mid-bay
    slab = np.abs(ax - HALF - .35) - .35
    opening = np.maximum(arch(zb, y, 1.8, ARCADE), -y - 1)
    window = np.maximum(arch(zb, y, 1.0, CLERE, 1.6), SILL - y)
    wall = np.maximum(slab, -np.minimum(opening, window))
    course = np.maximum(np.abs(ax - HALF) - .14, np.abs(y - 6.5) - .1)
    px, pz = ax - HALF, zc
    r = np.sqrt(px * px + pz * pz)
    pier = r - .4
    for sx, sz in ((-.42, 0), (0, .42), (0, -.42)):
        pier = np.minimum(pier, np.sqrt((px - sx) ** 2 + (pz - sz) ** 2) - .15)
    pier = np.minimum(pier, np.maximum(np.maximum(np.abs(px), np.abs(pz)) - .72, np.abs(y - .3) - .3))
    pier = np.minimum(pier, np.maximum(r - .72, np.abs(y - ARCADE - .05) - .15))
    shaft = np.sqrt((px + .32) ** 2 + pz * pz) - .17
    press = np.maximum(np.abs(ax - HALF - .85) - .5, np.maximum(np.abs(zb) - 1.9, y - 3.6))
    cornice = np.maximum(np.abs(ax - HALF - .8) - .62, np.maximum(np.abs(zb) - 1.95, np.abs(y - 3.65) - .1))
    vault = -arch(x, y, HALF, VAULT, 1.1)
    rib = np.maximum(-arch(x, y, HALF - .4, VAULT, 1.1), np.abs(zc) - .2)
    diag = np.maximum(-arch(x, y, HALF - .28, VAULT, 1.1), np.abs(np.abs(zc) - (HALF - ax) / HALF * BAY / 2) * .62 - .1)
    diag = np.maximum(diag, VAULT - .2 - y)
    d = np.minimum.reduce([wall, course, pier, shaft, press, cornice, vault, rib, diag, y, END - z])
    return np.minimum(d, HALF + 1.7 - ax)


def person(p):
    """Long coat, lantern held out to the side."""
    x, y, z = p[0] - MAN[0], p[1], p[2] - MAN[2]
    r = np.sqrt(x * x + (z * 1.25) ** 2)
    coat = np.maximum(r - (.36 - .17 * np.clip(y / 1.4, 0, 1)), np.maximum(.12 - y, y - 1.42)) * .8
    shoulders = np.sqrt((x / 1.75) ** 2 + ((y - 1.36) / .8) ** 2 + z * z) - .15
    head = np.sqrt(x * x + ((y - 1.64) * .85) ** 2 + z * z) - .125
    legs = np.maximum(np.sqrt((np.abs(x) - .1) ** 2 + z * z) - .07, y - .2)
    a, b = np.array([-.2, 1.3, 0], F), LAMP + np.array([0, .22, 0], F) - np.array([MAN[0], 0, MAN[2]], F)
    q, ab = np.stack([x - a[0], y - a[1], z - a[2]]), b - a
    t = np.clip((ab @ q) / (ab @ ab), 0, 1)
    arm = np.linalg.norm(q - ab[:, None] * t, axis=0) - .055
    return np.minimum.reduce([coat, shoulders * .7, head, legs, arm])


def ghost(p):
    """Too tall, too thin, and only there while the lightning lasts."""
    x, y, z = p[0] - GHOST[0], p[1], p[2] - GHOST[2]
    r = np.sqrt(x * x + (z * 1.2) ** 2)
    robe = np.maximum(r - (.5 - .3 * np.clip(y / 2.5, 0, 1)), np.maximum(-y, y - 2.55)) * .8
    shoulders = np.sqrt((x / 1.9) ** 2 + (y - 2.5) ** 2 + z * z) - .15
    head = np.sqrt((x - .05) ** 2 + ((y - 2.92) * .72) ** 2 + z * z) - .14
    arms = np.sqrt((np.abs(x) - .3 - .05 * (2.4 - y)) ** 2 + z * z) - .05
    arms = np.maximum(arms, np.maximum(.75 - y, y - 2.45))
    return np.minimum.reduce([robe, shoulders * .6, head, arms])


def scene(p):
    return np.minimum(building(p), person(p))


def haunted(p):
    return np.minimum(scene(p), ghost(p))


def through_window(p):
    """Moonlight only enters where the ray back to the moon passes a high window."""
    t = (-HALF - .35 - p[0]) / MOON[0]
    y, zb = p[1] + MOON[1] * t, wrap(p[2] + MOON[2] * t - BAY / 2)
    inside = np.maximum(arch(zb, y, 1.0, CLERE, 1.6), SILL - y)
    return ((inside < 0) & (t > 0) & (np.abs(zb) > .07) & (np.abs(y % .9 - .45) > .05)).astype(F)


def end_window(x, y):
    """Three lancets and a rose."""
    lit = np.zeros_like(x)
    for cx, hw, spring in ((0, .92, 6.9), (-2.1, .78, 5.6), (2.1, .78, 5.6)):
        a = arch(x - cx, y, hw, spring, 1.5)
        lead = (np.abs(x - cx) > .08) & (np.abs((y + .3) % 1.2 - .6) > .07)
        lit = np.maximum(lit, (a < 0) & (y > 2.4) & lead)
    r, t = np.hypot(x, y - 10.6), np.arctan2(y - 10.6, x)
    rose = (r < 1.6) & (r > .32) & (np.abs(np.sin(t * 4)) * r > .2) & (np.abs(r - 1.05) > .07)
    return np.maximum(lit, rose).astype(F)


def surface(p, n):
    """Painted detail: rows of books, tiles, damp stone."""
    x, y, z = p
    zb = wrap(z - BAY / 2)
    stone = .52 + .28 * noise(z * 1.3 + x, y * 1.3) + .2 * noise(z * 5 + x * 5, y * 5)
    joints = (np.abs((y % .9) - .45) > .41) | (np.abs(((z + (np.floor(y / .9) % 2) * .7) % 1.4) - .7) > .67)
    stone = np.where(joints & (np.abs(n[1]) < .5), stone * .6, stone)
    floor = np.where((np.floor(x / .8) + np.floor(z / .8)) % 2 > 0, .66, .3) * (.65 + .6 * noise(x * 2, z * 2))
    albedo = np.where((y < .05) & (n[1] > .7), floor, stone)
    press = (np.abs(x) > HALF + .2) & (y < 3.6) & (np.abs(zb) < 1.92) & (np.abs(n[0]) > .6)
    row, cell = np.floor(y / .5), np.floor(z / .11)
    tall, yy = .28 + .16 * hash2(cell, row), y % .5
    book = (yy < tall) & ((z % .11) > .016) & (yy > .04)
    ink = np.where(book, .15 + .85 * hash2(cell + 7, row + 3) ** 1.5, np.where(yy <= .04, .4, .02))
    ink = np.where(book & (np.abs(yy - .1) < .018), ink + .3, ink)
    return np.where(press, ink, albedo).astype(F)


def shade(o, d, moon, lamp, storm, bounce=True):
    sdf = haunted if storm else scene
    t = march(sdf, o, d, 60)
    p = o + d * t
    n = normal(sdf, p)
    figure = person(p) < .05
    if storm:
        figure |= ghost(p) < .07
    albedo = np.where(figure, .05, surface(p, n))
    q = p + n * .05
    v = GREAT[:, None] - q
    far = np.linalg.norm(v, axis=0)
    glow = np.clip(np.sum(v / far * n, 0) * .75 + .25, 0, 1) * np.exp(-far / 17) * 1.15
    sky = np.exp(-np.abs(q[1] - 8.5) / 4.5) * .05                    # what the high windows leave in the air
    direct = through_window(q) * np.clip(MOON @ n, 0, 1) * 1.0
    cold = albedo * moon * (direct + glow + sky + .014 + .016 * np.abs(n[0]))
    outside = (np.abs(p[0]) > HALF + .75) & (p[1] > SILL - .5)
    cold = np.where(outside, .62 * moon * (np.abs(wrap(p[2] - BAY / 2)) > .06), cold)
    back = p[2] > END - .12
    cold = np.where(back, end_window(p[0], p[1]) * 1.0 * moon + .03 * moon, cold)
    v = LAMP[:, None] - q
    dist = np.linalg.norm(v, axis=0)
    warm = lamp * 4.6 * np.clip(np.sum(v / dist * n, 0) * .8 + .2, 0, 1) / (1 + .75 * dist ** 2) * shadow(scene, q, LAMP)
    warm = np.where(back | outside, 0, warm * albedo)
    if bounce:
        wet = (p[1] < .05) & (n[1] > .7) & ~back
        if wet.any():
            dr = d[:, wet].copy()
            dr[1] *= -1
            dr[0] += (noise(p[0, wet] * 5, p[2, wet] * 1.6) - .5) * .06
            c2, w2, _ = shade(p[:, wet] + np.array([[0], [.05], [0]], F), dr, moon, lamp, storm, False)
            fres = .16 + .6 * (1 - np.abs(d[1, wet])) ** 5
            cold[wet] += c2 * fres
            warm[wet] += w2 * fres
    return cold, warm, t


def air(o, d, t, jitter, moon, lamp, samples=44):
    """Dust in the shafts of light."""
    cold, warm = np.zeros(o.shape[1], F), np.zeros(o.shape[1], F)
    for i in range(samples):
        p = o + d * (t * (i + jitter) / samples)
        dens = .55 + .8 * noise(p[0] * .5 + p[2] * .3, p[1] * .45)
        step = t / samples
        cold += through_window(p) * dens * step * .03
        cold += np.exp(-np.maximum(END - p[2], 0) / 13) * np.exp(-((p[0] / 3.6) ** 2)) * dens * step * .011
        r2 = np.sum((p - LAMP[:, None]) ** 2, 0)
        warm += dens / (.25 + r2) * step * .04
    return cold * min(moon, 1.15), warm * lamp


W, H = 400, 200


def render(moon=1.0, lamp=1.0, storm=False, aa=2):
    w, h = W * aa, H * aa
    o, d = rays(w, h, (0, 1.7, -.6), (0, 4.95, 20), 60)
    jitter = np.tile(BAYER, (h // 8 + 1, w // 8 + 1))[:h, :w].ravel()

    def pixels(o, dj):
        d, jitter = dj[:3], dj[3]
        cold, warm, t = shade(o, d, moon, lamp, storm)
        c2, w2 = air(o, d, t, jitter, moon, lamp)
        fog = np.exp(-t * .01)
        cold, warm = cold * fog + c2, warm * fog + w2
        close = o + d * np.maximum(np.sum((LAMP[:, None] - o) * d, 0), 0)
        r2 = np.sum((close - LAMP[:, None]) ** 2, 0)
        seen = np.linalg.norm(LAMP - o[:, 0]) < t + .4
        return cold, warm + lamp * seen * (1.8 * (r2 < .009) + .02 / (.03 + r2 * 5))

    cold, warm = in_tiles(pixels, o, np.vstack([d, jitter]))
    X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h))
    vig = np.clip(1.1 - .5 * (X ** 2 * .9 + np.clip(Y, 0, 1) ** 2 * .5), 0, 1).ravel().astype(F)
    shrink = lambda a: (a * vig).reshape(H, aa, W, aa).mean((1, 3))
    return shrink(cold), shrink(warm)
