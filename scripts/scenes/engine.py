"""A tiny ray marcher with an old-game finish: real light and shadow, then a dozen colours and ordered dithering.

Runs locally only (numpy, scipy, Pillow). The daily workflow just uses the finished pictures.
"""
import os
import struct
import zlib
from itertools import groupby

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")                        # one thread per frame; frames run side by side
import numpy as np

F = np.float32
COLD = ["#070709", "#0e1114", "#1b2126", "#343d42", "#606c6c", "#9ea69b", "#dcd8c6"]
WARM = ["#070709", "#1a0d09", "#3a180e", "#6e2e14", "#b36124", "#e6a554", "#fbe2a6"]
BAYER = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22],
                  [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25], [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]], F) / 64


def rgb(color):
    return tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))


def rays(w, h, eye, target, fov):
    eye, target = np.array(eye, F), np.array(target, F)
    f = target - eye
    f /= np.linalg.norm(f)
    r = np.cross(np.array([0, 1, 0], F), f)
    r /= np.linalg.norm(r)
    u = np.cross(f, r)
    t = np.tan(np.radians(fov) / 2)
    xs = (np.arange(w, dtype=F) + .5 - w / 2) / (h / 2) * t
    ys = (h / 2 - np.arange(h, dtype=F) - .5) / (h / 2) * t
    X, Y = np.meshgrid(xs, ys)
    d = f[:, None] + r[:, None] * X.ravel() + u[:, None] * Y.ravel()
    d /= np.linalg.norm(d, axis=0)
    return np.repeat(eye[:, None], w * h, 1).astype(F), d.astype(F)


def march(sdf, o, d, far, steps=110, eps=.012):
    t = np.zeros(o.shape[1], F)
    alive = np.arange(o.shape[1])
    for _ in range(steps):
        if not len(alive):
            break
        dist = sdf(o[:, alive] + d[:, alive] * t[alive])
        t[alive] += dist * .92
        alive = alive[(dist > eps * (1 + t[alive] * .15)) & (t[alive] < far)]
    return np.minimum(t, far)


def normal(sdf, p, e=.02):
    k = np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], F)
    g = sum(np.outer(v, np.ones(p.shape[1], F)) * sdf(p + v[:, None] * e) for v in k)
    return g / (np.linalg.norm(g, axis=0) + 1e-9)


def shadow(sdf, p, light, k=9, steps=34):
    v = light[:, None] - p
    dist = np.linalg.norm(v, axis=0)
    v = v / dist
    t, lit = np.full(p.shape[1], .06, F), np.ones(p.shape[1], F)
    alive = np.flatnonzero(dist < 16)
    for _ in range(steps):
        if not len(alive):
            break
        ta = t[alive]
        h = sdf(p[:, alive] + v[:, alive] * ta)
        lit[alive] = np.minimum(lit[alive], np.clip(k * h / ta, 0, 1))
        t[alive] = ta + np.clip(h, .03, 1.2)
        alive = alive[(lit[alive] > .01) & (t[alive] < dist[alive] - .12)]
    return lit


def in_tiles(shader, o, d, size=12000):
    """Shades a few thousand rays at a time, so the arrays stay in the processor's cache."""
    parts = [shader(o[:, i:i + size], d[:, i:i + size]) for i in range(0, o.shape[1], size)]
    return [np.concatenate(p) for p in zip(*parts)]


def hash2(a, b):
    s = np.sin(a * 127.1 + b * 311.7) * 43758.547
    return (s - np.floor(s)).astype(F)


def noise(x, y):
    xi, yi = np.floor(x), np.floor(y)
    xf, yf = x - xi, y - yi
    u, v = xf * xf * (3 - 2 * xf), yf * yf * (3 - 2 * yf)
    return ((hash2(xi, yi) * (1 - u) + hash2(xi + 1, yi) * u) * (1 - v) + (hash2(xi, yi + 1) * (1 - u) + hash2(xi + 1, yi + 1) * u) * v)


def arch(a, y, hw, spring, rise=1.25):
    """2D distance to a pointed arch opening (negative inside), a = offset from its axis."""
    a = np.abs(a)
    R = hw * (rise * rise + 1) / 2
    above = np.sqrt((a + R - hw) ** 2 + np.maximum(y - spring, 0) ** 2) - R
    return np.where(y > spring, above, a - hw)


def finish(cold, warm, w, h, gamma=.62, spread=1.0):
    """Two light channels -> 13 colours. The dither pattern is fixed to the screen, so it never shimmers."""
    cold, warm = cold.reshape(h, w), warm.reshape(h, w)
    b = np.tile(BAYER, (h // 8 + 1, w // 8 + 1))[:h, :w]
    b2 = np.tile(BAYER.T[::-1], (h // 8 + 1, w // 8 + 1))[:h, :w]
    total = np.clip(cold + warm, 0, 1) ** gamma
    level = np.clip(np.floor(total * 6 + (b - .5) * spread + .5), 0, 6).astype(np.uint8)
    hot = (warm / (cold + warm + 1e-6)) > (.28 + b2 * .44)
    return np.where(hot & (level > 0), level + 6, level).astype(np.uint8)


PALETTE = [rgb(c) for c in COLD + WARM[1:]] + [(0, 0, 0)] * 3   # index 15 is kept for "transparent"


CLEAR = 15


def _chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def _rows(index, scale):
    """Four bits per pixel. Repeated rows are stored as "same as above", which costs almost nothing."""
    a = np.repeat(index, scale, 1)
    a = np.pad(a, ((0, 0), (0, a.shape[1] % 2)))
    packed, blank = (a[:, ::2] << 4 | a[:, 1::2]).astype(np.uint8), bytes(a.shape[1] // 2)
    return zlib.compress(b"".join(b"\0" + row.tobytes() + (b"\2" + blank) * (scale - 1) for row in packed), 9)


def picture(frames, scale=3):
    """frames: [(palette-indexed array, milliseconds), ...] -> PNG, animated if there is more than one.

    GitHub serves SVG files with a policy that forbids pictures inside them, so the scenes are plain PNG files.
    """
    merged = []
    for a, ms in frames:
        if merged and np.array_equal(merged[-1][0], a):
            merged[-1][1] += ms
        else:
            merged.append([a, ms])
    h, w = merged[0][0].shape
    out = [b"\x89PNG\r\n\x1a\n", _chunk(b"IHDR", struct.pack(">IIBBBBB", w * scale, h * scale, 4, 3, 0, 0, 0)),
           _chunk(b"PLTE", b"".join(bytes(c) for c in PALETTE)), _chunk(b"tRNS", b"\xff" * 15 + b"\0")]
    if len(merged) > 1:
        out.append(_chunk(b"acTL", struct.pack(">II", len(merged), 0)))
    seq, before = 0, None
    for a, ms in merged:
        x = y = blend = 0
        part = a
        if before is not None:                                            # store only what changed
            diff = a != before
            rows, cols = np.flatnonzero(diff.any(1)), np.flatnonzero(diff.any(0))
            y, x = rows[0], cols[0]
            box = np.s_[y:rows[-1] + 1, x:cols[-1] + 1]
            part, blend = np.where(diff, a, CLEAR)[box].astype(np.uint8), 1
        data = _rows(part, scale)
        if len(merged) > 1:
            out.append(_chunk(b"fcTL", struct.pack(">IIIIIHHBB", seq, part.shape[1] * scale, part.shape[0] * scale, x * scale, y * scale, ms, 1000, 0, blend)))
            seq += 1
        if before is None:
            out.append(_chunk(b"IDAT", data))
        else:
            out.append(_chunk(b"fdAT", struct.pack(">I", seq) + data))
            seq += 1
        before = a
    return b"".join(out + [_chunk(b"IEND", b"")])


def paste(canvas, piece, x, y):
    """Puts a small picture on a scene; index 15 stays see-through."""
    h, w = piece.shape
    spot = canvas[y:y + h, x:x + w]
    spot[piece != CLEAR] = piece[piece != CLEAR]


def outline(index):
    """Pixels as vector strokes, one path per colour, so they are allowed inside an SVG."""
    out = ""
    for color in np.unique(index[index != CLEAR]):
        d, px, py = "", 0, 0
        for y, row in enumerate(index == color):
            x = 0
            for on, run in groupby(row):
                n = len(list(run))
                if on:
                    d += f"m{x - px} {y - py}h{n}"
                    px, py = x + n, y
                x += n
        out += f'<path stroke="#{"%02x%02x%02x" % PALETTE[color]}" d="M0 .5{d}"/>'
    return out


def save(path, frames):
    """The animation, and its first picture for visitors who prefer no motion."""
    path.write_bytes(picture(frames))
    path.with_name(path.stem + "-still.png").write_bytes(picture(frames[:1]))
    print(path.name, path.stat().st_size // 1024, "KB,", len(frames), "frames")
