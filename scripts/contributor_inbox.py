"""Read-only public Org queue. Emit JSON lines only after a complete scan."""

import json
import subprocess

from issue_progress import HUB, pages

ORG = HUB.split("/")[0]


def github(path):
    return json.loads(subprocess.check_output(["gh", "api", "--method", "GET", path]))


def collect(get=github):
    for repo in pages(f"orgs/{ORG}/repos?type=public", get):
        name = repo["full_name"]
        base = f"repos/{name}"
        for item in pages(f"{base}/issues?state=open", get):
            number = item["number"]
            pr = "pull_request" in item
            row = dict(repo=name, number=number, url=item["html_url"],
                       kind="PR" if pr else "Issue", author=item["user"]["login"],
                       title=item["title"], updated=item["updated_at"],
                       labels=[label["name"] for label in item["labels"]])
            if item["comments"]:
                latest = max(pages(f"{base}/issues/{number}/comments", get),
                             key=lambda c: c["created_at"], default=None)
                if latest:
                    row["last_comment"] = latest["html_url"]
                    row["last_commenter"] = latest["user"]["login"]
            if pr:
                path = f"{base}/pulls/{number}"
                head = get(path)["head"]["sha"]
                row["head"] = head
                row["reviews"] = [
                    dict(url=r["html_url"], state=r["state"], current=r["commit_id"] == head)
                    for r in pages(path + "/reviews", get)
                ]
                row["inline_comments"] = [c["html_url"] for c in pages(path + "/comments", get)]
            yield row


if __name__ == "__main__":
    rows = list(collect())
    for row in sorted(rows, key=lambda r: r["updated"], reverse=True):
        print(json.dumps(row))
