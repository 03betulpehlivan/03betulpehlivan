"""Draws assets/languages.svg: the share of each language in my public repositories.

    python scripts/languages.py

Only the standard library is needed. If GitHub cannot be reached, the script stops and the last card stays as it is.
"""
import json
import os
import urllib.request
from html import escape
from pathlib import Path

USER = "03betulpehlivan"
API = "https://api.github.com"
CARD = Path(__file__).resolve().parent.parent / "assets" / "languages.svg"

NOT_CODE = {"Jupyter Notebook", "HTML", "CSS", "SCSS", "CMake"}
FLUTTER_GENERATED = {"C++", "C", "Swift", "Objective-C", "Kotlin", "Java", "Ruby"}   # platform files that Flutter writes itself
USED_IN = {
    "Python": "Gold Price Forecast, Breast Cancer, TuringLab",
    "Dart": "Roastify",
    "C#": "WedSync, Healthcare Center Automation",
    "JavaScript": "Gold Price Forecast website, Roastify backend",
    "Kotlin": "EUDI Wallet benchmarks",
}

CREAM, GOLD, MUTED, TRACK = "#f3e9d7", "#c6a56b", "#b3a187", "#33201d"
SERIF = "'Cormorant Garamond', Georgia, 'Times New Roman', serif"
W, LEFT, BAR, LENGTH, TOP, ROW = 720, 48, 186, 396, 112, 56


def fetch(url):
    headers = {"User-Agent": "profile-readme", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def shares():
    """The five biggest languages, measured in bytes of code. Forks and this profile are left out."""
    totals = {}
    for repo in fetch(f"{API}/users/{USER}/repos?per_page=100"):
        if repo["fork"] or repo["name"] == USER:
            continue
        for language, size in fetch(repo["languages_url"]).items():
            if language not in NOT_CODE and not (repo["language"] == "Dart" and language in FLUTTER_GENERATED):
                totals[language] = totals.get(language, 0) + size
    whole = sum(totals.values())
    return [(name, size / whole) for name, size in sorted(totals.items(), key=lambda item: -item[1])[:5]]


def text(x, y, words, size, color, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{escape(words)}</text>'


def card(languages):
    height = TOP + ROW * len(languages) + 38
    middle = W // 2
    out = [
        f'<rect width="{W}" height="{height}" rx="4" fill="url(#night)"/>',
        f'<rect x="10" y="10" width="{W - 20}" height="{height - 20}" rx="2" fill="none" stroke="{GOLD}" stroke-opacity=".45"/>',
        text(middle, 50, "MOST USED LANGUAGES", 18, CREAM, 'text-anchor="middle" letter-spacing="4"'),
        f'<path d="M{middle - 130},70H{middle - 14}M{middle + 14},70H{middle + 130}" stroke="{GOLD}" stroke-opacity=".6"/>',
        f'<path d="M{middle},64l3,6l-3,6l-3,-6z" fill="none" stroke="{GOLD}"/>',
    ]
    for i, (name, share) in enumerate(languages):
        y, length = TOP + i * ROW, max(share * LENGTH, 6)
        out.append(text(LEFT, y + 6, name, 20, CREAM))
        out.append(f'<rect x="{BAR}" y="{y - 5}" width="{LENGTH}" height="10" rx="5" fill="{TRACK}"/>')
        out.append(f'<g class="bar" style="animation-delay:{i * .15:.2f}s"><rect x="{BAR}" y="{y - 5}" width="{length:.1f}" height="10" rx="4" fill="url(#gold)"/></g>')
        out.append(f'<circle class="glow" cx="{BAR + length - 4:.1f}" cy="{y}" r="16" fill="url(#ember)" style="animation-delay:-{i * .7:.1f}s"/>')
        out.append(text(W - LEFT, y + 6, f"{share:.0%}", 20, GOLD, 'text-anchor="end"'))
        out.append(text(BAR, y + 25, USED_IN.get(name, ""), 14, MUTED, 'font-style="italic"'))
    out.append(text(middle, height - 26, "Share of the code in my public repositories, without notebooks and markup", 12.5, MUTED, 'text-anchor="middle"'))
    label = "Most used languages: " + ", ".join(f"{name} {share:.0%}" for name, share in languages)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-label="{escape(label)}" font-family="{SERIF}">'
        f"<title>{escape(label)}</title><defs>"
        '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0807"/><stop offset=".6" stop-color="#1a0d10"/><stop offset="1" stop-color="#2a1216"/></linearGradient>'
        f'<linearGradient id="gold" gradientUnits="userSpaceOnUse" x1="{BAR}" x2="{BAR + LENGTH}" y1="0" y2="0"><stop offset="0" stop-color="#a5834c"/><stop offset="1" stop-color="#e0c088"/></linearGradient>'
        '<radialGradient id="ember"><stop offset="0" stop-color="#e8b86a" stop-opacity=".75"/><stop offset="1" stop-color="#e8b86a" stop-opacity="0"/></radialGradient></defs>'
        "<style>@keyframes grow{from{transform:scaleX(0)}}@keyframes glow{0%,100%{opacity:.35}30%{opacity:.9}55%{opacity:.5}75%{opacity:1}}"
        f".bar{{transform-origin:{BAR}px 0;animation:grow 1.4s ease-out backwards}}.glow{{opacity:.6;animation:glow 4s ease-in-out infinite}}"
        "@media (prefers-reduced-motion:reduce){.bar,.glow{animation:none}}</style>"
        f'{"".join(out)}</svg>\n'
    )


if __name__ == "__main__":
    languages = shares()
    CARD.write_text(card(languages), encoding="utf-8", newline="\n")
    print(", ".join(f"{name} {share:.1%}" for name, share in languages))
