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


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args], text=True).strip()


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


def build(profile=None):
    pin = git(ROOT, "rev-parse", "HEAD:" + MOUNT)
    book = ROOT / MOUNT
    src = git(book, "show", pin + ":" + LEDGER)
    payload = {"pin": pin}
    issues = {}
    if profile:
        sha = git(profile, "rev-parse", "HEAD")
        issues = reports(git(profile, "show", sha + ":profile/FINDINGS.md"))
        payload["profile"] = sha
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
    payload["rows"] = index(src, locations, data["guides"], issues)
    return embed((reader / "index.html").read_text(), payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--profile", type=Path, help="Optional checkout of the public HCF .github repo")
    args = parser.parse_args()
    output = build(args.profile)
    with args.output.open("x", encoding="utf-8") as f:
        f.write(output)
