#!/usr/bin/env python3
"""Render the hub's formalization dashboard from project priorities and the HTT ledger."""

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import ha_chart
import htt_chart
import shared_books
import issue_progress
from rzk_progress import rzk_evidence


ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "external" / "higher-topos-theory"
LEDGER = "docs/ledger.csv"
SCOPE = "docs/scope-decisions.csv"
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

**[Synthetic mathematics](../blueprint/synthetic-proof-transfer.md)**

- **Evidence** — State the construction, hypotheses and scope of each result
- **Next steps** — Select work by its independent mathematical purpose

**[Higher Topos Theory in Lean](#higher-topos-theory-in-lean)** (#580)

- **Evidence** — Book ledger, {ledger}
- **Next steps** — Reuse the foundational quasicategory and CSS library in [`lean-formalizations`](https://github.com/higher-category-formalization/lean-formalizations/tree/{lean})

**[Higher Algebra in Lean](../blueprint/04-higher-algebra.md)** (#29)

- **Evidence** — [Statement reviews and verified proofs](#higher-algebra-in-lean) · [Pinned HA catalog](https://github.com/higher-category-formalization/higher-algebra/tree/{ha}/catalog)
- **Next steps** — Check [live ready units](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Atrack%3A04-ha+label%3Alane%3Alean+label%3Akind%3Awork-unit+label%3Astatus%3Aready), prerequisites and ownership before claiming."""

DTT = "https://github.com/higher-category-formalization/directed-type-theory/tree"

PAUSED_TRACKS = """\
## Paused tracks

**Lane A · Synthetic Rzk** (`rzk-formalizations`, `rzk-shott`, #30) stays paused until a maintainer explicitly lifts or narrows the pause. Read-only audits (#1387) and minimal mRsk compiler examples remain in scope. Lean HTT (#580) continues.

See [current Track 05 goals](../blueprint/synthetic-proof-transfer.md) for scope. Earlier compatibility and implementation plans have expired. The [narrow pilot]({issues}/30#issuecomment-7747821431) for #1088 was retracted.

**Paper-level dependencies** vary by result. The [`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny) draft at `e22dd61e` needs audit (#1834). Related work covers the erratum (#1833), non-tiny direct classifier (#1835), cubical `rar` comparison (#709) and archived powered locks (#1836). These carry no Lean completion credit and impose no blanket prerequisite for restarting Lane A."""

PAPER_TRACKS = """\
## Paper-level research tracks

These drafts are paper-only. Lean verification of their full claims remains open.

**[Phase III C1]({dtt}/d63a8dfb6a436b5d542b22ddfd3334722b48b9c6/okf/phase3)** · Revision `d63a8df` · Specification `8c97f8ab716bc372`

- Tracker #1587

**[`okf/tiny/`]({dtt}/e22dd61e353e0c310446fd8277062d045efa0914/okf/tiny)** · Revision `e22dd61` · Specification `23b28d8e6b81d5cc`

- Audit #1834 → #1833, #1835, #709

**[`okf/algorithms/`]({dtt}/e29d3a2445c8544dc0c0e83cde4cfe0422611ade/okf/algorithms)** · Revision `e29d3a2` · Specification `6b5ad07df004fc34`

- Audit #1883 → #1740, #1741, #1751

**[`okf/transfer/`]({dtt}/7a0ae24627fe0f15a52fc45ab6db8d088fce571f/okf/transfer)** · Revision `7a0ae24` · Specification `416eeb2270439cfe`

- Audit #1883 → #1885, #1887, #1886, #1752, #1387

**[`okf/cat-universe/`]({dtt}/1aad1b5e5a3e143eae257990fb7673c70acecc49/okf/cat-universe)** · Revision `1aad1b5` · Specification `d0a4379b7c9c3d7f`

- Audit #1884 → #1888, #1889, #1890"""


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
    ]
    for title, (issue, stages) in BOOK_ROADMAPS.items():
        counts = Counter(status for _, _, status, _ in stages)
        lines.append(
            f"- [{title}]({issue_progress.URL}/{issue}) · {counts['Complete']}/{len(stages)} complete"
            f" · {counts['Partial']} partial"
        )

    lines += ["", "<details>", "<summary>Stage targets and Blueprint evidence</summary>"]
    for title, (_, stages) in BOOK_ROADMAPS.items():
        lines += ["", f"### {title}", ""]
        for stage, target, status, track in stages:
            evidence = f" · [Track {track:02}](../blueprint/{TRACKS[track]}.md)" if track is not None else ""
            lines.append(f"- **{stage}** · {target} · **{status}**{evidence}")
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


def disposition(counts):
    total = sum(counts.values())
    assessed = counts["proved"] + counts["reused"] + counts["refuted"]
    return f"{assessed:,} / {total:,} ({assessed / total:.1%})", total - assessed


def scope_breakdown(rows, decisions):
    """Count unresolved references once even if several clauses have decisions."""
    unresolved = {row["ref"] for row in rows
                  if row["status"] not in {"proved", "reused", "refuted"}}
    scoped = defaultdict(set)
    for row in decisions:
        if row["edition"] == "April 2017" and row["ref"] in unresolved:
            scoped[row["ref"]].add(row["decision"])
    chapters = Counter(ref.split(".", 1)[0] for ref in scoped)
    kinds = Counter(kind for kinds_at_ref in scoped.values() for kind in kinds_at_ref)
    return chapters, kinds


def scope_summary(total, remaining, scoped, kinds, url):
    recorded = total - remaining + scoped
    return (
        f"**HTT ledger** — {recorded:,} / {total:,} ({recorded / total:.1%}) entries have "
        f"a proof, reuse, refutation or [scope decision]({url}). "
        f"The {remaining:,} unresolved entries include {remaining - scoped:,} without a scope decision "
        f"and {scoped:,} with decisions on specific clauses "
        f"({kinds['excluded']} excluded · {kinds['deferred']} deferred · {kinds['external']} external). "
        "Decisions can overlap and leave other clauses open. They grant no proof credit."
    )


def chapter_row(key, counts, scoped=0):
    label = f"Chapter {key}" if key.isdigit() else f"Appendix {key}"
    assessed, remaining = disposition(counts)
    detail = f" ({scoped} with scope decisions, {remaining - scoped} without)" if scoped else ""
    done = counts["proved"] + counts["reused"]
    total = sum(counts.values())
    return (
        f"| {label} | **{done}/{total} ({done / total:.1%}) covered** · {counts['proved']} proved"
        f" · {counts['reused']} reused<br>{assessed} assessed · {counts['refuted']} refuted"
        f" · {remaining} unresolved{detail} |"
    )


def book_coverage(pin):
    if not (BOOK / ".git").exists():
        raise SystemExit("Initialize external/higher-topos-theory before generating progress.")
    revision = git_book("rev-parse", "HEAD").strip()
    if revision != pin:
        raise SystemExit("HTT checkout differs from Hub HEAD. Update the submodule before generating progress.")
    rows = list(csv.DictReader(git_book("show", f"{revision}:{LEDGER}").splitlines(keepends=True)))
    decisions = csv.DictReader(git_book("show", f"{revision}:{SCOPE}").splitlines(keepends=True))
    chapters = defaultdict(Counter)
    for row in rows:
        chapters[row["ref"].split(".", 1)[0]][row["status"]] += 1
    if not chapters:
        raise SystemExit("The HTT source ledger has no entries.")
    return revision, chapters, *scope_breakdown(rows, decisions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-issues", action="store_true",
                        help="Refresh Hub work queues via gh api before rendering")
    args = parser.parse_args()
    pins = hub_pins()
    revision, chapters, scoped, kinds = book_coverage(pins.get("higher-topos-theory"))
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
    history = htt_chart.revision_counts(
        git_book, revision, LEDGER, with_refutations=True, scope_decisions=SCOPE)
    if history[-1][1:] != (book_total["proved"], covered, sum(book_total.values()),
                           book_total["refuted"], sum(scoped.values())):
        raise SystemExit("Latest HTT history point differs from pinned ledger.")
    shared_lines, shared_charts, shared_rows, window = shared_books.dashboard(
        pins["lean-formalizations"], history)
    ha_lines, shared_charts["ha.svg"] = ha_chart.dashboard(pins["higher-algebra"])
    chart = htt_chart.render(
        history, window=window,
        caption="Each point marks a ledger or scope-decision revision at its commit time.")
    total = sum(book_total.values())
    counts = f"{book_total['proved']:,} proved · {book_total['reused']:,} reused / {total:,} · {book_total['refuted']:,} refuted"
    pin = f"at [`{revision[:7]}`]({ledger_url})"
    page = "okf/generated/progress.md"
    assessed, remaining = disposition(book_total)
    assessment = (f"**HTT source statements assessed** — {assessed} · "
                  f"{book_total['refuted']:,} refuted · {remaining:,} unresolved. "
                  "Refutations count toward assessment only, never proof coverage.")
    scope = scope_summary(total, remaining, sum(scoped.values()), kinds,
                          ledger_url.removesuffix(LEDGER) + SCOPE)
    summary = [
        "",
        "| Book | Proved in Lean | Reused | Covered | Coverage |",
        "| --- | ---: | ---: | ---: | ---: |",
        shared_books.coverage_row("Higher Topos Theory", ledger_url, history[-1][:4]),
        *shared_rows,
        "",
        assessment,
        "",
        scope,
        "",
        f"[HTT by chapter]({page}#higher-topos-theory-in-lean) · "
        f"[Riehl–Verity and Cisinski]({page}#riehlverity-and-cisinski-in-lean)",
        "",
        "<details>",
        "<summary>Priorities and work queues</summary>",
        "",
        f"- [Active priorities]({page}#active-priorities) track machine-checked Lean results, "
        "conditional comparisons and paper-level drafts separately.",
        f"- Higher Algebra in Lean ({issue_progress.link(29)}) is active. "
        f"[New Rzk library work remains paused]({page}#paused-tracks) ({issue_progress.link(30)}).",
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
        issue_progress.linked(ACTIVE_PRIORITIES.format(
            ledger=f"{counts} {pin}", ha=pins["higher-algebra"], lean=pins["lean-formalizations"])),
        "",
        issue_progress.linked(PAUSED_TRACKS.format(issues=issue_progress.URL, dtt=DTT)),
        "",
        issue_progress.linked(PAPER_TRACKS.format(dtt=DTT)),
        "",
        "## Higher Topos Theory in Lean",
        "",
        "**Proof coverage** " + progress(covered, total),
        "",
        assessment,
        "",
        scope,
        "",
        "![HTT proof coverage rises from below; refutations and clause-level scope decisions extend down from above](htt.svg)",
        "",
        f"{book_total['proved']:,} proved · {book_total['reused']:,} reused · {book_total['refuted']:,} refuted · [HTT ledger at `{revision[:7]}`]({ledger_url})",
        "",
        "<details>",
        "<summary>Coverage by chapter and appendix</summary>",
        "",
        "Refuted items have a counterexample to at least one printed claim. "
        "A corrected statement or a remaining clause may still need work. Assessment does not close Issues.",
        "",
        "| Scope | Coverage and assessment |",
        "| --- | --- |",
        *(chapter_row(key, counts, scoped[key]) for key, counts in chapters.items()),
    ]
    lines += ["", "</details>", ""]
    lines += ha_lines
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
