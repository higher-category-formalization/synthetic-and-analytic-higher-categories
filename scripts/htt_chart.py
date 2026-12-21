"""Daily HTT ledger snapshots from the Hub pin's first-parent history."""
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def daily_counts(git, revision, ledger):
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit(f"Fetch full submodule history for {ledger} with git fetch --unshallow")
    log = git("log", "--first-parent", "--format=%ct %H", revision, "--", ledger)
    days = {}
    for line in log.splitlines():
        stamp, sha = line.split()
        day = datetime.fromtimestamp(int(stamp), JST).date()
        days.setdefault(day, sha)  # Newest first, including merge commits.
    if not days:
        raise SystemExit(f"No history found for {ledger}")
    rows = []
    for day, sha in sorted(days.items()):
        data = git("show", f"{sha}:{ledger}")
        counts = Counter(row["status"] for row in csv.DictReader(data.splitlines(True)))
        total = sum(counts.values())
        if not total:
            raise SystemExit(f"Empty {ledger} at {sha}")
        rows.append((day, counts["proved"], counts["proved"] + counts["reused"], total))
    return rows


def render(rows, *, title="Higher Topos Theory in Lean", ceiling=1,
           caption="Share of all HTT ledger entries at the last revision of each active day"):
    first, last = rows[0][0], rows[-1][0]
    span = (last - first).days
    shares = [(day, proved / total, covered / total) for day, proved, covered, total in rows]
    blue, green = "#155bc4", "#08796f"

    def x(day):
        return 70 + 740 * (day - first).days / span if span else 440

    def y(value):
        return 336 - 220 * value / ceiling

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 410" role="img">',
        f'<title>{title} — share of ledger entries</title>',
        '<rect width="900" height="410" fill="white"/>',
        '<g font-family="sans-serif" font-size="15" fill="#52657a">',
        f'<text x="32" y="40" font-size="24" font-weight="bold" fill="#172943">{title}</text>',
        f'<text x="32" y="72">{first} – {last} · JST</text>',
        f'<text x="32" y="397">{caption}</text>',
    ]
    for i in range(6):
        level = y(i * ceiling / 5)
        svg.append(f'<path d="M70 {level} H810" stroke="#dfe6ef"/>')
        svg.append(f'<text x="60" y="{level+5}" text-anchor="end">{i*ceiling/5:.0%}</text>')
    ticks = min(8, span)
    for i in range(ticks + 1):
        day = first + timedelta(days=round(span*i/max(1, ticks)))
        svg.append(f'<text x="{x(day):.1f}" y="363" text-anchor="middle">{day:%m-%d}</text>')
    upper = [f"{x(d):.1f},{y(t):.1f}" for d, _, t in shares]
    lower = [f"{x(d):.1f},{y(p):.1f}" for d, p, _ in shares]
    band = " ".join(upper + lower[::-1])
    svg.append(f'<polygon points="{band}" fill="#e8f1fd"/>')
    for index, points, label, color, left, dash in [
        (2, upper, "Proved + reused", blue, 490, "none"),
        (1, lower, "Proved", green, 716, "8 5"),
    ]:
        svg.append(f'<g stroke="{color}" stroke-width="3" stroke-dasharray="{dash}" fill="none">')
        svg.append(f'<path d="M{left} 66 h36"/>')
        svg.append(f'<polyline points="{" ".join(points)}"/></g>')
        svg.append(f'<text x="{left+44}" y="72" fill="{color}">{label}</text>')
        for row in shares if len(shares) <= 40 else shares[-1:]:
            svg.append(f'<circle cx="{x(row[0]):.1f}" cy="{y(row[index]):.1f}" r="2.5" fill="{color}"/>')
        value = shares[-1][index]
        upper_label = min(y(shares[-1][2]), 314)
        level = upper_label if index == 2 else max(y(value), upper_label + 20)
        svg.append(f'<text x="{x(last)+12:.1f}" y="{level+5:.1f}" fill="{color}" font-weight="bold">{value:.1%}</text>')
    return "\n".join(svg + ["</g></svg>", ""])
