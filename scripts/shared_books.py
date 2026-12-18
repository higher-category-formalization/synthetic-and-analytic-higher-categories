"""Shared Lean coverage before and after introduction of the two ledgers."""
from datetime import date, timedelta
from pathlib import Path
import subprocess

from htt_chart import daily_counts

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/higher-category-formalization/lean-formalizations"
BASE = "05b4a782f43c75a47ae8a27453577f41edb3960a"
INITIAL_LEDGERS = "397b8f85c52b2d047381093ccf0756bb42b52f7b"
# The first nine days predate the ledgers. Each pair is (proved, including reuse).
# Use the latest first appearance of the needed declarations on first-parent
# history, or the Mathlib pin date for existing Mathlib results. See Lean PR 807.
START = date(2026, 12, 10)
BASELINE = {
    "rv": ("Riehl–Verity", 1097, [(0, 27), (5, 44), (28, 78), (38, 89), (66, 117),
                                (66, 117), (72, 124), (72, 124), (72, 124)]),
    "cisinski": ("Cisinski", 848, [(0, 22), (0, 34), (0, 35), (0, 35), (0, 35),
                                 (0, 35), (1, 36), (2, 42), (2, 44)]),
}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT / "external/lean-formalizations"), *args],
                                   encoding="utf-8")


def history(book, pin):
    title, total, pairs = BASELINE[book]
    rows = [(START + timedelta(days=i), p, c, total) for i, (p, c) in enumerate(pairs)]
    ledger = f"docs/ledgers/{book}.csv"
    if not git("ls-tree", pin, "--", ledger).strip():
        # During rollout, never attribute the reconstruction to a later pin.
        if git("log", "-1", "--format=%H", pin, "--", ledger).strip():
            raise SystemExit(f"Missing shared ledger at {pin}: {ledger}")
        if git("merge-base", BASE, pin).strip() != BASE:
            raise SystemExit("Shared Lean pin predates the reconstructed coverage baseline")
        return title, rows, None
    actual = daily_counts(git, pin, ledger)
    return title, [row for row in rows if row[0] < actual[0][0]] + actual, ledger


def dashboard(pin):
    books = [history(key, pin) for key in BASELINE]
    lines = ["## Riehl–Verity and Cisinski in Lean", "",
             "![Source coverage in shared Lean](shared-books.svg)", "",
             "Each numbered item counts once per book. Partial results are excluded. "
             "The initial search may have missed reusable results.", ""]
    for key, (title, rows, ledger) in zip(BASELINE, books):
        _, proved, covered, total = rows[-1]
        url = f"{REPO}/blob/{pin if ledger else INITIAL_LEDGERS}/docs/ledgers/{key}.csv"
        lines.append(f"- [{title}]({url}) — {proved:,} proved · {covered-proved:,} reused / "
                     f"{total:,} ({covered/total:.2%})")
    lines += ["", f"[Baseline at `{BASE[:7]}`]({REPO}/tree/{BASE}) · "
              "[Ledger methodology and initial review](https://github.com/higher-category-formalization/lean-formalizations/pull/807)", "",
              "The December 10–18, 2026 baseline estimates when the required declarations became available. "
              "Mathlib reuse starts at the dependency pin. Daily ledger snapshots replace these estimates "
              "from the first recorded ledger revision onward.", ""]
    return lines, render(books)


def render(books):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 430" role="img">',
           '<title>Shared Lean coverage by numbered source item</title>',
           '<rect width="960" height="430" fill="white"/>',
           '<g font-family="sans-serif" font-size="14" fill="#52657a">']
    series = [(2, "#155bc4", "none", "Proved + reused"), (1, "#08796f", "7 4", "Proved")]
    for j, (_, color, dash, name) in enumerate(series):
        x = 328 + 220*j
        svg.append(f'<path d="M{x} 374 h32" stroke="{color}" stroke-width="3" stroke-dasharray="{dash}"/>')
        svg.append(f'<text x="{x+40}" y="379" fill="{color}">{name}</text>')
    first = min(rows[0][0] for _, rows, _ in books)
    last = max(rows[-1][0] for _, rows, _ in books)
    span = max(1, (last-first).days)
    peak = max(c/t for _, rows, _ in books for _, _, c, t in rows)
    zoom = next(cap for cap in (.15, .25, .5, 1) if peak <= cap)
    for j, (title, rows, _) in enumerate(books):
        _, p, c, t = rows[-1]
        svg += [f'<g transform="translate({62+478*j} 0)">',
                f'<text x="-34" y="34" fill="#172943" font-size="22" font-weight="bold">{title}</text>',
                f'<text x="386" y="34" text-anchor="end" font-size="21" fill="#155bc4">{c/t:.2%}</text>',
                f'<text x="-34" y="60">{p:,} proved + {c-p:,} reused / {t:,} numbered items</text>']
        for bottom, cap, ticks in [(174, 1, 2), (316, zoom, 3)]:
            if bottom == 316:
                svg.append(f'<text x="0" y="204">Detail · 0–{cap:.0%}</text>')
            for i in range(ticks+1):
                y = bottom - 90*i/ticks
                svg += [f'<path d="M0 {y} h386" stroke="#dfe6ef"/>',
                        f'<text x="-8" y="{y+5}" text-anchor="end">{cap*i/ticks:.0%}</text>']
            for idx, color, dash, _ in series:
                points = [f"{386*(r[0]-first).days/span:.1f},{bottom-90*r[idx]/r[3]/cap:.1f}" for r in rows]
                svg.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{color}" '
                           f'stroke-width="2.6" stroke-dasharray="{dash}"/>')
                for pt in points if len(points) < 25 else points[-1:]:
                    x, y = pt.split(",")
                    svg.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{color}"/>')
        for i in range(5):
            day = first + timedelta(days=round(span*i/4))
            svg.append(f'<text x="{386*(day-first).days/span:.1f}" y="342" text-anchor="middle">{day:%m-%d}</text>')
        svg.append("</g>")
    svg.append(f'<text x="480" y="410" text-anchor="middle">{first} – {last} · JST · '
               'Initial coverage reconstructed from source history</text>')
    return "\n".join(svg + ["</g></svg>", ""])
