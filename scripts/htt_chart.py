"""Ledger revisions from the Hub pin's first-parent history."""
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def revision_counts(git, revision, ledger, *, with_refutations=False, scope_decisions=None):
    if scope_decisions and not with_refutations:
        raise ValueError("Scope decisions require refutations")
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit(f"Fetch full submodule history for {ledger} with git fetch --unshallow")
    paths = (ledger, scope_decisions) if scope_decisions else (ledger,)
    log = git("log", "--first-parent", "--format=%ct %H", revision, "--", *paths)
    scope_commits = (set(git("log", "--first-parent", "--format=%H", revision, "--", scope_decisions).splitlines())
                     if scope_decisions else set())
    current_scoped = set()
    rows = []
    # Keep first-parent order for commits sharing a timestamp.
    for line in reversed(log.splitlines()):
        stamp, sha = line.split()
        instant = datetime.fromtimestamp(int(stamp), JST)
        data = git("show", f"{sha}:{ledger}")
        ledger_rows = list(csv.DictReader(data.splitlines(True)))
        counts = Counter(row["status"] for row in ledger_rows)
        total = sum(counts.values())
        if not total:
            raise SystemExit(f"Empty {ledger} at {sha}")
        point = (instant, counts["proved"], counts["proved"] + counts["reused"], total)
        if with_refutations:
            point = (*point, counts["refuted"])
        if scope_decisions:
            if sha in scope_commits:
                scope_data = git("show", f"{sha}:{scope_decisions}")
                current_scoped = {
                    row["ref"] for row in csv.DictReader(scope_data.splitlines(True))
                    if row["edition"] == "April 2017"
                }
            unresolved = {row["ref"] for row in ledger_rows
                          if row["status"] not in {"proved", "reused", "refuted"}}
            point = (*point, len(current_scoped & unresolved))
        rows.append(point)
    if not rows:
        raise SystemExit(f"No history found for {ledger}")
    return rows


def time_window(*histories):
    dates = [row[0].date() for history in histories for row in history]
    start = datetime.combine(min(dates), datetime.min.time(), JST)
    return start, (max(dates) - min(dates)).days + 1


def render(rows, *, window=None, title="Higher Topos Theory in Lean", ceiling=1,
           labels=("Proved", "Proved + reused"), denominator="ledger entries", highlight_lower=False,
           caption="Each point marks a ledger revision at its commit time."):
    first, span = window or time_window(rows)
    last = first + timedelta(days=span - 1)
    # Sort for plotting only. The last ledger revision determines the totals.
    latest = rows[-1]
    rows = sorted(rows, key=lambda row: row[0])
    show_refuted = len(latest) >= 5
    show_scoped = len(latest) == 6
    if show_refuted and ceiling != 1:
        raise ValueError("Refutations require the full ledger scale")
    shares = [(r[0], r[1] / r[3], r[2] / r[3]) for r in rows]
    blue, green = "#155bc4", "#08796f"

    def x(day):
        return 70 + 740 * (day - first) / timedelta(days=span)

    def y(value):
        return 336 - 220 * value / ceiling

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 410" role="img">',
        f'<title>{title} — share of {denominator}</title>',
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
    if show_refuted:
        # Refutations occupy the top of the same denominator.
        edge = [f"{x(r[0]):.1f},{y(1 - r[4] / r[3]):.1f}" for r in rows]
        orange = "#a34410"
        area = " ".join([f"{x(rows[0][0]):.1f},116", *edge, f"{x(rows[-1][0]):.1f},116"])
        if show_scoped:
            # Clause-level scope decisions sit directly below refutations and grant no proof credit.
            neutral, neutral_fill = "#52525b", "#e4e4e7"
            segments = []
            for idx, r in enumerate(rows):
                if r[5] > 0 and (idx == 0 or rows[idx - 1][5] == 0):
                    segments.append([idx])
                elif r[5] > 0:
                    segments[-1].append(idx)
            scoped_svg = []
            for seg in segments:
                top = [f"{x(rows[i][0]):.1f},{y(1 - rows[i][4] / rows[i][3]):.1f}" for i in seg]
                bot = [f"{x(rows[i][0]):.1f},{y(1 - (rows[i][4] + rows[i][5]) / rows[i][3]):.1f}"
                       for i in seg]
                scoped_svg.append(f'<polygon points="{" ".join(top + bot[::-1])}" fill="{neutral_fill}"/>')
                scoped_svg.append(f'<polyline points="{" ".join(bot)}" stroke="{neutral}" '
                                  'stroke-width="1.5" stroke-dasharray="4 3" fill="none"/>')
            svg += [
                '<desc>Coverage rises from zero. Refutations and clause-level scope decisions extend '
                'down from 100% without granting proof credit. The remaining gap has no scope decision yet.</desc>',
                f'<polygon points="{area}" fill="#ffdab7"/>',
                f'<polyline points="{" ".join(edge)}" stroke="{orange}" stroke-width="2" fill="none"/>',
                *scoped_svg,
                f'<text x="32" y="99" fill="{orange}" font-weight="bold">↓ Refuted {latest[4]/latest[3]:.1%}</text>',
                f'<path d="M168 94 h22" stroke="{neutral}" stroke-width="1.5" stroke-dasharray="4 3" fill="none"/>',
                f'<text x="196" y="99" fill="{neutral}">Scope decision (clause-level) {latest[5]/latest[3]:.1%}</text>',
                f'<text x="500" y="99">No decision {(latest[3]-latest[2]-latest[4]-latest[5])/latest[3]:.1%}</text>',
            ]
        else:
            svg += [
                '<desc>Coverage rises from zero. Refutations extend down from 100%. '
                'The gap represents unresolved entries.</desc>',
                f'<polygon points="{area}" fill="#ffdab7"/>',
                f'<polyline points="{" ".join(edge)}" stroke="{orange}" stroke-width="2" fill="none"/>',
                f'<text x="32" y="99" fill="{orange}" font-weight="bold">↓ Refuted {latest[4]/latest[3]:.1%}</text>',
                f'<text x="205" y="99">Unresolved gap {(latest[3]-latest[2]-latest[4])/latest[3]:.1%}</text>',
            ]
    if highlight_lower:
        area = [f"{x(rows[0][0]):.1f},336", *lower, f"{x(rows[-1][0]):.1f},336"]
        fill = "#cce2ff"
        upper_style, lower_style = ("#737373", "2 5"), (blue, "none")
    else:
        area = upper + lower[::-1]
        fill = "#e8f1fd"
        upper_style, lower_style = (blue, "none"), (green, "8 5")
    svg.append(f'<polygon points="{" ".join(area)}" fill="{fill}"/>')
    for index, points, label, left, (color, dash) in [
        (2, upper, labels[1], 490, upper_style),
        (1, lower, labels[0], 716, lower_style),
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
