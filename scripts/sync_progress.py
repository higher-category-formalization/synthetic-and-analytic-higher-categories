#!/usr/bin/env python3
"""Render the hub's formalization dashboard from selected capstones and the HTT ledger."""

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import issue_progress
from rzk_progress import rzk_evidence


ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "external" / "higher-topos-theory"
LEDGER = "docs/ledger.csv"
OUT = ROOT / "okf" / "generated" / "progress.md"
SNAPSHOT = OUT.with_name("issue-progress.json")
README = ROOT / "README.md"
README_START = "<!-- formalization-progress:start -->"
README_END = "<!-- formalization-progress:end -->"

TRACKS = (
    "00-foundations-and-models",
    "01-infty-categories-basics",
    "02-fibrations-and-straightening",
    "03-presentability-and-htt",
    "04-higher-algebra",
    "05-rzk-core-and-cctt-semantics",
)

# One row per selected deliverable. Update status against the linked Blueprint.
PROJECTS = {
    "sHoTT foundations (Rzk)": (
        (0, "Segal and Rezk foundations", "Unverified"),
        (0, "Covariant closures and directed univalence", "Conditional"),
    ),
    "Higher Topos Theory in Rzk": (
        (1, "Pointwise limits and Kan extensions", "Conditional"),
        (2, "Synthetic Yoneda lemma", "Unverified"),
        (2, "Quillen B for fibration base change", "Conditional"),
        (3, "Descent, flattening and marked localization constructions", "Unverified"),
        (3, "Presheaf universal property and the Giraud characterization", "Partial"),
    ),
    "Quasicategories and fibrations in Lean": (
        (0, "Quasicategory foundations", "Complete"),
        (1, "Strong finality and contractible spaces of final vertices", "Complete"),
        (2, "Left and right fibrations under composition and base change", "Complete"),
        (2, "Straightening and unstraightening", "Partial"),
    ),
    "Filtered colimits and presentability in Lean": (
        (3, "Strict κ-filtered colimits of κ-filtered quasicategories", "Complete"),
        (3, "Accessibility, presentability and the adjoint functor theorem", "Partial"),
        (3, "Presheaf universal property and Giraud characterization in Lean", "Open"),
    ),
    "Higher Algebra in Rzk": (
        (4, "Zero morphisms in a Segal type with a specified zero object (ExtExt for absorption)", "Complete"),
        (4, "Pointed and stable ∞-categories (HA-1)", "Partial"),
        (4, "∞-Operads, monadicity and presentable stable algebra (HA-2–4)", "Open"),
    ),
    "Higher Algebra in Lean": (
        (4, "Pointed and stable ∞-categories (HA-1)", "Partial"),
        (4, "∞-Operads, monadicity and presentable stable algebra (HA-2–4)", "Open"),
    ),
    "Algebraic K-theory": (
        (4, "Exact and Waldhausen ∞-categories and connective K-theory", "Specified"),
        (4, "Additivity and BGT corepresentability", "Specified"),
    ),
    "Rzk–Lean model comparison": (
        (0, "Coherent nerve and realization adjunction", "Complete"),
        (0, "Cosmological biequivalences of CSS and quasicategories (Riehl–Verity E.2.2)", "Complete"),
        (5, "End-to-end transport of covariant Yoneda evaluation", "Partial"),
    ),
    "Rzk Core and Path 2 semantics": (
        (5, "Cube substitution and sound tope certificate checking", "Complete"),
        (5, "Verifier for full universe-stratified Rzk", "Partial"),
        (5, "Direct CCTT restriction semantics and concrete bisimplicial soundness", "Partial"),
    ),
}

# Each book view follows the stages in its Hub proposal. Evidence links for
# partial stages point to the pinned work summarized in the Blueprint.
BOOK_ROADMAPS = {
    "Cisinski — Higher Categories and Homotopical Algebra": (9, (
        ("CIS-1", "Ch. 3 · Joyal model structure, equivalences, joins and slices", "Partial", 1),
        ("CIS-2", "Ch. 4–5 · Finality, limits, fibrations and Yoneda", "Partial", 2),
        ("CIS-3", "Ch. 6 · Pointwise Kan extensions and limits", "Open", None),
        ("CIS-4", "Ch. 7 · Localization and calculus of fractions", "Partial", 1),
    )),
    "Riehl–Verity — Elements of ∞-Category Theory": (8, (
        ("RV-1", "∞-Cosmoi and homotopy 2-categories", "Partial", 0),
        ("RV-2", "Adjunctions, limits and comma constructions", "Partial", 0),
        ("RV-3", "Cartesian fibrations and model-independent Yoneda", "Open", None),
        ("RV-4", "Cosmological functors and the CSS–quasicategory comparison", "Partial", 0),
    )),
    "Lurie — Higher Algebra": (6, (
        ("HA-1", "Pointed and stable ∞-categories", "Partial", 4),
        ("HA-2", "∞-Operads and symmetric monoidal ∞-categories", "Open", None),
        ("HA-3", "Algebras, modules and monadicity", "Open", None),
        ("HA-4", "Presentable tensor products and Eₖ-algebras", "Open", None),
    )),
    "Clausen–Scholze — Condensed Mathematics": (7, (
        ("CM-1", "Condensed sets, anima and abelian groups", "Open", None),
        ("CM-2", "Solid modules", "Open", None),
        ("CM-3", "Analytic rings and gaseous modules", "Open", None),
    )),
    "Martini–Wolf and Weinberger — Internal and Synthetic Higher Categories": (10, (
        ("MW-1", "Internal fibrations and straightening", "Partial", 2),
        ("MW-2", "Internal Yoneda, adjunctions and Kan extensions", "Partial", 3),
        ("MW-3", "Internal presentability and localizations", "Open", None),
        ("MW-4", "Interpretation in an ambient ∞-topos", "Open", None),
    )),
}


def book_roadmaps():
    lines = [
        "",
        "## Book and source roadmaps",
        "",
        "Partial stages have checked components or prerequisites. These counts are separate from the HTT ledger.",
        "",
        "| Source | Complete | Partial |",
        "| --- | ---: | ---: |",
    ]
    for title, (issue, stages) in BOOK_ROADMAPS.items():
        counts = Counter(status for _, _, status, _ in stages)
        lines.append(
            f"| [{title}]({issue_progress.URL}/{issue}) | {counts['Complete']}/{len(stages)}"
            f" | {counts['Partial']} |"
        )

    lines += ["", "<details>", "<summary>Stage targets and Blueprint evidence</summary>"]
    for title, (_, stages) in BOOK_ROADMAPS.items():
        lines += [
            "",
            f"### {title}",
            "",
            "| Stage | Target | Status | Blueprint evidence |",
            "| --- | --- | --- | --- |",
        ]
        for stage, target, status, track in stages:
            evidence = f"[Track {track:02}](../blueprint/{TRACKS[track]}.md)" if track is not None else "—"
            lines.append(f"| {stage} | {target} | {status} | {evidence} |")
    return lines + ["", "</details>"]


def progress(done, total):
    ratio = done / total
    width = 20
    eighths = width * 8 * done // total
    filled, remainder = divmod(eighths, 8)
    partial = "▏▎▍▌▋▊▉"[remainder - 1] if remainder else ""
    bar = "█" * filled + partial + "░" * (width - filled - len(partial))
    return f"`{bar}` **{ratio:.1%}** ({done:,} / {total:,})"


def git_book(*args):
    return subprocess.check_output(["git", "-C", str(BOOK), *args], encoding="utf-8")


def hub_pins():
    tree = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "HEAD", "external/"], encoding="utf-8")
    pins = {}
    for entry in tree.splitlines():
        mode, _, sha, path = entry.split(maxsplit=3)
        if mode == "160000":
            pins[Path(path).name] = sha
    return pins


def book_coverage(pin):
    if not (BOOK / ".git").exists():
        raise SystemExit("Initialize external/higher-topos-theory before generating progress.")
    revision = git_book("rev-parse", "HEAD").strip()
    if revision != pin:
        raise SystemExit("HTT checkout differs from Hub HEAD. Update the submodule before generating progress.")
    rows = csv.DictReader(git_book("show", f"{revision}:{LEDGER}").splitlines(keepends=True))
    chapters = defaultdict(Counter)
    for row in rows:
        chapters[row["ref"].split(".", 1)[0]][row["status"]] += 1
    if not chapters:
        raise SystemExit("The HTT source ledger has no entries.")
    return revision, chapters


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-issues", action="store_true",
                        help="Refresh Hub work queues via gh api before rendering")
    args = parser.parse_args()
    pins = hub_pins()
    revision, chapters = book_coverage(pins.get("higher-topos-theory"))
    # Finish collecting and validating before touching the last verified output.
    snapshot = (issue_progress.collect() if args.refresh_issues else
                json.loads(SNAPSHOT.read_text(encoding="utf-8")))
    milestones = [row for project in PROJECTS.values() for row in project]
    roadmap = progress(sum(status == "Complete" for _, _, status in milestones), len(milestones))
    readme = README.read_bytes()
    start, end = README_START.encode(), README_END.encode()
    if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(end) < readme.index(start):
        raise SystemExit("README.md must contain one ordered pair of formalization progress markers.")
    before = readme[:readme.index(start) + len(start)]
    after = readme[readme.index(end):]
    newline = b"\r\n" if b"\r\n" in readme else b"\n"
    summary = [
        "",
        f"**Organization roadmap** {roadmap} of selected Blueprint milestones. "
        "[Conditional and unverified claims](okf/blueprint/index.md#source-applicability) are excluded.",
        "",
        "[Project milestones, book roadmaps, and Lean HTT chapter coverage](okf/generated/progress.md)"
        " · [Work queues and research](okf/generated/progress.md#work-queues)"
        " · [Rzk evidence and example](okf/generated/progress.md#rzk-verification-evidence)",
        "",
    ]
    book_total = sum(chapters.values(), Counter())
    ledger_url = (
        "https://github.com/higher-category-formalization/higher-topos-theory/"
        f"blob/{revision}/{LEDGER}"
    )
    lines = [
        "---",
        "type: progress-dashboard",
        "title: Formalization Progress",
        "description: Selected milestones, book coverage, project queues, proof advice and Rzk verification evidence.",
        "---",
        "",
        "# Formalization Progress",
        "",
        "[HTT ledger](#higher-topos-theory-in-lean) · [Work queues](#work-queues) · "
        "[Research notes](#informal-mathematical-research) · [Rzk evidence](#rzk-verification-evidence) · "
        "[Book roadmaps](#book-and-source-roadmaps)",
        "",
        "## Organization roadmap",
        "",
        roadmap,
        "",
        "Only Complete results count at their stated scope. "
        "[Source comparisons](../blueprint/index.md#source-applicability) marked Conditional or Unverified "
        "remain outside the score. Book coverage and verification evidence are separate.",
        "",
        "| Project | Complete |",
        "| --- | ---: |",
    ]
    for name, entries in PROJECTS.items():
        done = sum(row[2] == "Complete" for row in entries)
        lines.append(f"| {name} | {done}/{len(entries)} |")

    lines += [
        "",
        "## Higher Topos Theory in Lean",
        "",
        progress(book_total["proved"] + book_total["reused"], sum(book_total.values())),
        "",
        f"{book_total['proved']:,} proved · {book_total['reused']:,} reused · [HTT ledger at `{revision[:7]}`]({ledger_url})",
        "",
        "<details>",
        "<summary>Coverage by chapter and appendix</summary>",
        "",
        "| Scope | Covered | Proved | Reused |",
        "| --- | ---: | ---: | ---: |",
    ]
    for key, counts in chapters.items():
        label = f"Chapter {key}" if key.isdigit() else f"Appendix {key}"
        done = counts["proved"] + counts["reused"]
        total = sum(counts.values())
        lines.append(f"| {label} | {done}/{total} ({done / total:.1%}) | {counts['proved']} | {counts['reused']} |")
    lines += ["", "</details>", ""]
    lines += issue_progress.render(snapshot)
    lines += rzk_evidence(pins)
    lines += book_roadmaps()
    lines += [
        "",
        "## Blueprint milestones by project",
        "",
        "<details>",
        f"<summary>All {len(milestones)} milestones and their status</summary>",
        "",
        "Complete credits the named result only. Conditional flags a variant or an extra premise. "
        "Unverified flags a missing comparison. Partial covers components or prerequisites. "
        "Specified means a documented target. Open means the result is outstanding.",
        "",
    ]
    for name, entries in PROJECTS.items():
        lines += [f"### {name}", "", "| Milestone | Status | Blueprint |", "| --- | --- | --- |"]
        for track, milestone, status in entries:
            lines.append(f"| {milestone} | {status} | [{track:02}](../blueprint/{TRACKS[track]}.md) |")
        lines.append("")
    lines += ["</details>", "", "Regenerate offline with `python scripts/sync_progress.py`. "
              "Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.", ""]
    if args.refresh_issues:
        SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    README.write_bytes(before + newline.join(line.encode("utf-8") for line in summary) + after)


if __name__ == "__main__":
    main()
