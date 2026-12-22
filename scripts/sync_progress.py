#!/usr/bin/env python3
"""Render the hub's formalization dashboard from project priorities and the HTT ledger."""

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import htt_chart
import shared_books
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

ACTIVE_PRIORITIES = """\
## Active priorities

See the [current project goals](../../README.md#current-project-goals). Machine-checked Lean results cover the stated scope. [Conditional comparisons](../blueprint/index.md#source-applicability) depend on extra premises or unresolved source matches. Paper-only claims await formalization.

| Priority | Evidence | Next steps |
| --- | --- | --- |
| **Standalone mRsk compiler (Lean 4)** (#1090, #1587) | Machine-checked Lean kernel slices (#1662–#1670, #1733, #1737), C1v1 CLI (#1671), dependent display sharpening (#1746), dependent-sum projection replay (#1769) and literal based J replay for one directed root (#1777) | General dependent replacement and congruence (#1738); #1798 → #1799 |
| **Source-to-model soundness & first transfers** (#530, #31) | Machine-checked Lean components include the ordinal Reedy hierarchy (#1262), bounded direct soundness (#1560) and C1 guards, substitution and moving union (#1672–#1674, #1731). End-to-end comparisons remain conditional. | #1732 → #1742 / #1743 → #703 → #707 (finality), then #706 (Yoneda). Direct classifier #1835 |
| **[Higher Topos Theory in Lean](#higher-topos-theory-in-lean)** (#580) | Book ledger, {ledger} | Reuse the foundational quasicategory and CSS library in [`lean-formalizations`](../../external/lean-formalizations) |
| **Directed type theory & transfer audits** (#1587, #1387) | Paper-only C1 specification frozen at `8c97f8ab`. Scoped Lean comparisons include native identity insertion (#1860) and prescribed-extension spaces (#1882, #1892, #1895); these do not establish the general theorem. | Independent Lane D audits of companion papers (#1834, #1883, #1884) → #1885, #1887–#1889 |"""

DTT = "https://github.com/higher-category-formalization/directed-type-theory/tree"

PAUSED_TRACKS = """\
## Paused tracks

**Lane A · Synthetic Rzk** (`rzk-formalizations`, `rzk-shott`, #30) stays paused until a maintainer explicitly lifts or narrows the pause. Read-only audits (#1387) and minimal mRsk compiler examples remain in scope. Lean HTT (#580) continues.

The [pause rationale]({issues}/1772#issuecomment-7748468982) prioritizes the stratified mRsk compiler (#1090), soundness (#530) and first transfers (#31) while source-fidelity gaps (#1387) are resolved. The [narrow pilot]({issues}/30#issuecomment-7747821431) for #1088 was retracted. It neither claims the issue nor restarts Lane A.

**Paper-level dependencies** vary by result. The [`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) draft at `e22dd61e` needs audit (#1834). Related work covers the erratum (#1833), non-tiny direct classifier (#1835), cubical `rar` comparison (#709) and post-C1 powered locks (#1836). These carry no Lean completion credit and impose no blanket prerequisite for restarting Lane A.

**Track 04 · Higher Algebra** (#29) [remains paused]({issues}/29#issuecomment-7624932011). The staged paper gateways (#1885 / #1886 and #1890) do not resume implementation."""

PAPER_TRACKS = """\
## Paper-level research tracks

These drafts are paper-only. Lean verification of their full claims remains open.

| Draft | Revision | Specification | Tracker, audit and follow-ups |
| --- | --- | --- | --- |
| [Phase III C1]({dtt}/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3) | `d63a8df` | `8c97f8ab716bc372` | #1587 |
| [`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) | `e22dd61` | `23b28d8e6b81d5cc` | Audit #1834 → #1833, #1835, #709, #1836 |
| [`okf/algorithms/`]({dtt}/e29d3a2445c8544dc0c0e83cde4cfe0422611ade/okf/algorithms) | `e29d3a2` | `6b5ad07df004fc34` | Audit #1883 → #1740, #1741, #1751 |
| [`okf/transfer/`]({dtt}/7a0ae24627fe0f15a52fc45ab6db8d088fce571f/okf/transfer) | `7a0ae24` | `416eeb2270439cfe` | Audit #1883 → #1885, #1887, #1886, #1752, #1387 |
| [`okf/cat-universe/`]({dtt}/1aad1b5e5a3e143eae257990fb7673c70acecc49/okf/cat-universe) | `1aad1b5` | `d0a4379b7c9c3d7f` | Audit #1884 → #1888, #1889, #1890 (paused under #29) |"""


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


def chapter_row(key, counts):
    label = f"Chapter {key}" if key.isdigit() else f"Appendix {key}"
    done = counts["proved"] + counts["reused"]
    total = sum(counts.values())
    return (
        f"| {label} | {done}/{total} ({done / total:.1%}) | {counts['proved']} "
        f"| {counts['reused']} | {counts['refuted']} |"
    )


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
    readme = README.read_bytes()
    start, end = README_START.encode(), README_END.encode()
    if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(end) < readme.index(start):
        raise SystemExit("README.md must contain one ordered pair of formalization progress markers.")
    before = readme[:readme.index(start) + len(start)]
    after = readme[readme.index(end):]
    newline = b"\r\n" if b"\r\n" in readme else b"\n"
    book_total = sum(chapters.values(), Counter())
    ledger_url = (
        "https://github.com/higher-category-formalization/higher-topos-theory/"
        f"blob/{revision}/{LEDGER}"
    )
    covered = book_total["proved"] + book_total["reused"]
    history = htt_chart.revision_counts(git_book, revision, LEDGER)
    if history[-1][1:] != (book_total["proved"], covered, sum(book_total.values())):
        raise SystemExit("Latest HTT history point differs from pinned ledger.")
    shared_lines, shared_charts, shared_rows, window = shared_books.dashboard(
        pins["lean-formalizations"], history)
    chart = htt_chart.render(history, window=window)
    total = sum(book_total.values())
    counts = f"{book_total['proved']:,} proved · {book_total['reused']:,} reused / {total:,} · {book_total['refuted']:,} refuted"
    pin = f"at [`{revision[:7]}`]({ledger_url})"
    page = "okf/generated/progress.md"
    summary = [
        "",
        "| Book | Proved in Lean | Reused | Covered | Coverage |",
        "| --- | ---: | ---: | ---: | ---: |",
        shared_books.coverage_row("Higher Topos Theory", ledger_url, history[-1]),
        *shared_rows,
        "",
        f"[HTT by chapter]({page}#higher-topos-theory-in-lean) · "
        f"[Riehl–Verity and Cisinski]({page}#riehlverity-and-cisinski-in-lean)",
        "",
        "<details>",
        "<summary>Priorities and work queues</summary>",
        "",
        f"- [Active priorities]({page}#active-priorities) track machine-checked Lean results, "
        "conditional comparisons and paper-level drafts separately.",
        f"- [Paused tracks]({page}#paused-tracks) include Lane A / synthetic Rzk ({issue_progress.link(30)}) "
        f"and Higher Algebra ({issue_progress.link(29)}).",
        f"- [Work queues]({page}#work-queues) · [Paper tracks]({page}#paper-level-research-tracks) · "
        f"[Rzk evidence]({page}#rzk-verification-evidence) · [Book roadmaps]({page}#book-and-source-roadmaps)",
        "",
        "</details>",
        "",
    ]
    lines = [
        "---",
        "type: progress-dashboard",
        "title: Formalization Progress",
        "description: Active priorities, book coverage, project queues, proof advice and Rzk verification evidence.",
        "---",
        "",
        "# Formalization Progress",
        "",
        "[Active priorities](#active-priorities) · [Paused tracks](#paused-tracks) · "
        "[Paper tracks](#paper-level-research-tracks) · [HTT ledger](#higher-topos-theory-in-lean) · "
        "[Work queues](#work-queues) · [Research notes](#informal-mathematical-research) · "
        "[Rzk evidence](#rzk-verification-evidence) · [Book roadmaps](#book-and-source-roadmaps)",
        "",
        issue_progress.linked(ACTIVE_PRIORITIES.format(ledger=f"{counts} {pin}")),
        "",
        issue_progress.linked(PAUSED_TRACKS.format(issues=issue_progress.URL, dtt=DTT)),
        "",
        issue_progress.linked(PAPER_TRACKS.format(dtt=DTT)),
        "",
        "## Higher Topos Theory in Lean",
        "",
        progress(covered, total),
        "",
        "![HTT ledger coverage over time, with and without reuse](htt.svg)",
        "",
        f"{book_total['proved']:,} proved · {book_total['reused']:,} reused · {book_total['refuted']:,} refuted · [HTT ledger at `{revision[:7]}`]({ledger_url})",
        "",
        "<details>",
        "<summary>Coverage by chapter and appendix</summary>",
        "",
        "Refuted items have a counterexample to at least one printed claim. "
        "They remain in the total and contribute zero to coverage.",
        "",
        "| Scope | Covered | Proved | Reused | Refuted |",
        "| --- | ---: | ---: | ---: | ---: |",
        *(chapter_row(key, counts) for key, counts in chapters.items()),
    ]
    lines += ["", "</details>", ""]
    lines += shared_lines
    lines += issue_progress.render(snapshot)
    lines += rzk_evidence(pins)
    lines += book_roadmaps()
    lines += ["", "Regenerate offline with `python scripts/sync_progress.py`. "
              "Use `--refresh-issues` with authenticated GitHub CLI to replace the dated queue snapshot.", ""]
    if args.refresh_issues:
        SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT.with_name("htt.svg").write_bytes(chart.encode("utf-8"))
    for filename, svg in shared_charts.items():
        OUT.with_name(filename).write_bytes(svg.encode("utf-8"))
    OUT.write_text("\n".join(lines), encoding="utf-8")
    README.write_bytes(before + newline.join(line.encode("utf-8") for line in summary) + after)


if __name__ == "__main__":
    main()
