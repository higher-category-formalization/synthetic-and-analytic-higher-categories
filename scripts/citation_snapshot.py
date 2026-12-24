"""Record a reproducible source snapshot. Does not tag, publish or certify a release."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HUB = "synthetic-and-analytic-higher-categories"
BOOK = "higher-topos-theory"
ORG = "https://github.com/higher-category-formalization/"


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def dependencies(manifest):
    rows = json.loads(manifest)["packages"]
    result = {r["name"].strip("«»"): r["rev"] for r in rows}
    if len(rows) != len(result) or any(r["type"] != "git" or not r["rev"] for r in rows):
        raise ValueError("Missing or ambiguous dependency pin")
    return result


def coverage(ledger):
    rows = list(csv.DictReader(io.StringIO(ledger.decode())))
    if not rows or len({r["ref"] for r in rows}) != len(rows):
        raise ValueError("Empty or ambiguous ledger")
    counts = Counter(r["status"] for r in rows)
    if set(counts) - {"proved", "reused", "planned", "blocked", "refuted"}:
        raise ValueError("Unknown status. Check the current coverage convention.")
    return {"rows": len(rows), "complete": counts["proved"] + counts["reused"], "counts": counts}


def snapshot(ref):
    sha = git(ROOT, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
    pins = {}
    for line in git(ROOT, "ls-tree", sha + ":external").decode().splitlines():
        mode, kind, commit, name = line.split(maxsplit=3)
        if mode == "160000" and kind == "commit":
            pins[name] = commit
    base = ORG + HUB + "/blob/" + sha + "/"
    book = ROOT / "external" / BOOK
    data = {file: git(book, "show", pins[BOOK] + ":" + file)
            for file in ["docs/ledger.csv", "lake-manifest.json", "lean-toolchain", "lakefile.toml"]}
    locks = dependencies(data["lake-manifest.json"])
    return {
        "schema": 1,
        "scope": "Source snapshot. Build, independent review and release status are not assessed.",
        "hub": sha,
        "citation": base + "CITATION.cff",
        "references": base + "REFERENCES.bib",
        "mounts": {name: {"sha": rev, "url": ORG + name + "/tree/" + rev}
                   for name, rev in pins.items()},
        "book": {
            "toolchain": data["lean-toolchain"].decode().strip(),
            "ledger": ORG + BOOK + "/blob/" + pins[BOOK] + "/docs/ledger.csv",
            "coverage": coverage(data["docs/ledger.csv"]),
            "sha256": {file: hashlib.sha256(buf).hexdigest() for file, buf in data.items()},
            "lake_revisions": locks,
            "uses_hub_shared_revision": locks["lean-formalizations"] == pins["lean-formalizations"],
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    print(json.dumps(snapshot(parser.parse_args().ref), indent=2, sort_keys=True, ensure_ascii=False))
