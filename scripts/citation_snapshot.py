"""Record a reproducible source snapshot. Does not tag, publish or certify a release."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HUB = "synthetic-and-analytic-higher-categories"
BOOK = "higher-topos-theory"
ORG = "https://github.com/higher-category-formalization/"


def git(root, *args):
    return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=root)


def dependencies(manifest):
    """Keep symbolic inputRev separate from the resolved Git object ID."""
    revisions, sources = {}, {}
    for row in json.loads(manifest)["packages"]:
        name = row.get("name", "")
        if isinstance(name, str) and name.startswith("«") and name.endswith("»"):
            name = name[1:-1]
        rev, url, subdir = row.get("rev"), row.get("url"), row.get("subDir")
        if (not isinstance(name, str) or not name.strip() or name in revisions
                or row.get("type") != "git" or not isinstance(rev, str)
                or not re.fullmatch("[0-9a-f]{40}", rev) or rev == "0" * 40
                or not isinstance(url, str) or not url.strip()
                or (subdir is not None and not isinstance(subdir, str))):
            raise ValueError(f"Missing or ambiguous Git dependency: {name!r}")
        revisions[name] = rev
        sources[name] = {"url": url, "subDir": subdir}
    return revisions, sources


def mount_urls(root, sha):
    """Resolve paths from the selected tree, independent of local submodule configuration."""
    raw = git(root, "config", "--no-includes", "--blob", sha + ":.gitmodules",
              "--null", "--get-regexp", r"^submodule\..*\.(path|url)$")
    modules = {}
    for field in raw.decode().rstrip("\0").split("\0"):
        key, _, value = field.partition("\n")
        section, option = key.rsplit(".", 1)
        settings = modules.setdefault(section, {})
        if option in settings:
            raise ValueError(f"Ambiguous .gitmodules entry for {key}")
        settings[option] = value
    urls = {}
    for module in modules.values():
        path = module.get("path")
        url = module.get("url", "").removesuffix(".git")
        if not path or path in urls or not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", url):
            raise ValueError(f"Cannot identify a unique GitHub source for {path!r}")
        urls[path] = url
    return urls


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
    origins = mount_urls(ROOT, sha)
    pins = {}
    for line in git(ROOT, "ls-tree", sha + ":external").decode().splitlines():
        mode, kind, commit, name = line.split(maxsplit=3)
        if mode == "160000" and kind == "commit":
            pins[name] = commit
    base = ORG + HUB + "/blob/" + sha + "/"
    book = ROOT / "external" / BOOK
    data = {file: git(book, "cat-file", "blob", pins[BOOK] + ":" + file)
            for file in ["docs/ledger.csv", "lake-manifest.json", "lean-toolchain", "lakefile.toml"]}
    locks, sources = dependencies(data["lake-manifest.json"])
    return {
        "schema": 1,
        "scope": "Source snapshot. Build, independent review and release status are not assessed.",
        "hub": sha,
        "citation": base + "CITATION.cff",
        "references": base + "REFERENCES.bib",
        "mounts": {name: {"sha": rev, "url": origins["external/" + name] + "/tree/" + rev}
                   for name, rev in pins.items()},
        "book": {
            "toolchain": data["lean-toolchain"].decode().strip(),
            "ledger": origins["external/" + BOOK] + "/blob/" + pins[BOOK] + "/docs/ledger.csv",
            "coverage": coverage(data["docs/ledger.csv"]),
            "sha256": {file: hashlib.sha256(buf).hexdigest() for file, buf in data.items()},
            "lake_revisions": locks,
            "lake_sources": sources,
            "uses_hub_shared_revision": locks["lean-formalizations"] == pins["lean-formalizations"],
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    print(json.dumps(snapshot(parser.parse_args().ref), indent=2, sort_keys=True, ensure_ascii=False))
