"""Higher Algebra statement and proof reviews at pinned first-parent revisions."""
import csv
import io
import json
import subprocess
import tarfile
from datetime import datetime
from pathlib import Path

from htt_chart import JST, render

BOOK = Path(__file__).resolve().parents[1] / "external/higher-algebra"
CATALOG = "catalog/items.csv"


def counts(catalog, records):
    refs = [row["ref"] for row in csv.DictReader(catalog)]
    remaining = set(refs)
    if not refs or len(remaining) != len(refs) or "" in remaining:
        raise ValueError("Empty or duplicate HA catalog references")
    reviewed = verified = 0
    for record in records:
        ref, state = record["ref"], record["state"]
        if ref not in remaining or state not in ("unstarted", "draft", "reviewed", "linked", "verified"):
            raise ValueError(f"Unknown or duplicate HA reference or invalid state: {ref} ({state})")
        remaining.remove(ref)
        reviewed += state in ("reviewed", "linked", "verified")
        verified += state == "verified"
    return verified, reviewed, len(refs)


def history(pin):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(BOOK), *args])

    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        raise SystemExit("Fetch full higher-algebra history before generating progress")
    log = git("log", "--first-parent", "--format=%ct %H", pin, "--", CATALOG, "metadata/*.json")
    rows = []
    for line in reversed(log.decode().splitlines()):
        stamp, sha = line.split()
        data = git("archive", sha, CATALOG, "metadata")
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
            catalog = archive.extractfile(CATALOG).read().decode().splitlines(True)
            records = (json.load(archive.extractfile(item)) for item in archive
                       if item.isfile() and item.name.endswith(".json"))
            rows.append((datetime.fromtimestamp(int(stamp), JST), *counts(catalog, records)))
    if not rows:
        raise SystemExit("No HA catalog history found")
    return rows


def dashboard(pin):
    rows = history(pin)
    _, verified, reviewed, total = rows[-1]
    peak = max(r / n for _, _, r, n in rows)
    ceiling = next(cap for cap in (.15, .25, .5, 1) if peak <= cap)
    chart = render(rows, title="Higher Algebra in Lean", ceiling=ceiling, highlight_lower=True,
                   labels=("Verified", "Reviewed"), denominator="catalog items",
                   caption="Catalog and item metadata revisions by commit time")
    url = f"https://github.com/higher-category-formalization/higher-algebra/tree/{pin}"
    return [
        "## Higher Algebra in Lean", "",
        "![Higher Algebra statement reviews and verified proofs over time](ha.svg)", "",
        f"Of [{total:,} catalog items]({url}/catalog/items.csv), "
        f"**{reviewed:,}** ({reviewed/total:.2%}) have reviewed statements, including "
        f"**{verified:,}** ({verified/total:.2%}) with verified proofs.", "",
        f"[Item metadata at `{pin[:7]}`]({url}/metadata) · Reviewed includes "
        "`reviewed`, `linked` and `verified`. Only `verified` counts toward proof coverage.", "",
    ], chart
