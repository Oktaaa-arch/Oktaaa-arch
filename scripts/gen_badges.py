#!/usr/bin/env python3
"""Generate a dark-glass neon SVG badge bar for Oktaaa-arch's GitHub profile."""

import html
import json
import os
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "Oktaaa-arch")
OUT_PATH = os.environ.get("OUT_PATH", "assets/profile-badges.svg")


def api_get(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Oktaaa-arch-badge-gen",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_svg(followers: int, stars: int, repos: int, location: str) -> str:
    loc_label = html.escape(location or "SURABAYA, ID")
    cards = [
        ("FOLLOWERS", str(followers), "#38bdf8", "#0ea5e9"),
        ("TOTAL STARS", str(stars), "#22d3ee", "#06b6d4"),
        ("PUBLIC REPOS", str(repos), "#a78bfa", "#7c3aed"),
        ("LOCATION", loc_label, "#34d399", "#10b981"),
    ]

    width = 760
    height = 68
    card_w = 178
    gap = 12
    start_x = (width - (card_w * 4 + gap * 3)) // 2

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="GitHub profile stats">',
        "<defs>",
        '  <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">',
        '    <stop offset="0%" stop-color="#0f172a" />',
        '    <stop offset="100%" stop-color="#1e293b" />',
        "  </linearGradient>",
        '  <style>',
        '    .label { font: 600 10px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; letter-spacing: 1.2px; fill: #94a3b8; }',
        '    .val { font: 700 18px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }',
        '    .val-sm { font: 700 13px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }',
        '  </style>',
        "</defs>",
    ]

    for i, (label, value, color, glow) in enumerate(cards):
        x = start_x + i * (card_w + gap)
        val_cls = "val" if len(value) <= 6 else "val-sm"
        val_y = 48 if val_cls == "val" else 46
        parts.extend([
            f'<g transform="translate({x}, 4)">',
            f'  <rect x="0" y="0" width="{card_w}" height="60" rx="12" fill="url(#bgGrad)" stroke="{glow}" stroke-opacity="0.55" stroke-width="1.2" />',
            f'  <rect x="16" y="0" width="{card_w - 32}" height="2.5" rx="1.25" fill="{color}" />',
            f'  <text x="{card_w // 2}" y="24" text-anchor="middle" class="label">{html.escape(label)}</text>',
            f'  <text x="{card_w // 2}" y="{val_y}" text-anchor="middle" class="{val_cls}" fill="{color}">{html.escape(value)}</text>',
            "</g>",
        ])

    parts.append("</svg>\n")
    return "\n".join(parts)


def main() -> None:
    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos_data = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")

    followers = int(user.get("followers", 0))
    public_repos = int(user.get("public_repos", 0))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos_data if not r.get("fork"))

    raw_loc = (user.get("location") or "").strip()
    if "surabaya" in raw_loc.lower():
        loc = "SURABAYA, ID"
    elif raw_loc:
        loc = raw_loc.upper()[:16]
    else:
        loc = "INDONESIA"

    os.makedirs(os.path.dirname(OUT_PATH) or ".", exist_ok=True)
    svg = build_svg(followers, total_stars, public_repos, loc)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Wrote {OUT_PATH}: followers={followers}, stars={total_stars}, repos={public_repos}, loc={loc}")


if __name__ == "__main__":
    main()
