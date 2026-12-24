"""Build a single offline HTML file at the Hub's committed Book pin."""
import argparse
from collections import defaultdict
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tarfile

from lean_scan import lean_code, LEAN_DECL_RE

ROOT = Path(__file__).resolve().parents[1]
MOUNT = "external/higher-topos-theory"
LEDGER = "docs/ledger.csv"
ISSUE = re.compile(r"^\| \[Hub #(\d+)\]\(https://github.com/higher-category-formalization/"
                   r"synthetic-and-analytic-higher-categories/issues/\1\).*?\| ([^|]+)\|")
REF = re.compile(r"(?<![\w.])(?:[1-7]|A)\.\d+\.\d+\.\d+(?!\w|\.\d)")


BASE_URL = "https://github.com/higher-category-formalization/"
REPORT_URL = BASE_URL + "synthetic-and-analytic-higher-categories/issues/"
CHECK_URL = re.compile(re.escape(BASE_URL) + r"(?:synthetic-and-analytic-higher-categories|"
                       r"higher-topos-theory)/(?:issues|pull)/[1-9]\d*(?:#issuecomment-\d+)?")
CHECK_LINK = re.compile(r"\[(Machine|Independent|Human · (supported|partial|disputed|inconclusive))\]"
                        r"\(([^)]+)\)")
GUIDE_HEADER = "| Issue | Passage | Report | Checks | Checked by |"
SHA = re.compile("[a-f0-9]{40}")


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args], text=True).strip()


def validate_link(record):
    if not CHECK_URL.fullmatch(record["url"]):
        raise ValueError("Expected a public HCF check link")
    if record.get("kind") == "human":
        if (record["outcome"] not in {"supported", "partial", "disputed", "inconclusive"}
                or not record["url"].startswith(f"{REPORT_URL}{record['issue']}#issuecomment-")):
            raise ValueError("Human comparison must cite its own report and outcome")


def finding_checks(text):
    """Import only explicit evidence cells in the HTT source table. Ignore public credit."""
    inside = enabled = False
    checked = {}
    for line in text.splitlines():
        if line.startswith(("## ", "### ")):
            inside = line == "### Jacob Lurie — Higher Topos Theory"
            enabled = False
        if not inside:
            continue
        if line.startswith("| Issue |"):
            enabled = line == GUIDE_HEADER
        if not enabled or not line.startswith("| [#"):
            continue
        number, passage, _, links, _ = [col.strip() for col in re.split(r"(?<!\\)\|", line)[1:-1]]
        match = re.fullmatch(r"\[#(\d+)\]\(" + re.escape(REPORT_URL) + r"\1\)", number)
        if not match:
            raise ValueError("Unexpected Hub issue link")
        issue = int(match[1])
        refs = set(REF.findall(passage.split("<br>")[0]))
        records = []
        for link in links.split("<br>"):
            if link == "—":
                continue
            match = CHECK_LINK.fullmatch(link)
            if not match:
                raise ValueError(f"Unexpected check in report #{issue}")
            kind = "human" if match[2] else {"Machine": "lean", "Independent": "independent"}[match[1]]
            record = dict(kind=kind, url=match[3], issue=issue)
            if kind == "human":
                record["outcome"] = match[2]
            validate_link(record)
            records.append(record)
        if issue in checked or sum(r["kind"] == "human" for r in records) > 1:
            raise ValueError(f"Ambiguous evidence for report #{issue}")
        checked[issue] = (refs, records)
    return checked


def add_checks(rows, pin, tree, data, findings):
    """Keep report dispositions separate from declarations and overall build evidence."""
    by_ref = {row["ref"]: row for row in rows}
    build = None
    if pin == data["pin"]:
        build = data["build"]
        validate_link(build)
        if tree != build["tree"] or not SHA.fullmatch(build["revision"]):
            raise ValueError("Recheck the Book build record")
        for ref, checks in data["entries"].items():
            if ref not in by_ref:
                raise ValueError(f"No ledger entry {ref} for review record")
            for check in checks:
                validate_link(check)
                if check["kind"] == "human":
                    if findings:
                        continue  # the selected profile controls that report, including withdrawals
                elif (check["kind"] not in {"lean", "independent"} or not check["scope"].strip()
                      or not SHA.fullmatch(check["revision"])):
                    raise ValueError(f"Invalid check for {ref}")
                by_ref[ref].setdefault("checks", []).append(check)
    for issue, (refs, checks) in findings.items():
        for ref in refs & by_ref.keys():
            row = by_ref[ref]
            if issue not in row["issues"]:
                row["issues"].append(issue)
            if checks:
                row.setdefault("checks", []).extend(checks)
    return build


def reports(text):
    by_ref = defaultdict(set)
    inside = False
    for line in text.splitlines():
        if line.startswith("### "):
            inside = line == "### Jacob Lurie — Higher Topos Theory"
        if inside and (match := ISSUE.match(line)):
            for ref in REF.findall(match[2].split("<br>")[0]):
                by_ref[ref].add(int(match[1]))
    if not by_ref:
        raise ValueError("Unrecognized Findings format")
    return by_ref


def declarations(files):
    locations = defaultdict(set)
    for path, source in files:
        clean = lean_code(source)
        for match in LEAN_DECL_RE.finditer(clean):
            line = clean.count("\n", 0, match.start()) + 1
            locations[match[1].split(".")[-1]].add(f"{path}#L{line}")
    return locations


def index(src, locations, guides, issues):
    rows = []
    reader = csv.DictReader(io.StringIO(src))
    if not reader.fieldnames or "ref" not in reader.fieldnames:
        raise ValueError("Missing ledger header")
    seen = set()
    line = 2
    for row in reader:
        ref = row["ref"]
        if not REF.fullmatch(ref) or ref in seen:
            raise ValueError(f"Invalid reference {ref}")
        seen.add(ref)
        names = []
        for name in row["lean_declarations"].split("|"):
            name = name.strip()
            if name:
                paths = locations.get(name.split(".")[-1], set())
                link = next(iter(paths)) if len(paths) == 1 and name.startswith("HigherToposTheory.") else None
                names.append([name, link])
        rows.append(dict(ref=ref, kind=row["kind"], page=row["printed_page"], status=row["status"],
                         note=row["notes"], names=names, line=line, guide=guides.get(ref),
                         issues=sorted(issues.get(ref, []))))
        line = reader.line_num + 1
    for ref, guide in guides.items():
        row = next(r for r in rows if r["ref"] == ref)
        if (guide["status"] != row["status"] or not seen.issuperset(guide["related"])
                or not any(n.endswith("." + guide["anchor"]) and link for n, link in row["names"])):
            raise ValueError(f"Recheck the guide for {ref}")
    return rows


def embed(template, payload):
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    if template.count("READER_JSON") != 1:
        raise ValueError("Invalid reader template")
    return template.replace("READER_JSON", blob)


CHECK_NAMES = {"lean": "Lean check", "independent": "Independent review", "human": "Human source check"}


def check_paths(book, pin, paths, rows):
    guides = {r["ref"] for r in rows if r["guide"]}
    for path in paths:
        if not set(path["refs"]) <= guides:
            raise ValueError(f"Missing guide for {path['title']}")
        for part in path["parts"]:
            for link in part["links"].values():
                match = re.fullmatch(r"((?:Examples|HigherToposTheory)/[\w/]+\.lean)#L(\d+)-L(\d+)", link)
                if not match:
                    raise ValueError(f"Invalid Book link {link}")
                source = git(book, "cat-file", "blob", f"{pin}:{match[1]}")
                if not 1 <= int(match[2]) <= int(match[3]) <= len(source.splitlines()):
                    raise ValueError(f"Line range outside source for {link}")


def highlights(payload):
    """Render the same three paths as GitHub Markdown, without hosting a site."""
    if not payload["paths"] or not payload["build"]:
        raise ValueError("Recheck guides and build evidence at the new pin before replacing this snapshot.")
    rows = {row["ref"]: row for row in payload["rows"]}
    pin, build = payload["pin"], payload["build"]
    book = BASE_URL + "higher-topos-theory/blob/" + pin + "/"
    lines = [
        "# HTT Reader · What did we prove?",
        "",
        "Explore three results from Jacob Lurie’s *Higher Topos Theory* "
        "(IAS edition, April 9, 2017). Each link opens the code or ledger at "
        f"[Book `{pin[:8]}`]({book}docs/ledger.csv).",
        "",
        "[Counterexample](#counterexample) · [Reuse](#reuse) · [Open comparison](#open-comparison) "
        "· [Search the complete Book offline](USAGE.md)",
        "",
        f"[Batch 11]({build['url']}) reports a full Lean build and axiom audit at "
        f"`{build['revision'][:8]}`. The mounted tree is identical. Individual checks below "
        "cover the linked claims and revisions. A dash means no separate record here. "
        "Human comparisons concern the printed passage. They give no endorsement of the Lean code.",
    ]
    for path in payload["paths"]:
        lines.extend(["", "## " + path["section"], "", "**" + path["title"] + "**", ""])
        refs = [rows[ref] for ref in path["refs"]]
        lines.append(" · ".join(f"[{r['kind']} {r['ref']} · IAS p. {r['page']}]"
                                f"({book}docs/ledger.csv#L{r['line']}) (`{r['status']}`)" for r in refs))
        lines.extend(["", path["intro"]])
        for part in path["parts"]:
            lines.extend(["", "### " + part["title"], "", part["text"], "",
                          " · ".join(f"[{label}]({book}{link})" for label, link in part["links"].items())])
        lines.extend(["", "> " + path["note"], "", "| HTT | Check | Scope of the linked evidence |",
                      "|---|---|---|"])
        for row in refs:
            for kind, label in CHECK_NAMES.items():
                records = [r for r in row.get("checks", []) if r["kind"] == kind]
                links = []
                for record in records:
                    if kind == "human":
                        detail = f"Report #{record['issue']} · {record['outcome']}"
                    else:
                        detail = record["revision"][:8]
                    links.append(f"[{detail}]({record['url']}) " + record.get("scope", ""))
                lines.append(f"| {row['ref']} | {label} | {'<br>'.join(links) or '—'} |")
    return "\n".join(lines) + "\n"


def build(profile=None, *, markdown=False):
    pin = git(ROOT, "rev-parse", "HEAD:" + MOUNT)
    book = ROOT / MOUNT
    src = git(book, "show", pin + ":" + LEDGER)
    payload = {"pin": pin}
    issues, findings = {}, {}
    if profile:
        sha = git(profile, "rev-parse", "HEAD")
        issues = reports(git(profile, "show", sha + ":profile/FINDINGS.md"))
        if git(profile, "ls-tree", sha, "--", "profile/finding/README.md"):
            findings = finding_checks(git(profile, "show", sha + ":profile/finding/README.md"))
        payload["profile"] = sha
        payload["hasGuide"] = bool(findings)
    with subprocess.Popen(["git", "-C", book, "archive", pin, "HigherToposTheory"],
                          stdout=subprocess.PIPE) as process:
        with tarfile.open(fileobj=process.stdout, mode="r|") as files:
            locations = declarations((f.name, files.extractfile(f).read().decode())
                                     for f in files if f.isfile() and f.name.endswith(".lean"))
        process.stdout.read()
        if process.wait():
            raise ValueError("Book archive unavailable")
    reader = ROOT / "reader"
    data = json.loads((reader / "guides.json").read_text())
    if data["pin"] != pin:
        print("Book pin changed. Omitting guides until rechecked.", file=sys.stderr)
        data["guides"] = {}
        data["paths"] = []
    payload["rows"] = index(src, locations, data["guides"], issues)
    payload["paths"] = data["paths"]
    check_paths(book, pin, data["paths"], payload["rows"])
    tree = git(book, "rev-parse", pin + "^{tree}")
    evidence = json.loads((reader / "checks.json").read_text())
    payload["build"] = add_checks(payload["rows"], pin, tree, evidence, findings)
    if markdown:
        return highlights(payload)
    return embed((reader / "index.html").read_text(), payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--highlights", action="store_true", help="Write the pinned GitHub reading page")
    mode.add_argument("--profile", type=Path, help="Optional checkout of the public HCF .github repo")
    args = parser.parse_args()
    output = build(args.profile, markdown=args.highlights)
    with args.output.open("x", encoding="utf-8") as f:
        f.write(output)
