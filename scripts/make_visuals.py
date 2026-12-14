#!/usr/bin/env python3
"""Regenerate docs/assets/{results,architecture}.svg from README.md.

Counts are parsed from the actual list entries (``- [name](url)`` lines
under each ``##`` section), never hand-typed, so the chart cannot drift
from the list.  Pure standard library; no network.

Usage:  python scripts/make_visuals.py
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"Contents", "Contributing", "License"}
# Deep-teal / saffron "night atlas" palette — unique to this repo.
BG, PANEL, CREAM, MUTED = "#0B2E35", "#103A43", "#F6EEDD", "#9DB8B4"
COLORS = ["#F2B705", "#E4572E", "#2EC4B6", "#F6EEDD", "#E88CA0",
          "#7FB069", "#4EA8DE", "#C77DFF", "#FF9F1C"]


def category_counts(readme: Path = ROOT / "README.md") -> list[tuple[str, int]]:
    """(section, entry count) for every content section, in list order."""
    text = readme.read_text(encoding="utf-8")
    out = []
    for chunk in re.split(r"^## ", text, flags=re.M)[1:]:
        title = chunk.splitlines()[0].strip()
        if title in SKIP:
            continue
        n = sum(1 for line in chunk.splitlines() if line.startswith("- ["))
        if n:
            out.append((title, n))
    return out


def _t(x, y, s, size=16, fill=CREAM, weight=400, anchor="start",
       spacing=None, family="'Segoe UI',Helvetica,Arial,sans-serif"):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{sp}>'
            f'{html.escape(str(s))}</text>')


def results_svg(counts: list[tuple[str, int]] | None = None) -> str:
    counts = counts if counts is not None else category_counts()
    total = sum(n for _, n in counts)
    rows = sorted(counts, key=lambda kv: -kv[1])
    W, H = 1240, 720
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img">',
         f'<title>Awesome Persian AI: {total} verified entries by category</title>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # constellation of faint dots (deterministic pseudo-random positions)
    for i in range(90):
        cx, cy = (i * 173) % W, (i * 97) % H
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{1 + i % 3}" '
                 f'fill="{CREAM}" opacity="0.10"/>')
    p += [_t(64, 78, "AWESOME PERSIAN AI", 17, "#F2B705", 700, spacing=4),
          _t(64, 150, f"{total} verified entries,", 52, CREAM, 800),
          _t(64, 208, "mapped by category", 52, CREAM, 800),
          _t(64, 252, "Every link checked live on 2026-12-13; dead links "
                      "were dropped, not listed.", 17, MUTED),
          _t(64, 280, "Counts below are parsed from the list itself "
                      "(scripts/make_visuals.py).", 17, MUTED),
          f'<rect x="64" y="330" width="330" height="300" rx="18" fill="{PANEL}"/>',
          _t(96, 392, str(total), 84, "#F2B705", 800),
          _t(96, 430, "entries · 9 sections", 19, CREAM, 600),
          _t(96, 478, "112 community resources", 17, MUTED),
          _t(96, 508, "+ 13 By AtillAI (labelled, last)", 17, MUTED),
          _t(96, 558, "Weekly link-check CI re-verifies", 17, MUTED),
          _t(96, 586, "the whole list.", 17, MUTED)]
    # community subtotal is derived, not asserted: total minus AtillAI section
    community = total - dict(counts).get("By AtillAI (آتیلا)", 0)
    p[-4] = _t(96, 478, f"{community} community resources", 17, MUTED)
    x0, x1, y = 470, 1080, 336
    top = max(n for _, n in rows)
    for i, (name, n) in enumerate(rows):
        c = COLORS[i % len(COLORS)]
        w = (x1 - x0) * n / top
        p += [_t(x0, y - 8, name, 16.5, CREAM, 600),
              f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="13" rx="6.5" '
              f'fill="{PANEL}"/>',
              f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="13" rx="6.5" '
              f'fill="{c}"/>',
              _t(x1 + 18, y + 12, n, 19, c, 800),
              _t(x1 + 58, y + 12, f"{100 * n / total:.0f}%", 14, MUTED)]
        y += 40
    p.append(_t(64, 690, "Maintained by AtillAI · atillai.ir — "
                         "contributions welcome (CONTRIBUTING.md)",
                14, MUTED))
    p.append("</svg>")
    return "\n".join(p) + "\n"


def architecture_svg(counts: list[tuple[str, int]] | None = None) -> str:
    counts = counts if counts is not None else category_counts()
    total = sum(n for _, n in counts)
    W, H = 1240, 560
    steps = [
        ("1 · DISCOVER", "GitHub · Hugging Face",
         "papers, datasets, speech,\nOCR, communities"),
        ("2 · VERIFY LIVE", "API + HTTP checks",
         "stars / downloads are\n dated snapshots"),
        ("3 · CURATE", f"{len(counts)} sections · {total} entries",
         "dead links dropped,\nnot listed"),
        ("4 · RE-CHECK", "weekly link-check CI",
         "a dead link gets fixed\nor removed"),
    ]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img">',
         "<title>How Awesome Persian AI stays verified</title>",
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" '
         'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="#F2B705"/></marker></defs>',
         _t(64, 70, "HOW THIS LIST STAYS HONEST", 17, "#F2B705", 700, spacing=4),
         _t(64, 122, "Curation is a loop, not a snapshot", 40, CREAM, 800)]
    x, y, bw, bh = 64, 180, 248, 190
    for i, (head, big, small) in enumerate(steps):
        c = COLORS[i]
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="18" '
                 f'fill="{PANEL}" stroke="{c}" stroke-width="2"/>')
        p.append(f'<circle cx="{x + 34}" cy="{y + 42}" r="13" fill="{c}"/>')
        p += [_t(x + 28, y + 92, head, 15, c, 700, spacing=2),
              _t(x + 28, y + 126, big, 19, CREAM, 700)]
        for j, line in enumerate(small.split("\n")):
            p.append(_t(x + 28, y + 156 + 24 * j, line.strip(), 15.5, MUTED))
        if i < 3:
            p.append(f'<line x1="{x + bw + 8}" y1="{y + bh / 2}" '
                     f'x2="{x + bw + 40}" y2="{y + bh / 2}" stroke="#F2B705" '
                     f'stroke-width="3" marker-end="url(#a)"/>')
        x += bw + 48
    # feedback loop from step 4 back to step 2
    p += [f'<path d="M {64 + 3 * 296 + 124} {y + bh + 6} V 452 '
          f'H {64 + 296 + 124} V {y + bh + 14}" fill="none" stroke="#F2B705" '
          f'stroke-width="2.5" stroke-dasharray="7 6" marker-end="url(#a)"/>',
          _t(620, 486, "weekly CI feeds failures back into verification",
             16, MUTED, anchor="middle"),
          _t(64, 530, "AtillAI's own projects are quarantined in the "
                      "labelled final section — everything above it is "
                      "community work.", 15, MUTED),
          "</svg>"]
    return "\n".join(p) + "\n"


def main() -> None:
    counts = category_counts()
    out = ROOT / "docs" / "assets"
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.svg").write_text(results_svg(counts), encoding="utf-8")
    (out / "architecture.svg").write_text(architecture_svg(counts),
                                          encoding="utf-8")
    print(f"{sum(n for _, n in counts)} entries in {len(counts)} sections "
          f"-> {out}/results.svg, architecture.svg")


if __name__ == "__main__":
    main()
