"""Print a read-only Book queue report from GitHub and full Hub/Book histories.

Run python3 scripts/htt_queue.py from a current Hub checkout with the Book
submodule initialized and gh authenticated. Uses the Hub HEAD as its baseline.
"""
import json
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
BOOK = "higher-category-formalization/higher-topos-theory"
MOUNT = "external/higher-topos-theory"
QUERY = """
query($endCursor: String) {
  repository(owner:"higher-category-formalization",name:"higher-topos-theory"){
    pullRequests(states:OPEN,first:100,after:$endCursor,orderBy:{field:CREATED_AT,direction:ASC}){
      totalCount pageInfo { hasNextPage endCursor }
      nodes { number createdAt isDraft mergeable baseRefName }
    }
  }
}"""
SAMPLE = """
query {
  repository(owner:"higher-category-formalization",name:"higher-topos-theory"){
    pullRequests(states:MERGED,first:50,baseRefName:"main",orderBy:{field:UPDATED_AT,direction:DESC}){
      nodes { number createdAt mergedAt mergeCommit {oid} author {login}
        reviews(first:100) { totalCount nodes { submittedAt state author {login} } }
      }
    }
  }
}"""


def github(query):
    cmd = ["gh", "api", "graphql", "-f", "query=" + query]
    pages = []
    cursor = []
    while True:
        data = subprocess.check_output(cmd + cursor, cwd=ROOT)
        page = json.loads(data)["data"]["repository"]["pullRequests"]
        pages.append(page)
        if not page.get("pageInfo", {}).get("hasNextPage"):
            break
        cursor = ["-f", "endCursor=" + page["pageInfo"]["endCursor"]]
    rows = [row for page in pages for row in page["nodes"]]
    if any(page.get("totalCount", len(rows)) != len(rows) for page in pages) or (
            len({p["number"] for p in rows}) != len(rows)):
        raise SystemExit("Queue changed during pagination. Please retry.")
    return rows


def first_mounts(pins, parents):
    seen = {}
    for when, sha in pins:
        stack = [sha]
        while stack:
            commit = stack.pop()
            if commit not in seen:
                seen[commit] = when
                stack.extend(parents[commit])
    return seen


def history():
    def git(repo, *args, lines=None):
        return subprocess.check_output(["git", *args], cwd=repo, input=lines, text=True).strip()

    for repo in (ROOT, ROOT / MOUNT):
        if git(repo, "rev-parse", "--is-shallow-repository") != "false":
            raise SystemExit("Full Hub and Book history required.")
    head = git(ROOT, "rev-parse", "HEAD")
    raw = git(ROOT, "log", "--first-parent", "--format=@%ct", "--raw", "--no-abbrev",
              head, "--", MOUNT)
    pins = []
    for line in raw.splitlines():
        if line.startswith("@"):
            when = int(line[1:])
        elif line.startswith(":") and line.split()[1] == "160000":
            pins.append((when, line.split()[3]))
    if not pins or pins[0][1] != git(ROOT, "rev-parse", head + ":" + MOUNT):
        raise SystemExit("Cannot resolve the current Book mount.")
    graph = git(ROOT / MOUNT, "rev-list", "--parents", "--stdin",
                lines="".join(sha + "\n" for _, sha in pins))
    parents = {sha: rest for sha, *rest in map(str.split, graph.splitlines())}
    return head, pins[0][1], first_mounts(reversed(pins), parents)


def epoch(date):
    return datetime.fromisoformat(date.replace("Z", "+00:00")).timestamp()


def timings(pr, mounted):
    start, end = epoch(pr["createdAt"]), epoch(pr["mergedAt"])
    events = pr["reviews"]
    author = pr["author"]
    reviews = sorted((epoch(r["submittedAt"]), r["state"]) for r in events["nodes"]
                     if r["submittedAt"] and r["state"] != "PENDING"
                     and author and r["author"] and r["author"] != author
                     and start <= epoch(r["submittedAt"]) <= end)
    if len(events["nodes"]) < events["totalCount"]:
        reviews = []
    first = reviews[0][0] if reviews else None
    approval = next((t for t, state in reviews if state == "APPROVED"), None)
    pin = mounted.get((pr["mergeCommit"] or {}).get("oid"))
    return [end - start, first - start if first else None,
            approval - first if approval else None, end - approval if approval else None,
            pin - end if pin and pin >= end else None]


def link(pr):
    n = pr["number"]
    return f"[#{n}](https://github.com/{BOOK}/pull/{n})"


def report(queue, sample, head, pin, mounted, now):
    yield f"# HTT Book queue · {now:%Y-%m-%d %H:%M UTC}"
    yield f"\nHub `{head}` · Book pin `{pin}`\n"
    yield "| Open | Mergeable | Conflicting | Unknown | Total | Median age |"
    yield "|---|---:|---:|---:|---:|---:|"
    for label, rows in [("Non-draft", [p for p in queue if not p["isDraft"]]),
                        ("Draft", [p for p in queue if p["isDraft"]]), ("All", queue)]:
        c = Counter(p["mergeable"] for p in rows)
        ages = [(now.timestamp() - epoch(p["createdAt"])) / 3600 for p in rows]
        age = f"{median(ages):.1f} h" if rows else "—"
        yield (f"| {label} | {c['MERGEABLE']} | {c['CONFLICTING']} | "
               f"{c['UNKNOWN']} | {len(rows)} | {age} |")
    yield f"\n{sum(p['baseRefName'] != 'main' for p in queue)} target another branch. " \
          "Age starts at opening, including draft time. Mergeability is relative to each base."
    conflicts = [link(p) for p in queue if not p["isDraft"] and p["mergeable"] == "CONFLICTING"]
    yield "\nOldest non-draft conflicts · " + (", ".join(conflicts[:10]) or "none")
    yield f"\n## {len(sample)} most recently updated PRs merged into main\n"
    yield "| Interval | Observed | Median |"
    yield "|---|---:|---:|"
    values = [timings(p, mounted) for p in sample]
    for i, label in enumerate(["Open → merge", "Open → first submitted review",
                               "First review → first approval", "First approval → merge",
                               "Merge → first Hub pin containing the merge commit"]):
        minutes = [row[i] / 60 for row in values if row[i] is not None]
        value = f"{median(minutes):.1f} min" if minutes else "—"
        yield f"| {label} | {len(minutes)}/{len(sample)} | {value} |"
    pending = [link(p) for p in sample if p["mergeCommit"] and p["mergeCommit"]["oid"] not in mounted]
    yield "\nNo recorded Hub mount in this history · " + (", ".join(pending) or "none")
    yield ("\nReview intervals use recorded GitHub reviews by another login through merge. "
           "Hub verdicts and PR comments, including shared-login reviews, are separate. "
           "A missing interval leaves review status unknown. Truncated reviews and negative mount times "
           "are omitted from the corresponding intervals. Mount time uses first-parent "
           "Hub commit timestamps. Batch PRs may share a merge commit. "
           "Check the work unit and exact head before deciding eligibility.")


if __name__ == "__main__":
    print(*report(github(QUERY), github(SAMPLE), *history(), datetime.now(timezone.utc)), sep="\n")
