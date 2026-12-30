"""Old-game lettering: Linux Libertine capitals drawn on the same coarse pixel grid as the scenes."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from engine import BAYER, CLEAR

FONTS = {"display": "C:/Windows/Fonts/LinLibertine_DR_G.ttf", "bold": "C:/Windows/Fonts/LinLibertine_RB_G.ttf", "roman": "C:/Windows/Fonts/LinLibertine_R_G.ttf"}


def mask(text, size, font="display", spacing=0.0, over=6):
    f = ImageFont.truetype(FONTS[font], size * over)
    x, widths = 0, []
    for ch in text:
        widths.append(x)
        x += f.getlength(ch) + spacing * over
    w, h = int(x - spacing * over) + 2 * over, int(size * 1.5) * over
    im = Image.new("L", (w // over * over + over, h // over * over), 0)
    d = ImageDraw.Draw(im)
    for ch, cx in zip(text, widths):
        d.text((cx + over, int(size * .12) * over), ch, 255, font=f)
    a = np.asarray(im, np.float32) / 255
    return a.reshape(a.shape[0] // over, over, a.shape[1] // over, over).mean((1, 3))


def word(text, size, font="display", spacing=0.0, top=6, bottom=4, shadow=True, hot=False):
    """Palette-indexed letters, lit from above, with a dark edge so they read over any background."""
    m = np.pad(mask(text, size, font, spacing), 2)
    rows, cols = np.where(m > .3)
    m = m[max(rows.min() - 2, 0):rows.max() + 3, max(cols.min() - 2, 0):cols.max() + 3]
    h, w = m.shape
    ramp = np.linspace(top, bottom, h)[:, None] + (np.tile(BAYER, (h // 8 + 1, w // 8 + 1))[:h, :w] - .5) * .9
    level = np.clip(np.round(ramp - (m < .62) * 1.6), 1, 6)
    out = np.full((h, w), CLEAR, np.uint8)
    if shadow:
        s = m > .3
        halo = np.zeros_like(s)
        for dy in (-1, 0, 1, 2):
            for dx in (-1, 0, 1):
                halo |= np.roll(np.roll(s, dy, 0), dx, 1)
        out[halo] = 0
    ink = m > .34
    out[ink] = (level + (6 if hot else 0))[ink].astype(np.uint8)
    return out
