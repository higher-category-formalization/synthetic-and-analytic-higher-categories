"""Report expired GitHub confirmations. Never edit ownership or labels."""
import os
import re
from datetime import datetime, timezone
from claim_bot import api_request, latest_confirmation, list_all_comments, was_reassigned

DEADLINE = re.compile(r"lease through `(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)`")


def inspect_issue(call, repo, n, now):
    url = f"/repos/{repo}/issues/{n}"
    history = list_all_comments(call, repo, n)
    receipt = latest_confirmation(history)
    match = receipt and DEADLINE.search(receipt["body"])
    if not match:
        return "manual or unknown deadline"
    try:
        deadline = datetime.strptime(match[1], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return "unknown deadline"
    if now < deadline:
        return "current"
    marker = f"<!-- hcf-expired:{receipt['id']} -->"
    if any(c["user"]["login"] == "github-actions[bot]" and c["body"].startswith(marker)
           for c in history):
        return "already flagged"
    live = call("GET", url)
    labels = {x["name"] for x in live["labels"]}
    if (live["state"] != "open" or "kind:work-unit" not in labels or
            {x for x in labels if x.startswith("status:")} != {"status:claimed"} or
            live["comments"] != len(history)):
        return "changed during scan"
    if was_reassigned(call, url, receipt):
        return "manual relabel, check history"
    if call("GET", url)["updated_at"] != live["updated_at"]:
        return "changed during scan"
    body = (f"{marker}\nThe confirmation in [this comment](https://github.com/{repo}/issues/"
            f"{n}#issuecomment-{receipt['id']}) expired at {match[1]}. "
            "Ownership is unchanged. Check later updates, manual assignments, branches, "
            "draft PRs and unpublished work before deciding whether to renew or hand off.")
    call("POST", url + "/comments", {"body": body})
    return "flagged"


def report(call, repo, now):
    page = 1
    while True:
        issues = call("GET", f"/repos/{repo}/issues?state=open&labels=status%3Aclaimed&per_page=100&page={page}")
        for issue in issues:
            if "pull_request" not in issue:
                n = issue["number"]
                yield f"- #{n} — {inspect_issue(call, repo, n, now)}"
        if len(issues) < 100:
            break
        page += 1


if __name__ == "__main__":
    def github(method, path, payload=None):
        return api_request(os.environ["GITHUB_TOKEN"], method, path, payload)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as out:
        for line in report(github, os.environ["GITHUB_REPOSITORY"], datetime.now(timezone.utc)):
            print(line, file=out)
