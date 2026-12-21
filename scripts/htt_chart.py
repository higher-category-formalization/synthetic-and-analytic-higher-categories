"""Ledger revisions from the Hub pin's first-parent history."""
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def revision_counts(git, revision, ledger):
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit(f"Fetch full submodule history for {ledger} with git fetch --unshallow")
    log = git("log", "--first-parent", "--format=%ct %H", revision, "--", ledger)
    rows = []
    # Keep first-parent order for commits sharing a timestamp.
    for line in reversed(log.splitlines()):
        stamp, sha = line.split()
        instant = datetime.fromtimestamp(int(stamp), JST)
        data = git("show", f"{sha}:{ledger}")
        counts = Counter(row["status"] for row in csv.DictReader(data.splitlines(True)))
        total = sum(counts.values())
        if not total:
            raise SystemExit(f"Empty {ledger} at {sha}")
        rows.append((instant, counts["proved"], counts["proved"] + counts["reused"], total))
    if not rows:
        raise SystemExit(f"No history found for {ledger}")
    return rows


def time_window(*histories):
    dates = [row[0].date() for history in histories for row in history]
    start = datetime.combine(min(dates), datetime.min.time(), JST)
    return start, (max(dates) - min(dates)).days + 1


def render(rows, *, window=None, title="Higher Topos Theory in Lean", ceiling=1,
           caption="Each point marks a ledger revision at its commit time."):
    first, span = window or time_window(rows)
    last = first + timedelta(days=span - 1)
    # Sort for plotting only. The last ledger revision determines the totals.
    latest = rows[-1]
    rows = sorted(rows, key=lambda row: row[0])
    shares = [(day, proved / total, covered / total) for day, proved, covered, total in rows]
    blue, green = "#155bc4", "#08796f"

    def x(day):
        return 70 + 740 * (day - first) / timedelta(days=span)

    def y(value):
        return 336 - 220 * value / ceiling

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 410" role="img">',
        f'<title>{title} — share of ledger entries</title>',
        '<rect width="900" height="410" fill="white"/>',
        '<g font-family="sans-serif" font-size="15" fill="#52657a">',
        f'<text x="32" y="40" font-size="24" font-weight="bold" fill="#172943">{title}</text>',
        f'<text x="32" y="72">{first:%Y-%m-%d} – {last:%Y-%m-%d} · JST</text>',
        f'<text x="32" y="397">{caption}</text>',
    ]
    for i in range(6):
        level = y(i * ceiling / 5)
        svg.append(f'<path d="M70 {level} H810" stroke="#dfe6ef"/>')
        svg.append(f'<text x="60" y="{level+5}" text-anchor="end">{i*ceiling/5:.0%}</text>')
    # Thin labels by a whole-day stride as the history grows.
    stride = (span + 13) // 14
    grid_stride = 1 if span <= 90 else stride
    for i in range(0, span, grid_stride):
        boundary = first + timedelta(days=i)
        svg.append(f'<path d="M{x(boundary):.1f} 116 V336" stroke="#e6ebf1"/>')
    for i in range(0, span, stride):
        day = first + timedelta(days=i)
        center = day + timedelta(hours=12)
        svg.append(f'<text x="{x(center):.1f}" y="363" text-anchor="middle">{day:%m-%d}</text>')
    svg.append('<path d="M810 116 V336" stroke="#e6ebf1"/>')
    upper = [f"{x(d):.1f},{y(t):.1f}" for d, _, t in shares]
    lower = [f"{x(d):.1f},{y(p):.1f}" for d, p, _ in shares]
    band = " ".join(upper + lower[::-1])
    svg.append(f'<polygon points="{band}" fill="#e8f1fd"/>')
    for index, points, label, color, left, dash in [
        (2, upper, "Proved + reused", blue, 490, "none"),
        (1, lower, "Proved", green, 716, "8 5"),
    ]:
        svg.append(f'<g stroke="{color}" stroke-width="2" stroke-dasharray="{dash}" fill="none">')
        svg.append(f'<path d="M{left} 66 h36"/>')
        svg.append(f'<polyline points="{" ".join(points)}"/></g>')
        svg.append(f'<text x="{left+44}" y="72" fill="{color}">{label}</text>')
        for row in shares:
            svg.append(f'<circle cx="{x(row[0]):.1f}" cy="{y(row[index]):.1f}" r="1.9" fill="{color}"/>')
        value = latest[index] / latest[3]
        upper_label = min(y(latest[2] / latest[3]), 314)
        level = upper_label if index == 2 else max(y(value), upper_label + 20)
        svg.append(f'<text x="822" y="{level+5:.1f}" fill="{color}" font-weight="bold">{value:.1%}</text>')
    return "\n".join(svg + ["</g></svg>", ""])
