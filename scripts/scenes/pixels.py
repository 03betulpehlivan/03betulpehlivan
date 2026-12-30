"""Draws the pixel titles of the project cards (scripts/pixels.json)."""
import json
from pathlib import Path

from engine import *
from lettering import word

OUT = Path(__file__).resolve().parents[1] / "pixels.json"
TITLES = {
    "gold": ("ALTIN PUSULASI", "THE GOLD COMPASS"), "breast": ("BREAST CANCER", "HISTOPATHOLOGY"), "wedsync": ("WEDSYNC", None),
    "roastify": ("ROASTIFY", None), "turing": ("TURINGLAB", None), "eudi": ("EUDI WALLET", "PERFORMANCE BENCHMARK"),
    "thyroid": ("RADIATION & RISK", "THYROID CANCER"), "climate": ("31 YEARS OF WEATHER", "CLIMATE BIG DATA"),
    "languages": ("LANGUAGES", None), "frameworks": ("FRAMEWORKS", None),
}


def fitted(text, size, limit, **style):
    while True:
        w = word(text, size, **style)
        if w.shape[1] <= limit:
            return {"w": w.shape[1], "h": w.shape[0], "art": outline(w)}
        size -= 1


if __name__ == "__main__":
    out = {}
    for key, (big, small) in TITLES.items():
        out[f"{key}.1"] = fitted(big, 26, 196, spacing=1.2)
        if small:
            out[f"{key}.2"] = fitted(small, 14, 196, font="bold", spacing=1.6, top=5, bottom=4.4, hot=True)
    OUT.write_text(json.dumps(out, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print("pixels.json", OUT.stat().st_size // 1024, "KB")
