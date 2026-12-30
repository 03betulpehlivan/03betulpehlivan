"""Turns the calligraphic titles into vector drawings (scripts/lettering.json).

Only needed when a title, quote or motto changes. Runs locally on Windows,
because it draws with the Gabriola typeface that ships with the system:

    pip install fonttools
    python scripts/make_lettering.py

The daily workflow never runs this; it only reads the finished drawings.
"""
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from texts import MOTTOS, PHASES, QUOTES, TITLES

FONT = "C:/Windows/Fonts/Gabriola.ttf"
OUT = Path(__file__).with_name("lettering.json")

# Hand-picked swashes for the name: letter index -> alternate glyph.
NAME = "Betül Pehlivan"
NAME_SWASHES = {0: "glyph01491", 6: "glyph00892", 9: "glyph01563"}

font = TTFont(FONT)
glyphs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
SCALE = 1000 / font["head"].unitsPerEm


def swash_map():
    """Capital -> modest swash form (the stylistic set where B is glyph00862)."""
    gsub, found = font["GSUB"].table, {}
    for lookup in gsub.LookupList.Lookup:
        for sub in lookup.SubTable:
            sub = getattr(sub, "ExtSubTable", sub)
            mapping = getattr(sub, "mapping", None)
            if mapping and mapping.get("B") == "glyph00862":
                found.update(mapping)
    return found


SWASH = swash_map()
paths, index = [], {}


def outline(glyph):
    if glyph not in index:
        pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
        glyphs[glyph].draw(TransformPen(pen, (SCALE, 0, 0, -SCALE, 0, 0)))
        index[glyph] = len(paths)
        paths.append(pen.getCommands())
    return index[glyph]


def draw(text, swashes=None, swash_initial=False, word_gap=0):
    x, run = 0, []
    for i, char in enumerate(text):
        glyph = cmap[ord(char)]
        if swashes and i in swashes:
            glyph = swashes[i]
        elif swash_initial and i == 0:
            glyph = SWASH.get(glyph, glyph)
        if char != " ":
            run.append([round(x), outline(glyph)])
        x += hmtx[glyph][0] * SCALE + (word_gap if char == " " else 0)
    return {"text": text, "w": round(x), "run": run}


art = {"name": draw(NAME, NAME_SWASHES, word_gap=70)}
art |= {f"title.{k}": draw(v, swash_initial=True) for k, v in TITLES.items()}
art |= {f"quote.{i}": draw(v) for i, v in enumerate(QUOTES)}
art |= {f"motto.{i}": draw(v[0], swash_initial=True) for i, v in enumerate(MOTTOS)}
art |= {f"phase.{i}": draw(v, swash_initial=True) for i, v in enumerate(PHASES)}

OUT.write_text(json.dumps({"paths": paths, "art": art}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"{len(art)} drawings, {len(paths)} shapes, {OUT.stat().st_size // 1024} KB")
