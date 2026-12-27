#!/usr/bin/env python3
"""Build Oktaaa-arch's Synthwave Systems Lab SVG assets and dynamic README sections."""

import html
import json
import os
import re
import urllib.error
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "Oktaaa-arch")
REPO_FULL = f"{USERNAME}/{USERNAME}"
ASSETS_DIR = "assets"
README_PATH = "README.md"

# Synthwave / Neon Violet Palette
BG_DARK = "#0d0221"
BG_PANEL = "#190a32"
BG_PANEL_2 = "#220c42"
MAGENTA = "#ff2a85"
VIOLET = "#a855f7"
LAVENDER = "#e9d5ff"
AMBER = "#ff9e64"
CYAN = "#22d3ee"
MUTED = "#94a3b8"


def api_get(url: str, default=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Oktaaa-arch-profile-builder",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404 and default is not None:
            return default
        raise
    except Exception:
        if default is not None:
            return default
        raise


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def write_svg(filename: str, content: str) -> None:
    os.makedirs(ASSETS_DIR, exist_ok=True)
    path = os.path.join(ASSETS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def gen_hero_banner(followers: int, total_stars: int, public_repos: int) -> None:
    # Perspective wireframe grid lines
    h_lines = []
    for i, y in enumerate([192, 200, 210, 223, 240, 258]):
        op = round(0.28 + i * 0.11, 2)
        h_lines.append(f'<line x1="0" y1="{y}" x2="900" y2="{y}" stroke="{MAGENTA}" stroke-opacity="{op}" stroke-width="1"/>')
    v_lines = []
    for dx in range(-9, 10):
        x_top = 450 + dx * 28
        x_bot = 450 + dx * 125
        v_lines.append(f'<line x1="{x_top}" y1="186" x2="{x_bot}" y2="260" stroke="{VIOLET}" stroke-opacity="0.45" stroke-width="1"/>')

    # Twinkling stars
    star_coords = [
        (60, 32, 1.5, 2.4), (135, 58, 1.1, 3.1), (210, 26, 1.8, 2.7), (295, 72, 1.2, 3.5),
        (615, 28, 1.6, 2.2), (705, 54, 1.3, 3.0), (775, 24, 1.9, 2.6), (845, 68, 1.2, 3.3),
        (95, 112, 1.0, 2.9), (812, 120, 1.4, 2.5), (170, 145, 1.1, 3.4), (735, 138, 1.0, 2.8),
    ]
    stars_svg = []
    for x, y, r, dur in star_coords:
        stars_svg.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fdf4ff">'
            f'<animate attributeName="opacity" values="0.2;1;0.2" dur="{dur}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Sun slices
    sun_slices = "\n".join(
        f'<rect x="330" y="{y}" width="240" height="{h}" fill="{BG_DARK}"/>'
        for y, h in [(126, 3), (137, 4), (149, 5), (162, 6), (175, 7)]
    )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260" role="img" aria-label="Febi Oktavian Saputra Synthwave Banner">
  <defs>
    <linearGradient id="skyGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#090118"/>
      <stop offset="55%" stop-color="#1d063a"/>
      <stop offset="100%" stop-color="#3b0764"/>
    </linearGradient>
    <linearGradient id="sunGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="52%" stop-color="{MAGENTA}"/>
      <stop offset="100%" stop-color="{VIOLET}"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="55%" stop-color="{LAVENDER}"/>
      <stop offset="100%" stop-color="{AMBER}"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{MAGENTA}"/>
      <stop offset="50%" stop-color="{VIOLET}"/>
      <stop offset="100%" stop-color="{AMBER}"/>
    </linearGradient>
    <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="cardClip">
      <rect x="2" y="2" width="896" height="256" rx="18"/>
    </clipPath>
    <clipPath id="sunClip">
      <circle cx="450" cy="146" r="76"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect x="0" y="0" width="900" height="260" fill="url(#skyGrad)"/>
    {''.join(stars_svg)}

    <!-- Synthwave Sun -->
    <circle cx="450" cy="146" r="78" fill="{MAGENTA}" opacity="0.24" filter="url(#neonGlow)"/>
    <g clip-path="url(#sunClip)">
      <rect x="330" y="65" width="240" height="140" fill="url(#sunGrad)"/>
      {sun_slices}
    </g>

    <!-- Horizon Floor & Perspective Grid -->
    <rect x="0" y="186" width="900" height="74" fill="{BG_DARK}"/>
    {''.join(v_lines)}
    {''.join(h_lines)}
    <line x1="0" y1="186" x2="900" y2="186" stroke="{MAGENTA}" stroke-width="2" filter="url(#neonGlow)"/>

    <!-- Animated Scanline -->
    <rect x="0" y="0" width="900" height="3" fill="{MAGENTA}" opacity="0.16">
      <animate attributeName="y" values="0;258;0" dur="7s" repeatCount="indefinite"/>
    </rect>

    <!-- Status Pill Top-Left -->
    <g transform="translate(26, 20)">
      <rect x="0" y="0" width="142" height="24" rx="12" fill="#0d0221" fill-opacity="0.82" stroke="{MAGENTA}" stroke-opacity="0.7" stroke-width="1"/>
      <circle cx="15" cy="12" r="4" fill="#34d399">
        <animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <text x="27" y="16" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" fill="#f8fafc" letter-spacing="1.1">SYSTEM ONLINE</text>
    </g>

    <!-- Telemetry Pills Top-Right -->
    <g transform="translate(598, 20)" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700">
      <rect x="0" y="0" width="88" height="24" rx="12" fill="#0d0221" fill-opacity="0.82" stroke="{VIOLET}" stroke-opacity="0.75" stroke-width="1"/>
      <text x="44" y="16" text-anchor="middle" fill="{LAVENDER}">FLW {followers}</text>

      <rect x="96" y="0" width="84" height="24" rx="12" fill="#0d0221" fill-opacity="0.82" stroke="{AMBER}" stroke-opacity="0.75" stroke-width="1"/>
      <text x="138" y="16" text-anchor="middle" fill="{AMBER}">STR {total_stars}</text>

      <rect x="188" y="0" width="88" height="24" rx="12" fill="#0d0221" fill-opacity="0.82" stroke="{MAGENTA}" stroke-opacity="0.75" stroke-width="1"/>
      <text x="232" y="16" text-anchor="middle" fill="#fbcfe8">REP {public_repos}</text>
    </g>

    <!-- Main Hero Typography -->
    <rect x="128" y="88" width="644" height="86" rx="14" fill="#0d0221" fill-opacity="0.52"/>
    <text x="450" y="132" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="40" font-weight="900" letter-spacing="2.5" fill="url(#titleGrad)" filter="url(#neonGlow)">FEBI OKTAVIAN SAPUTRA</text>
    <text x="450" y="160" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13.5" font-weight="600" letter-spacing="1.6" fill="#f5d0fe">@OKTAAA-ARCH  //  ANDROID ARM64 &#183; SYSTEMS LAB &#183; SURABAYA</text>

    <!-- Subtle bottom subtitle -->
    <text x="450" y="242" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600" letter-spacing="2" fill="{AMBER}" opacity="0.92">C++20 &#8226; RUST &#8226; KOTLIN &#8226; JETPACK COMPOSE &#8226; LUA 5.4 &#8226; TYPESCRIPT</text>
  </g>

  <rect x="1.5" y="1.5" width="897" height="257" rx="18" fill="none" stroke="url(#borderGrad)" stroke-width="2"/>
</svg>
"""
    write_svg("hero-banner.svg", svg)


def gen_telemetry_neofetch() -> None:
    rows = [
        ("OPERATOR", "Febi Oktavian Saputra (Oktaaa-arch)", "#f8fafc"),
        ("BASE", "Surabaya, Indonesia  [UTC+7 WIB]", AMBER),
        ("HOST / ARCH", "Android ARM64 (aarch64) &#183; Termux Workbench", LAVENDER),
        ("CORE STACK", "C++20 &#183; Rust &#183; Kotlin &#183; Lua 5.4 &#183; TypeScript", "#fbcfe8"),
        ("SPECIALTY", "NDK/JNI &#183; Memory Tooling &#183; KernelSU / Magisk", CYAN),
        ("ACTIVE LABS", "ToolsEngineAndroid &#183; oktadev_mega &#183; okta-portfolio", "#d8b4fe"),
        ("PORTFOLIO", "okta-portfolio-mu.vercel.app", AMBER),
    ]
    rows_svg = []
    for i, (k, v, col) in enumerate(rows):
        y = 86 + i * 24
        rows_svg.append(
            f'<text x="275" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5" font-weight="700" fill="{MAGENTA}">{esc(k):<12}</text>'
            f'<text x="382" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5" fill="{MUTED}">:</text>'
            f'<text x="398" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12.5" font-weight="600" fill="{col}">{v}</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270" role="img" aria-label="Systems Lab Telemetry Neofetch Card">
  <defs>
    <linearGradient id="termBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_PANEL}"/>
    </linearGradient>
    <linearGradient id="termBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{VIOLET}"/>
      <stop offset="100%" stop-color="{MAGENTA}"/>
    </linearGradient>
  </defs>

  <rect x="1.5" y="1.5" width="897" height="267" rx="16" fill="url(#termBg)" stroke="url(#termBorder)" stroke-width="1.6"/>
  <!-- Window Bar -->
  <rect x="2" y="2" width="896" height="36" rx="14" fill="#14062b"/>
  <rect x="2" y="24" width="896" height="14" fill="#14062b"/>
  <line x1="2" y1="38" x2="898" y2="38" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="24" cy="20" r="5.5" fill="{MAGENTA}"/>
  <circle cx="44" cy="20" r="5.5" fill="{AMBER}"/>
  <circle cx="64" cy="20" r="5.5" fill="#34d399"/>
  <text x="450" y="24" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="600" fill="{LAVENDER}">okta@arm64-lab ~ % neofetch --telemetry</text>

  <!-- Animated Orbital ARM64 Core Emblem -->
  <g transform="translate(135, 148)">
    <circle cx="0" cy="0" r="76" fill="{VIOLET}" opacity="0.09"/>
    <g>
      <ellipse cx="0" cy="0" rx="68" ry="26" fill="none" stroke="{MAGENTA}" stroke-opacity="0.65" stroke-width="1.5" transform="rotate(-28)"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </g>
    <g>
      <ellipse cx="0" cy="0" rx="68" ry="26" fill="none" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1.3" transform="rotate(32)"/>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="11s" repeatCount="indefinite"/>
    </g>
    <polygon points="0,-40 35,-20 35,20 0,40 -35,20 -35,-20" fill="#1b0838" stroke="{AMBER}" stroke-width="2"/>
    <text x="0" y="5" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13.5" font-weight="800" fill="#ffffff" letter-spacing="1">ARM64</text>
    <text x="0" y="20" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="8.5" font-weight="700" fill="{MAGENTA}">LAB v1.0</text>
  </g>

  <!-- Vertical Separator -->
  <line x1="252" y1="60" x2="252" y2="236" stroke="{VIOLET}" stroke-opacity="0.3" stroke-width="1" stroke-dasharray="4 4"/>

  <!-- Telemetry Header -->
  <text x="275" y="64" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="800" fill="{AMBER}">okta@arm64-lab</text>
  <text x="415" y="64" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" fill="{MUTED}">&#9472;&#9472; LOW-LEVEL SYSTEMS PROFILE</text>

  {''.join(rows_svg)}

  <!-- Blinking prompt cursor -->
  <text x="275" y="254" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" fill="{CYAN}">$ status: building native Android tooling &amp; root modules</text>
  <rect x="676" y="243" width="8" height="13" fill="{MAGENTA}">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
    write_svg("telemetry-neofetch.svg", svg)


def gen_skill_hud() -> None:
    left_skills = [
        ("C++20 / Android NDK", 90, MAGENTA),
        ("ARM64 Internals / JNI", 86, AMBER),
        ("Rust Systems", 84, VIOLET),
        ("Kotlin / Jetpack Compose", 82, CYAN),
        ("Lua 5.4 / RE Tooling", 80, "#f472b6"),
    ]
    right_skills = [
        ("KernelSU / Magisk", 92, AMBER),
        ("Linux / Termux Env", 90, "#34d399"),
        ("TypeScript / Next.js", 78, CYAN),
        ("React / Tailwind CSS", 76, VIOLET),
        ("CMake / Gradle / Git", 85, MAGENTA),
    ]

    bar_w = 360

    def render_col(skills, start_x):
        out = []
        for i, (name, pct, col) in enumerate(skills):
            y = 66 + i * 38
            fw = int(bar_w * pct / 100)
            out.append(
                f'<text x="{start_x}" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5" font-weight="700" fill="{LAVENDER}">{esc(name)}</text>'
                f'<text x="{start_x + bar_w}" y="{y}" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" fill="{col}">{pct}%</text>'
                f'<rect x="{start_x}" y="{y + 7}" width="{bar_w}" height="10" rx="5" fill="#120426" stroke="{VIOLET}" stroke-opacity="0.35" stroke-width="0.8"/>'
                f'<rect x="{start_x}" y="{y + 7}" width="0" height="10" rx="5" fill="{col}">'
                f'  <animate attributeName="width" from="0" to="{fw}" dur="{0.9 + i * 0.14:.2f}s" fill="freeze"/>'
                f'</rect>'
            )
        return "\n".join(out)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260" role="img" aria-label="Skill Telemetry HUD">
  <defs>
    <linearGradient id="hudBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_PANEL}"/>
    </linearGradient>
    <linearGradient id="hudBorder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="50%" stop-color="{MAGENTA}"/>
      <stop offset="100%" stop-color="{VIOLET}"/>
    </linearGradient>
  </defs>

  <rect x="1.5" y="1.5" width="897" height="257" rx="16" fill="url(#hudBg)" stroke="url(#hudBorder)" stroke-width="1.5"/>
  <text x="42" y="34" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" font-weight="800" fill="{AMBER}" letter-spacing="1.6">SKILL TELEMETRY HUD</text>
  <text x="858" y="34" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" fill="{MUTED}">TARGET: ARM64-V8A &amp; WEB</text>
  <line x1="42" y1="45" x2="858" y2="45" stroke="{VIOLET}" stroke-opacity="0.3" stroke-width="1"/>

  {render_col(left_skills, 42)}
  {render_col(right_skills, 498)}
</svg>
"""
    write_svg("skill-hud.svg", svg)


def render_project_card(
    filename: str,
    title: str,
    tag_badge: str,
    line1: str,
    line2: str,
    pills: list[str],
    meta_right: str,
    accent: str,
    accent2: str,
) -> None:
    px = 24
    pills_svg = []
    for p in pills:
        pw = max(56, len(p) * 7 + 18)
        pills_svg.append(
            f'<rect x="{px}" y="142" width="{pw}" height="22" rx="11" fill="#120426" stroke="{accent}" stroke-opacity="0.6" stroke-width="1"/>'
            f'<text x="{px + pw / 2:.1f}" y="157" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="700" fill="{LAVENDER}">{esc(p)}</text>'
        )
        px += pw + 8

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="435" height="185" viewBox="0 0 435 185" role="img" aria-label="{esc(title)} Project Card">
  <defs>
    <linearGradient id="pBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_PANEL_2}"/>
    </linearGradient>
    <linearGradient id="pBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent2}"/>
    </linearGradient>
  </defs>

  <rect x="1.5" y="1.5" width="432" height="182" rx="16" fill="url(#pBg)" stroke="{accent}" stroke-opacity="0.6" stroke-width="1.4"/>
  <rect x="24" y="1.5" width="120" height="3.5" rx="1.75" fill="url(#pBar)"/>

  <!-- Header -->
  <circle cx="30" cy="34" r="5" fill="{accent}"/>
  <text x="44" y="39" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="18" font-weight="800" fill="#ffffff">{esc(title)}</text>

  <!-- Right Badge -->
  <rect x="315" y="21" width="96" height="24" rx="12" fill="#120426" stroke="{accent2}" stroke-opacity="0.8" stroke-width="1"/>
  <text x="363" y="37" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" fill="{accent2}">{esc(tag_badge)}</text>

  <!-- Description -->
  <text x="24" y="76" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="12.5" fill="#e2e8f0">{esc(line1)}</text>
  <text x="24" y="96" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="12.5" fill="{MUTED}">{esc(line2)}</text>

  <line x1="24" y1="122" x2="411" y2="122" stroke="{VIOLET}" stroke-opacity="0.28" stroke-width="1"/>

  {''.join(pills_svg)}
  <text x="411" y="157" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="700" fill="{AMBER}">{esc(meta_right)}</text>
</svg>
"""
    write_svg(filename, svg)


def gen_button(filename: str, label: str, sublabel: str, color: str, width: int = 166) -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="44" viewBox="0 0 {width} 44" role="img" aria-label="{esc(label)}">
  <defs>
    <linearGradient id="bBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_PANEL}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="42" rx="12" fill="url(#bBg)" stroke="{color}" stroke-opacity="0.85" stroke-width="1.3"/>
  <circle cx="20" cy="22" r="5" fill="{color}"/>
  <text x="34" y="19" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="800" fill="#ffffff" letter-spacing="0.8">{esc(label)}</text>
  <text x="34" y="33" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9.5" fill="{MUTED}">{esc(sublabel)}</text>
</svg>
"""
    write_svg(filename, svg)


def gen_divider() -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="16" viewBox="0 0 900 16" role="presentation">
  <defs>
    <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BG_DARK}" stop-opacity="0"/>
      <stop offset="20%" stop-color="{VIOLET}" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="{MAGENTA}" stop-opacity="1"/>
      <stop offset="80%" stop-color="{AMBER}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{BG_DARK}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="20" y1="8" x2="880" y2="8" stroke="url(#divGrad)" stroke-width="1.5"/>
  <circle cx="450" cy="8" r="3" fill="{MAGENTA}">
    <animate attributeName="cx" values="120;780;120" dur="6s" repeatCount="indefinite"/>
  </circle>
</svg>
"""
    write_svg("divider.svg", svg)


def format_activity(events: list) -> str:
    if not events:
        return "_No recent public activity yet._"
    lines = []
    for ev in events:
        etype = ev.get("type", "")
        repo = ev.get("repo", {}).get("name", "")
        date = (ev.get("created_at") or "")[:10]
        repo_url = f"https://github.com/{repo}" if repo else f"https://github.com/{USERNAME}"
        payload = ev.get("payload", {})
        if etype == "PushEvent":
            n = len(payload.get("commits") or []) or payload.get("size", 1)
            lines.append(f"- `{date}` Pushed **{n}** commit(s) to [{repo}]({repo_url})")
        elif etype == "CreateEvent":
            ref_type = payload.get("ref_type", "ref")
            ref = payload.get("ref") or ""
            lines.append(f"- `{date}` Created {ref_type} `{ref}` in [{repo}]({repo_url})")
        elif etype == "ReleaseEvent":
            tag = (payload.get("release") or {}).get("tag_name", "")
            lines.append(f"- `{date}` Published release **{tag}** in [{repo}]({repo_url})")
        elif etype == "WatchEvent":
            lines.append(f"- `{date}` Starred [{repo}]({repo_url})")
        elif etype == "IssuesEvent":
            act = payload.get("action", "updated")
            num = (payload.get("issue") or {}).get("number", "")
            lines.append(f"- `{date}` {act.capitalize()} issue `#{num}` in [{repo}]({repo_url})")
        elif etype == "PullRequestEvent":
            act = payload.get("action", "updated")
            num = (payload.get("pull_request") or {}).get("number", "")
            lines.append(f"- `{date}` {act.capitalize()} PR `#{num}` in [{repo}]({repo_url})")
        else:
            short = etype.replace("Event", "")
            lines.append(f"- `{date}` {short} on [{repo}]({repo_url})")
        if len(lines) >= 6:
            break
    return "\n".join(lines) if lines else "_No recent public activity yet._"


def format_guestbook(issues: list) -> str:
    rows = []
    for iss in issues:
        if iss.get("pull_request"):
            continue
        author = (iss.get("user") or {}).get("login", "guest")
        title = (iss.get("title") or "").replace("|", "\\|").strip()
        body = (iss.get("body") or "").strip().splitlines()
        msg = body[0].replace("|", "\\|").strip() if body else title
        if len(msg) > 90:
            msg = msg[:87] + "..."
        if not msg:
            msg = "Dropped by!"
        date = (iss.get("created_at") or "")[:10]
        rows.append(f"| **[@{author}](https://github.com/{author})** | {msg} | `{date}` |")
        if len(rows) >= 12:
            break
    header = "| Visitor | Message | Date |\n| :--- | :--- | :--- |"
    if not rows:
        return f"{header}\n| _No signatures yet_ | Be the first to sign the lab guestbook! | — |"
    return f"{header}\n" + "\n".join(rows)


def replace_section(md: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:START -->).*?(<!-- {name}:END -->)", re.DOTALL)
    replacement = f"<!-- {name}:START -->\n{body}\n<!-- {name}:END -->"
    if pattern.search(md):
        return pattern.sub(replacement, md)
    return md


def main() -> None:
    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos_list = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner") or []
    rel_te = api_get(f"https://api.github.com/repos/{USERNAME}/ToolsEngineAndroid/releases/latest", default={}) or {}
    events = api_get(f"https://api.github.com/users/{USERNAME}/events/public?per_page=15", default=[]) or []
    guestbook_issues = api_get(
        f"https://api.github.com/repos/{REPO_FULL}/issues?labels=guestbook&state=all&per_page=15",
        default=[],
    ) or []

    followers = int(user.get("followers", 0))
    public_repos = int(user.get("public_repos", 0))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos_list if not r.get("fork"))

    repo_map = {r.get("name"): r for r in repos_list}
    te_stars = int((repo_map.get("ToolsEngineAndroid") or {}).get("stargazers_count", 0))
    te_tag = rel_te.get("tag_name") or "v1.0.0"
    ok_stars = int((repo_map.get("oktadev_mega") or {}).get("stargazers_count", 0))
    pf_stars = int((repo_map.get("okta-portfolio") or {}).get("stargazers_count", 0))

    gen_hero_banner(followers, total_stars, public_repos)
    gen_telemetry_neofetch()
    gen_skill_hud()
    gen_divider()

    render_project_card(
        "project-toolsengine.svg",
        "ToolsEngineAndroid",
        te_tag,
        "Native ARM64 memory inspector, AoB scanner,",
        "ARM64 disassembler & Lua 5.4 root daemon.",
        ["C++20", "NDK", "Compose", "Lua"],
        f"STAR {te_stars}",
        MAGENTA,
        AMBER,
    )
    render_project_card(
        "project-oktadev.svg",
        "oktadev_mega",
        "RUST CORE",
        "All-in-One KernelSU/Magisk module with a",
        "zero-dep Rust daemon & 7-tab WebUI.",
        ["Rust", "KernelSU", "Magisk"],
        f"STAR {ok_stars}",
        VIOLET,
        CYAN,
    )
    render_project_card(
        "project-portfolio.svg",
        "okta-portfolio",
        "LIVE WEB",
        "Personal developer portfolio site deployed",
        "on Vercel (okta-portfolio-mu.vercel.app).",
        ["TypeScript", "Web", "Vercel"],
        f"STAR {pf_stars}",
        CYAN,
        MAGENTA,
    )
    render_project_card(
        "project-lab-card.svg",
        "Systems Lab Index",
        f"{public_repos} REPOS",
        "Browse all public repositories, releases,",
        "ARM64 builds & root experiments on GitHub.",
        ["ARM64", "Termux", "OSS"],
        f"FLW {followers}  STR {total_stars}",
        AMBER,
        VIOLET,
    )

    # Contact & Action Pill Buttons
    gen_button("btn-portfolio.svg", "PORTFOLIO", "okta-portfolio-mu.vercel.app", AMBER, width=212)
    gen_button("btn-email.svg", "EMAIL", "febisaputra317@gmail.com", MAGENTA, width=196)
    gen_button("btn-telegram.svg", "TELEGRAM", "@OktYounk", CYAN, width=140)
    gen_button("btn-whatsapp.svg", "WHATSAPP", "+62 857-9106-3557", "#34d399", width=164)
    gen_button("btn-discord.svg", "DISCORD", "@keyounk", VIOLET, width=136)
    gen_button("btn-guestbook.svg", "SIGN GUESTBOOK", "Open a GitHub Issue", MAGENTA, width=210)

    if os.path.isfile(README_PATH):
        with open(README_PATH, encoding="utf-8") as f:
            md = f.read()
        md = replace_section(md, "ACTIVITY", format_activity(events))
        md = replace_section(md, "GUESTBOOK", format_guestbook(guestbook_issues))
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(md)

    print(
        f"Built Synthwave assets | followers={followers} stars={total_stars} "
        f"repos={public_repos} te_tag={te_tag} events={len(events)} guestbook={len(guestbook_issues)}"
    )


if __name__ == "__main__":
    main()
