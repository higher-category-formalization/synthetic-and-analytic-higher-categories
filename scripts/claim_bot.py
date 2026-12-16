#!/usr/bin/env python3
"""Safe comment-command bot for external work-unit claims (/claim, /release, /in-review).

Designed for GitHub Actions `issue_comment` events on the OKF Hub repository.
Never touches `review:adversarial-passed`, `status:done`, `status:blocked`, or closes issues.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

ORG = "higher-category-formalization"
API = "https://api.github.com"
PRIVILEGED_ASSOCIATIONS = frozenset({"OWNER", "MEMBER", "COLLABORATOR"})
PR_URL_RE = re.compile(
    rf"^https://github\.com/{re.escape(ORG)}/[A-Za-z0-9._-]+/pull/\d+(?:#[A-Za-z0-9._-]+)?$"
)
CLAIM_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:claim:([A-Za-z0-9-]+) -->")
RELEASE_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:release:([A-Za-z0-9-]+) -->")
IN_REVIEW_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:in-review:([A-Za-z0-9-]+) -->")
COMMAND_RE = re.compile(r"^/(claim|release|unclaim|abandon|in-review)(?:\s+(\S+))?(?:\s+.*)?$")


def parse_command(body: str) -> tuple[str, str | None] | None:
    """Parse a slash command from the first non-empty line of a comment."""
    for raw_line in (body or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        match = COMMAND_RE.match(line)
        if not match:
            return None
        return match.group(1), match.group(2)
    return None


def pause_reason(issue: dict, label_names: set[str]) -> str | None:
    """Return a non-empty reason if claiming this issue is currently paused."""
    body = (issue.get("body") or "").lstrip()
    if body.lower().startswith("> **paused"):
        return "this issue is explicitly marked paused"
    if "lane:rzk" in label_names:
        return "Lane A (`lane:rzk`) library work is currently paused under #30"
    if "track:04-ha" in label_names and "lane:blueprint" not in label_names:
        return "Track 04 (`track:04-ha`) implementation is currently paused under #29"
    return None


def active_claimant(comments: list[dict]) -> str | None:
    """Return the login of the most recent active bot claim, or None if released/absent."""
    claimant: str | None = None
    for comment in comments:
        body = comment.get("body") or ""
        if RELEASE_MARKER_RE.search(body) or IN_REVIEW_MARKER_RE.search(body):
            claimant = None
            continue
        match = CLAIM_MARKER_RE.search(body)
        if match:
            claimant = match.group(1)
    return claimant


def is_authorized_for_transition(comment: dict, comments: list[dict]) -> bool:
    """Allow either the active bot claimant or a repository member/collaborator."""
    login = (comment.get("user") or {}).get("login", "")
    assoc = (comment.get("author_association") or "").upper()
    if assoc in PRIVILEGED_ASSOCIATIONS:
        return True
    owner = active_claimant(comments)
    return bool(owner and login and owner.lower() == login.lower())


def decide_action(
    issue: dict,
    comment: dict,
    comments: list[dict],
    now: datetime | None = None,
) -> dict:
    """Pure decision function returning label mutations and optional reply text."""
    user = comment.get("user") or {}
    login = user.get("login", "")
    if "pull_request" in issue:
        return {"action": "ignore"}
    if user.get("type") == "Bot" or login.endswith("[bot]"):
        return {"action": "ignore"}

    parsed = parse_command(comment.get("body") or "")
    if not parsed:
        return {"action": "ignore"}
    cmd, arg = parsed

    if issue.get("state") != "open":
        return {"action": "reply", "remove": [], "add": [],
                "reply": f"@{login} `/{cmd}` ignored: this issue is not open."}

    label_names = {label["name"] for label in issue.get("labels", [])}
    if "kind:work-unit" not in label_names:
        return {"action": "reply", "remove": [], "add": [],
                "reply": f"@{login} `/{cmd}` ignored: only `kind:work-unit` issues can be claimed via bot."}

    if cmd == "claim":
        paused = pause_reason(issue, label_names)
        if paused:
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/claim` declined: {paused}."}
        other_states = label_names & {"status:claimed", "status:in-review", "status:blocked", "status:done"}
        if "status:ready" not in label_names or other_states:
            current = ", ".join(sorted(other_states or (label_names & {"status:ready"}))) or "no status label"
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/claim` declined: issue must have only `status:ready` (found: `{current}`)."}
        expiry = ((now or datetime.now(timezone.utc)).replace(microsecond=0) + timedelta(hours=4))
        expiry_str = expiry.strftime("%Y-%m-%dT%H:%M:%SZ")
        return {
            "action": "mutate",
            "remove": ["status:ready"],
            "add": ["status:claimed"],
            "reply": (
                f"<!-- hcf-claim-bot:claim:{login} -->\n"
                f"Claimed by @{login} (`status:ready` → `status:claimed`; lease through `{expiry_str}`).\n\n"
                "Open a PR from your fork of the target repository, then comment `/in-review <PR-URL>` "
                "(or `/in-review` for a Lane D draft handoff) when ready, or `/release` to return this issue to `status:ready`."
            ),
        }

    if cmd in ("release", "unclaim", "abandon"):
        if "status:claimed" not in label_names or (label_names & {"status:in-review", "status:done"}):
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/{cmd}` declined: issue is not currently `status:claimed`."}
        if not is_authorized_for_transition(comment, comments):
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/{cmd}` declined: only the active claimant or a repository maintainer may release a claim."}
        return {
            "action": "mutate",
            "remove": ["status:claimed"],
            "add": ["status:ready"],
            "reply": (
                f"<!-- hcf-claim-bot:release:{login} -->\n"
                f"Claim explicitly released (`/{cmd}`) by @{login} (`status:claimed` → `status:ready`). "
                "See the comment above for any handoff notes."
            ),
        }

    if cmd == "in-review":
        if "status:claimed" not in label_names or (label_names & {"status:in-review", "status:done"}):
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/in-review` declined: issue must currently be `status:claimed`."}
        if not is_authorized_for_transition(comment, comments):
            return {"action": "reply", "remove": [], "add": [],
                    "reply": f"@{login} `/in-review` declined: only the active claimant or a repository maintainer may submit for review."}
        is_blueprint = "lane:blueprint" in label_names
        if arg:
            if not PR_URL_RE.match(arg):
                return {"action": "reply", "remove": [], "add": [],
                        "reply": (f"@{login} `/in-review` declined: expected a pull request URL under "
                                  f"`https://github.com/{ORG}/<repo>/pull/<number>`.")}
            evidence = f" Linked PR: {arg}"
        elif is_blueprint:
            evidence = " (Lane D draft handoff)."
        else:
            return {"action": "reply", "remove": [], "add": [],
                    "reply": (f"@{login} `/in-review` declined: code lanes require a PR URL "
                              f"(`/in-review https://github.com/{ORG}/<repo>/pull/<number>`).")}
        return {
            "action": "mutate",
            "remove": ["status:claimed"],
            "add": ["status:in-review", "review:adversarial-pending"],
            "reply": (
                f"<!-- hcf-claim-bot:in-review:{login} -->\n"
                f"Marked `status:in-review` + `review:adversarial-pending` by @{login}.{evidence}"
            ),
        }

    return {"action": "ignore"}


def api_request(token: str, method: str, path: str, payload: dict | None = None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        f"{API}{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "hcf-claim-bot",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        if method == "DELETE" and exc.code == 404:
            return None
        raise


def list_all_comments(call: Callable, repo: str, number: int) -> list[dict]:
    items: list[dict] = []
    page = 1
    while True:
        batch = call("GET", f"/repos/{repo}/issues/{number}/comments?per_page=100&page={page}")
        if not batch:
            break
        items.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return items


def run_event(event: dict, call: Callable, now: datetime | None = None) -> dict:
    repo = event["repository"]["full_name"]
    issue_num = event["issue"]["number"]
    comment = event["comment"]
    if not parse_command(comment.get("body") or ""):
        return {"action": "ignore"}
    # Re-fetch live issue state so serialized concurrent /claim runs never double-claim.
    live_issue = call("GET", f"/repos/{repo}/issues/{issue_num}")
    comments = list_all_comments(call, repo, issue_num)
    decision = decide_action(live_issue, comment, comments, now=now)
    if decision["action"] == "ignore":
        return decision
    for label in decision.get("remove", []):
        encoded = urllib.parse.quote(label, safe="")
        call("DELETE", f"/repos/{repo}/issues/{issue_num}/labels/{encoded}")
    if decision.get("add"):
        call("POST", f"/repos/{repo}/issues/{issue_num}/labels", {"labels": decision["add"]})
    if decision.get("reply"):
        call("POST", f"/repos/{repo}/issues/{issue_num}/comments", {"body": decision["reply"]})
    return decision


def main() -> int:
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    token = os.environ.get("GITHUB_TOKEN")
    if not event_path or not token:
        raise SystemExit("GITHUB_EVENT_PATH and GITHUB_TOKEN are required.")
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    run_event(event, lambda m, p, d=None: api_request(token, m, p, d))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
