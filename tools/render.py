"""Render the animated SVGs used by the profile README.

Everything is drawn from tools/labs.json with the standard library only, so
the figures can be rebuilt anywhere:

    python tools/render.py          # write assets/*.svg
    python tools/render.py --check  # fail if assets/ is out of date

The animations are plain CSS inside each SVG (no scripts, no external fonts,
no network), and they stop for readers who ask for reduced motion.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA = ROOT / "tools" / "labs.json"

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,'DejaVu Sans',sans-serif"

INK = "#e6e9ff"
SOFT = "#c3c9f5"
DIM = "#8b93c9"
LINE = "#252c63"
CYAN, VIOLET, PINK = "#5ef2ff", "#8b7bff", "#ff5ec8"

BASE_CSS = (
    f".m{{font-family:{MONO}}}.s{{font-family:{SANS}}}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
)


def t(text: str) -> str:
    return escape(text)


def svg(width: int, height: int, label: str, css: str, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{t(label)}">\n'
        f"<title>{t(label)}</title>\n"
        f"<defs>{defs}</defs>\n"
        f"<style>{BASE_CSS}{css}</style>\n"
        f"{body}\n</svg>\n"
    )


def background(width: int, height: int, gid: str = "bg") -> tuple[str, str]:
    defs = (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#05060f"/><stop offset=".55" stop-color="#0a1033"/>'
        '<stop offset="1" stop-color="#180b33"/></linearGradient>'
        '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M32 0H0V32" fill="none" stroke="{LINE}" stroke-width="1"/></pattern>'
        '<radialGradient id="fade" cx=".5" cy=".5" r=".65">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        f'<mask id="gridmask"><rect width="{width}" height="{height}" fill="url(#fade)"/></mask>'
    )
    body = (
        f'<rect width="{width}" height="{height}" rx="18" fill="url(#{gid})"/>'
        f'<rect width="{width}" height="{height}" rx="18" fill="url(#grid)" mask="url(#gridmask)"/>'
    )
    return defs, body


def count_word(n: int) -> str:
    words = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve".split()
    return words[n] if n < len(words) else str(n)


def command(lab: dict) -> str:
    """The one line a reader types to try the lab."""
    return lab.get("command") or f"pip install {lab['package']}"


def text_width(chars: int, size: float, mono: bool = True) -> float:
    """Rough advance width, used only to place cursors and pills."""
    return chars * size * (0.61 if mono else 0.55)


# --------------------------------------------------------------------------- hero


def hero(labs: list[dict]) -> str:
    w, h = 1200, 400
    bg_defs, bg = background(w, h)
    defs = bg_defs + (
        '<linearGradient id="title" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/>'
        f'<stop offset="1" stop-color="{PINK}"/></linearGradient>'
        '<radialGradient id="glowR" cx="930" cy="200" r="260" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#6d5dfc" stop-opacity=".35"/>'
        '<stop offset="1" stop-color="#6d5dfc" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".22"/></linearGradient>'
    )
    n = len(labs)
    cycle = 3 * n
    css = (
        "@keyframes scan{from{transform:translateY(-60px);opacity:1}to{transform:translateY(400px);opacity:1}}"
        ".scan{opacity:0;animation:scan 7s linear infinite}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".cur{animation:blink 1.1s steps(1) infinite}"
        "@keyframes gl1{0%,92%,100%{transform:translate(0,0)}94%{transform:translate(-4px,1px)}96%{transform:translate(3px,-1px)}}"
        "@keyframes gl2{0%,92%,100%{transform:translate(0,0)}94%{transform:translate(4px,-1px)}96%{transform:translate(-3px,1px)}}"
        ".g1{animation:gl1 6s infinite}.g2{animation:gl2 6s infinite}"
        f"@keyframes cyc{{0%{{opacity:1}}{100 / n - 0.5:.2f}%{{opacity:1}}{100 / n:.2f}%,100%{{opacity:0}}}}"
        f".cy{{opacity:0;animation:cyc {cycle}s steps(1,end) infinite}}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        ".spin{transform-box:view-box;transform-origin:930px 200px;animation:spin 40s linear infinite}"
        ".spinr{transform-box:view-box;transform-origin:930px 200px;animation:spin 16s linear infinite reverse}"
        "@keyframes pulse{0%,100%{opacity:.15;transform:scale(1)}50%{opacity:.75;transform:scale(1.7)}}"
        ".pl{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}"
        "@keyframes flow{to{stroke-dashoffset:-40}}"
        ".fl{stroke-dasharray:4 8;animation:flow 2.4s linear infinite}"
        "@keyframes core{0%,100%{opacity:.55}50%{opacity:1}}"
        ".core{animation:core 2.6s ease-in-out infinite}"
    )
    parts = [bg, f'<rect width="{w}" height="{h}" rx="18" fill="url(#glowR)"/>']

    # left column
    parts.append(f'<text x="70" y="96" class="m" font-size="16" fill="{DIM}">~/simomistralii $ ls labs/</text>')
    title = "simomistralii"
    parts.append(f'<g class="g1" opacity=".55"><text x="70" y="168" class="m" font-size="64" font-weight="700" fill="{CYAN}">{title}</text></g>')
    parts.append(f'<g class="g2" opacity=".55"><text x="70" y="168" class="m" font-size="64" font-weight="700" fill="{PINK}">{title}</text></g>')
    parts.append(f'<text x="70" y="168" class="m" font-size="64" font-weight="700" fill="url(#title)">{title}</text>')
    parts.append(f'<text x="72" y="214" class="s" font-size="22" fill="{SOFT}">Small, tested labs for hard problems.</text>')
    parts.append(f'<text x="72" y="248" class="m" font-size="15" fill="{DIM}">complexity \u00b7 proofs \u00b7 elliptic curves \u00b7 keys \u00b7 chains</text>')

    # cycling terminal
    parts.append(f'<rect x="70" y="276" width="520" height="50" rx="10" fill="#0b1030" stroke="{LINE}"/>')
    for i, cx in enumerate((92, 110, 128)):
        col = ("#ff5f57", "#febc2e", "#28c840")[i]
        parts.append(f'<circle cx="{cx}" cy="301" r="5" fill="{col}" opacity=".8"/>')
    for i, lab in enumerate(labs):
        cmd = command(lab)
        x0 = 156
        end = x0 + text_width(len(cmd) + 2, 18)
        # line i shows for seconds [3i, 3i + 3) of each cycle; the first line
        # is also the still frame for readers who turn motion off
        first = "opacity:1;" if i == 0 else ""
        parts.append(
            f'<g class="cy" style="{first}animation-delay:{3 * i}s">'
            f'<text x="{x0}" y="307" class="m" font-size="18" fill="{INK}">'
            f'<tspan fill="{lab["accent"]}">$</tspan> {t(cmd)}</text>'
            f'<rect class="cur" x="{end + 4:.0f}" y="292" width="10" height="20" fill="{lab["accent"]}"/></g>'
        )

    # chips
    x = 70
    for label in (f"{n} labs", "Python \u00b7 TypeScript", "MIT licensed", "open source"):
        wpx = text_width(len(label), 13) + 26
        parts.append(
            f'<rect x="{x}" y="346" width="{wpx:.0f}" height="28" rx="14" fill="#0e1440" stroke="{LINE}"/>'
            f'<text x="{x + wpx / 2:.0f}" y="365" text-anchor="middle" class="m" font-size="13" fill="{SOFT}">{t(label)}</text>'
        )
        x += wpx + 10

    # constellation
    cx, cy, r = 930, 200, 140
    pts = [
        (cx + r * math.cos(math.radians(-90 + 360 * i / n)), cy + r * math.sin(math.radians(-90 + 360 * i / n)))
        for i in range(n)
    ]
    ring = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    parts.append(f'<polygon points="{ring}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    parts.append(f'<polygon class="fl" points="{ring}" fill="none" stroke="{VIOLET}" stroke-width="1.5" opacity=".7"/>')
    for (x, y), lab in zip(pts, labs):
        parts.append(f'<line class="fl" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{lab["accent"]}" stroke-width="1.2" opacity=".55"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 30}" fill="none" stroke="{LINE}" stroke-dasharray="2 10" class="spin"/>')
    parts.append(f'<g class="spin"><circle cx="{cx + r + 30}" cy="{cy}" r="4" fill="{CYAN}"/></g>')
    parts.append(f'<g class="spinr"><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{VIOLET}" stroke-width="2" stroke-dasharray="40 24" opacity=".8"/></g>')
    parts.append(f'<circle class="core" cx="{cx}" cy="{cy}" r="34" fill="#0e1440" stroke="url(#title)" stroke-width="2.5"/>')
    parts.append(f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" class="m" font-size="17" font-weight="700" fill="{INK}">labs</text>')
    for i, ((x, y), lab) in enumerate(zip(pts, labs)):
        a = lab["accent"]
        parts.append(f'<circle class="pl" style="animation-delay:{i * 0.5}s" cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{a}"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{a}"/>')
        dx = x - cx
        if abs(dx) < 1:
            ty = y - 18 if y < cy else y + 28
            parts.append(f'<text x="{x:.1f}" y="{ty:.1f}" text-anchor="middle" class="m" font-size="14" fill="{a}">{t(lab["repo"])}</text>')
        else:
            anchor, tx = ("start", x + 16) if dx > 0 else ("end", x - 16)
            parts.append(f'<text x="{tx:.1f}" y="{y + 5:.1f}" text-anchor="{anchor}" class="m" font-size="14" fill="{a}">{t(lab["repo"])}</text>')

    parts.append(f'<rect class="scan" x="0" y="0" width="{w}" height="60" fill="url(#scan)"/>')
    parts.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{LINE}"/>')
    return svg(w, h, "simomistralii: small, tested labs for hard problems", css, "\n".join(parts), defs)


# --------------------------------------------------------------------------- cards


def motif(kind: str, a: str) -> tuple[str, str]:
    """Return (css, body) for a 132x132 animated motif drawn at the origin."""
    if kind == "tour":
        p = [(18, 30), (60, 12), (112, 26), (120, 78), (88, 118), (34, 110), (60, 64)]
        edges = "".join(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
            for i, (x1, y1) in enumerate(p) for (x2, y2) in p[i + 1:]
        )
        order = [0, 1, 2, 3, 4, 5, 6, 0]
        d = "M" + " L".join(f"{p[i][0]} {p[i][1]}" for i in order)
        css = (
            "@keyframes draw{0%{stroke-dashoffset:100}55%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:-100}}"
            ".tour{stroke-dasharray:100;animation:draw 5s ease-in-out infinite}"
            "@keyframes flick{0%,100%{opacity:.08}50%{opacity:.3}}.edges{animation:flick 1.6s infinite}"
        )
        body = (
            f'<g class="edges" stroke="{a}" stroke-width="1">{edges}</g>'
            f'<path class="tour" pathLength="100" d="{d}" fill="none" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#05060f" stroke="{a}" stroke-width="2"/>' for x, y in p)
        )
        return css, body
    if kind == "certificate":
        lines = "".join(
            f'<rect class="ln" style="animation-delay:{i * 0.35}s" x="30" y="{34 + i * 13}" width="{44 - (i % 2) * 14}" height="5" rx="2.5" fill="{a}"/>'
            for i in range(5)
        )
        css = (
            "@keyframes ln{0%{opacity:.15}20%,80%{opacity:.9}100%{opacity:.15}}.ln{opacity:.9;animation:ln 4s infinite}"
            "@keyframes tick{0%,45%{stroke-dashoffset:100}65%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:100}}"
            ".tick{stroke-dasharray:100;animation:tick 4s ease-out infinite}"
            "@keyframes halo{0%,50%{opacity:0}70%,90%{opacity:.5}100%{opacity:0}}.halo{opacity:0;animation:halo 4s infinite}"
        )
        body = (
            f'<path d="M18 12h52l16 16v84H18z" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
            f'<path d="M70 12v16h16" fill="none" stroke="{a}" stroke-width="2"/>'
            f'<text x="30" y="27" class="m" font-size="9" fill="{a}">{{ cert }}</text>{lines}'
            f'<circle class="halo" cx="96" cy="98" r="30" fill="{a}"/>'
            f'<circle cx="96" cy="98" r="22" fill="#05060f" stroke="{a}" stroke-width="2.5"/>'
            f'<path class="tick" pathLength="100" d="M85 98l8 8 15-17" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        return css, body
    if kind == "curve":
        # y^2 = x^3 - x + 1 over the reals, scaled into the box
        root = -1.324718
        xs = [root + (1.9 - root) * k / 60 for k in range(61)]

        def pt(x: float, sign: int) -> tuple[float, float]:
            y = math.sqrt(max(x ** 3 - x + 1, 0.0)) * sign
            return 14 + (x - root) / (1.9 - root) * 108, 66 - y * 22

        upper = [pt(x, 1) for x in xs]
        lower = [pt(x, -1) for x in xs]
        path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in list(reversed(lower)) + upper)
        hops = [pt(x, s) for x, s in ((-1.0, 1), (0.2, -1), (1.1, 1), (-0.6, -1), (1.6, -1), (0.6, 1))]
        css = (
            "@keyframes hop{0%{opacity:0;transform:scale(.4)}8%,30%{opacity:1;transform:scale(1)}45%,100%{opacity:0;transform:scale(.4)}}"
            ".hp{opacity:1;transform-box:fill-box;transform-origin:center;animation:hop 4.8s infinite}"
            "@keyframes trace{to{stroke-dashoffset:-30}}.cv{stroke-dasharray:6 4;animation:trace 3s linear infinite}"
        )
        dots = "".join(
            f'<circle class="hp" style="animation-delay:{i * 0.8}s" cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{a}"/>'
            for i, (x, y) in enumerate(hops)
        )
        body = (
            f'<line x1="6" y1="66" x2="128" y2="66" stroke="{LINE}"/><line x1="44" y1="4" x2="44" y2="128" stroke="{LINE}"/>'
            f'<path class="cv" d="{path}" fill="none" stroke="{a}" stroke-width="2.5"/>{dots}'
            f'<text x="66" y="128" text-anchor="middle" class="m" font-size="11" fill="{a}">Q = k\u00b7P</text>'
        )
        return css, body
    if kind == "tree":
        nodes = [(66, 14), (30, 60), (102, 60), (12, 112), (48, 112), (84, 112), (120, 112)]
        links = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
        css = (
            "@keyframes down{to{stroke-dashoffset:-20}}.lk{stroke-dasharray:3 7;animation:down 1.2s linear infinite}"
            "@keyframes lit{0%,100%{opacity:.35}30%{opacity:1}}.nd{opacity:.35;animation:lit 3s infinite}"
        )
        body = "".join(
            f'<line class="lk" x1="{nodes[i][0]}" y1="{nodes[i][1]}" x2="{nodes[j][0]}" y2="{nodes[j][1]}" stroke="{a}" stroke-width="2"/>'
            for i, j in links
        )
        depth = [0, 1, 1, 2, 2, 2, 2]
        for k, (x, y) in enumerate(nodes):
            r = 9 if k == 0 else 7
            body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#05060f" stroke="{a}" stroke-width="2"/>'
            body += f'<circle class="nd" style="animation-delay:{depth[k] * 0.5}s" cx="{x}" cy="{y}" r="{r - 3}" fill="{a}"/>'
        body += f'<text x="66" y="132" text-anchor="middle" class="m" font-size="10" fill="{a}">m/44\'/...</text>'
        return css, body
    if kind == "radar":
        css = (
            "@keyframes sweep{to{transform:rotate(360deg)}}"
            ".sw{transform-box:view-box;transform-origin:66px 66px;animation:sweep 3.2s linear infinite}"
            "@keyframes blip{0%,100%{opacity:0}10%{opacity:1}60%{opacity:0}}.bp{opacity:0;animation:blip 3.2s infinite}"
        )
        rings = "".join(f'<circle cx="66" cy="66" r="{r}" fill="none" stroke="{a}" stroke-opacity=".35"/>' for r in (20, 40, 60))
        blips = "".join(
            f'<circle class="bp" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="4" fill="{a}"/>'
            for x, y, d in ((96, 40, 0.4), (40, 92, 1.9), (88, 100, 1.2), (34, 44, 2.6))
        )
        body = (
            f'<defs><linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{a}" stop-opacity=".55"/></linearGradient></defs>'
            f'{rings}<line x1="6" y1="66" x2="126" y2="66" stroke="{a}" stroke-opacity=".25"/>'
            f'<line x1="66" y1="6" x2="66" y2="126" stroke="{a}" stroke-opacity=".25"/>'
            f'<g class="sw"><path d="M66 66 L126 66 A60 60 0 0 0 108.4 23.6 Z" fill="url(#sw)"/>'
            f'<line x1="66" y1="66" x2="126" y2="66" stroke="{a}" stroke-width="2"/></g>{blips}'
            f'<circle cx="66" cy="66" r="3" fill="{a}"/>'
        )
        return css, body
    if kind == "blocks":
        css = (
            "@keyframes mine{0%{opacity:.15}12%,100%{opacity:1}}.bk{animation:mine 6s infinite}"
            "@keyframes head{0%,100%{stroke-opacity:.2}50%{stroke-opacity:1}}.hd{animation:head 1.2s infinite}"
        )
        body = ""
        for k in range(4):
            x = 4 + k * 34
            delay = k * 1.2
            if k:
                body += f'<line class="bk" style="animation-delay:{delay}s" x1="{x - 10}" y1="66" x2="{x}" y2="66" stroke="{a}" stroke-width="2"/>'
            body += (
                f'<g class="bk" style="animation-delay:{delay}s">'
                f'<rect x="{x}" y="54" width="24" height="24" rx="4" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
                f'<rect x="{x + 6}" y="60" width="12" height="3" fill="{a}"/><rect x="{x + 6}" y="66" width="8" height="3" fill="{a}"/></g>'
            )
        body += f'<rect class="hd" x="102" y="50" width="32" height="32" rx="6" fill="none" stroke="{a}" stroke-width="1.5"/>'
        body += f'<text x="66" y="104" text-anchor="middle" class="m" font-size="11" fill="{a}">127.0.0.1</text>'
        body += f'<text x="66" y="36" text-anchor="middle" class="m" font-size="10" fill="{DIM}">height +1</text>'
        return css, body
    if kind == "verdict":
        # a pass/fail grid filling in, like the report's criteria table
        fails = {(0, 3), (1, 1), (2, 3), (3, 2)}
        css = (
            "@keyframes cell{0%{opacity:.12}10%,85%{opacity:1}100%{opacity:.12}}"
            ".cl{animation:cell 6s infinite}"
        )
        body = ""
        for r in range(4):
            for c in range(4):
                fill = PINK if (r, c) in fails else a
                body += (
                    f'<rect class="cl" style="animation-delay:{(r * 4 + c) * 0.18:.2f}s" x="{14 + c * 28}" y="{8 + r * 24}" '
                    f'width="22" height="18" rx="3" fill="{fill}" fill-opacity=".85"/>'
                )
        body += f'<text x="66" y="118" text-anchor="middle" class="m" font-size="11" fill="{a}">seed → b ?</text>'
        return css, body
    if kind == "explorer":
        # a lens sweeping a chain of blocks, read from two nodes that agree
        css = (
            "@keyframes lens{0%,100%{transform:translateX(0)}50%{transform:translateX(84px)}}"
            ".ls{animation:lens 5s ease-in-out infinite}"
            "@keyframes agree{0%,40%{opacity:.25}55%,90%{opacity:1}100%{opacity:.25}}.ag{animation:agree 5s infinite}"
        )
        body = ""
        for k in range(3):
            x = 6 + k * 42
            if k:
                body += f'<line x1="{x - 6}" y1="46" x2="{x}" y2="46" stroke="{a}" stroke-width="2" stroke-opacity=".6"/>'
            body += (
                f'<rect x="{x}" y="34" width="36" height="24" rx="4" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
                f'<rect x="{x + 7}" y="41" width="16" height="3" fill="{a}"/><rect x="{x + 7}" y="48" width="10" height="3" fill="{a}"/>'
            )
        body += (
            f'<g class="ls"><circle cx="24" cy="46" r="17" fill="{a}" fill-opacity=".08" stroke="{a}" stroke-width="2.5"/>'
            f'<line x1="36" y1="58" x2="46" y2="68" stroke="{a}" stroke-width="4" stroke-linecap="round"/></g>'
        )
        for x in (36, 96):
            body += f'<circle cx="{x}" cy="100" r="7" fill="#0b1030" stroke="{a}" stroke-width="2"/><circle cx="{x}" cy="100" r="2.5" fill="{a}"/>'
        body += f'<text class="ag m" x="66" y="105" text-anchor="middle" font-size="14" font-weight="700" fill="{a}">=</text>'
        body += f'<text x="66" y="128" text-anchor="middle" class="m" font-size="10" fill="{DIM}">your nodes</text>'
        return css, body
    if kind == "vault":
        # a padlock that stays put while a signed packet leaves it for one node
        css = (
            "@keyframes key{0%,100%{opacity:.35}50%{opacity:1}}.kh{animation:key 2.4s ease-in-out infinite}"
            "@keyframes pkt{0%{transform:translateX(0);opacity:0}15%,80%{opacity:1}100%{transform:translateX(64px);opacity:0}}"
            ".pt{animation:pkt 2.4s linear infinite}"
        )
        body = (
            f'<path d="M28 52 V38 a18 18 0 0 1 36 0 V52" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="18" y="50" width="56" height="44" rx="8" fill="#0b1030" stroke="{a}" stroke-width="2.5"/>'
            f'<circle class="kh" cx="46" cy="68" r="6" fill="{a}"/><rect class="kh" x="43.5" y="70" width="5" height="12" rx="2" fill="{a}"/>'
            f'<line x1="78" y1="72" x2="112" y2="72" stroke="{a}" stroke-width="2" stroke-dasharray="3 5" stroke-opacity=".7"/>'
            f'<g class="pt"><rect x="62" y="67" width="14" height="10" rx="2" fill="{a}"/></g>'
            f'<circle cx="118" cy="72" r="8" fill="#0b1030" stroke="{a}" stroke-width="2"/><circle cx="118" cy="72" r="3" fill="{a}"/>'
            f'<text x="66" y="118" text-anchor="middle" class="m" font-size="10" fill="{DIM}">signed here</text>'
        )
        return css, body
    if kind == "mesh":
        # five nodes around one hub: four feed it, one on the wrong chain is cut off
        hub = (62, 64)
        nodes = [(62, 14), (112, 46), (100, 108), (24, 108), (12, 46)]
        css = (
            "@keyframes feed{to{stroke-dashoffset:-24}}.fd{stroke-dasharray:3 5;animation:feed 1.2s linear infinite}"
            "@keyframes cut{0%,100%{opacity:1}50%{opacity:.2}}.cut{animation:cut 1.4s steps(2) infinite}"
            "@keyframes beat{0%,100%{opacity:.5}50%{opacity:1}}.hb{animation:beat 2.4s ease-in-out infinite}"
        )
        body = ""
        for i, (x, y) in enumerate(nodes):
            if i == 3:
                body += (
                    f'<line x1="{x}" y1="{y}" x2="{(x + hub[0]) / 2:.0f}" y2="{(y + hub[1]) / 2:.0f}" stroke="{DIM}" stroke-width="1.5" stroke-dasharray="2 4"/>'
                    f'<circle cx="{x}" cy="{y}" r="8" fill="#0b1030" stroke="{DIM}" stroke-width="2"/>'
                    f'<path class="cut" d="M{x - 4} {y - 4}l8 8M{x + 4} {y - 4}l-8 8" stroke="{DIM}" stroke-width="2"/>'
                )
                continue
            body += (
                f'<line class="fd" style="animation-delay:{i * 0.2:.1f}s" x1="{x}" y1="{y}" x2="{hub[0]}" y2="{hub[1]}" stroke="{a}" stroke-width="2"/>'
                f'<circle cx="{x}" cy="{y}" r="8" fill="#0b1030" stroke="{a}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="3" fill="{a}"/>'
            )
        body += (
            f'<circle class="hb" cx="{hub[0]}" cy="{hub[1]}" r="17" fill="#0b1030" stroke="{a}" stroke-width="2.5"/>'
            f'<text x="{hub[0]}" y="{hub[1] + 4}" text-anchor="middle" class="m" font-size="10" fill="{a}">3/4</text>'
        )
        return css, body
    if kind == "registry":
        # rows of a table, each ticked in turn as its quote is found in a source
        css = (
            "@keyframes tick{0%,15%{opacity:0}25%,85%{opacity:1}100%{opacity:0}}.tk{opacity:0;animation:tick 4s linear infinite}"
            "@keyframes sweep{0%{transform:translateY(0)}100%{transform:translateY(72px)}}.sw{animation:sweep 4s linear infinite}"
        )
        body = f'<rect x="10" y="14" width="112" height="88" rx="8" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
        for i in range(4):
            y = 30 + i * 18
            body += (
                f'<rect x="20" y="{y - 5}" width="{44 - (i % 2) * 10}" height="5" rx="2" fill="{a}" fill-opacity=".55"/>'
                f'<rect x="70" y="{y - 5}" width="26" height="5" rx="2" fill="{a}" fill-opacity=".3"/>'
                f'<path class="tk" style="animation-delay:{i}s" d="M102 {y - 4} l4 4 l8 -9" fill="none" '
                f'stroke="{a}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        body += f'<rect class="sw" x="14" y="20" width="104" height="2" fill="{a}" opacity=".5"/>'
        body += f'<text x="66" y="126" text-anchor="middle" class="m" font-size="10" fill="{DIM}">cited, then checked</text>'
        return css, body
    if kind == "index":
        # a chain of blocks, each ticked as its hash checks out, then filed into rows
        css = (
            "@keyframes ok{0%,10%{opacity:0}20%,80%{opacity:1}100%{opacity:0}}.ok{opacity:0;animation:ok 3.6s linear infinite}"
            "@keyframes row{0%,20%{transform:scaleX(0)}45%,85%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
            ".row{transform-box:fill-box;transform-origin:left;animation:row 3.6s ease-out infinite}"
        )
        body = ""
        for i in range(3):
            y = 16 + i * 30
            body += f'<rect x="12" y="{y}" width="30" height="22" rx="5" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
            body += (
                f'<path class="ok" style="animation-delay:{i * 0.6}s" d="M19 {y + 11} l5 5 l9 -10" fill="none" '
                f'stroke="{a}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
            )
            if i:
                body += f'<line x1="27" y1="{y - 8}" x2="27" y2="{y}" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M48 51 h14 M56 45 l6 6 l-6 6" fill="none" stroke="{a}" stroke-width="2"/>'
        body += f'<rect x="68" y="14" width="56" height="84" rx="6" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
        for i in range(5):
            y = 26 + i * 15
            body += (
                f'<rect class="row" style="animation-delay:{0.3 + i * 0.35:.2f}s" x="76" y="{y}" width="{40 - (i % 3) * 8}" '
                f'height="5" rx="2" fill="{a}" fill-opacity=".6"/>'
            )
        body += f'<text x="66" y="126" text-anchor="middle" class="m" font-size="10" fill="{DIM}">checked, then stored</text>'
        return css, body
    if kind == "stack":
        # three nodes start, each goes green in turn, then the one command lights up
        css = (
            "@keyframes on{0%,8%{fill-opacity:.12}22%,86%{fill-opacity:1}100%{fill-opacity:.12}}"
            ".on{fill-opacity:.12;animation:on 4.2s ease-out infinite}"
            "@keyframes flow{to{stroke-dashoffset:-24}}.flow{stroke-dasharray:3 9;animation:flow 1.2s linear infinite}"
            "@keyframes ring{0%,55%{opacity:.15}75%,90%{opacity:1}100%{opacity:.15}}.ring{opacity:.15;animation:ring 4.2s infinite}"
        )
        body = ""
        for i in range(3):
            y = 14 + i * 32
            body += f'<rect x="8" y="{y}" width="58" height="24" rx="6" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
            body += f'<circle class="on" style="animation-delay:{i * 0.45:.2f}s" cx="20" cy="{y + 12}" r="5" fill="{a}"/>'
            body += f'<rect x="31" y="{y + 9}" width="{26 - i * 4}" height="5" rx="2" fill="{a}" fill-opacity=".45"/>'
            body += f'<path class="flow" d="M66 {y + 12} C84 {y + 12} 84 51 98 51" fill="none" stroke="{a}" stroke-width="2"/>'
        body += f'<circle class="ring" cx="110" cy="51" r="17" fill="none" stroke="{a}" stroke-width="2.5"/>'
        body += f'<circle cx="110" cy="51" r="10" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
        body += f'<path d="M106 45 l8 6 l-8 6z" fill="{a}"/>'
        body += f'<text x="66" y="126" text-anchor="middle" class="m" font-size="10" fill="{DIM}">one command, all up</text>'
        return css, body
    if kind == "probe":
        # bytes mutate under a scan line; one turns red and is caught, then a timing trace pulses
        css = (
            "@keyframes flip{0%,30%{fill-opacity:.25}35%,60%{fill-opacity:1}65%,100%{fill-opacity:.25}}"
            ".flip{fill-opacity:.25;animation:flip 2.4s steps(1) infinite}"
            "@keyframes scan{0%{transform:translateY(0)}100%{transform:translateY(62px)}}.scan{animation:scan 2.4s ease-in-out infinite alternate}"
            "@keyframes hit{0%,62%{opacity:0}70%,92%{opacity:1}100%{opacity:0}}.hit{opacity:0;animation:hit 2.4s infinite}"
            "@keyframes trace{to{stroke-dashoffset:-60}}.trace{stroke-dasharray:6 4;animation:trace 1.6s linear infinite}"
        )
        body = ""
        for row in range(4):
            for col in range(5):
                x, y = 10 + col * 22, 12 + row * 18
                delay = ((row * 5 + col) * 7 % 12) * 0.2
                body += f'<rect class="flip" style="animation-delay:{delay:.1f}s" x="{x}" y="{y}" width="17" height="12" rx="3" fill="{a}"/>'
        body += f'<rect class="hit" x="76" y="46" width="17" height="12" rx="3" fill="#fb7185"/>'
        body += f'<circle class="hit" cx="84.5" cy="52" r="12" fill="none" stroke="#fb7185" stroke-width="2"/>'
        body += f'<line class="scan" x1="4" y1="10" x2="122" y2="10" stroke="{a}" stroke-width="2" stroke-opacity=".8"/>'
        body += (
            f'<path class="trace" d="M8 106 h14 l4 -10 l4 10 h12 l4 -14 l4 14 h12 l4 -6 l4 6 h14 l4 -12 l4 12 h18" '
            f'fill="none" stroke="{a}" stroke-width="2"/>'
        )
        body += f'<text x="66" y="126" text-anchor="middle" class="m" font-size="10" fill="{DIM}">fuzzed, then timed</text>'
        return css, body
    if kind == "glyphs":
        # the same word in three human languages takes turns, and all three land on one tree
        css = (
            "@keyframes say{0%,4%{opacity:0}9%,28%{opacity:1}33%,100%{opacity:0}}"
            ".say{opacity:0;animation:say 4.5s infinite}"
            "@keyframes down{to{stroke-dashoffset:-24}}.down{stroke-dasharray:3 9;animation:down 1.2s linear infinite}"
            "@keyframes node{0%,100%{fill-opacity:.35}50%{fill-opacity:1}}.node{animation:node 1.5s ease-in-out infinite}"
        )
        body = f'<rect x="14" y="8" width="104" height="30" rx="8" fill="#0b1030" stroke="{a}" stroke-width="2"/>'
        for i, word in enumerate(("sign", "signer", "\u0648\u0642\u0651\u0639")):
            body += (
                f'<text class="say s" style="animation-delay:{i * 1.5:.1f}s" x="66" y="29" text-anchor="middle" '
                f'font-size="15" fill="{a}">{word}</text>'
            )
        body += f'<path class="down" d="M66 38 V60" fill="none" stroke="{a}" stroke-width="2"/>'
        body += f'<circle class="node" cx="66" cy="66" r="7" fill="{a}"/>'
        for i, x in enumerate((34, 66, 98)):
            body += f'<path d="M66 73 L{x} 92" fill="none" stroke="{a}" stroke-width="1.5" stroke-opacity=".7"/>'
            body += f'<circle class="node" style="animation-delay:{0.25 * (i + 1):.2f}s" cx="{x}" cy="97" r="5" fill="{a}"/>'
        body += f'<text x="66" y="126" text-anchor="middle" class="m" font-size="10" fill="{DIM}">three languages, one AST</text>'
        return css, body
    raise ValueError(f"unknown motif {kind!r}")


def card(lab: dict, index: int) -> str:
    w, h = 600, 300
    a = lab["accent"]
    bg_defs, bg = background(w, h)
    defs = bg_defs + (
        f'<radialGradient id="glow" cx="510" cy="90" r="220" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{a}" stop-opacity=".18"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
    )
    mcss, mbody = motif(lab["motif"], a)
    css = (
        "@keyframes run{to{stroke-dashoffset:-1000}}"
        ".edge{stroke-dasharray:110 890;animation:run 7s linear infinite}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.cur{animation:blink 1.1s steps(1) infinite}"
        + mcss
    )
    parts = [
        bg,
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#glow)"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{LINE}" stroke-width="1.5"/>',
        f'<rect class="edge" pathLength="1000" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="{a}" stroke-width="2.5"/>',
        f'<text x="32" y="46" class="m" font-size="12" letter-spacing="3" fill="{a}">LAB {index:02d}</text>',
        f'<text x="32" y="88" class="m" font-size="34" font-weight="700" fill="{a}">{t(lab["repo"])}</text>',
        f'<text x="32" y="122" class="s" font-size="16" fill="{SOFT}">{t(lab["tagline"])}</text>',
        f'<line x1="32" y1="148" x2="420" y2="148" stroke="{LINE}"/>',
        f'<g transform="translate(440 20)">{mbody}</g>',
    ]
    for i, fact in enumerate(lab["facts"]):
        y = 182 + i * 28
        parts.append(f'<path d="M34 {y - 10}l8 5-8 5z" fill="{a}"/>')
        parts.append(f'<text x="52" y="{y}" class="s" font-size="15" fill="{INK}">{t(fact)}</text>')
    cmd = command(lab)
    end = 32 + text_width(len(cmd) + 2, 14)
    parts.append(f'<text x="32" y="270" class="m" font-size="14" fill="{DIM}"><tspan fill="{a}">$</tspan> {t(cmd)}</text>')
    parts.append(f'<rect class="cur" x="{end + 3:.0f}" y="258" width="8" height="15" fill="{a}"/>')
    parts.append(f'<text x="568" y="270" text-anchor="end" class="m" font-size="12" fill="{a}" opacity=".85">{t(lab["note"])}</text>')
    label = f"{lab['repo']}: {lab['tagline']} " + " ".join(f + "." for f in lab["facts"])
    return svg(w, h, label, css, "\n".join(parts), defs)


# --------------------------------------------------------------------------- map


def labmap(labs: list[dict]) -> str:
    w, h = 1200, 705
    by = {lab["repo"]: lab for lab in labs}
    bg_defs, bg = background(w, h)
    css = (
        "@keyframes go{to{stroke-dashoffset:-36}}.go{stroke-dasharray:2 10;animation:go 1.4s linear infinite}"
        "@keyframes pk{0%{transform:translateX(0);opacity:0}10%,90%{opacity:1}100%{transform:translateX(60px);opacity:0}}"
        ".pk{animation:pk 1.8s linear infinite}"
        "@keyframes wall{0%{stroke-dashoffset:100}60%,100%{stroke-dashoffset:0}}"
        ".wall{stroke-dasharray:100;animation:wall 4s ease-out infinite}"
        "@keyframes glowbox{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.bx{animation:glowbox 3s ease-in-out infinite}"
    )
    defs = bg_defs + (
        '<linearGradient id="exp" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
    )
    parts = [bg]
    parts.append(f'<text x="60" y="54" class="m" font-size="13" letter-spacing="3" fill="{CYAN}">THE MAP</text>')
    parts.append(f'<text x="60" y="88" class="s" font-size="26" font-weight="600" fill="{INK}">From what is hard to a chain you read yourself</text>')

    def box(repo: str, x: int, y: int, caption: str, delay: float) -> None:
        a = by[repo]["accent"]
        parts.append(
            f'<rect x="{x}" y="{y}" width="225" height="76" rx="12" fill="#0b1030" stroke="{LINE}"/>'
            f'<rect class="bx" style="animation-delay:{delay}s" x="{x}" y="{y}" width="225" height="76" rx="12" fill="none" stroke="{a}" stroke-width="1.5"/>'
            f'<text x="{x + 18}" y="{y + 32}" class="m" font-size="19" font-weight="700" fill="{a}">{t(repo)}</text>'
            f'<text x="{x + 18}" y="{y + 56}" class="s" font-size="13.5" fill="{SOFT}">{t(caption)}</text>'
        )

    parts.append(f'<text x="60" y="134" class="m" font-size="12" letter-spacing="2" fill="{DIM}">01 / HARDNESS, PROOF AND AUDIT</text>')
    box("np-lab", 60, 150, "why some problems explode", 0)
    box("curvecheck", 487, 150, "curve safety, working shown", 0.3)
    box("pcc-lab", 915, 150, "proofs a checker re-checks", 0.6)

    # the exponential wall between np-lab and curvecheck
    pts = []
    for k in range(41):
        n = k / 40
        pts.append((302 + n * 168, 222 - (2 ** (n * 7) - 1) / 127 * 66))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    parts.append(f'<line x1="302" y1="222" x2="470" y2="222" stroke="{LINE}"/>')
    parts.append(f'<path class="wall" pathLength="100" d="{d}" fill="none" stroke="url(#exp)" stroke-width="2.5"/>')
    parts.append(f'<text x="306" y="206" class="m" font-size="12" fill="{DIM}">2^n</text>')
    # between curvecheck and pcc-lab: both publish their working
    parts.append(f'<line class="go" x1="716" y1="188" x2="907" y2="188" stroke="{by["pcc-lab"]["accent"]}" stroke-width="2"/>')
    parts.append(f'<text x="811" y="178" text-anchor="middle" class="m" font-size="12" fill="{DIM}">show the working</text>')

    parts.append(f'<text x="60" y="314" class="m" font-size="12" letter-spacing="2" fill="{DIM}">02 / KEYS AND CHAINS</text>')
    chain = [
        ("ecdlp-lab", "k to Q = k\u00b7P, one way"),
        ("hd-wallet-lab", "phrase to keys to addresses"),
        ("watchlab", "addresses to balances"),
        ("chainlab", "all of it on your own nodes"),
    ]
    xs = [60, 345, 630, 915]
    for i, ((repo, cap), x) in enumerate(zip(chain, xs)):
        box(repo, x, 330, cap, i * 0.4)
        if i:
            x0, x1 = xs[i - 1] + 225, x
            a = by[repo]["accent"]
            parts.append(f'<line class="go" x1="{x0 + 4}" y1="368" x2="{x1 - 8}" y2="368" stroke="{a}" stroke-width="2"/>')
            parts.append(f'<path d="M{x1 - 12} 362 L{x1 - 4} 368 L{x1 - 12} 374" fill="none" stroke="{a}" stroke-width="2"/>')
            parts.append(f'<circle class="pk" style="animation-delay:{i * 0.3}s" cx="{x0 + 0}" cy="368" r="3.5" fill="{a}"/>')

    # the two vertical links, labelled as shared ideas
    for x, repo, label in ((262, "ecdlp-lab", "ECDLP is a hard problem too"), (1027, "chainlab", "check, don't trust")):
        a = by[repo]["accent"]
        parts.append(f'<line class="go" x1="{x}" y1="230" x2="{x}" y2="322" stroke="{a}" stroke-width="2"/>')
        anchor, tx = "end", x - 12
        parts.append(f'<text x="{tx}" y="282" text-anchor="{anchor}" class="m" font-size="12" fill="{a}">{t(label)}</text>')

    # explorerlab is built on chainlab: its adapters, endpoint policy and server
    a = by["explorerlab"]["accent"]
    box("explorerlab", 915, 450, "an explorer on those nodes", 1.6)
    parts.append(f'<line class="go" x1="1027" y1="410" x2="1027" y2="442" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<path d="M1021 436 L1027 444 L1033 436" fill="none" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="1015" y="431" text-anchor="end" class="m" font-size="12" fill="{a}">built on chainlab</text>')

    # walletlab takes hd-wallet-lab's derivation paths into a browser that signs
    a = by["walletlab"]["accent"]
    box("walletlab", 345, 450, "keys that sign, in a browser", 2.0)
    parts.append(f'<line class="go" x1="457" y1="410" x2="457" y2="442" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<path d="M451 436 L457 444 L463 436" fill="none" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="445" y="431" text-anchor="end" class="m" font-size="12" fill="{a}">same paths, now signing</text>')

    # rpc-mesh is chainlab's fallback and quorum layer, pulled out as its own repo
    a = by["rpc-mesh"]["accent"]
    box("rpc-mesh", 630, 450, "many nodes, one answer", 2.4)
    parts.append(f'<line class="go" x1="915" y1="396" x2="861" y2="446" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<path d="M861 438 L858 448 L868 446" fill="none" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="850" y="431" text-anchor="end" class="m" font-size="12" fill="{a}">pulled out of chainlab</text>')

    # registry-lab is the one table of chain facts the chain labs read from
    a = by["registry-lab"]["accent"]
    box("registry-lab", 60, 450, "one cited table of chains", 2.8)
    parts.append(f'<text x="60" y="438" class="m" font-size="12" fill="{a}">what rpc-mesh checks against</text>')

    # indexer-lab reads blocks through rpc-mesh and keeps every address's history
    a = by["indexer-lab"]["accent"]
    box("indexer-lab", 630, 580, "address history, hash-checked", 3.2)
    parts.append(f'<line class="go" x1="742" y1="530" x2="742" y2="572" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<path d="M736 566 L742 574 L748 566" fill="none" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="730" y="560" text-anchor="end" class="m" font-size="12" fill="{a}">reads through rpc-mesh</text>')

    # orchestra-lab starts the nodes, rpc-mesh and indexer-lab together, and checks them end to end
    a = by["orchestra-lab"]["accent"]
    box("orchestra-lab", 915, 580, "every node, one command", 3.6)
    parts.append(f'<line class="go" x1="859" y1="618" x2="905" y2="618" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<path d="M901 612 L909 618 L901 624" fill="none" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="1027" y="570" text-anchor="middle" class="m" font-size="12" fill="{a}">runs them all, end to end</text>')

    # sec-lab fuzzes the parsers and times the secret-handling code of the others
    a = by["sec-lab"]["accent"]
    box("sec-lab", 60, 580, "fuzzes and times the others", 4.0)
    parts.append(f'<text x="60" y="568" class="m" font-size="12" fill="{a}">fuzzes and times the labs above</text>')

    # UOL is the language the labs are spoken in: one source, three human surfaces
    a = by["uol"]["accent"]
    box("uol", 345, 580, "one language over the labs", 4.4)
    parts.append(f'<text x="345" y="568" class="m" font-size="12" fill="{a}">speaks to them in EN, FR, AR</text>')

    # curvecheck adapts ecdlp-lab's attack-cost model: a link that is code
    a = by["curvecheck"]["accent"]
    parts.append(f'<line class="go" x1="560" y1="230" x2="285" y2="326" stroke="{a}" stroke-width="2"/>')
    parts.append(f'<text x="436" y="292" class="m" font-size="12" fill="{a}">shares ecdlp-lab\'s attack-cost model</text>')

    parts.append(
        f'<text x="600" y="680" text-anchor="middle" class="s" font-size="13" fill="{DIM}">'
        f"{count_word(len(labs))} separate repositories. Most lines are shared ideas; curvecheck reuses "
        "ecdlp-lab's cost model, explorerlab is built on chainlab,</text>"
        f'<text x="600" y="698" text-anchor="middle" class="s" font-size="13" fill="{DIM}">'
        "rpc-mesh comes out of it, registry-lab holds the facts, orchestra-lab starts them together, and sec-lab attacks them all.</text>"
    )
    return svg(w, h, f"Map of the {count_word(len(labs)).lower()} labs: np-lab, curvecheck and pcc-lab on hardness, audit and proof; ecdlp-lab, hd-wallet-lab, watchlab and chainlab from one-way math to reading a chain on your own node; explorerlab, a block explorer built on chainlab; walletlab, a browser wallet that signs with the same derivation paths as hd-wallet-lab; rpc-mesh, chainlab's fallback and quorum layer as its own repo; registry-lab, one cited table of chain facts; indexer-lab, address history read through rpc-mesh and checked against block hashes; orchestra-lab, the nodes, rpc-mesh and indexer-lab started with one command and checked end to end; sec-lab, fuzzing and timing checks run against the other labs; UOL, one language over the labs, written in English, French or Arabic", css, "\n".join(parts), defs)


# --------------------------------------------------------------------------- small pieces


def divider() -> str:
    w, h = 1200, 24
    defs = (
        '<linearGradient id="ln" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}"/>'
        f'<stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>'
    )
    css = (
        "@keyframes slide{from{transform:translateX(-80px)}to{transform:translateX(1280px)}}"
        ".dot{animation:slide 5s linear infinite}"
    )
    body = (
        f'<rect x="0" y="11" width="{w}" height="2" fill="url(#ln)"/>'
        f'<g class="dot"><rect x="0" y="9" width="80" height="6" rx="3" fill="{CYAN}" opacity=".9"/></g>'
    )
    return svg(w, h, "divider", css, body, defs)


def footer() -> str:
    w, h = 1200, 110
    bg_defs, bg = background(w, h)
    line = "tested code \u00b7 measured numbers \u00b7 stated limits"
    css = "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.cur{animation:blink 1.1s steps(1) infinite}"
    width = text_width(len(line), 18)
    x0 = (w - width) / 2
    body = (
        bg
        + f'<text x="{x0:.0f}" y="52" class="m" font-size="18" fill="{SOFT}">{t(line)}</text>'
        + f'<rect class="cur" x="{x0 + width + 6:.0f}" y="37" width="10" height="20" fill="{CYAN}"/>'
        + f'<text x="600" y="82" text-anchor="middle" class="s" font-size="13" fill="{DIM}">Every lab has a section on what it does not do.</text>'
    )
    return svg(w, h, line, css, body, bg_defs)


# --------------------------------------------------------------------------- main


def build() -> dict[str, str]:
    labs = json.loads(DATA.read_text(encoding="utf-8"))["labs"]
    out = {
        "hero.svg": hero(labs),
        "map.svg": labmap(labs),
        "divider.svg": divider(),
        "footer.svg": footer(),
    }
    for i, lab in enumerate(labs, 1):
        out[f"card-{lab['repo']}.svg"] = card(lab, i)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if assets/ differs from what would be written")
    args = parser.parse_args(argv)
    files = build()
    if args.check:
        stale = [
            name for name, body in files.items()
            if not (ASSETS / name).is_file() or (ASSETS / name).read_text(encoding="utf-8") != body
        ]
        extra = sorted(p.name for p in ASSETS.glob("*.svg") if p.name not in files)
        for name in stale:
            print(f"out of date: assets/{name}")
        for name in extra:
            print(f"not generated by tools/render.py: assets/{name}")
        if stale or extra:
            print("run: python tools/render.py")
            return 1
        print(f"assets/ is up to date ({len(files)} files)")
        return 0
    ASSETS.mkdir(exist_ok=True)
    for name, body in files.items():
        (ASSETS / name).write_text(body, encoding="utf-8")
        print(f"wrote assets/{name} ({len(body.encode())} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
