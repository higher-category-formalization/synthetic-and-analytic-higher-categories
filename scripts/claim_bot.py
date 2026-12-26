#!/usr/bin/env python3
"""Safe comment-command bot for external work-unit claims (/claim, /renew, /release, /in-review).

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
ALL_LANE_LABELS = frozenset({"lane:rzk", "lane:lean", "lane:core", "lane:blueprint", "lane:integrator"})
BOOTSTRAP_ALLOWED_LANES = frozenset({"lane:lean", "lane:core", "lane:blueprint"})
CONFLICTING_KIND_LABELS = frozenset({"kind:policy", "kind:debt", "kind:book-proposal", "source:erratum"})
STATUS_LABELS = frozenset({"status:ready", "status:claimed", "status:in-review", "status:blocked", "status:done"})
LANE_LETTER_TO_LABEL = {
    "A": "lane:rzk",
    "B": "lane:lean",
    "C": "lane:core",
    "D": "lane:blueprint",
    "E": "lane:integrator",
}
PR_URL_RE = re.compile(
    rf"^https://github\.com/{re.escape(ORG)}/[A-Za-z0-9._-]+/pull/\d+(?:#[A-Za-z0-9._-]+)?$"
)
CLAIM_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:claim:([A-Za-z0-9-]+) -->")
RELEASE_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:release:([A-Za-z0-9-]+) -->")
IN_REVIEW_MARKER_RE = re.compile(r"<!-- hcf-claim-bot:in-review:([A-Za-z0-9-]+) -->")
COMMAND_RE = re.compile(
    r"^/(claim|renew|release|unclaim|abandon|in-review)(?:\s+(\S+))?(?:\s+.*)?$",
    re.IGNORECASE,
)
TITLE_BRACKET_RE = re.compile(r"^\s*\[([^\]]+)\]")
LANE_MULTI_SLASH_RE = re.compile(r"\blane\s+[a-e]\s*/\s*[a-e]\b", re.IGNORECASE)
LANE_SINGLE_RE = re.compile(r"\blane\s+([a-e])\b", re.IGNORECASE)
PART_OF_RE = re.compile(r"^Part of (#\d+(?: (?:·|and|under) #\d+)*)", re.MULTILINE)
TARGET_SECTION_RE = re.compile(r"^##\s+Target\b(.*?)(?=^##\s+|\Z)", re.MULTILINE | re.DOTALL | re.IGNORECASE)
ACCEPTANCE_HEADING_RE = re.compile(r"^##\s+Acceptance\b", re.MULTILINE | re.IGNORECASE)
REPO_FIELD_RE = re.compile(
    r"(?:target(?:\s+repo(?:sitory)?)?|repo(?:sitory)?)\**\s*[:=]", re.IGNORECASE,
)
HA_REPO_RE = re.compile(
    rf"(?<![\w./-])(?:(?:\./)?external/|(?:https?://github\.com/)?{re.escape(ORG)}/)?"
    r"higher-algebra(?:\.git)?(?![\w-]|\.[\w.-])", re.IGNORECASE,
)


def parse_command(body: str) -> tuple[str, str | None] | None:
    """Parse a slash command from the first non-empty line."""
    text = body or ""
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        match = COMMAND_RE.match(line)
        if match:
            return match.group(1).lower(), match.group(2)
        return None
    return None


def _extract_single_lane(text: str) -> str | None:
    if not text or LANE_MULTI_SLASH_RE.search(text):
        return None
    letters = {m.upper() for m in LANE_SINGLE_RE.findall(text)}
    if len(letters) == 1:
        return LANE_LETTER_TO_LABEL[next(iter(letters))]
    return None


def infer_lane(issue: dict) -> str | None:
    """Infer a single owning lane from a `[Lane X / ...]` title prefix or `## Target` section."""
    title = issue.get("title") or ""
    bracket = TITLE_BRACKET_RE.match(title)
    if bracket:
        lane = _extract_single_lane(bracket.group(1))
        if lane:
            return lane
        if LANE_SINGLE_RE.search(bracket.group(1)) or LANE_MULTI_SLASH_RE.search(bracket.group(1)):
            return None
    body = issue.get("body") or ""
    target = TARGET_SECTION_RE.search(body)
    if target:
        return _extract_single_lane(target.group(1))
    return None


def is_work_unit_shaped(issue: dict, label_names: set[str]) -> bool:
    """Return True if an issue has clear work-unit structure (not an arbitrary question/discussion)."""
    if "kind:work-unit" in label_names or bool(label_names & ALL_LANE_LABELS):
        return True
    title = issue.get("title") or ""
    bracket = TITLE_BRACKET_RE.match(title)
    if bracket and _extract_single_lane(bracket.group(1)):
        return True
    body = issue.get("body") or ""
    if PART_OF_RE.search(body):
        return True
    if TARGET_SECTION_RE.search(body) and ACCEPTANCE_HEADING_RE.search(body):
        return True
    return False


def targets_ha_repo(issue: dict) -> bool:
    """Look for the repository in routing fields, not in prerequisites or consumers."""
    title = (issue.get("title") or "").strip()
    bracket = TITLE_BRACKET_RE.match(title)
    if bracket:
        if HA_REPO_RE.search(bracket[1]):
            return True
        title = title[bracket.end():].lstrip()
    if HA_REPO_RE.match(title):
        return True
    # A Repo field under Consumers names the downstream project, not the owner.
    body = (issue.get("body") or "").replace("\\", "/")
    intro, *sections = re.split(r"^##[ \t]+", body, flags=re.MULTILINE)
    for line in intro.splitlines():
        if REPO_FIELD_RE.match(line.lstrip(" \t-*")) and HA_REPO_RE.search(line):
            return True
    for section in sections:
        heading = section.splitlines()[0] if section else ""
        if not re.fullmatch(r"(?:target(?:[ \t]+repo(?:sitory)?)?|repo(?:sitory)?)[ \t]*(:.*)?",
                            heading, re.IGNORECASE):
            continue
        for line in section.splitlines():
            if re.match(r"^(?:#{1,6}\s|(?:consumers?|(?:direct )?prerequisites|dependencies)\**\s*:)",
                        line.lstrip(" \t-*"), re.IGNORECASE):
                break
            if HA_REPO_RE.search(line):
                return True
    return False


def pause_reason(issue: dict, label_names: set[str]) -> str | None:
    """Return a non-empty reason if claiming this issue is currently paused."""
    body = (issue.get("body") or "").lstrip()
    title = issue.get("title") or ""
    if body.lower().startswith("> **paused"):
        return "this issue is explicitly marked paused"
    if "lane:rzk" in label_names:
        return "Lane A (`lane:rzk`) library work is currently paused under #30"
    part_of = PART_OF_RE.search(body)
    parent_nums = set(re.findall(r"#(\d+)", part_of.group(1))) if part_of else set()
    is_ha = ("track:04-ha" in label_names or "HA-W" in title or "29" in parent_nums
             or targets_ha_repo(issue))
    if is_ha and "lane:blueprint" not in label_names:
        return "Track 04 (`track:04-ha`) implementation is currently paused under #29"
    return None


def latest_confirmation(comments: list[dict]) -> dict | None:
    current = None
    for c in comments:
        body = c.get("body") or ""
        user = c.get("user") or {}
        if user.get("type") != "Bot" or user.get("login") != "github-actions[bot]":
            continue
        if RELEASE_MARKER_RE.match(body) or IN_REVIEW_MARKER_RE.match(body):
            current = None
        elif CLAIM_MARKER_RE.match(body):
            current = c
    return current


def active_claimant(comments: list[dict]) -> str | None:
    c = latest_confirmation(comments)
    return CLAIM_MARKER_RE.match(c["body"]).group(1) if c else None


def is_authorized_for_transition(comment: dict, comments: list[dict]) -> bool:
    """Allow either the active claimant or a repository member/collaborator."""
    login = (comment.get("user") or {}).get("login", "")
    assoc = (comment.get("author_association") or "").upper()
    if assoc in PRIVILEGED_ASSOCIATIONS:
        return True
    owner = active_claimant(comments)
    return bool(owner and login and owner.lower() == login.lower())


def _decline_claim(login: str, reason: str) -> dict:
    return {
        "action": "reply",
        "remove": [],
        "add": [],
        "reply": f"<!-- hcf-claim-bot:declined:{login} -->\n@{login} `/claim` declined: {reason}",
    }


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

    if cmd == "claim" and label_names & {"lane:integrator", "role:staging", "role:integration"}:
        return _decline_claim(login, "Release coordination uses the maintainer batch record.")

    if cmd == "renew":
        if (not login or active_claimant(comments) != login or
                label_names & STATUS_LABELS != {"status:claimed"} or "kind:work-unit" not in label_names):
            return {"action": "reply", "reply": "Renewal declined. Check current ownership with a maintainer."}
        paused = pause_reason(issue, label_names)
        if paused:
            return {"action": "reply", "reply": f"Renewal declined. {paused}."}
        deadline = (now or datetime.now(timezone.utc)) + timedelta(hours=4)
        return {"action": "reply", "reply": (
            f"<!-- hcf-claim-bot:claim:{login} -->\\n"
            f"Renewed by @{login} (lease through `{deadline:%Y-%m-%dT%H:%M:%SZ}`).")}

    if cmd == "claim":
        conflicting_kinds = label_names & CONFLICTING_KIND_LABELS
        if conflicting_kinds:
            kinds = ", ".join(sorted(conflicting_kinds))
            return _decline_claim(login, f"issues labeled `{kinds}` cannot be claimed via bot.")

        existing_lanes = label_names & ALL_LANE_LABELS
        if len(existing_lanes) > 1:
            lanes_str = ", ".join(sorted(existing_lanes))
            return _decline_claim(
                login,
                f"issue has multiple owning lane labels ({lanes_str}); ask a maintainer to keep one `lane:*` label.",
            )

        other_states = label_names & (STATUS_LABELS - {"status:ready"})
        if other_states:
            current = ", ".join(sorted(other_states))
            return _decline_claim(login, f"issue must have only `status:ready` (found: `{current}`).")

        needs_bootstrap = ("kind:work-unit" not in label_names) or ("status:ready" not in label_names)
        inferred_lane = next(iter(existing_lanes)) if existing_lanes else infer_lane(issue)

        if needs_bootstrap:
            issue_author = ((issue.get("user") or {}).get("login") or "").lower()
            assoc = (comment.get("author_association") or "").upper()
            is_author_or_maint = (bool(issue_author) and issue_author == login.lower()) or (
                assoc in PRIVILEGED_ASSOCIATIONS
            )
            if not is_author_or_maint:
                return _decline_claim(
                    login,
                    "this issue is not yet labeled `kind:work-unit` + `status:ready` "
                    "(only the issue author or a maintainer can bootstrap-claim a newly self-filed work unit).",
                )
            if not inferred_lane:
                return _decline_claim(
                    login,
                    "could not determine a single owning lane (`lane:lean`, `lane:core`, or `lane:blueprint`). "
                    "Prefix the issue title with `[Lane B / ...]`, `[Lane C / ...]`, or `[Lane D / ...]` "
                    "(or name the lane under `## Target`) and try `/claim` again.",
                )
            if not is_work_unit_shaped(issue, label_names):
                return _decline_claim(
                    login,
                    "self-filed work units must include a `[Lane B/C/D / ...]` title prefix, "
                    "`Part of #<parent>`, or `## Target` / `## Acceptance` sections before claiming.",
                )

        effective_labels = set(label_names)
        if inferred_lane:
            effective_labels.add(inferred_lane)

        paused = pause_reason(issue, effective_labels)
        if paused:
            return _decline_claim(login, f"{paused}.")

        if needs_bootstrap and inferred_lane not in BOOTSTRAP_ALLOWED_LANES:
            return _decline_claim(login, f"`{inferred_lane}` cannot be bootstrapped via self-filed claim.")

        if not existing_lanes and not inferred_lane:
            return _decline_claim(login, "issue is missing an owning `lane:*` label.")

        add_labels: list[str] = []
        if "kind:work-unit" not in label_names:
            add_labels.append("kind:work-unit")
        if not existing_lanes and inferred_lane:
            add_labels.append(inferred_lane)
        add_labels.append("status:claimed")
        remove_labels = ["status:ready"] if "status:ready" in label_names else []

        expiry = ((now or datetime.now(timezone.utc)).replace(microsecond=0) + timedelta(hours=4))
        expiry_str = expiry.strftime("%Y-%m-%dT%H:%M:%SZ")
        if remove_labels:
            transition = "`status:ready` → `status:claimed`"
        else:
            added_str = ", ".join(f"`{lbl}`" for lbl in add_labels)
            transition = f"self-filed work unit initialized with {added_str}"
        return {
            "action": "mutate",
            "remove": remove_labels,
            "add": add_labels,
            "reply": (
                f"<!-- hcf-claim-bot:claim:{login} -->\n"
                f"Claimed by @{login} ({transition}; lease through `{expiry_str}`).\n\n"
                "Open a PR from your fork of the target repository, then comment `/in-review <PR-URL>` "
                "(or `/in-review` for a Lane D draft handoff) when ready, `/renew` with progress, or `/release` to return this issue to `status:ready`."
            ),
        }

    if "kind:work-unit" not in label_names:
        return {"action": "reply", "remove": [], "add": [],
                "reply": f"@{login} `/{cmd}` ignored: only `kind:work-unit` issues can be claimed via bot."}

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


def was_reassigned(call, url, receipt):
    # Manual relabeling after a receipt invalidates its association with this claim.
    page = 1
    while True:
        events = call("GET", f"{url}/events?per_page=100&page={page}")
        if any(e["event"] in ("labeled", "unlabeled") and
               e.get("label", {}).get("name") == "status:claimed" and
               e["created_at"] > receipt["created_at"] for e in events):
            return True
        if len(events) < 100:
            break
        page += 1
    return False


def run_event(event: dict, call: Callable, now: datetime | None = None) -> dict:
    repo = event["repository"]["full_name"]
    issue_num = event["issue"]["number"]
    comment = event["comment"]
    if not parse_command(comment.get("body") or ""):
        return {"action": "ignore"}
    # Re-fetch live issue state so serialized concurrent /claim runs never double-claim.
    live_issue = call("GET", f"/repos/{repo}/issues/{issue_num}")
    comments = list_all_comments(call, repo, issue_num)
    receipt = latest_confirmation(comments)
    if receipt and was_reassigned(call, f"/repos/{repo}/issues/{issue_num}", receipt):
        # A new manual assignment cannot inherit the previous claimant's privileges.
        comments = []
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
