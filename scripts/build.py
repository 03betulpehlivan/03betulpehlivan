"""Draws the moving pictures of the profile into assets/. Only the standard library is needed.

    python scripts/build.py

The language shares come from GitHub, the gold and portfolio figures from the projects' own sites.
If one of them cannot be reached, its picture stays as it was.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

import cards
import cover
import night
import titles
import tools

ASSETS = Path(__file__).resolve().parent.parent / "assets"
USER = "03betulpehlivan"
GITHUB_API = "https://api.github.com"
GOLD_API = f"https://{USER}.github.io/turkey-gold-price-forecast/api/tahmin"
PORTFOLIO_DATA = "https://eneskaraca44.github.io/bist30-portfoy-optimizasyonu/veri.json"

NOT_CODE = {"Jupyter Notebook", "HTML", "CSS", "SCSS", "CMake"}
FLUTTER_GENERATED = {"C++", "C", "Swift", "Objective-C", "Kotlin", "Java", "Ruby"}   # platform files that Flutter writes itself


def fetch(url):
    headers = {"User-Agent": "profile-readme", "Accept": "application/json"}
    if url.startswith(GITHUB_API) and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def language_shares():
    """The five biggest languages, measured in bytes of code. Forks and this profile are left out."""
    totals = {}
    for repo in fetch(f"{GITHUB_API}/users/{USER}/repos?per_page=100"):
        if repo["fork"] or repo["name"] == USER:
            continue
        for language, size in fetch(repo["languages_url"]).items():
            if language not in NOT_CODE and not (repo["language"] == "Dart" and language in FLUTTER_GENERATED):
                totals[language] = totals.get(language, 0) + size
    whole = sum(totals.values())
    return [(name, size / whole) for name, size in sorted(totals.items(), key=lambda item: -item[1])[:5]]


def gold_figures():
    ahead, card, year = (fetch(f"{GOLD_API}/{name}.json") for name in ("ufuklar", "canli-karne", "bu-yil-yarisma"))
    return {
        "date": ahead["bilgi_gunu"], "close": ahead["son_kapanis"],
        "scored": sum(h["puanlanan"] for h in card["ufuklar"]), "held95": sum(h["tuttu95"] for h in card["ufuklar"]),
        "horizons": [{"days": h["ufuk_gun"], "lo80": h["aralik80"][0], "hi80": h["aralik80"][1], "lo95": h["aralik95"][0], "hi95": h["aralik95"][1]}
                     for h in ahead["ufuklar"]],
        "days": [{"date": d["tarih"], "close": d["gercek"], "lo": d["lo80"], "hi": d["hi80"]} for d in year["gunler"][-45:]],
    }


def portfolio_figures():
    """How far the suggested portfolio was ahead of the index in every finished week."""
    weeks = [{"date": w["gun"], "ahead": w["portfoy"] - w["endeks"]} for w in fetch(PORTFOLIO_DATA)["haftalar"] if w["portfoy"] is not None]
    if not weeks:
        raise ValueError("no finished week")
    return {"weeks": weeks}


PICTURES = {
    "header": cover.cover, "tags": cover.tags,
    "erasmus": cards.erasmus,
    "projects/breast-cancer": cards.breast, "projects/eudi-wallet": cards.eudi, "projects/gold-forecast": lambda: cards.gold(gold_figures()),
    "projects/climate": cards.climate, "projects/wedsync": cards.wedsync, "projects/roastify": cards.roastify, "projects/turinglab": cards.turing,
    "projects/portfoyoptim": lambda: cards.portfolio(portfolio_figures()),
    "galaxy": lambda: tools.galaxy(language_shares()), "footer": night.night,
    **{f"titles/{name}": draw for name, draw in titles.TITLES.items()},
}

if __name__ == "__main__":
    for name, draw in PICTURES.items():
        path = ASSETS / f"{name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text(draw(), encoding="utf-8", newline="\n")
        except (OSError, ValueError, KeyError, TypeError) as error:       # network trouble, or a site changed its data
            if not path.exists():
                raise
            print(f"warning: {name} not refreshed ({error})", file=sys.stderr)
    print(f"{len(PICTURES)} pictures, {sum(p.stat().st_size for p in ASSETS.rglob('*.svg')) // 1024} KB")
