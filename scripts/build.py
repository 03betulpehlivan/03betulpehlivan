"""Rebuilds every picture in assets/ from live data. Standard library only.

    python scripts/build.py              refresh data and redraw
    python scripts/build.py --candles    also light candles from open "candle: ..." issues

If a service is unreachable, the last good answer in data/state.json is used.
"""
import json
import math
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import cards
import hero
import panels
import shelf
from texts import MOTTOS, PHASES

ROOT = Path(__file__).resolve().parent.parent
ASSETS, STATE, GUESTS = ROOT / "assets", ROOT / "data" / "state.json", ROOT / "data" / "guestbook.json"
USER = "03betulpehlivan"
API = "https://api.github.com"
GOLD_API = f"https://{USER}.github.io/turkey-gold-price-forecast/api/tahmin"
TURKEY = timezone(timedelta(hours=3))

NOT_CODE = {"Jupyter Notebook", "HTML", "CSS", "SCSS", "CMake"}
FLUTTER_SCAFFOLD = {"C++", "C", "Swift", "Objective-C", "Kotlin", "Java", "Ruby"}
FLAMES = ("gold", "rose", "sage")


def fetch(url):
    headers = {"User-Agent": "profile-library", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(API):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def read(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


# ------------------------------------------------------------------ live data

def repositories():
    repos = [r for r in fetch(f"{API}/users/{USER}/repos?per_page=100&sort=pushed") if not r["fork"] and r["name"] != USER]
    commits = [[r["name"], r["pushed_at"][:10]] for r in repos]
    totals = {}
    for repo in repos:
        for language, size in fetch(repo["languages_url"]).items():
            generated = repo["language"] == "Dart" and language in FLUTTER_SCAFFOLD
            if language not in NOT_CODE and not generated:
                totals[language] = totals.get(language, 0) + size
    whole = sum(totals.values())
    shares = sorted(((k, round(v / whole, 4)) for k, v in totals.items()), key=lambda kv: -kv[1])
    return {"commits": commits[:4], "languages": [[k, v] for k, v in shares if v >= .01][:6]}


def gold_compass():
    ahead, card, year = (fetch(f"{GOLD_API}/{name}.json") for name in ("ufuklar", "canli-karne", "bu-yil-yarisma"))
    return {
        "date": ahead["bilgi_gunu"], "close": ahead["son_kapanis"],
        "scored": sum(h["puanlanan"] for h in card["ufuklar"]), "held95": sum(h["tuttu95"] for h in card["ufuklar"]),
        "horizons": [{"days": h["ufuk_gun"], "lo80": h["aralik80"][0], "hi80": h["aralik80"][1], "lo95": h["aralik95"][0], "hi95": h["aralik95"][1]}
                     for h in ahead["ufuklar"]],
        "days": [{"date": d["tarih"], "close": d["gercek"], "lo": d["lo80"], "hi": d["hi80"]} for d in year["gunler"][-45:]],
    }


def refresh(state):
    for key, source in (("github", repositories), ("gold", gold_compass)):
        try:
            state[key] = source()
        except Exception as error:  # keep yesterday's answer rather than break the page
            if key not in state:
                raise
            print(f"warning: {key} not refreshed ({error}); using saved data", file=sys.stderr)
    return state


# ------------------------------------------------------------------ sky

def moon_tonight(when):
    """Phase and lit share from the Moon's elongation (Meeus, Astronomical Algorithms, ch. 48)."""
    t = ((when - datetime(2000, 1, 1, 12, tzinfo=timezone.utc)).total_seconds() / 86400) / 36525
    d = 297.8501921 + 445267.1114034 * t
    m, mp = math.radians(357.5291092 + 35999.0502909 * t), math.radians(134.9633964 + 477198.8675055 * t)
    dr = math.radians(d)
    elongation = (d + 6.289 * math.sin(mp) - 2.1 * math.sin(m) + 1.274 * math.sin(2 * dr - mp)
                  + .658 * math.sin(2 * dr) + .214 * math.sin(2 * mp) + .11 * math.sin(dr)) % 360
    index = round(elongation / 45) % 8
    return {"phase": elongation / 360, "index": index, "name": PHASES[index], "lit": round(50 * (1 - math.cos(math.radians(elongation))))}


def season(month):
    return ("winter", "spring", "summer", "autumn")[month % 12 // 3]


# ------------------------------------------------------------------ candles

def light_candles(guests):
    """Reads open issues titled "candle: <colour>". Only the username and one of three colours are kept."""
    lit = []
    for issue in reversed(fetch(f"{API}/repos/{USER}/{USER}/issues?state=open&per_page=50")):
        title = re.fullmatch(r"candle:\s*(\w+)\s*", issue["title"].lower())
        name = issue["user"]["login"]
        if "pull_request" in issue or not title or not re.fullmatch(r"[A-Za-z0-9-]{1,39}", name):
            continue
        flame = title[1] if title[1] in FLAMES else "gold"
        guests = [g for g in guests if g["user"] != name] + [{"user": name, "flame": flame, "date": issue["created_at"][:10]}]
        lit.append(int(issue["number"]))
    if os.environ.get("LIT_ISSUES"):
        Path(os.environ["LIT_ISSUES"]).write_text("\n".join(map(str, lit)), encoding="utf-8")
    return guests


# ------------------------------------------------------------------ drawing

def main():
    now = datetime.now(TURKEY)
    today = now.date().isoformat()
    state = refresh(read(STATE, {}))
    guests = read(GUESTS, [])
    if "--candles" in sys.argv:
        guests = light_candles(guests)
    write(STATE, state)
    write(GUESTS, guests)

    # The moon is drawn for 21:00 in Turkey, so the picture is the same all day.
    moon = moon_tonight(now.replace(hour=21, minute=0, second=0, microsecond=0))
    github, gold = state["github"], state["gold"]
    pictures = {
        "hero": hero.render(moon["phase"], season(now.month), moon["name"]),
        "quill": shelf.quill(),
        "divider": panels.divider(),
        "footer": panels.footer(),
        "almanac": panels.almanac(today, moon, github["commits"], now.toordinal() % len(MOTTOS)),
        "flasks": panels.flasks(github["languages"]),
        "candles": panels.candles(guests),
        "shelf/left": shelf.bookend("left"),
        "shelf/right": shelf.bookend("right"),
        "volumes/1-breast-cancer": cards.breast(),
        "volumes/2-eudi-wallet": cards.eudi(),
        "volumes/3-gold-compass": cards.gold(gold),
        "volumes/4-wedsync": cards.wedsync(),
        "volumes/5-roastify": cards.roastify(),
        "volumes/6-turinglab": cards.turing(),
    }
    pictures |= {f"shelf/{i + 1}": shelf.book(i) for i in range(6)}
    pictures |= {f"candle-{flame}": panels.candle_button(flame) for flame in FLAMES}
    for name, picture in pictures.items():
        path = ASSETS / f"{name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(picture, encoding="utf-8", newline="\n")
    print(f"{len(pictures)} pictures, {sum(map(len, pictures.values())) // 1024} KB. Moon: {moon['name']}, {moon['lit']}% lit. Candles: {len(guests)}.")


if __name__ == "__main__":
    main()
