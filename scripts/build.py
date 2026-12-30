"""Redraws the project cards and the tools panel. The Gold Compass figures and the language shares are live. Standard library only.

    python scripts/build.py

If a service cannot be reached, the last good answer in data/state.json is used.
The night scenes (hero, Erasmus, exit) are finished pictures; scripts/scenes/ draws them.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

import cards

ROOT = Path(__file__).resolve().parent.parent
OUT, STATE = ROOT / "assets" / "projects", ROOT / "data" / "state.json"
USER = "03betulpehlivan"
GITHUB_API = "https://api.github.com"
GOLD_API = f"https://{USER}.github.io/turkey-gold-price-forecast/api/tahmin"

NOT_CODE = {"Jupyter Notebook", "HTML", "CSS", "SCSS", "CMake"}
FLUTTER_SCAFFOLD = {"C++", "C", "Swift", "Objective-C", "Kotlin", "Java", "Ruby"}


def fetch(url):
    headers = {"User-Agent": "profile-readme", "Accept": "application/json"}
    if url.startswith(GITHUB_API) and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def languages():
    """Share of each language in the code of my own public repositories, this one left out."""
    totals = {}
    for repo in fetch(f"{GITHUB_API}/users/{USER}/repos?per_page=100"):
        if repo["fork"] or repo["name"] == USER:
            continue
        for language, size in fetch(repo["languages_url"]).items():
            if language not in NOT_CODE and not (repo["language"] == "Dart" and language in FLUTTER_SCAFFOLD):
                totals[language] = totals.get(language, 0) + size
    whole = sum(totals.values())
    return [[name, round(size / whole, 4)] for name, size in sorted(totals.items(), key=lambda kv: -kv[1])[:5]]


def gold_compass():
    ahead, card, year = (fetch(f"{GOLD_API}/{name}.json") for name in ("ufuklar", "canli-karne", "bu-yil-yarisma"))
    return {
        "date": ahead["bilgi_gunu"], "close": ahead["son_kapanis"],
        "scored": sum(h["puanlanan"] for h in card["ufuklar"]), "held95": sum(h["tuttu95"] for h in card["ufuklar"]),
        "horizons": [{"days": h["ufuk_gun"], "lo80": h["aralik80"][0], "hi80": h["aralik80"][1], "lo95": h["aralik95"][0], "hi95": h["aralik95"][1]}
                     for h in ahead["ufuklar"]],
        "days": [{"date": d["tarih"], "close": d["gercek"], "lo": d["lo80"], "hi": d["hi80"]} for d in year["gunler"][-45:]],
    }


def main():
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    for key, source in (("gold", gold_compass), ("languages", languages)):
        try:
            state[key] = source()
        except Exception as error:  # keep the last good answer rather than break the page
            if key not in state:
                raise
            print(f"warning: {key} not refreshed ({error}); using saved data", file=sys.stderr)

    pictures = {
        "eudi-wallet": cards.eudi(), "gold-compass": cards.gold(state["gold"]), "breast-cancer": cards.breast(), "wedsync": cards.wedsync(),
        "roastify": cards.roastify(), "turinglab": cards.turing(), "thyroid-risk": cards.thyroid(), "climate": cards.climate(),
        "tools": cards.tools(state["languages"]),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    for name, picture in pictures.items():
        (OUT / f"{name}.svg").write_text(picture, encoding="utf-8", newline="\n")
    print(f"{len(pictures)} pictures, {sum(map(len, pictures.values())) // 1024} KB. Gold: {state['gold']['date']}. Languages: {state['languages']}")


if __name__ == "__main__":
    main()
