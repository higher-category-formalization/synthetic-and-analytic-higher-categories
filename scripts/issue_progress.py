"""Collect public Hub work units and render a separate, dated operational view."""

import json
import re
import subprocess
from datetime import datetime, timedelta, timezone

HUB = "higher-category-formalization/synthetic-and-analytic-higher-categories"
URL = f"https://github.com/{HUB}/issues"
LANES = {"rzk": "A · Rzk", "lean": "B · Lean", "core": "C · Core",
         "blueprint": "D · Blueprint", "integrator": "E · Integration"}
STATES = ("ready", "claimed", "in-review", "blocked")
TRACKERS = {29: "Higher Algebra", 30: "Synthetic HTT", 31: "First transports",
            530: "Source-to-model soundness", 580: "HTT library reuse",
            1090: "Standalone synthetic proof compiler", 1587: "Directed type theory"}

# Reviewed decisions and proof targets. Dot checks these against the latest handoffs.
# A release can restore status:ready while the parent project stays paused.
PAUSES = {29: "#issuecomment-7624932011", 30: ""}
# Keep one short goal per row. Milestone history belongs on the linked tracker.
FOCUS = {
    1587: "Internal proofs and analytic comparisons",
    29: "Stable categories and higher algebra",
    30: "Read-only comparisons (#1387)",
    31: "Finality and Yoneda comparisons",
    530: "Soundness for the specified source and model",
    580: "Compare the fibrant slice for HTT Lemma 2.2.3.9",
    1090: "Check source declarations with their dependencies",
}


def pages(path, get):
    """A failed page must abort collection before anything is published."""
    separator = "&" if "?" in path else "?"
    number = 1
    while True:
        items = get(f"{path}{separator}per_page=100&page={number}")
        if not isinstance(items, list):
            raise ValueError(f"Expected a GitHub list for {path}")
        yield from items
        if len(items) < 100:
            return
        number += 1


def github(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{HUB}/{path}"]))


def labels(item):
    return {label["name"] for label in item["labels"]}


def member(project, item, children):
    # Use explicit children and work-package names across track:03-htt and
    # track:03-presentability. A single unit can serve more than one tracker.
    if item["number"] in children:
        return True
    title = item["title"]
    # Phase I handoffs keep their original parentage and claims.
    if project == 1587 and item["number"] in {1560, 1561, 1563}:
        return True
    if project == 29 and ("track:04-ha" in labels(item) or "HA-W" in title):
        return True
    if project == 30 and "HTT-R" in title:
        return True
    if project == 31 and ("BR-" in title or item["number"] == 5):
        return True
    # Reviewed Book consumers predating the standard parent line.
    if project == 580 and (item["number"] in {13, 1071, 1072, 1076} or "HTT integration" in title):
        return True
    # Read declared parents only. Later mentions of readers or examples do not
    # assign a task to every tracker they name.
    prefix = re.search(r"^Part of (#\d+(?: (?:·|and|under) #\d+)*)", item["body"] or "", re.M)
    return bool(prefix and str(project) in re.findall(r"#(\d+)", prefix[1]))


def stage_summary(number, body):
    """Count only named top-level checkboxes. Nested checklists can be much larger."""
    pattern = {29: r"HA-W\d+", 30: r"HTT-R\d+", 31: r"BR-\d+"}
    if number in pattern:
        matches = re.findall(r"^- \[([xX ])\] \*\*(" + pattern[number] + r")\*\*", body, re.M)
        done = [name for mark, name in matches if mark != " "]
        if matches:
            return (", ".join(done) if done else "No stage") + f" checked ({len(done)}/{len(matches)})"
    if number == 1587:
        marks = re.findall(r"^- \[([xX ])\] \*\*DTT (?:I|II|III|IV|V|VI)\*\* #\d+ ", body, re.M)
        noun = "areas"
    elif number in (530, 1090):
        marks = re.findall(r"^- \[([xX ])\] \*\*", body.partition("## Linked work")[0], re.M)
        noun = "acceptance criteria"
    elif number == 580:
        marks = re.findall(r"^\d+\. \[([xX ])\] ", body, re.M)
        noun = "migration steps"
    else:
        marks = []
    if not marks:
        raise ValueError(f"Review the changed checklist format on #{number}")
    return f"{len(marks) - marks.count(' ')}/{len(marks)} {noun} checked"


def collect(get=github, now=None):
    end = (now or datetime.now(timezone.utc)).replace(microsecond=0)
    week = end - timedelta(days=7)
    since = week.strftime("%Y-%m-%dT%H:%M:%SZ")
    closed = pages(f"issues?state=closed&labels=kind%3Awork-unit&since={since}&sort=created&direction=asc", get)
    opened = pages("issues?state=open&sort=created&direction=asc", get)
    # The later open scan wins for a reopened issue. Never count pull requests.
    issues = {i["number"]: i for batch in (closed, opened) for i in batch if "pull_request" not in i}
    parents = {}
    children = {}
    for n in TRACKERS:
        if n not in issues:
            raise ValueError(f"Missing tracker #{n} in Hub data")
        parent = issues[n]
        if parent["state"] != "open" or "kind:policy" not in labels(parent):
            raise ValueError(f"Review the tracker configuration for #{n}")
        body = parent["body"]
        parents[str(n)] = {"progress": stage_summary(n, body), **{s: [] for s in STATES}}
        checklist = re.findall(r"^[ \t]*- \[([ xX])\] #(\d+)\b", body, re.M)
        children[n] = {int(i) for _, i in checklist}
        checked = {int(i) for mark, i in checklist if mark != " "}
        if n in (530, 1090) and children[n]:
            parents[str(n)]["progress"] += f" · {len(checked)}/{len(children[n])} child boxes checked"
        stale = [i for i in sorted(children[n]) if i in issues and
                 ((i in checked and issues[i]["state"] == "open") or
                  (i not in checked and issues[i]["state"] == "closed" and
                   issues[i]["state_reason"] == "completed" and "status:done" in labels(issues[i])))]
        parents[str(n)]["discrepancies"] = stale

    lanes = {key: dict.fromkeys((*STATES, "day", "week"), 0) for key in LANES}
    milestones = {}
    notes = []
    unmatched = []
    paused_ready = []
    for num, item in sorted(issues.items()):
        tags = labels(item)
        if "kind:work-unit" not in tags:
            continue
        owners = [key for key in LANES if f"lane:{key}" in tags]
        if len(owners) != 1:
            raise ValueError(f"Expected one owning lane for #{num}")
        lane = owners[0]
        if item["state"] == "closed":
            if item["state_reason"] != "completed" or "status:done" not in tags:
                continue
            when = datetime.fromisoformat(item["closed_at"].replace("Z", "+00:00"))
            if week < when <= end:
                lanes[lane]["week"] += 1
                lanes[lane]["day"] += int(when > end - timedelta(days=1))
            continue
        status = [s for s in STATES if f"status:{s}" in tags]
        if len(status) != 1:
            raise ValueError(f"Review workflow state for #{num}")
        state = status[0]
        lanes[lane][state] += 1
        matched = []
        for n, group in parents.items():
            if member(int(n), item, children[int(n)]):
                group[state].append(num)
                matched.append(int(n))
        tag = re.search(r"^\[Lane [BC] / DTT [^/]+ / (M[1-6])\]", item["title"])
        if 1587 in matched and tag:
            milestones.setdefault(tag[1], {}).setdefault(state, []).append(num)
        if not matched:
            unmatched.append(num)
        if state == "ready" and any(n in PAUSES and (n != 30 or lane == "rzk") for n in matched):
            paused_ready.append(num)

        if lane == "core" and item["comments"]:
            for comment in pages(f"issues/{num}/comments", get):
                if f"<!-- astra-lane-c-note:{num} -->" in (comment["body"] or ""):
                    # Render third-party headings as plain text, never as links or HTML.
                    heading = re.search(r"^### Astra · (.+)$", comment["body"], re.M)
                    title = heading[1].strip() if heading else "Informal advice"
                    title = title.replace(";", ".")
                    title = re.sub(r"[^\w ·,.!?()’'–+⁻¹≥≤∞=→↔∏ΣΠ-]", " ", title)
                    notes.append([num, int(comment["id"]), " ".join(title.split())[:180]])

    return {"as_of": end.isoformat(), "milestones": milestones, "lanes": lanes, "projects": parents, "astra": notes,
            "unmatched": unmatched, "paused_ready": paused_ready}


def link(n):
    return f"[#{n}]({URL}/{n})"


def linked(text):
    return re.sub(r"#(\d+)", lambda match: link(match[1]), text)


def render(data):
    stamp = datetime.fromisoformat(data["as_of"]).astimezone(timezone(timedelta(hours=9)))
    lines = [
        "## Work queues", "",
        f"**{stamp:%Y-%m-%d %H:%M JST}** · Issue labels by lane. Done counts use rolling windows. "
        "Ready can include paused work. Lane E can integrate without a separate Issue.", "",
        "| Lane | Ready | Claimed | In review | Blocked | Done 24h | Done 7d |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for key, name in LANES.items():
        row = data["lanes"][key]
        values = " | ".join(str(row[k]) for k in (*STATES, "day", "week"))
        lines.append(f"| [{name}]({URL}?q=is%3Aissue+is%3Aopen+label%3Alane%3A{key}+label%3Akind%3Awork-unit) | {values} |")
    for key, heading in (("unmatched", "Outside the tracked projects"),
                         ("paused_ready", "Ready label on a paused project — check before claiming")):
        if data.get(key):
            lines.extend(["", f"**{heading}** " + ", ".join(map(link, data[key]))])
    lines += ["", "### Long-term projects", "",
              "Checked = top-level tracker boxes. Projects can share open units. "
              "See the [integration log](../log.md) for milestones.", "",
              "| Tracker | Checked | Open units | Focus |",
              "| --- | ---: | ---: | --- |"]
    details = []
    for n, name in TRACKERS.items():
        group = data["projects"][str(n)]
        checked = re.search(r"\d+/\d+", group["progress"])[0]
        total = sum(len(group[state]) for state in STATES)
        focus = linked(FOCUS[n])
        if n in PAUSES:
            pause = f"[**Paused**]({URL}/{n}{PAUSES[n]})"
            focus = f"Library {pause} · {focus}" if n == 30 else pause
        lines.append(f"| [{name} #{n}]({URL}/{n}) | {checked} | {total} | {focus} |")

        details.extend(["", f"**{name}** · {group['progress']}", ""])
        if group["discrepancies"]:
            details.append("- Check parent " + ", ".join(map(link, group["discrepancies"])))
        if not any(group[s] for s in STATES[:3]) and n not in PAUSES:
            details.append("- **No ready or active unit found**")
        if not total and n in PAUSES:
            details.append("- No open units")
        for state in STATES:
            if group[state]:
                label = state.replace("-", " ").capitalize()
                if state == "ready" and n in PAUSES and set(group[state]) <= set(data["paused_ready"]):
                    label = "Released"
                details.append(f"- {label} " + ", ".join(map(link, group[state])))
    lines += ["", "<details>", "<summary>Checklists and linked work units by project</summary>",
              *details, "", "[Full snapshot](issue-progress.json)", "", "</details>"]
    if data.get("milestones"):
        lines += ["", "<details>", "<summary>Archived C1 development milestones · historical grouping</summary>", "",
                  "Historical grouping only. Use [current Track 05 goals](../blueprint/synthetic-proof-transfer.md) to determine eligibility. "
                  "For paper scope, executable behavior, local proofs, general results, instances and "
                  "independent comparison see the [evidence map](../blueprint/directed-type-theory/index.md).",
                  "", "| Milestone | Ready | Claimed | In review | Blocked |",
                  "| --- | --- | --- | --- | --- |"]
        for number, name in enumerate(("Explicit kernel", "Certified checker", "Source and CLI",
                                       "Model and comparisons", "Extraction", "Internal language"), 1):
            key = f"M{number}"
            row = data["milestones"].get(key, {})
            cells = [" ".join(map(link, row.get(state, []))) or "–" for state in STATES]
            lines.append(f"| {key} · {name} | " + " | ".join(cells) + " |")
        lines += ["", "Only open work units with a milestone in the title are listed. "
                  "An empty cell confers no mathematical credit. "
                  "[Implementation order](../blueprint/directed-type-theory/implementation-roadmap.md)",
                  "", "</details>"]
    lines += ["", "### Informal mathematical research", "",
              "Astra notes on open Lane C work units are proof advice. They confer no review verdict or formal credit.", ""]
    if data["astra"]:
        lines += ["<details>", f"<summary>Research notes ({len(data['astra'])})</summary>", ""]
        for n, comment, title in data["astra"]:
            lines.append(f"- [#{n}]({URL}/{n}#issuecomment-{comment}) · {title}")
        lines += ["", "</details>"]
    else:
        lines.append("No marked Astra notes found on those issues at the snapshot time.")
    return lines + [""]
